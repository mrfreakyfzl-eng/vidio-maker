#!/usr/bin/env python3
"""Video Studio: build a video scene by scene, with every layer cached.

Each scene goes through its own steps:  voice-over -> visual -> effects/captions.
The scene results are joined, then the audio (voice-over, SFX, music) is mixed on top.
Every step is saved under a hash of its inputs, so changing one thing rebuilds only
what depends on it. A scene that fails never stops the others: the last good version
(or a red placeholder) is used and the failure is reported.

Commands (python3 studio.py <command> -h for details):
  new <name>             make a new project
  status <name>          timeline with absolute times and what is cached
  render <name>          build the video (only what changed)
  preview <name> <id>    build one scene with its sound, for a quick look
  stills <name> <id>     still frames of one scene, to check the picture
  sheet <name>           update the breakdown sheet files (site/) and list what to publish
  notes <name> <file>    list review notes (exported from the sheet) by time and scene
  history <name>         list saved versions
  restore <name> <v>     put a saved version's project.json back
  clone <voice> <files> --mine  clone your OWN voice (local, free) and make it the default
  eleven-voices [--shared]  list ElevenLabs voice ids (Indonesian library voices with --shared)
  sfx-lib                (re)make the built-in sound effects
"""
import argparse, hashlib, json, math, os, re, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.abspath(__file__))
VENDOR = os.path.join(ROOT, 'vendor')
SFX_DIR = os.path.join(VENDOR, 'sfx')
PROJECTS = os.path.join(ROOT, 'projects')
SITE = os.path.join(ROOT, 'site')
HF = ['npx', '--yes', 'hyperframes@' + os.environ.get('HF_VERSION', '0.8.181')]
FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FONT_FALLBACK = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SR = 48000


# ---------------------------------------------------------------- helpers
class StepError(Exception):
    pass


def sh(cmd, cwd=None, quiet=True):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if r.returncode != 0:
        tail = '\n'.join((r.stderr or r.stdout or '').strip().splitlines()[-12:])
        raise StepError(f'{os.path.basename(cmd[0])} failed:\n{tail}')
    return r.stdout


_fh = {}


def fhash(path):
    st = os.stat(path)
    key = (path, st.st_size, st.st_mtime_ns)
    if key not in _fh:
        h = hashlib.sha1()
        with open(path, 'rb') as f:
            for b in iter(lambda: f.read(1 << 20), b''):
                h.update(b)
        _fh[key] = h.hexdigest()
    return _fh[key]


def dhash(*parts):
    return hashlib.sha1(json.dumps(parts, sort_keys=True, default=str).encode()).hexdigest()[:12]


def tc(sec):
    sec = max(0.0, sec)
    m = int(sec // 60)
    return f'{m}:{sec - m * 60:04.1f}'


def probe_dur(path):
    out = sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path])
    try:
        return float(out.strip())
    except ValueError:
        raise StepError(f'cannot read the length of {path}')


def esc_expr(s):
    return s.replace(',', r'\,')


def font():
    return FONT if os.path.exists(FONT) else FONT_FALLBACK


# ---------------------------------------------------------------- project
class Project:
    def __init__(self, name):
        self.name = name
        self.dir = os.path.join(PROJECTS, name)
        self.file = os.path.join(self.dir, 'project.json')
        if not os.path.exists(self.file):
            sys.exit(f'No project "{name}". Make one: python3 studio.py new {name}')
        with open(self.file) as f:
            try:
                self.cfg = json.load(f)
            except json.JSONDecodeError as e:
                sys.exit(f'project.json is not valid JSON: {e}')
        c = self.cfg
        self.W, self.H = int(c.get('width', 1920)), int(c.get('height', 1080))
        self.fps = int(c.get('fps', 30))
        self.build = os.path.join(self.dir, 'build')
        self.cache = os.path.join(self.build, 'cache')
        os.makedirs(self.cache, exist_ok=True)
        self.state_file = os.path.join(self.build, 'state.json')
        self.state = json.load(open(self.state_file)) if os.path.exists(self.state_file) else {'scenes': {}}
        ids = [s.get('id') for s in c.get('scenes', [])]
        dup = {i for i in ids if ids.count(i) > 1}
        if None in ids or dup:
            sys.exit(f'Every scene needs a unique "id". Problem: {dup or "missing id"}')

    def path(self, p):
        return p if os.path.isabs(p) else os.path.join(self.dir, p)

    def save_state(self):
        json.dump(self.state, open(self.state_file, 'w'), indent=1)

    @property
    def scenes(self):
        return self.cfg.get('scenes', [])


# ---------------------------------------------------------------- voice-over
def warn(msg):
    print(f'  ! {msg}', file=sys.stderr, flush=True)


VOICE_FX = {
    # deep, warm male: lower pitch (formants kept), more chest, a little presence, light room
    'deep': ('rubberband=pitch={pitch}:formant=preserved,equalizer=f=110:t=q:w=1:g=4,'
             'equalizer=f=3200:t=q:w=1.5:g=2,highpass=f=60,'
             'acompressor=threshold=0.1:ratio=3:attack=10:release=150,aecho=0.9:0.5:40:0.12'),
    'clean': 'highpass=f=70,acompressor=threshold=0.12:ratio=2.5:attack=10:release=150',
    # energetic, upfront male: a little lower (formants kept), presence and air, firmer compression
    'energetic': ('rubberband=pitch={pitch}:formant=preserved,highpass=f=80,equalizer=f=150:t=q:w=1:g=2,'
                  'equalizer=f=3000:t=q:w=1.2:g=3.5,equalizer=f=8000:t=q:w=1.5:g=2,'
                  'acompressor=threshold=0.08:ratio=4:attack=5:release=90'),
    # bright, natural voice (no pitch change): clarity, presence, a little air, even level
    'bright': ('highpass=f=75,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3500:t=q:w=1.2:g=2.5,'
               'equalizer=f=9000:t=q:w=1.5:g=2,acompressor=threshold=0.1:ratio=3:attack=5:release=100'),
    'none': 'anull',
}


def say_text(text, tts):
    """Spelling the voice engine reads (captions keep the real text)."""
    out = text
    for a, b in (tts.get('say') or {}).items():
        out = re.sub(r'(?<!\w)' + re.escape(a) + r'(?!\w)', b, out, flags=re.I)
    if tts.get('engine') == 'mbrola':
        out = re.sub(r'(?i)sy(?=[aeiou])', lambda m: m.group(0)[0] + 'iy', out)  # id1 has no "sy"
    return out


def google_tts(text, tts, raw):
    """Google Cloud Text-to-Speech. The key comes from the network proxy (saved credential) or
    GOOGLE_TTS_API_KEY; it is never printed."""
    import base64, urllib.request
    voice = tts.get('voice', 'id-ID-Wavenet-C')
    audio = {'audioEncoding': 'LINEAR16', 'sampleRateHertz': 48000, 'speakingRate': float(tts.get('rate', 1.0))}
    if 'Chirp' not in voice and tts.get('semitones') is not None:  # Chirp 3 HD voices take no pitch
        audio['pitch'] = float(tts['semitones'])
    body = {'input': {'text': text},
            'voice': {'languageCode': tts.get('language', 'id-ID'), 'name': voice},
            'audioConfig': audio}
    req = urllib.request.Request('https://texttospeech.googleapis.com/v1/text:synthesize',
                                 data=json.dumps(body).encode(), method='POST',
                                 headers={'Content-Type': 'application/json',
                                          'X-Goog-Api-Key': os.environ.get('GOOGLE_TTS_API_KEY', 'proxy-injected')})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            open(raw, 'wb').write(base64.b64decode(json.load(r)['audioContent']))
    except Exception as e:  # noqa: BLE001
        raise StepError(f'Google TTS failed: {str(e)[:200]}')


ELEVEN_API = 'https://api.elevenlabs.io'


def eleven_request(path, body=None, timeout=90, raw_body=None):
    """Call the ElevenLabs API. The key comes from the network proxy (a network secret saved on
    the environment for api.elevenlabs.io) or ELEVENLABS_API_KEY; it is never printed."""
    import urllib.request, urllib.error
    key = os.environ.get('ELEVENLABS_API_KEY') or 'sk_proxyinjectedkey0000000000000000000000000000000'
    data, ctype = raw_body or ((json.dumps(body).encode(), 'application/json') if body is not None else (None, 'application/json'))
    req = urllib.request.Request(ELEVEN_API + path, method='POST' if data is not None else 'GET',
                                 data=data, headers={'xi-api-key': key, 'Content-Type': ctype})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        detail = e.read()[:300].decode('utf-8', 'replace')
        raise StepError(f'ElevenLabs {e.code}: {detail}')
    except Exception as e:  # noqa: BLE001
        raise StepError(f'ElevenLabs failed: {str(e)[:200]}')


def eleven_multipart(path, fields, files, timeout=180):
    """POST multipart/form-data to ElevenLabs. files = [(field, filepath)]. Returns bytes."""
    import uuid, mimetypes
    b = uuid.uuid4().hex
    out = []
    for k, v in fields.items():
        out += [f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()]
    for k, fp in files:
        mt = mimetypes.guess_type(fp)[0] or 'application/octet-stream'
        out += [f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{os.path.basename(fp)}"\r\n'
                f'Content-Type: {mt}\r\n\r\n'.encode(), open(fp, 'rb').read(), b'\r\n']
    out.append(f'--{b}--\r\n'.encode())
    return eleven_request(path, raw_body=(b''.join(out), f'multipart/form-data; boundary={b}'), timeout=timeout)


def eleven_tts(text, tts, raw):
    """ElevenLabs text to speech (multilingual models speak Indonesian). tts: voice (voice_id),
    model (eleven_multilingual_v2 | eleven_v3 | eleven_turbo_v2_5), stability, similarity, style,
    speed (0.7-1.2), boost. Moods change speed, stability and style."""
    voice = tts.get('voice')
    if not voice or str(voice).startswith('id-ID'):
        raise StepError('ElevenLabs needs a voice_id in tts.voice (list them: python3 studio.py eleven-voices)')
    model = tts.get('model', 'eleven_multilingual_v2')
    vs = {'stability': float(tts.get('stability', 0.38)),
          'similarity_boost': float(tts.get('similarity', 0.8)),
          'style': float(tts.get('style', 0.45)),
          'use_speaker_boost': bool(tts.get('boost', True)),
          'speed': max(0.7, min(1.2, float(tts.get('speed', 1.0))))}
    if model == 'eleven_v3':  # v3 takes stability only as 0, 0.5 or 1
        vs['stability'] = min((0.0, 0.5, 1.0), key=lambda x: abs(x - vs['stability']))
    body = {'text': text, 'model_id': model, 'voice_settings': vs}
    if model != 'eleven_v3':
        body['language_code'] = tts.get('language', 'id')
    if tts.get('seed') is not None:
        body['seed'] = int(tts['seed'])
    data = eleven_request(f'/v1/text-to-speech/{voice}?output_format=mp3_44100_192', body, timeout=120)
    if len(data) < 1000:
        raise StepError('ElevenLabs returned no audio')
    open(raw, 'wb').write(data)


