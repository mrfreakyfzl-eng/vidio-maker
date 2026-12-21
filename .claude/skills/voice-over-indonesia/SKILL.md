---
name: voice-over-indonesia
description: Voice over bahasa Indonesia yang natural dan energik (bukan robot, bukan deep) plus backsound positif untuk video di studio ini. Use when the person asks for a voice over, VO, narasi, suara, pengisi suara, "suara lebih energik/natural/ceria", backsound, musik latar, or positive vibes for a video project.
---

# Voice over Indonesia: natural, energik, positif

The person speaks Indonesian: answer in Indonesian. Everything goes in
`projects/<p>/project.json` → `tts`, `music`, and per scene `vo`. Then
`python3 studio.py render <p> --note "..."`: only the audio and captions rebuild.

## 1. Pick the engine (best first)

| engine | voice | sound | needs |
|---|---|---|---|
| `elevenlabs` | a stock voice_id (`python3 studio.py eleven-voices --shared` lists Indonesian library voices; pick a native Indonesian male, young, conversational) | most expressive, best for "gaya YouTuber" | API key for `api.elevenlabs.io`, saved by the person as a network secret (header `xi-api-key`) or env `ELEVENLABS_API_KEY`. Never in chat. Host must be allowed. |
| `edge` | `id-ID-ArdiNeural` (pria), `id-ID-GadisNeural` (wanita) | neural, natural, lively | `pip install edge-tts` ([rany2/edge-tts](https://github.com/rany2/edge-tts)) and host `speech.platform.bing.com` allowed. No key. |
| `google` | `id-ID-Chirp3-HD-Puck` (pria, ceria), `id-ID-Chirp3-HD-Fenrir` (pria, semangat), `id-ID-Chirp3-HD-Charon` (pria, kalem), `id-ID-Wavenet-B/C` (pria) | neural, very natural | API key for `texttospeech.googleapis.com`, saved as a network secret (header `X-Goog-Api-Key`). Ask with request_credential, never in chat. |
| `mbrola` | `mb-id1` | synthetic, offline | `apt-get install -y mbrola mbrola-id1` |
| `espeak` | `id` | robot, drafts only | espeak-ng |

The person's own recording (`vo.file`) always wins and sounds best. Next best: their cloned
voice (`tts.clone`, see CLAUDE.md: base voice with moods, converted locally with Chatterbox).

Always give a `fallback` so a render never fails when a network voice is missing:

```json
"tts": {
  "engine": "edge", "voice": "id-ID-ArdiNeural", "rate": "+12%", "pitch": "+4Hz",
  "fx": "bright", "fit": true,
  "fallback": {"engine": "mbrola", "voice": "mb-id1", "speed": 172, "pitch_base": 55,
               "fx": "energetic", "deep_pitch": 0.93, "fit": true}
}
```

## 2. Energetic, not stiff, not deep

**Gaya kreator tech-explainer (cepat, santai, punchy), with a stock voice:**

```json
"tts": {
  "engine": "elevenlabs", "voice": "<voice_id>", "model": "eleven_multilingual_v2",
  "speed": 1.1, "stability": 0.32, "similarity": 0.8, "style": 0.55, "boost": true,
  "fx": "clean", "fit": true,
  "fallback": {"engine": "edge", "voice": "id-ID-ArdiNeural", "rate": "+15%", "pitch": "+4Hz", "fx": "bright", "fit": true}
}
```
- Copy the *style* of a reference (tempo, energy, punch on key words), never a real
  person's voice. Clone only the person's own voice, or one whose owner agreed.
- Script for that style: very short phrases, spoken slang ("dipadatin", "coba kita buka",
  "nah", "ternyata"), a hook question first, one `semangat`/`wow` word per line, `pause` 0.05–0.1.
- `speed` 0.7–1.2 (1.05–1.12 = lively). Lower `stability` (0.25–0.4) = more emotion;
  `style` 0.4–0.65 = more character. Moods adjust speed, stability and style per part.
- `eleven_v3` is the most expressive model (stability snaps to 0 / 0.5 / 1); try it when
  v2 sounds flat. `seed` keeps a take repeatable.

- **edge:** `rate` "+8%" … "+15%" (faster = more energy; over +20% sounds rushed),
  `pitch` "+2Hz" … "+8Hz" (brighter; never negative for "energik"), `volume` "+0%".
- **google:** `rate` 1.05 … 1.15. Chirp 3 HD voices take no pitch; Wavenet takes
  `semitones` (0 … +2 for energy).
- **fx:** `bright` (no pitch change: clarity, presence, air) for neural voices;
  `energetic` (slightly lower, upfront) for mbrola; avoid `deep` unless asked.
- Write like people talk: short sentences, "Yuk", "lho", "nah", "kerennya", questions,
  exclamation marks. Split a long line into `vo.lines` with `at` so each has breathing room.
- Wrong pronunciation: `tts.say: {"murabahah": "murabaha"}` (captions keep the real text).
- `fit: true` speeds a line up to 1.3× to fit its slot; if `render` warns, lengthen the
  scene `dur` or shorten the line rather than going faster.

## 3. Emotion and intonation per phrase (don't read flat)

Give every line, or every phrase inside a line, a `mood` that matches what it says. Each
mood shifts speed, pitch and loudness from the base voice (works for edge, google and
mbrola). Split a line into `parts`; they are joined with short pauses (`pause`, seconds,
default 0.12) and captions show the joined text.

```json
"vo": {"lines": [
  {"at": 0.3, "parts": [
    {"text": "Kerennya,", "mood": "wow", "pause": 0.2},
    {"text": "cicilanmu flat sampai lunas!", "mood": "tegas", "pause": 0.15},
    {"text": "Nggak ikut naik, walau suku bunga naik.", "mood": "semangat"}]},
  {"at": 5.5, "text": "Yuk, konsultasi dulu!", "mood": "ajakan"}
]}
```

| mood | use for | rate % / pitch Hz / volume % |
|---|---|---|
| `tanya` | questions, curiosity ("Lagi cari rumah?") | -3 / +16 / +2 |
| `semangat` | excitement, good news | +10 / +20 / +12 |
| `wow` | amazement ("Kerennya,") | -6 / +26 / +10 |
| `tegas` | the key point, a promise | -8 / -6 / +12 |
| `jelas` | explaining facts, definitions | -5 / -2 / 0 |
| `hangat` | greeting, friendly | -3 / +8 / +2 |
| `lega` | relief, reassurance ("Tenang…") | -12 / -6 / -3 |
| `ajakan` | call to action | +6 / +14 / +12 |
| `segera` | urgency ("segera dilelang!") | +12 / +10 / +14 |
| `netral` | no change | 0 / 0 / 0 |

Custom or tuned moods: `tts.moods: {"bisik": {"rate": -10, "pitch": -4, "volume": -8}}`.
Tips: contrast drives emotion: put a calm `jelas` phrase before a `semangat` or `tegas`
one; end questions with "?" and excitement with "!"; a comma after a hook word ("Nah,",
"Kerennya,") plus `pause` 0.2 gives a natural beat. Pauses and slow moods make a line longer:
check `render` for "sped up" warnings and give the scene more time if needed.

## 4. Positive backsound that stays under the voice

```json
"music": {"synth": "upbeat", "bpm": 118, "gain": -21, "duck": true, "duck_ratio": 8}
```

- `upbeat` (upbeat.py): bright pop loop, C–G–Am–F, plucks, claps, shaker. `lofi` is calmer.
- Not dominant: `gain` -20 … -23 with `duck: true`; raise `duck_ratio` (6 → 10) if the
  voice still fights the music. Check with
  `ffmpeg -i out.mp4 -af volumedetect -f null -` (mean around -19 dB, max under -1 dB).
- A real track the person owns goes in `media/` as `music.file`.

## 5. Positive vibes on screen

Prefer warm and happy cues: gold/tosca, sparkles, confetti, bounce and elastic ease,
`chime`, `ding` (`rate` 1.12 = higher, happier), `pop`, `kaching`, `bounce`.
Avoid alarming cues unless asked: red warnings, shakes, glitch, `boom`, `impact`, `error`.

## 6. Check before saying it is done

1. `render`, then read the render's warnings (fallback used? lines sped up?).
2. Listen proxy: `volumedetect` on the output; look at stills of changed scenes.
3. Tell the person which engine was actually used. If the fallback voice played, say so
   and what is missing (host or key).