def edge_tts(text, tts, raw):
    """Microsoft Edge neural voices through edge-tts (github.com/rany2/edge-tts): free, no key.
    Needs speech.platform.bing.com on the network. Indonesian: id-ID-ArdiNeural (male),
    id-ID-GadisNeural (female)."""
    try:
        import edge_tts as _  # noqa: F401
    except ImportError:
        raise StepError('edge-tts missing. Install: pip install edge-tts')
    cmd = [sys.executable, '-m', 'edge_tts', '--voice', tts.get('voice', 'id-ID-ArdiNeural'),
           f"--rate={tts.get('rate', '+0%')}", f"--pitch={tts.get('pitch', '+0Hz')}",
           f"--volume={tts.get('volume', '+0%')}", '--text', text, '--write-media', raw]
    proxy = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    if proxy:  # edge-tts (aiohttp) ignores proxy variables unless told
        cmd[3:3] = ['--proxy', proxy]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if r.returncode != 0 or not os.path.exists(raw) or os.path.getsize(raw) < 1000:
        raise StepError(f'edge-tts failed: {(r.stderr or r.stdout).strip().splitlines()[-1:] or "no audio"}')


# Emotions as changes to speed (%), pitch (Hz) and loudness (%) from the base voice. A line or a
# part of a line picks one with "mood"; project tts.moods can add or override presets.
MOODS = {
    'netral':   {'rate': 0,   'pitch': 0,   'volume': 0},
    'tanya':    {'rate': -3, 'pitch': 16, 'volume': 2},    # curious question
    'semangat': {'rate': 10, 'pitch': 20, 'volume': 12},   # excited
    'wow':      {'rate': -6, 'pitch': 26, 'volume': 10},    # amazed, "kerennya"
    'tegas':    {'rate': -8, 'pitch': -6, 'volume': 12},   # confident, the key point
    'jelas':    {'rate': -5, 'pitch': -2, 'volume': 0},    # explaining, easy to follow
    'hangat':   {'rate': -3, 'pitch': 8, 'volume': 2},    # friendly, warm
    'lega':     {'rate': -12, 'pitch': -6, 'volume': -3},   # relief, "tenang"
    'ajakan':   {'rate': 6, 'pitch': 14, 'volume': 12},   # call to action
    'segera':   {'rate': 12, 'pitch': 10, 'volume': 14},   # urgency, "segera"
}


def _num(v, default=0.0):
    m = re.match(r'\s*([+-]?\d+(?:\.\d+)?)', str(v if v is not None else default))
    return float(m.group(1)) if m else float(default)


def apply_mood(tts, mood):
    """Return tts settings with a mood applied, in the terms each engine understands."""
    if not mood:
        return tts
    presets = {**MOODS, **(tts.get('moods') or {})}
    m = presets.get(mood) if isinstance(mood, str) else mood
    if m is None:
        raise StepError(f'unknown mood "{mood}" (moods: {", ".join(sorted(presets))})')
    r, pt, vl = float(m.get('rate', 0)), float(m.get('pitch', 0)), float(m.get('volume', 0))
    t = {k: v for k, v in tts.items() if k != 'moods'}
    e = t.get('engine', 'espeak')
    if e == 'edge':
        t['rate'] = f"{int(round(_num(t.get('rate'), 0) + r)):+d}%"
        t['pitch'] = f"{int(round(_num(t.get('pitch'), 0) + pt)):+d}Hz"
        t['volume'] = f"{int(round(_num(t.get('volume'), 0) + vl)):+d}%"
    elif e == 'elevenlabs':
        t['speed'] = round(max(0.7, min(1.2, float(t.get('speed', 1.0)) * (1 + r / 100))), 3)
        lift = max(0.0, (pt + vl) / 40)  # livelier moods: less stable, more style
        t['stability'] = round(max(0.15, float(t.get('stability', 0.38)) - 0.12 * lift), 3)
        t['style'] = round(min(1.0, float(t.get('style', 0.45)) + 0.2 * lift), 3)
        vl = 0  # loudness is evened out after synthesis; keep the voice's own dynamics
    elif e == 'google':
        t['rate'] = round(float(t.get('rate', 1.0)) * (1 + r / 100), 3)
        if 'Chirp' not in str(t.get('voice', '')):
            t['semitones'] = round(float(t.get('semitones') or 0) + pt / 8, 2)
    else:  # mbrola / espeak
        t['speed'] = int(round(float(t.get('speed', 160)) * (1 + r / 100)))
        t['pitch_base'] = int(max(0, min(99, float(t.get('pitch_base', 50)) + pt * 1.2)))
    if vl:
        t['gain_db'] = round(vl * 0.12, 2)  # loudness after normalisation (+10% -> +1.2 dB)
    if t.get('fallback'):
        t['fallback'] = apply_mood({**t['fallback'], 'moods': tts.get('moods')}, mood)
    return t


def line_text(l):
    """A vo line's words: its text, or its parts joined."""
    if l.get('parts'):
        return ' '.join((p.get('text') or '').strip() for p in l['parts'] if (p.get('text') or '').strip())
    return (l.get('text') or '').strip()


def tts_parts(P, l, tts):
    """A line made of parts, each with its own mood, joined with short pauses."""
    if not l.get('parts'):
        return tts_line(P, l['text'].strip(), apply_mood(tts, l.get('mood')))
    segs = []
    for i, part in enumerate(l['parts']):
        if not (part.get('text') or '').strip():
            continue
        p, _ = tts_line(P, part['text'].strip(), apply_mood(tts, part.get('mood') or l.get('mood')))
        segs.append((p, float(part.get('pause', 0.12)) if i < len(l['parts']) - 1 else 0.0))
    key = dhash('parts', [(fhash(p), pz) for p, pz in segs])
    out = os.path.join(P.cache, f'voline-{key}.wav')
    if not os.path.exists(out):
        cmd, flt = ['ffmpeg', '-v', 'error', '-y'], []
        for i, (p, pz) in enumerate(segs):
            cmd += ['-i', p]
            flt.append(f'[{i}:a]apad=pad_dur={pz}[s{i}]')
        flt.append(''.join(f'[s{i}]' for i in range(len(segs))) + f'concat=n={len(segs)}:v=0:a=1[o]')
        sh(cmd + ['-filter_complex', ';'.join(flt), '-map', '[o]', '-ac', '2', '-ar', str(SR), out])
    return out, probe_dur(out)


VC_PYTHON = os.environ.get('STUDIO_VC_PYTHON') or os.path.join(ROOT, '.venv-vc', 'bin', 'python')
VC_SETUP = ('python3 -m venv .venv-vc && .venv-vc/bin/pip install chatterbox-tts onnxruntime soundfile "setuptools<81"'
            ' (needs huggingface.co and us.aws.cdn.hf.co allowed)')


def clone_ref(c):
    ref = c.get('ref') if isinstance(c, dict) else c
    p = ref if os.path.isabs(ref) else os.path.join(ROOT, ref)
    if not os.path.exists(p):
        raise StepError(f'clone reference missing: {ref}. Make it: python3 studio.py clone <name> <recording> --mine')
    return p


def clone_voice(raw, c):
    """Turn a synthetic take into the cloned voice (tools/voiceclone.py, Chatterbox, local)."""
    if not os.path.exists(VC_PYTHON):
        raise StepError(f'voice clone tools missing. Install: {VC_SETUP}')
    out = raw.rsplit('.', 1)[0] + '.vc.wav'
    r = subprocess.run([VC_PYTHON, '-I', os.path.join(ROOT, 'tools', 'voiceclone.py'), clone_ref(c), raw, out],
                       capture_output=True, text=True, timeout=1800)
    if r.returncode != 0 or not os.path.exists(out):
        raise StepError('voice clone failed: ' + ((r.stderr or r.stdout).strip().splitlines() or ['?'])[-1])
    os.remove(raw)
    return out


def tts_line(P, text, tts):
    """One spoken line -> cached 48 kHz stereo wav. Returns (path, seconds)."""
    engine = tts.get('engine', 'espeak')
    fx = tts.get('fx', 'deep' if engine == 'mbrola' else 'none')
    spoken = say_text(text, tts)
    key = dhash('vo3', spoken, {k: v for k, v in tts.items() if k != 'say'},
                fhash(clone_ref(tts['clone'])) if tts.get('clone') else '')
    out = os.path.join(P.cache, f'vo-{key}.wav')
    if not os.path.exists(out):
        raw = out + '.raw.wav'
        if engine == 'espeak':
            sh(['espeak-ng', '-v', tts.get('voice', 'id'), '-s', str(int(tts.get('speed', 165))), '-w', raw, spoken])
        elif engine == 'mbrola':
            if not os.path.exists('/usr/share/mbrola/id1'):
                raise StepError('MBROLA voice missing. Install: apt-get install -y mbrola mbrola-id1')
            sh(['espeak-ng', '-v', tts.get('voice', 'mb-id1'), '-s', str(int(tts.get('speed', 150))),
                '-p', str(int(tts.get('pitch_base', 35))), '-g', str(int(tts.get('gap', 2))), '-w', raw, spoken])
        elif engine in ('google', 'edge', 'elevenlabs'):
            try:
                if engine == 'google':
                    google_tts(spoken, tts, raw)
                elif engine == 'elevenlabs':
                    raw = out + '.raw.mp3'
                    eleven_tts(spoken, tts, raw)
                else:
                    raw = out + '.raw.mp3'
                    edge_tts(spoken, tts, raw)
            except StepError as e:
                fb = tts.get('fallback')
                if not fb:
                    raise
                warn(f'{e}; using the fallback voice ({fb.get("engine")}) for this render')
                return tts_line(P, text, {**{k: v for k, v in tts.items() if k == 'say'}, **fb})
        else:
            raise StepError(f'unknown TTS engine "{engine}" (edge, elevenlabs, google, mbrola, espeak, none) or give vo.file')
        if tts.get('clone'):
            try:
                raw = clone_voice(raw, tts['clone'])
            except StepError as e:
                warn(f'{e}; this line keeps the base voice')
        chain = VOICE_FX.get(fx, fx).format(pitch=float(tts.get('deep_pitch', 0.86)))
        sh(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af',
            f'aresample=48000,{chain},silenceremove=start_periods=1:start_threshold=-50dB,'
            f'areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,loudnorm=I=-16:TP=-1.5'
            + (f",volume={tts['gain_db']}dB,alimiter=limit=0.89:level=disabled" if tts.get('gain_db') else ''),
            '-ar', '48000', '-ac', '2', out])
        os.remove(raw)
    return out, probe_dur(out)


def fit_line(P, path, length, room):
    """Speed a line up (at most 1.3x) so it ends before `room` seconds."""
    if room <= 0 or length <= room:
        return path, length, None
    f = min(1.3, length / room)
    out = path.replace('.wav', f'-x{f:.3f}.wav')
    if not os.path.exists(out):
        sh(['ffmpeg', '-v', 'error', '-y', '-i', path, '-af', f'atempo={f:.4f}', out])
    new = probe_dur(out)
    return out, new, (f'line is {length:.1f}s for a {room:.1f}s slot; sped up {f:.2f}x' +
                      ('' if new <= room + 0.05 else ', still too long: shorten the text or the slot'))


def vo_scene(P, sc, dur):
    """The scene's voice-over as one track. Returns (path, at, length, lines, warnings);
    lines = [(text, at, length)] in scene seconds, for captions."""
    vo = sc.get('vo') or {}
    if vo.get('file'):
        p = P.path(vo['file'])
        if not os.path.exists(p):
            raise StepError(f'voice-over file not found: {vo["file"]}')
        n = probe_dur(p)
        at = float(vo.get('at', 0))
        return p, at, n, [((vo.get('captions') or vo.get('text') or ''), at, n)], []
    tts = dict(P.cfg.get('tts', {}))
    tts.update({k: v for k, v in vo.items() if k not in ('text', 'lines', 'at', 'gain', 'captions', 'file', 'mood')})
    lines = vo.get('lines') or ([{'text': vo['text'], 'at': vo.get('at', 0.3)}] if vo.get('text') else [])
    lines = [l for l in lines if line_text(l)]
    if not lines or tts.get('engine') == 'none':
        return None, 0.0, 0.0, [], []
    built, warns = [], []
    for i, l in enumerate(lines):
        p, n = tts_parts(P, l, tts)
        at = float(l.get('at', 0.3))
        nxt = float(lines[i + 1].get('at', 0)) if i + 1 < len(lines) else (dur if dur else 0)
        if vo.get('fit', P.cfg.get('tts', {}).get('fit', True)) and nxt:
            p, n, w = fit_line(P, p, n, nxt - at - 0.15)
            if w:
                warns.append(f'"{line_text(l)[:30]}…": {w}')
        built.append((p, at, n, line_text(l)))
    first = built[0][1]
    if len(built) == 1:
        p, at, n, t = built[0]
        return p, at, n, [(t, at, n)], warns
    key = dhash('voscene', [(fhash(p), at) for p, at, _, _ in built])
    out = os.path.join(P.cache, f'voscene-{key}.wav')
    if not os.path.exists(out):
        cmd, flt = ['ffmpeg', '-v', 'error', '-y'], []
        for i, (p, at, _, _) in enumerate(built):
            cmd += ['-i', p]
            ms = int(round((at - first) * 1000))
            flt.append(f'[{i}:a]adelay={ms}:all=1[l{i}]')
        flt.append(''.join(f'[l{i}]' for i in range(len(built))) +
                   f'amix=inputs={len(built)}:normalize=0:duration=longest[o]')
        sh(cmd + ['-filter_complex', ';'.join(flt), '-map', '[o]', '-ac', '2', '-ar', str(SR), out])
    end = max(at + n for _, at, n, _ in built)
    return out, first, end - first, [(t, at, n) for _, at, n, t in built], warns


# ---------------------------------------------------------------- timing
def timeline(P, build_vo=True):
    """Resolve every scene's start, length and voice-over. Returns list of dicts."""
    rows, t = [], 0.0
    for sc in P.scenes:
        err, vo_path, vo_len, vo_at, lines, warn = None, None, 0.0, 0.0, [], []
        d = sc.get('dur', 'auto')
        fixed = None if d in (None, 'auto') else float(d)
        if build_vo:
            try:
                vo_path, vo_at, vo_len, lines, warn = vo_scene(P, sc, fixed)
            except StepError as e:
                err = str(e)
        dur = fixed if fixed else max(2.0, vo_at + vo_len + float(sc.get('pad', 0.5)))
        frames = max(1, round(dur * P.fps))
        dur = frames / P.fps
        if vo_len and vo_at + vo_len > dur + 0.05:
            warn.append(f'voice-over ends at {vo_at + vo_len:.1f}s but the scene is {dur:.1f}s')
        rows.append(dict(sc=sc, id=sc['id'], start=t, dur=dur, frames=frames, vo=vo_path,
                         vo_len=vo_len, vo_at=vo_at, lines=lines, err=err, warn=warn))
        t += dur
    return rows


# ---------------------------------------------------------------- visual
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
       '-video_track_timescale', '15360', '-an']
AUDIO_KBPS = '192k'


def set_quality(q):
    """high: slower, finer x264 encode (keys already differ by quality) and richer audio."""
    global AUDIO_KBPS
    if q == 'high':
        ENC[ENC.index('-preset') + 1] = 'slow'
        ENC[ENC.index('-crf') + 1] = '14'
        if '-tune' not in ENC:
            ENC[2:2] = ['-tune', 'animation', '-profile:v', 'high']
        AUDIO_KBPS = '256k'


def cover(P):
    return (f'scale={P.W}:{P.H}:force_original_aspect_ratio=increase,crop={P.W}:{P.H},'
            f'setsar=1,fps={P.fps}')


def html_stage(P, sc, row, quality):
    """Copy the scene folder (or a filled card template) into build/stage/<id>."""
    vis = sc.get('visual') or {}
    stage = os.path.join(P.build, 'stage', sc['id'])
    if vis.get('kind') == 'card':
        tpl = open(os.path.join(ROOT, 'templates', 'card.html')).read()
        data = {'title': vis.get('text', sc.get('title', '')), 'sub': vis.get('sub', ''),
                'size': vis.get('size', 150)}
        fill = {'W': P.W, 'H': P.H, 'DUR': f'{row["dur"]:.3f}', 'BG': vis.get('bg', '#111111'),
                'FG': vis.get('fg', '#ffffff'), 'ACCENT': vis.get('accent', '#ffd23f'),
                'DATA': json.dumps(data).replace('<', '\\u003c')}
        for k, v in fill.items():
            tpl = tpl.replace('{{' + k + '}}', str(v))
        files = {'index.html': tpl.encode()}
        src = None
    else:
        src = P.path(vis.get('src', f'scenes/{sc["id"]}'))
        if os.path.isfile(src):
            src = os.path.dirname(src)
        if not os.path.exists(os.path.join(src, 'index.html')):
            raise StepError(f'no index.html in {os.path.relpath(src, P.dir)}')
        files = {}
        for dp, _, fns in os.walk(src):
            for fn in fns:
                full = os.path.join(dp, fn)
                files[os.path.relpath(full, src)] = full
    # media the page names (media/...) is copied in too
    html = files['index.html'] if isinstance(files['index.html'], bytes) else open(files['index.html'], 'rb').read()
    media = sorted(set(re.findall(rb'media/[\w./ -]+?\.\w{2,5}', html)))
    key = dhash('html', {k: (fhash(v) if isinstance(v, str) else hashlib.sha1(v).hexdigest())
                         for k, v in files.items()},
                [(m.decode(), fhash(P.path(m.decode()))) for m in media if os.path.exists(P.path(m.decode()))],
                P.W, P.H, P.fps, row['frames'], quality, fhash(os.path.join(VENDOR, 'studio.js')))
    return stage, files, media, key


def build_visual(P, sc, row, quality):
    vis = sc.get('visual') or {'kind': 'color', 'color': '#000000'}
    kind = vis.get('kind', 'html')
    N, dur = row['frames'], row['dur']
    if kind in ('html', 'card'):
        stage, files, media, key = html_stage(P, sc, row, quality)
    else:
        src = P.path(vis['src']) if vis.get('src') else None
        if src and not os.path.exists(src):
            raise StepError(f'file not found: {vis["src"]}')
        key = dhash(kind, vis, src and fhash(src), P.W, P.H, P.fps, N)
    out = os.path.join(P.cache, f'visual-{sc["id"]}-{key}.mp4')
    if os.path.exists(out):
        return out, key, False
    tmp = out + '.tmp.mp4'
    if kind in ('html', 'card'):
        shutil.rmtree(stage, ignore_errors=True)
        os.makedirs(stage)
        for rel, v in files.items():
            dst = os.path.join(stage, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if isinstance(v, bytes):
                open(dst, 'wb').write(v)
            else:
                shutil.copy2(v, dst)
        for lib in ('gsap.min.js', 'studio.js'):
            if not os.path.exists(os.path.join(stage, lib)):
                shutil.copy2(os.path.join(VENDOR, lib), stage)
        for m in media:
            m = m.decode()
            if os.path.exists(P.path(m)):
                os.makedirs(os.path.dirname(os.path.join(stage, m)), exist_ok=True)
                shutil.copy2(P.path(m), os.path.join(stage, m))
        idx = os.path.join(stage, 'index.html')
        h = open(idx).read()
        h = h.replace('https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js', 'gsap.min.js')
        h = re.sub(r'data-duration="[0-9.]+"', f'data-duration="{dur:.3f}"', h, count=1)
        open(idx, 'w').write(h)
        raw = os.path.join(stage, 'render.mp4')
        sh(HF + ['render', stage, '-o', raw, '-q', 'draft' if quality == 'draft' else 'delivery',
                 '-f', str(P.fps), '-w', os.environ.get('HF_WORKERS', 'auto'), '--quiet'])
        sh(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-vf', cover(P) + f',tpad=stop_mode=clone:stop_duration={dur}',
            '-frames:v', str(N)] + ENC + [tmp])
    elif kind == 'image':
        motion = vis.get('motion', 'zoom-in')
        amt = float(vis.get('amount', 0.12))
        z = {'zoom-in': f'1+{amt}*on/{N}', 'zoom-out': f'1+{amt}-{amt}*on/{N}', 'none': '1'}.get(motion, f'1+{amt}*on/{N}')
        W2, H2 = P.W * 2, P.H * 2
        pan = {'left': f"(iw-iw/zoom)*(1-on/{N})", 'right': f"(iw-iw/zoom)*on/{N}"}.get(vis.get('pan'), 'iw/2-(iw/zoom/2)')
        vf = (f'scale={W2}:{H2}:force_original_aspect_ratio=increase,crop={W2}:{H2},'
              f"zoompan=z='{z}':x='{pan}':y='ih/2-(ih/zoom/2)':d=1:s={P.W}x{P.H}:fps={P.fps},setsar=1")
        sh(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', str(P.fps), '-i', src, '-vf', vf,
            '-frames:v', str(N)] + ENC + [tmp])
    elif kind == 'video':
        sh(['ffmpeg', '-v', 'error', '-y', '-ss', str(vis.get('in', 0)), '-i', src, '-vf',
            cover(P) + f',tpad=stop_mode=clone:stop_duration={dur}', '-frames:v', str(N)] + ENC + [tmp])
    elif kind == 'color':
        sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i',
            f'color=c={vis.get("color", "#000000")}:s={P.W}x{P.H}:r={P.fps}', '-frames:v', str(N)] + ENC + [tmp])
    else:
        raise StepError(f'unknown visual kind "{kind}" (use html, card, image, video, color)')
    os.replace(tmp, out)
    return out, key, True


# ---------------------------------------------------------------- effects + captions
def fx_filter(P, f, dur):
    a = float(f.get('at', 0))
    b = a + float(f.get('dur', dur - a))
    en = f"enable='between(t,{a:.3f},{b:.3f})'"
    fx = f.get('fx')
    amt = f.get('amount')
    if fx == 'punch':  # quick zoom in and back
        z = float(amt or 1.12) - 1
        r = min(0.15, (b - a) / 3)
        env = f"min(1,max(0,(t-{a})/{r}))*min(1,max(0,({b}-t)/{r}))"
        return (f"scale=w='trunc(iw*(1+{z}*{env})/2)*2':h='trunc(ih*(1+{z}*{env})/2)*2':eval=frame,"
                f"crop={P.W}:{P.H}:(iw-{P.W})/2:(ih-{P.H})/2")
    if fx == 'zoom':  # slow push in over the range, holds after
        z = float(amt or 1.1) - 1
        env = f"min(1,max(0,(t-{a})/{max(0.01, b - a)}))"
        return (f"scale=w='trunc(iw*(1+{z}*{env})/2)*2':h='trunc(ih*(1+{z}*{env})/2)*2':eval=frame,"
                f"crop={P.W}:{P.H}:(iw-{P.W})/2:(ih-{P.H})/2")
    if fx == 'shake':
        A = float(amt or 16)
        pad = int(A * 2.5)
        on = f"between(t,{a},{b})"
        return (f"scale={P.W + pad * 2}:{P.H + pad * 2},"
                f"crop={P.W}:{P.H}:x='{pad}+{A}*sin(t*61)*{on}':y='{pad}+{A}*cos(t*47)*{on}'")
    if fx == 'flash':
        return f"drawbox=x=0:y=0:w=iw:h=ih:color={f.get('color', 'white')}@{f.get('opacity', 0.85)}:t=fill:{en}"
    if fx == 'fade-in':
        return f"fade=t=in:st={a}:d={b - a}:color={f.get('color', 'black')}"
    if fx == 'fade-out':
        return f"fade=t=out:st={a}:d={b - a}:color={f.get('color', 'black')}"
    if fx == 'blur':
        return f"gblur=sigma={amt or 12}:{en}"
    if fx == 'vignette':
        return f"vignette=angle={amt or 0.6}:{en}"
    if fx == 'grain':
        return f"noise=alls={amt or 14}:allf=t+u:{en}"
    if fx == 'glitch':
        A = int(amt or 14)
        return f"rgbashift=rh={A}:bh=-{A}:gv={A // 2}:{en}"
    if fx == 'bw':
        return f"hue=s=0:{en}"
    if fx == 'text':
        return None  # handled by drawtext below
    raise StepError(f'unknown effect "{fx}" (punch, zoom, shake, flash, fade-in, fade-out, blur, '
                    'vignette, grain, glitch, bw, text)')


def caption_chunks(text, words_per, start, length, max_chars=0, clauses=False):
    words, chunks, cur = text.split(), [], []
    for w in words:  # at most `words_per` words, and at most `max_chars` characters when set
        if cur and (len(cur) >= words_per or (max_chars and len(' '.join(cur + [w])) > max_chars)
                    or (clauses and cur[-1][-1:] in ',.?!:;' and len(' '.join(cur)) >= 12)):
            chunks.append(' '.join(cur))
            cur = []
        cur.append(w)
    if cur:
        chunks.append(' '.join(cur))
    # no orphan: a short last piece ("awal?") joins the piece before it
    if clauses and len(chunks) > 1 and (len(chunks[-1]) <= 8 or len(chunks[-1].split()) == 1):
        chunks[-2:] = [chunks[-2] + ' ' + chunks[-1]]
    total = sum(len(c) + 1 for c in chunks) or 1
    out, t = [], start
    for c in chunks:
        d = length * (len(c) + 1) / total
        out.append((c, t, t + d))
        t += d
    return out


def drawtext(P, tf, a, b, pos, size, box=True, color='white', fontfile=None, y=None, boxcolor='black@0.55'):
    yy = y
    y = {'top': f'h*0.1', 'center': '(h-text_h)/2', 'bottom': 'h*0.82-text_h/2'}.get(pos, 'h*0.82-text_h/2')
    x = 'w*0.07' if pos == 'left' else '(w-text_w)/2'
    if pos == 'left':
        y = '(h-text_h)/2'
    if yy is not None:
        y = f'h*{float(yy)}-text_h/2'
    s = (f"drawtext=fontfile='{fontfile or font()}':textfile='{tf}':fontsize={size}:fontcolor={color}:"
         f"x={x}:y={y}:enable='between(t,{a:.3f},{b:.3f})'")
    if box:
        s += f":box=1:boxcolor={boxcolor}:boxborderw={int(size * 0.35)}"
    return s


def ass_color(c, alpha=0):
    """#RRGGBB -> ASS &HAABBGGRR."""
    c = c.lstrip('#')
    return f'&H{alpha:02X}{c[4:6]}{c[2:4]}{c[0:2]}'.upper()


def ass_captions(P, lines, capcfg, cfont, path):
    """Captions as an ASS file: white bold words with a dark outline, highlight phrases in a
    second colour (and a touch bigger), each chunk popping in. Returns the subtitles filter."""
    W, H = P.W, P.H
    size = int(float(capcfg.get('size', 0.05)) * H)
    fam = capcfg.get('family') or ('Poppins ExtraBold' if 'ExtraBold' in os.path.basename(cfont) else 'Poppins')
    outline = capcfg.get('outline', '#0B4F4C')
    hi = capcfg.get('highlight_color', '#F7A81B')
    marg = int((1 - float(capcfg.get('y', 0.82))) * H - size * 0.5)
    phrases = sorted([p.lower().split() for p in capcfg.get('highlight') or []], key=len, reverse=True)
    norm = lambda w: re.sub(r'[^\w-]', '', w.lower())
    ev = []
    for text, at, ln in lines:
        words = text.split()
        mark = [False] * len(words)
        nw = [norm(w) for w in words]
        for ph in phrases:
            for i in range(len(words) - len(ph) + 1):
                if nw[i:i + len(ph)] == ph:
                    for k in range(i, i + len(ph)):
                        mark[k] = True
        ital = [False] * len(words)  # captions.italic: phrases set in italic (e.g. English terms)
        for ph in [q.lower().split() for q in capcfg.get('italic') or []]:
            for i in range(len(words) - len(ph) + 1):
                if nw[i:i + len(ph)] == ph:
                    for k in range(i, i + len(ph)):
                        ital[k] = True
        pos = 0
        for c, a, b in caption_chunks(text, int(capcfg.get('words', 4)), at, ln, int(capcfg.get('chars', 0)), bool(capcfg.get('clauses'))):
            n = len(c.split())
            parts = []
            for w, m, it in zip(words[pos:pos + n], mark[pos:pos + n], ital[pos:pos + n]):
                w = w.replace('{', '(').replace('}', ')')
                if it:
                    w = f'{{\\i1}}{w}{{\\i0}}'
                parts.append(f'{{\\c{ass_color(hi)}\\fscx106\\fscy106}}{w}{{\\r}}' if m else w)
            pos += n
            ev.append((a, b, '{\\fad(90,70)\\fscx92\\fscy92\\t(0,140,\\fscx100\\fscy100)}' + ' '.join(parts)))
    t = lambda x: f'{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}'
    head = (f'[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n'
            '[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, '
            'Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, '
            'MarginL, MarginR, MarginV, Encoding\n'
            f'Style: Cap,{fam},{size},{ass_color(capcfg.get("color", "#FFFFFF") if capcfg.get("color", "").startswith("#") else "#FFFFFF")},'
            f'&H000000FF,{ass_color(outline)},&H64000000,0,0,0,0,100,100,{capcfg.get('spacing', 0)},0,1,{capcfg.get('outline_w') or max(3, size // 12)},{max(2, size // 22)},2,'
            f'{int(W * 0.07)},{int(W * 0.07)},{marg},1\n\n'
            '[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n')
    open(path, 'w').write(head + ''.join(f'Dialogue: 0,{t(a)},{t(b)},Cap,,0,0,0,,{x}\n' for a, b, x in ev))
    fdir = os.path.dirname(cfont)
    esc = lambda p: p.replace('\\', '/').replace(':', '\\:').replace("'", "\\'")
    return f"subtitles='{esc(path)}':fontsdir='{esc(fdir)}'"


def build_post(P, sc, row, vis_path, vis_key):
    vfx = sc.get('vfx') or []
    cap = sc.get('captions', P.cfg.get('captions', {}).get('on', False))
    capcfg = dict(P.cfg.get('captions', {}))
    if isinstance(cap, dict):
        capcfg.update(cap)
        cap = capcfg.get('on', True)
    lines = row.get('lines') or []
    over = (sc.get('vo') or {}).get('captions')
    if over and len(lines) == 1:
        lines = [(over, lines[0][1], lines[0][2])]
    use_cap = bool(cap and lines and row['vo_len'])
    cfont = P.path(capcfg['font']) if capcfg.get('font') else font()
    if not vfx and not use_cap:
        return vis_path, vis_key, False
    key = dhash('post2', vis_key, vfx, use_cap and [lines, capcfg], cfont, fhash(cfont))
    out = os.path.join(P.cache, f'post-{sc["id"]}-{key}.mp4')
    if os.path.exists(out):
        return out, key, False
    tdir = os.path.join(P.build, 'text', sc['id'])
    shutil.rmtree(tdir, ignore_errors=True)
    os.makedirs(tdir)
    chain, n = [], 0

    def tfile(s):
        nonlocal n
        n += 1
        p = os.path.join(tdir, f'{n}.txt')
        open(p, 'w').write(s)
        return p
    for f in vfx:
        flt = fx_filter(P, f, row['dur'])
        if flt:
            chain.append(flt)
        elif f.get('fx') == 'text':
            a = float(f.get('at', 0))
            chain.append(drawtext(P, tfile(f.get('text', '')), a, a + float(f.get('dur', row['dur'] - a)),
                                  f.get('pos', 'center'), int(float(f.get('size', 0.07)) * P.H),
                                  f.get('box', False), f.get('color', 'white')))
    if use_cap and capcfg.get('style') == 'ass':
        chain.append(ass_captions(P, lines, capcfg, cfont, os.path.join(tdir, 'captions.ass')))
    elif use_cap:
        size = int(float(capcfg.get('size', 0.05)) * P.H)
        for text, at, ln in lines:
            for c, a, b in caption_chunks(text, int(capcfg.get('words', 4)), at, ln, int(capcfg.get('chars', 0)), bool(capcfg.get('clauses'))):
                chain.append(drawtext(P, tfile(c), a, b, capcfg.get('pos', 'bottom'), size,
                                      capcfg.get('box', True), capcfg.get('color', 'white'),
                                      fontfile=cfont, y=capcfg.get('y'), boxcolor=capcfg.get('boxcolor', 'black@0.55')))
    chain.append('format=yuv420p')
    tmp = out + '.tmp.mp4'
    sh(['ffmpeg', '-v', 'error', '-y', '-i', vis_path, '-vf', ','.join(chain), '-frames:v', str(row['frames'])]
       + ENC + [tmp])
    os.replace(tmp, out)
    return out, key, True


def placeholder(P, sc, row, msg):
    key = dhash('fail', sc['id'], row['frames'], msg[:80])
    out = os.path.join(P.cache, f'failed-{sc["id"]}-{key}.mp4')
    if not os.path.exists(out):
        tf = os.path.join(P.cache, f'failed-{sc["id"]}.txt')
        open(tf, 'w').write(f'SCENE {sc["id"]} FAILED\n{msg.splitlines()[0][:70]}')
        sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=#7a0010:s={P.W}x{P.H}:r={P.fps}',
            '-vf', f"drawtext=fontfile='{font()}':textfile='{tf}':fontsize={P.H // 20}:fontcolor=white:"
                   f"x=(w-text_w)/2:y=(h-text_h)/2:line_spacing=20",
            '-frames:v', str(row['frames'])] + ENC + [out])
    return out


# ---------------------------------------------------------------- sound effects
SFX_RECIPES = {
    # name: (seconds, ffmpeg lavfi source, extra filter)
    'whoosh': (0.7, "anoisesrc=d=0.7:c=pink:a=0.9", "highpass=f=300,lowpass=f=5000,afade=t=in:d=0.35,afade=t=out:st=0.35:d=0.35"),
    'swoosh': (0.45, "anoisesrc=d=0.45:c=white:a=0.6", "bandpass=f=2500:w=1800,afade=t=in:d=0.15,afade=t=out:st=0.15:d=0.3"),
    'pop': (0.18, "sine=f=520:d=0.18", "vibrato=f=1:d=0,asetrate=48000*1.0,afade=t=out:st=0.02:d=0.16,volume=1.2"),
    'click': (0.06, "anoisesrc=d=0.06:c=white:a=0.8", "highpass=f=2000,afade=t=out:st=0.005:d=0.05"),
    'tick': (0.05, "sine=f=1800:d=0.05", "afade=t=out:st=0.005:d=0.045"),
    'ding': (1.2, "sine=f=1318:d=1.2", "afade=t=out:st=0.01:d=1.19,volume=0.7"),
    'boom': (1.4, "sine=f=55:d=1.4", "afade=t=out:st=0.05:d=1.35,volume=2.5,lowpass=f=200"),
    'impact': (0.9, "anoisesrc=d=0.9:c=brown:a=1", "lowpass=f=400,afade=t=out:st=0.02:d=0.88,volume=2"),
    'riser': (2.0, "anoisesrc=d=2:c=white:a=0.5", "highpass=f=800,afade=t=in:d=1.9,volume=0.9"),
    'typing': (1.0, "anoisesrc=d=1:c=white:a=0.7", "highpass=f=2500,volume='if(lt(mod(t,0.11),0.02),1,0)':eval=frame"),
    'cash': (0.8, "sine=f=2093:d=0.8", "afade=t=out:st=0.01:d=0.79,volume=0.6"),
    'error': (0.5, "sine=f=180:d=0.5", "afade=t=out:st=0.3:d=0.2,volume=0.8"),
    'glitch': (0.4, "anoisesrc=d=0.4:c=white:a=0.8", "volume='if(lt(mod(t,0.05),0.025),1,0.1)':eval=frame,bandpass=f=1800:w=2500,acrusher=bits=4:mode=log:aa=1,afade=t=out:st=0.3:d=0.1"),
    'stamp': (0.5, "anoisesrc=d=0.5:c=brown:a=1", "lowpass=f=260,afade=t=out:st=0.01:d=0.45,volume=3"),
    'chime': (1.6, "aevalsrc='0.35*sin(2*PI*1046.5*t)*exp(-3*t)+0.3*sin(2*PI*1568*t)*exp(-3*(t-0.12))*gte(t,0.12)+0.25*sin(2*PI*2093*t)*exp(-3*(t-0.24))*gte(t,0.24)':s=48000:d=1.6", "aecho=0.8:0.6:90:0.25"),
    'keys': (0.7, "aevalsrc='0.3*sin(2*PI*3520*t)*exp(-14*t)+0.25*sin(2*PI*4186*(t-0.09))*exp(-14*(t-0.09))*gte(t,0.09)+0.25*sin(2*PI*3951*(t-0.21))*exp(-14*(t-0.21))*gte(t,0.21)':s=48000:d=0.7", "highpass=f=1500"),
    'kaching': (1.2, "aevalsrc='0.5*(random(0)-0.5)*exp(-25*t)+0.35*sin(2*PI*2637*(t-0.08))*exp(-4*(t-0.08))*gte(t,0.08)+0.3*sin(2*PI*3136*(t-0.08))*exp(-4*(t-0.08))*gte(t,0.08)':s=48000:d=1.2", "aecho=0.8:0.5:60:0.2"),
    'bounce': (0.3, "aevalsrc='0.6*sin(2*PI*(180+900*t)*t)*exp(-9*t)':s=48000:d=0.3", "anull"),
}


def sfx_lib(force=False):
    os.makedirs(SFX_DIR, exist_ok=True)
    for name, (d, src, flt) in SFX_RECIPES.items():
        out = os.path.join(SFX_DIR, name + '.wav')
        if os.path.exists(out) and not force:
            continue
        sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', src, '-af', flt + ',aresample=48000',
            '-ac', '2', '-t', str(d), out])
    return sorted(os.listdir(SFX_DIR))


def sfx_path(P, name):
    if '/' in name or '.' in name:
        p = P.path(name)
    else:
        p = os.path.join(SFX_DIR, name + '.wav')
        if not os.path.exists(p):
            sfx_lib()
    if not os.path.exists(p):
        raise StepError(f'sound effect not found: {name} (built-in: {", ".join(SFX_RECIPES)})')
    return p


def sfx_rate(P, path, rate):
    """Same sound, pitched by `rate` (1.122 = +2 semitones)."""
    out = os.path.join(P.cache, f'sfx-{fhash(path)[:10]}-r{rate:.4f}.wav')
    if not os.path.exists(out):
        sh(['ffmpeg', '-v', 'error', '-y', '-i', path, '-af', f'asetrate={int(SR * rate)},aresample={SR}', out])
    return out


def sfx_trim(P, path, dur):
    """Cut a sound to `dur` seconds with a short fade."""
    out = os.path.join(P.cache, f'sfx-{fhash(path)[:10]}-d{dur:.3f}.wav')
    if not os.path.exists(out):
        sh(['ffmpeg', '-v', 'error', '-y', '-i', path, '-af',
            f'atrim=0:{dur:.3f},afade=t=out:st={max(0, dur - 0.05):.3f}:d=0.05', out])
    return out


def music_path(P):
    m = P.cfg.get('music') or {}
    if m.get('file'):
        p = P.path(m['file'])
        if not os.path.exists(p):
            raise StepError(f'music file not found: {m["file"]}')
        return p
    if m.get('synth') in ('lofi', 'upbeat'):
        kind = m['synth']
        bpm = int(m.get('bpm', 100 if kind == 'lofi' else 118))
        out = os.path.join(VENDOR, f'music-{kind}-{bpm}.wav')
        if not os.path.exists(out):
            sh([sys.executable, os.path.join(ROOT, f'{kind}.py'), out, '--bpm', str(bpm)])
        return out
    if m.get('synth'):
        out = os.path.join(VENDOR, 'music-pad.wav')
        if not os.path.exists(out):
            # soft 16 s chord loop for drafts
            notes = [(220, 0), (277.18, 0), (329.63, 0), (196, 8), (246.94, 8), (293.66, 8)]
            parts = '+'.join(f"0.12*sin(2*PI*{f}*t)*between(mod(t,16),{s},{s + 8})" for f, s in notes)
            sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f"aevalsrc='{parts}':s=48000:d=16",
                '-af', 'lowpass=f=1800,aecho=0.8:0.7:120:0.3', '-ac', '2', out])
        return out
    return None


# ---------------------------------------------------------------- audio mix
def audio_items(P, rows):
    items = []  # (kind, path, start, gain_db, label)
    for r in rows:
        sc = r['sc']
        if r['vo']:
            items.append(('vo', r['vo'], r['start'] + r['vo_at'], float((sc.get('vo') or {}).get('gain', 0)), r['id']))
        for s in sc.get('sfx') or []:
            path = sfx_path(P, s['name'])
            if s.get('rate') and float(s['rate']) != 1:
                path = sfx_rate(P, path, float(s['rate']))
            if s.get('dur'):
                path = sfx_trim(P, path, float(s['dur']))
            items.append(('sfx', path, r['start'] + float(s.get('at', 0)),
                          float(s.get('gain', -6)), s['name']))
    return items


def build_audio(P, rows, total):
    items = audio_items(P, rows)
    m = P.cfg.get('music') or {}
    mp = music_path(P)
    key = dhash('audio3', [(k, fhash(p), round(t, 3), g) for k, p, t, g, _ in items],
                mp and fhash(mp), m, round(total, 3))
    out = os.path.join(P.cache, f'audio-{key}.wav')
    if os.path.exists(out):
        return out, key, False
    cmd, flt, vo, fx = ['ffmpeg', '-v', 'error', '-y'], [], [], []
    for i, (k, p, t, g, _) in enumerate(items):
        cmd += ['-i', p]
        ms = int(round(t * 1000))
        flt.append(f'[{i}:a]aformat=sample_rates={SR}:channel_layouts=stereo,volume={g}dB,adelay={ms}:all=1[a{i}]')
        (vo if k == 'vo' else fx).append(f'[a{i}]')
    buses = []
    if vo:
        flt.append(f'{"".join(vo)}amix=inputs={len(vo)}:normalize=0:duration=longest[vo]')
        if mp and m.get('duck', True):
            flt.append('[vo]asplit=2[vob][key]')
            buses.append('[vob]')
        else:
            buses.append('[vo]')
    if fx:
        flt.append(f'{"".join(fx)}amix=inputs={len(fx)}:normalize=0:duration=longest[fx]')
        buses.append('[fx]')
    if mp:
        j = len(items)
        cmd += ['-stream_loop', '-1', '-i', mp]
        fo = max(0, total - 1.5)
        flt.append(f'[{j}:a]aformat=sample_rates={SR}:channel_layouts=stereo,atrim=0:{total:.3f},'
                   f'volume={float(m.get("gain", -18))}dB,afade=t=in:d=0.8,afade=t=out:st={fo:.3f}:d=1.5'
                   + (f",lowpass=f=450:enable='lt(t,{float(m['muffle_until']):.3f})'" if m.get('muffle_until') else '')
                   + '[mu]')
        if vo and m.get('duck', True):
            flt.append(f'[mu][key]sidechaincompress=threshold=0.02:ratio={float(m.get("duck_ratio", 10))}:attack=15:release=350[mud]')
            buses.append('[mud]')
        else:
            buses.append('[mu]')
    if not buses:
        sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r={SR}:cl=stereo', '-t', f'{total:.3f}', out])
        return out, key, True
    flt.append(f'{"".join(buses)}amix=inputs={len(buses)}:normalize=0:duration=longest,'
               f'apad,atrim=0:{total:.3f},alimiter=limit=0.84:level=disabled[out]')
    sh(cmd + ['-filter_complex', ';'.join(flt), '-map', '[out]', '-ac', '2', '-ar', str(SR), out + '.tmp.wav'])
    os.replace(out + '.tmp.wav', out)
    return out, key, True


# ---------------------------------------------------------------- render
def render_scenes(P, rows, quality, only=None, force=()):
    """Build every scene's picture. Returns {id: (path, key, status)}."""
    res = {}
    for r in rows:
        sc, sid = r['sc'], r['id']
        st = P.state['scenes'].setdefault(sid, {})
        if only and sid not in only:
            # not asked for: use what is cached if it still matches, else last good
            try:
                v, vk, _ = build_visual_cached_only(P, sc, r, quality)
                if v:
                    p, k, _ = build_post(P, sc, r, v, vk) if os.path.exists(v) else (None, None, None)
                    if p:
                        res[sid] = (p, k, 'cached')
                        continue
            except StepError:
                pass
            res[sid] = (st.get('good') if st.get('good') and os.path.exists(st['good']) and
                        st.get('frames') == r['frames'] else placeholder(P, sc, r, 'not rendered yet'), None, 'skipped')
            continue
        t0 = time.time()
        try:
            if r['err']:
                raise StepError(r['err'])
            if sid in force:
                for f in os.listdir(P.cache):
                    if f.startswith((f'visual-{sid}-', f'post-{sid}-')):
                        os.remove(os.path.join(P.cache, f))
            v, vk, new_v = build_visual(P, sc, r, quality)
            p, k, new_p = build_post(P, sc, r, v, vk)
            status = 'built' if (new_v or new_p) else 'cached'
            st.update(good=p, key=k, frames=r['frames'], error=None, at=time.strftime('%Y-%m-%d %H:%M:%S'))
            res[sid] = (p, k, status)
            print(f'  {sid:<8} {status:<7} {time.time() - t0:5.1f}s  {sc.get("title", "")}', flush=True)
        except StepError as e:
            st['error'] = str(e)
            good = st.get('good')
            use = good if good and os.path.exists(good) and st.get('frames') == r['frames'] else placeholder(P, sc, r, str(e))
            res[sid] = (use, None, 'FAILED')
            print(f'  {sid:<8} FAILED  {time.time() - t0:5.1f}s  {e}'.replace('\n', '\n' + ' ' * 26), flush=True)
            print(f'{"":26}-> using {"the last good version" if use == good else "a red placeholder"}', flush=True)
        P.save_state()
    return res


def build_visual_cached_only(P, sc, r, quality):
    """Path of a cached visual for the current settings, or (None, None, None)."""
    vis = sc.get('visual') or {'kind': 'color'}
    kind = vis.get('kind', 'html')
    if kind in ('html', 'card'):
        _, _, _, key = html_stage(P, sc, r, quality)
    else:
        src = P.path(vis['src']) if vis.get('src') else None
        key = dhash(kind, vis, src and os.path.exists(src) and fhash(src), P.W, P.H, P.fps, r['frames'])
    out = os.path.join(P.cache, f'visual-{sc["id"]}-{key}.mp4')
    return (out, key, False) if os.path.exists(out) else (None, None, None)


def concat(P, paths):
    key = dhash('concat', [fhash(p) for p in paths])
    out = os.path.join(P.cache, f'video-{key}.mp4')
    if not os.path.exists(out):
        lst = os.path.join(P.build, 'concat.txt')
        with open(lst, 'w') as f:
            for p in paths:
                f.write(f"file '{p}'\n")
        sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out + '.tmp.mp4'])
        os.replace(out + '.tmp.mp4', out)
    return out, key


def next_version(P):
    hist = os.path.join(P.dir, 'history')
    os.makedirs(hist, exist_ok=True)
    vs = [int(d[1:]) for d in os.listdir(hist) if re.fullmatch(r'v\d+', d)]
    return max(vs, default=0) + 1, hist


def cmd_render(a):
    P = Project(a.name)
    only = set(a.only.split(',')) if a.only else None
    force = set(a.force.split(',')) if a.force else set()
    if only:
        bad = only - {s['id'] for s in P.scenes}
        if bad:
            sys.exit(f'No scene with id {", ".join(bad)}')
    t0 = time.time()
    set_quality(a.quality)
    print(f'{P.name}: {len(P.scenes)} scenes, {P.W}x{P.H} {P.fps}fps, quality {a.quality}')
    rows = timeline(P)
    total = sum(r['dur'] for r in rows)
    res = render_scenes(P, rows, a.quality, only, force)
    video, vkey = concat(P, [res[r['id']][0] for r in rows])
    try:
        audio, akey, new_a = build_audio(P, rows, total)
    except StepError as e:
        print(f'  audio    FAILED  {e}\n  -> the video is made without sound; fix and render again')
        audio, akey, new_a = None, 'none', False
    print(f'  audio    {"built" if new_a else "cached"}')
    final_key = dhash(vkey, akey)
    last = P.state.get('last')
    if last and last.get('key') == final_key and os.path.exists(last.get('file', '')) and not a.new_version:
        print(f'Nothing changed since {os.path.relpath(last["file"], ROOT)} (v{last["v"]:03d}).')
        return
    v, hist = next_version(P)
    outdir = os.path.join(P.dir, 'out')
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, f'{P.name}-v{v:03d}.mp4')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', video]
    if audio:
        cmd += ['-i', audio, '-c:a', 'aac', '-b:a', AUDIO_KBPS]
    sh(cmd + ['-c:v', 'copy', '-t', f'{total:.3f}', '-movflags', '+faststart', out])
    failed = [r['id'] for r in rows if res[r['id']][2] == 'FAILED']
    changed = [r['id'] for r in rows if res[r['id']][2] == 'built']
    prev = (last or {}).get('scenes', {})
    now = {r['id']: res[r['id']][1] for r in rows}
    changed_vs_prev = [i for i in now if prev.get(i) != now[i]]
    vdir = os.path.join(hist, f'v{v:03d}')
    os.makedirs(vdir)
    shutil.copy2(P.file, os.path.join(vdir, 'project.json'))
    report = dict(v=v, at=time.strftime('%Y-%m-%d %H:%M:%S'), file=os.path.relpath(out, P.dir),
                  duration=round(total, 3), quality=a.quality, built=changed, failed=failed,
                  changed=changed_vs_prev, audio_changed=akey != (last or {}).get('audio'),
                  note=a.note or '')
    json.dump(report, open(os.path.join(vdir, 'report.json'), 'w'), indent=1)
    P.state['last'] = dict(v=v, key=final_key, file=out, scenes=now, audio=akey)
    P.save_state()
    mb = os.path.getsize(out) / 1e6
    print(f'\nv{v:03d}: {os.path.relpath(out, ROOT)}  {tc(total)}  {mb:.1f} MB  ({time.time() - t0:.0f}s)')
    print(f'  rebuilt: {", ".join(changed) or "none"}   changed since last version: {", ".join(changed_vs_prev) or ("audio only" if report["audio_changed"] else "-")}')
    if failed:
        print(f'  FAILED: {", ".join(failed)} (see "status"); the rest of the video is fine')
    for r in rows:
        for w in r['warn']:
            print(f'  warning {r["id"]}: {w}')


# ---------------------------------------------------------------- status / preview / stills
def cmd_status(a):
    P = Project(a.name)
    rows = timeline(P)
    total = sum(r['dur'] for r in rows)
    print(f'{P.name}  {P.W}x{P.H} {P.fps}fps  length {tc(total)}  scenes {len(rows)}')
    last = P.state.get('last')
    if last:
        print(f'last version: v{last["v"]:03d}  {os.path.relpath(last["file"], ROOT)}')
    print(f'\n{"id":<8}{"time":<16}{"len":>6}  {"visual":<8}{"vo":>6}  {"sfx":>3} {"vfx":>3}  state   title')
    for r in rows:
        sc = r['sc']
        st = P.state['scenes'].get(r['id'], {})
        try:
            v = build_visual_cached_only(P, sc, r, 'draft')[0] or build_visual_cached_only(P, sc, r, 'high')[0]
        except StepError:
            v = None
        state = 'ERROR' if st.get('error') else ('ok' if v else 'todo')
        print(f'{r["id"]:<8}{tc(r["start"]) + "-" + tc(r["start"] + r["dur"]):<16}{r["dur"]:>5.1f}s  '
              f'{(sc.get("visual") or {}).get("kind", "?"):<8}{r["vo_len"]:>5.1f}s  {len(sc.get("sfx") or []):>3} '
              f'{len(sc.get("vfx") or []):>3}  {state:<7} {sc.get("title", "")}')
        for w in r['warn'] + ([st['error'].splitlines()[0]] if st.get('error') else []) + ([r['err']] if r['err'] else []):
            print(f'{"":8}! {w}')


def cmd_preview(a):
    P = Project(a.name)
    rows = timeline(P)
    r = next((x for x in rows if x['id'] == a.id), None)
    if not r:
        sys.exit(f'No scene {a.id}')
    res = render_scenes(P, rows, a.quality, only={a.id})
    one = dict(r, start=0.0)
    audio, _, _ = build_audio(P, [one], r['dur'])
    out = os.path.join(P.dir, 'out', f'preview-{a.id}.mp4')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    sh(['ffmpeg', '-v', 'error', '-y', '-i', res[a.id][0], '-i', audio, '-c:v', 'copy', '-c:a', 'aac',
        '-t', f'{r["dur"]:.3f}', out])
    print(f'preview: {os.path.relpath(out, ROOT)} ({r["dur"]:.1f}s, music not included)')


def scene_file(P, rows, sid):
    r = next((x for x in rows if x['id'] == sid), None)
    if not r:
        sys.exit(f'No scene {sid}')
    st = P.state['scenes'].get(sid, {})
    if not st.get('good') or not os.path.exists(st['good']):
        sys.exit(f'Scene {sid} is not rendered yet. Run: python3 studio.py preview {P.name} {sid}')
    return r, st['good']


def cmd_stills(a):
    P = Project(a.name)
    rows = timeline(P)
    r, path = scene_file(P, rows, a.id)
    times = [float(x) for x in a.at.split(',')] if a.at else [r['dur'] * f for f in (0.15, 0.5, 0.92)]
    od = os.path.join(P.build, 'stills', a.id)
    shutil.rmtree(od, ignore_errors=True)
    os.makedirs(od)
    outs = []
    for t in times:
        o = os.path.join(od, f'{a.id}-{t:05.2f}.jpg')
        sh(['ffmpeg', '-v', 'error', '-y', '-ss', f'{min(t, r["dur"] - 0.02):.3f}', '-i', path, '-frames:v', '1',
            '-vf', 'scale=960:-2', '-q:v', '4', o])
        outs.append(o)
    print('\n'.join(outs))


# ---------------------------------------------------------------- sheet
def cmd_sheet(a):
    """Write site/data/<name>.json plus per-scene thumbnails and clips, named by content."""
    P = Project(a.name)
    last = P.state.get('last')
    if not last or not os.path.exists(last['file']):
        sys.exit('Render first: python3 studio.py render ' + P.name)
    rows = timeline(P)
    final = last['file']
    mdir = os.path.join(SITE, 'media', P.name)
    os.makedirs(mdir, exist_ok=True)
    os.makedirs(os.path.join(SITE, 'data'), exist_ok=True)
    keep, scenes = set(), []
    fkey = fhash(final)[:10]
    for r in rows:
        sc = r['sc']
        k = dhash(fkey, r['start'], r['dur'])
        thumb, clip = f'{r["id"]}-{k}.jpg', f'{r["id"]}-{k}.mp4'
        tp, cp = os.path.join(mdir, thumb), os.path.join(mdir, clip)
        mid = r['start'] + min(r['dur'] * 0.6, r['dur'] - 0.05)
        if not os.path.exists(tp):
            sh(['ffmpeg', '-v', 'error', '-y', '-ss', f'{mid:.3f}', '-i', final, '-frames:v', '1',
                '-vf', 'scale=480:-2', '-q:v', '5', tp])
        if not os.path.exists(cp):
            sh(['ffmpeg', '-v', 'error', '-y', '-ss', f'{r["start"]:.3f}', '-i', final, '-t', f'{r["dur"]:.3f}',
                '-vf', 'scale=640:-2', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '30',
                '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', cp])
        keep |= {thumb, clip}
        st = P.state['scenes'].get(r['id'], {})
        vis = sc.get('visual') or {}
        scenes.append(dict(
            id=r['id'], title=sc.get('title', ''), type=sc.get('type', vis.get('kind', '').upper()),
            start=round(r['start'], 3), end=round(r['start'] + r['dur'], 3), dur=round(r['dur'], 3),
            note=sc.get('note', ''), visual=dict(kind=vis.get('kind'), text=vis.get('text'),
                                                  src=vis.get('src'), motion=vis.get('motion')),
            background=sc.get('background') or (vis.get('bg') and f'colour {vis.get("bg")}') or '',
            vo=dict(text=' '.join(t for t, _, _ in r['lines']) or (sc.get('vo') or {}).get('text', ''),
                    lines=[dict(text=t, t=round(r['start'] + a, 3), len=round(n, 2)) for t, a, n in r['lines']],
                    at=round(r['start'] + r['vo_at'], 3),
                    len=round(r['vo_len'], 2), source='file' if (sc.get('vo') or {}).get('file') else
                    ('draft voice' if r['vo'] else 'none')),
            sfx=[dict(name=s['name'], t=round(r['start'] + float(s.get('at', 0)), 3), gain=s.get('gain', -6))
                 for s in sc.get('sfx') or []],
            vfx=[dict(fx=f.get('fx'), t=round(r['start'] + float(f.get('at', 0)), 3),
                      end=round(r['start'] + float(f.get('at', 0)) + float(f.get('dur', r['dur'] - float(f.get('at', 0)))), 3),
                      amount=f.get('amount'), text=f.get('text'))
                 for f in sc.get('vfx') or []],
            captions=bool(sc.get('captions', P.cfg.get('captions', {}).get('on', False))),
            thumb=f'media/{P.name}/{thumb}', clip=f'media/{P.name}/{clip}',
            status='error' if st.get('error') else 'ok', error=(st.get('error') or '').splitlines()[:1],
            warnings=r['warn']))
    full = f'full-v{last["v"]:03d}-{fkey}.mp4'
    fp = os.path.join(mdir, full)
    if not os.path.exists(fp):
        sh(['ffmpeg', '-v', 'error', '-y', '-i', final, '-vf', 'scale=960:-2', '-c:v', 'libx264', '-preset',
            'veryfast', '-crf', '28', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', fp])
    keep.add(full)
    removed = []
    for f in os.listdir(mdir):
        if f not in keep:
            os.remove(os.path.join(mdir, f))
            removed.append(f'media/{P.name}/{f}')
    hist = []
    hd = os.path.join(P.dir, 'history')
    for d in sorted(os.listdir(hd)) if os.path.isdir(hd) else []:
        rp = os.path.join(hd, d, 'report.json')
        if os.path.exists(rp):
            rep = json.load(open(rp))
            hist.append({k: rep.get(k) for k in ('v', 'at', 'duration', 'changed', 'failed', 'note', 'audio_changed')})
    m = P.cfg.get('music') or {}
    data = dict(project=P.name, title=P.cfg.get('title', P.name), version=last['v'],
                updated=time.strftime('%Y-%m-%d %H:%M'), width=P.W, height=P.H, fps=P.fps,
                duration=round(sum(r['dur'] for r in rows), 3), style=P.cfg.get('style', ''),
                music=dict(file=m.get('file') or (m.get('synth') and 'draft pad') or '', gain=m.get('gain', -18),
                           duck=m.get('duck', True)),
                full=f'media/{P.name}/{full}', scenes=scenes, history=hist[-30:])
    json.dump(data, open(os.path.join(SITE, 'data', f'{P.name}.json'), 'w'), indent=1, ensure_ascii=False)
    plist = os.path.join(SITE, 'data', 'projects.json')
    projs = json.load(open(plist)) if os.path.exists(plist) else []
    projs = [p for p in projs if p['id'] != P.name] + [dict(id=P.name, title=data['title'], version=last['v'],
                                                          updated=data['updated'])]
    json.dump(sorted(projs, key=lambda p: p['id']), open(plist, 'w'), indent=1, ensure_ascii=False)
    # what changed since the last publish
    man_p = os.path.join(SITE, '.published.json')
    man = json.load(open(man_p)) if os.path.exists(man_p) else {}
    changed = []
    for dp, _, fns in os.walk(SITE):
        for fn in fns:
            full_p = os.path.join(dp, fn)
            rel = os.path.relpath(full_p, SITE)
            if rel == '.published.json':
                continue
            hsh = fhash(full_p)
            if man.get(rel) != hsh or a.all:
                changed.append(rel)
                man[rel] = hsh
    for rel in removed:
        man.pop(rel, None)
    json.dump(man, open(man_p, 'w'), indent=1)
    print(json.dumps(dict(publish=sorted(changed), remove=removed, site=SITE), indent=1))


# ---------------------------------------------------------------- notes
def cmd_notes(a):
    """Read notes exported from the sheet's database and line them up with scenes."""
    P = Project(a.name)
    rows = timeline(P)
    raw = open(a.file).read().strip()
    docs = []
    try:
        j = json.loads(raw)
        docs = j if isinstance(j, list) else j.get('documents', j.get('docs', [j]))
    except json.JSONDecodeError:
        for line in raw.splitlines():
            line = line.strip()
            if line.startswith('{'):
                try:
                    docs.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    notes = []
    for d in docs:
        data = d.get('data', d)
        if not isinstance(data, dict) or data.get('project', P.name) != P.name or data.get('done'):
            continue
        notes.append({**data, 'seen_v': data.get('version'), 'id': d.get('id'), 'docv': d.get('version')})
    notes.sort(key=lambda n: (float(n.get('t', 0) or 0)))
    if not notes:
        print('No open notes.')
        return
    for n in notes:
        t = float(n.get('t', 0) or 0)
        r = next((x for x in rows if x['start'] <= t < x['start'] + x['dur']), rows[-1] if rows else None)
        sid = n.get('scene') or (r and r['id'])
        local = t - next((x['start'] for x in rows if x['id'] == sid), 0)
        print(f'[note {n.get("id")} docv={n.get("docv")} seen-in=v{n.get("seen_v")}] {tc(t)} scene {sid} (+{local:.1f}s) '
              f'track={n.get("track", "general")}: {n.get("text", "").strip()}')


# ---------------------------------------------------------------- history / restore / new
def cmd_history(a):
    P = Project(a.name)
    hd = os.path.join(P.dir, 'history')
    for d in sorted(os.listdir(hd)) if os.path.isdir(hd) else []:
        rp = os.path.join(hd, d, 'report.json')
        if os.path.exists(rp):
            r = json.load(open(rp))
            print(f'{d}  {r["at"]}  {tc(r["duration"])}  changed: {", ".join(r["changed"]) or "-"}'
                  f'{"  FAILED: " + ", ".join(r["failed"]) if r["failed"] else ""}  {r.get("note", "")}')


def cmd_restore(a):
    P = Project(a.name)
    v = a.version if a.version.startswith('v') else f'v{int(a.version):03d}'
    src = os.path.join(P.dir, 'history', v, 'project.json')
    if not os.path.exists(src):
        sys.exit(f'No saved version {v}. See: python3 studio.py history {P.name}')
    bak = os.path.join(P.dir, 'history', f'before-restore-{time.strftime("%Y%m%d-%H%M%S")}.json')
    shutil.copy2(P.file, bak)
    shutil.copy2(src, P.file)
    print(f'project.json is now {v}. The previous one is kept in {os.path.relpath(bak, P.dir)}.\n'
          f'Render again; scenes that match the cache are not rebuilt.')


def default_voice_cfg():
    p = os.path.join(ROOT, 'voice-default.json')
    return json.load(open(p)) if os.path.exists(p) else {}


def default_tts():
    """The studio's default voice (voice-default.json): ElevenLabs when a voice_id is set,
    else edge; each falls back to the next one so a render never stops."""
    d = default_voice_cfg()
    if not d:
        return dict(engine='espeak', voice='id', speed=165)
    chain = [d[k] for k in ('elevenlabs', 'edge', 'offline') if d.get(k) and (k != 'elevenlabs' or d[k].get('voice'))]
    if d.get('clone'):  # the clone sits on top of whichever voice speaks the line
        chain = [{**t, 'clone': d['clone']['ref'], 'fx': 'clean'} for t in chain]
    tts = dict(chain[-1])
    for t in reversed(chain[:-1]):
        tts = {**t, 'fallback': tts}
    return tts


def cmd_new(a):
    d = os.path.join(PROJECTS, a.name)
    if os.path.exists(d):
        sys.exit(f'{d} exists already')
    W, H = (1080, 1920) if a.size == '9x16' else (1920, 1080)
    os.makedirs(os.path.join(d, 'scenes'))
    os.makedirs(os.path.join(d, 'media'))
    cfg = dict(title=a.name, width=W, height=H, fps=30, style=a.style or '',
               tts=default_tts(),
               captions=dict(on=True, pos='bottom', words=4, size=0.05),
               music=default_voice_cfg().get('music') or dict(synth='pad', gain=-20, duck=True),
               scenes=[dict(id='s01', title='Pembuka', type='CARD', dur='auto',
                            visual=dict(kind='card', text='Judul *video* kamu', sub='subjudul', bg='#101010'),
                            vo=dict(text='Halo, ini adalah adegan pertama.'),
                            sfx=[dict(name='whoosh', at=0.1)], vfx=[])])
    json.dump(cfg, open(os.path.join(d, 'project.json'), 'w'), indent=1, ensure_ascii=False)
    print(f'new project: {os.path.relpath(d, ROOT)}  ({W}x{H})')


def cmd_clone(a):
    """Clone the person's OWN voice (or one whose owner agreed). Local (default): take the voice
    out of the music with Kim Vocal 2 (tools/mdx.py), keep the clearest 10 s as the reference,
    and make it the studio default: every line is spoken by the base voice, then converted.
    With --eleven: ElevenLabs Instant Voice Clone instead."""
    if not a.mine:
        sys.exit('Clone only your own voice or one whose owner agreed; pass --mine to confirm.')
    if not a.eleven:
        return clone_local(a)
    vd = os.path.join(ROOT, 'voices', a.name)  # voices/ is git-ignored: recordings stay off GitHub
    os.makedirs(vd, exist_ok=True)
    clean = []
    for i, src in enumerate(a.files):
        wav = os.path.join(vd, f'src{i}.mp3')
        sh(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vn', '-ac', '1', '-ar', '44100', '-b:a', '192k', wav])
        out = os.path.join(vd, f'clean{i}.mp3')
        if a.no_isolate:
            shutil.copy(wav, out)
        else:
            print(f'cleaning {os.path.basename(src)} (voice isolator)...')
            data = eleven_multipart('/v1/audio-isolation', {}, [('audio', wav)])
            open(out, 'wb').write(data)
        clean.append(out)
    print('creating the voice...')
    r = json.loads(eleven_multipart('/v1/voices/add',
                                    {'name': a.name, 'description': 'Studio voice (own voice, consented)',
                                     'remove_background_noise': 'false' if not a.no_isolate else 'true'},
                                    [('files', p) for p in clean]))
    vid = r['voice_id']
    print(f'voice_id: {vid}')
    if not a.no_default:
        p = os.path.join(ROOT, 'voice-default.json')
        d = json.load(open(p))
        d['elevenlabs']['voice'] = vid
        d['elevenlabs']['voice_name'] = a.name
        json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
        print('voice-default.json: new projects now use this voice')


MDX_URL = 'https://huggingface.co/Acapellas/Kim_Vocal_2.onnx/resolve/main/Kim_Vocal_2.onnx'


def clone_local(a):
    vd = os.path.join(ROOT, 'voices', a.name)  # voices/ is git-ignored: recordings stay off GitHub
    os.makedirs(vd, exist_ok=True)
    if not os.path.exists(VC_PYTHON):
        sys.exit(f'voice clone tools missing. Install: {VC_SETUP}')
    mix = os.path.join(vd, 'mix44.wav')
    parts = []
    for i, f in enumerate(a.files):
        sh(['ffmpeg', '-v', 'error', '-y', '-i', f, '-vn', '-ac', '2', '-ar', '44100', mix + f'.{i}.wav'])
        parts.append(mix + f'.{i}.wav')
    lst = os.path.join(vd, 'list.txt')
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    sh(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', mix])
    voc = os.path.join(vd, 'vocals.wav')
    if a.no_isolate:
        shutil.copy(mix, voc)
    else:
        model = os.path.join(ROOT, 'voices', '_models', 'Kim_Vocal_2.onnx')
        if not os.path.exists(model):
            os.makedirs(os.path.dirname(model), exist_ok=True)
            print('downloading the vocal separator (66 MB)...')
            sh(['curl', '-sSfL', '-m', '900', '-o', model, MDX_URL])
        print('taking the voice out of the music...')
        sh([VC_PYTHON, '-I', os.path.join(ROOT, 'tools', 'mdx.py'), model, mix, voc])
    # the clearest 10 s: loudest steady window of speech
    import wave, array
    tmp = os.path.join(vd, 'mono16.wav')
    sh(['ffmpeg', '-v', 'error', '-y', '-i', voc, '-ac', '1', '-ar', '16000', tmp])
    w = wave.open(tmp); x = array.array('h', w.readframes(w.getnframes())); w.close()
    sec = [math.sqrt(sum(v * v for v in x[i:i + 16000]) / 16000) for i in range(0, len(x) - 16000, 16000)]
    span = min(10, len(sec))
    best = max(range(len(sec) - span + 1), key=lambda i: min(sec[i:i + span]) + sum(sec[i:i + span]) / span)
    ref = os.path.join(vd, 'ref.wav')
    sh(['ffmpeg', '-v', 'error', '-y', '-ss', str(best), '-t', str(span), '-i', voc, '-ac', '1', '-ar', '24000',
        '-af', 'highpass=f=70,loudnorm=I=-18:TP=-2', ref])
    os.remove(tmp)
    print(f'reference: voices/{a.name}/ref.wav ({best}-{best + span} s of the clean voice)')
    if not a.no_default:
        p = os.path.join(ROOT, 'voice-default.json')
        d = json.load(open(p))
        d['clone'] = {'ref': f'voices/{a.name}/ref.wav', 'name': a.name}
        json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
        print('voice-default.json: new projects now speak in this voice')


def cmd_eleven_voices(a):
    """List ElevenLabs voices: your own, then (with --shared) Indonesian voices from the library."""
    mine = json.loads(eleven_request('/v1/voices'))
    print('Your voices:')
    for v in mine.get('voices', []):
        lab = v.get('labels') or {}
        print(f"  {v['voice_id']}  {v['name']:<22} {lab.get('gender', ''):<7} {lab.get('accent', '')} {lab.get('description', '')} {lab.get('use_case', '')}")
    if a.shared:
        q = f"/v1/shared-voices?page_size=40&language=id&gender={a.gender}&sort=usage_character_count_7d"
        lib = json.loads(eleven_request(q))
        print('\nLibrary voices (Indonesian):')
        for v in lib.get('voices', []):
            print(f"  {v['voice_id']}  {v['name'][:28]:<28} {v.get('gender', ''):<7} {v.get('age', ''):<12} {v.get('use_case', '')}  {(v.get('descriptive') or '')}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('new'); p.add_argument('name'); p.add_argument('--size', default='16x9', choices=['16x9', '9x16']); p.add_argument('--style')
    p.set_defaults(f=cmd_new)
    p = sp.add_parser('status'); p.add_argument('name'); p.set_defaults(f=cmd_status)
    p = sp.add_parser('render'); p.add_argument('name')
    p.add_argument('--only', help='scene ids, comma separated: build only these (others come from cache)')
    p.add_argument('--force', help='scene ids to rebuild even if cached')
    p.add_argument('--quality', default='draft', choices=['draft', 'high'])
    p.add_argument('--note', help='a short note saved with this version')
    p.add_argument('--new-version', action='store_true', help='save a version even if nothing changed')
    p.set_defaults(f=cmd_render)
    p = sp.add_parser('preview'); p.add_argument('name'); p.add_argument('id'); p.add_argument('--quality', default='draft')
    p.set_defaults(f=cmd_preview)
    p = sp.add_parser('stills'); p.add_argument('name'); p.add_argument('id'); p.add_argument('--at', help='seconds in the scene, comma separated')
    p.set_defaults(f=cmd_stills)
    p = sp.add_parser('sheet'); p.add_argument('name'); p.add_argument('--all', action='store_true'); p.set_defaults(f=cmd_sheet)
    p = sp.add_parser('notes'); p.add_argument('name'); p.add_argument('file'); p.set_defaults(f=cmd_notes)
    p = sp.add_parser('history'); p.add_argument('name'); p.set_defaults(f=cmd_history)
    p = sp.add_parser('restore'); p.add_argument('name'); p.add_argument('version'); p.set_defaults(f=cmd_restore)
    p = sp.add_parser('eleven-voices'); p.add_argument('--shared', action='store_true', help='also list Indonesian library voices'); p.add_argument('--gender', default='male'); p.set_defaults(f=cmd_eleven_voices)
    p = sp.add_parser('clone'); p.add_argument('name'); p.add_argument('files', nargs='+'); p.add_argument('--mine', action='store_true', help='I confirm this is my own voice or the owner agreed'); p.add_argument('--no-isolate', action='store_true'); p.add_argument('--no-default', action='store_true'); p.add_argument('--eleven', action='store_true', help='use ElevenLabs instead of the local clone'); p.set_defaults(f=cmd_clone)
    p = sp.add_parser('sfx-lib'); p.add_argument('--force', action='store_true')
    p.set_defaults(f=lambda a: print('\n'.join(sfx_lib(a.force))))
    a = ap.parse_args()
    a.f(a)


if __name__ == '__main__':
    main()
