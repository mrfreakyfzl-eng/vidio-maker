#!/usr/bin/env python3
"""Warm acoustic score that follows a story: fingerpicked guitar, piano, glockenspiel, a low
cello for tension, soft strings, heartbeat. Original synthesis, so it is free to use anywhere.

usage: python3 warm.py out.wav --plan plan.json
plan.json: {"bpm": 84, "key": 55, "length": 98.5,
            "sections": [{"at": 0, "mood": "tension"}, {"at": 4.1, "mood": "lift"}, ...]}
moods: intro calm bright tension tense lift full grow peak end
Deterministic: the same plan always gives the same file.
"""
import argparse, json, wave
import numpy as np
from scipy.signal import lfilter

SR = 48000
rng = np.random.default_rng(7)


def hz(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def ks(f, dur, damp=0.996, bright=0.5):
    """Karplus-Strong plucked string."""
    n = int(dur * SR)
    p = max(2, int(SR / f))
    exc = np.zeros(n)
    exc[:p] = np.convolve(rng.uniform(-1, 1, p), [bright, 1 - bright], 'same')
    a = np.zeros(p + 2)
    a[0], a[p], a[p + 1] = 1, -damp * 0.5, -damp * 0.5
    out = lowpass(lfilter([1.0], a, exc), 3800)
    return out * np.minimum(1, (n - np.arange(n)) / (0.05 * SR))


def piano(f, dur, vel=1.0):
    t = np.arange(int(dur * SR)) / SR
    x = sum((0.55 ** h) * np.sin(2 * np.pi * f * (h + 1) * (1 + 0.0004 * h * h) * t) * np.exp(-t * (1.6 + 1.3 * h))
            for h in range(6))
    x += 0.15 * rng.standard_normal(len(t)) * np.exp(-t * 90)  # hammer
    return vel * x * np.minimum(1, t / 0.003) * np.minimum(1, (dur - t) / 0.08).clip(0)


def glock(f, dur):
    t = np.arange(int(dur * SR)) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * 3.2) + 0.35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 7)
    return x * np.minimum(1, t / 0.002)


def lowpass(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    return lfilter([1 - a], [1, -a], x)


def bowed(f, dur, fc=1200):
    """Cello / strings: detuned saws, slow attack, vibrato, low-passed."""
    t = np.arange(int(dur * SR)) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t / 0.6)
    x = 0
    for d in (-0.003, 0, 0.0035):
        ph = np.cumsum(f * (1 + d) * vib) / SR
        x = x + 2 * (ph % 1) - 1
    env = np.minimum(1, t / min(0.5, dur / 3)) * np.minimum(1, (dur - t) / min(0.6, dur / 3)).clip(0)
    return lowpass(x / 3, fc) * env


def thump(dur=0.5):
    t = np.arange(int(dur * SR)) / SR
    f = 45 + 40 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)


# chords as scale degrees in the key (semitones from the tonic), voiced for guitar
CH = {'I': [0, 4, 7], 'V': [7, 11, 14], 'vi': [9, 12, 16], 'IV': [5, 9, 12], 'ii': [2, 5, 9],
      'iii': [4, 7, 11], 'IVmaj7': [5, 9, 12, 16], 'Vsus': [7, 12, 14], 'vi7': [9, 12, 16, 19]}
PROG = {
    'intro': ['I', 'IV'], 'calm': ['I', 'V', 'vi', 'IV'], 'bright': ['I', 'V', 'vi', 'IV'],
    'tension': ['vi', 'IV', 'ii', 'Vsus'], 'tense': ['vi', 'vi7', 'IV', 'Vsus'], 'lift': ['IV', 'V', 'I', 'I'],
    'full': ['I', 'V', 'vi', 'IV'], 'grow': ['IV', 'I', 'V', 'vi'], 'peak': ['IV', 'V', 'iii', 'vi', 'IV', 'V', 'I', 'I'],
    'end': ['IV', 'I'],
}
# layer levels per mood: guitar, piano, glock, cello, strings, heart, bass
LAY = {
    'intro':   (0.8, 0.0, 0.0, 0.0, 0.15, 0, 0.3),
    'calm':    (0.9, 0.0, 0.0, 0.0, 0.2, 0, 0.45),
    'bright':  (0.9, 0.25, 0.45, 0.0, 0.25, 0, 0.5),
    'tension': (0.55, 0.0, 0.0, 0.55, 0.15, 0, 0.35),
    'tense':   (0.35, 0.0, 0.0, 0.7, 0.1, 0.6, 0.25),
    'lift':    (0.6, 0.8, 0.25, 0.0, 0.45, 0, 0.5),
    'full':    (0.9, 0.55, 0.45, 0.0, 0.45, 0, 0.6),
    'grow':    (0.85, 0.5, 0.35, 0.2, 0.7, 0, 0.6),
    'peak':    (1.0, 0.7, 0.5, 0.25, 0.85, 0, 0.7),
    'end':     (0.8, 0.3, 0.2, 0.0, 0.3, 0, 0.3),
}


def add(buf, x, t0, gain, pan=0.0):
    i = int(t0 * SR)
    if i >= buf.shape[1] or i < 0:
        return
    x = x[:buf.shape[1] - i] * gain
    buf[0, i:i + len(x)] += x * (1 - pan) * 0.5 ** 0.5 * 1.2
    buf[1, i:i + len(x)] += x * (1 + pan) * 0.5 ** 0.5 * 1.2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--plan', required=True)
    a = ap.parse_args()
    plan = json.load(open(a.plan))
    bpm, key, L = plan.get('bpm', 84), plan.get('key', 55), plan['length']
    beat = 60 / bpm
    bar = beat * 4
    secs = sorted(plan['sections'], key=lambda s: s['at'])
    buf = np.zeros((2, int((L + 4) * SR)))
    melody = [12, 14, 16, 19, 16, 14, 12, 11]  # gentle motif over the tonic
    for si, s in enumerate(secs):
        t0, t1 = s['at'], (secs[si + 1]['at'] if si + 1 < len(secs) else L)
        mood = s['mood']
        g, pn, gl, ce, st, hb, bs = LAY[mood]
        prog = PROG[mood]
        bi, t = 0, t0
        while t < t1 - 0.05:
            ch = CH[prog[bi % len(prog)]]
            blen = min(bar, t1 - t)
            root = key + ch[0] - 12
            if bs:
                add(buf, piano(hz(root - 12), min(blen, 2.4), 0.8), t, 0.22 * bs)
            if g:  # fingerpicked: bass, then chord tones in eighths
                pat = [0, 2, 1, 2, 0, 2, 1, 3][:max(1, int(blen / (beat / 2)))]
                for k, idx in enumerate(pat):
                    tone = root if idx == 0 else key + ch[(idx - 1) % len(ch)] + (12 if idx == 3 else 0)
                    tt = t + k * beat / 2 + rng.uniform(0, 0.012)
                    add(buf, ks(hz(tone), 1.6, bright=0.45), tt, 0.16 * g * (1.15 if k == 0 else 1), pan=-0.25)
            if pn:  # piano: soft chord on 1, melody notes
                for n in ch:
                    add(buf, piano(hz(key + n), min(blen + 0.4, 3), 0.6), t + 0.01, 0.07 * pn, pan=0.2)
                if mood in ('lift', 'full', 'peak', 'grow'):
                    for k in range(2):
                        m = key + melody[(bi * 2 + k) % len(melody)] + (12 if mood == 'peak' else 0)
                        add(buf, piano(hz(m), 1.4, 0.9), t + k * beat * 2, 0.09 * pn, pan=0.15)
                if mood == 'lift':  # rising arpeggio
                    for k, n in enumerate(ch + [ch[0] + 12]):
                        add(buf, piano(hz(key + 12 + n), 1.0), t + beat * 2 + k * beat / 2, 0.06 * pn, pan=0.3)
            if gl:
                for k in (0, 3, 5):
                    if k * beat / 2 < blen:
                        n = key + 24 + ch[k % len(ch)]
                        add(buf, glock(hz(n), 1.2), t + k * beat / 2, 0.05 * gl, pan=0.35)
            if ce:
                add(buf, bowed(hz(root - 12), blen + 0.3, 700), t, 0.18 * ce, pan=-0.1)
            if st:
                for n in ch:
                    add(buf, bowed(hz(key + n), blen + 0.5, 1800), t, 0.045 * st, pan=0.05 * (n % 3 - 1))
            if hb:
                for k in range(int(blen / (beat * 2)) + 1):
                    add(buf, thump(), t + k * beat * 2, 0.28 * hb)
                    add(buf, thump(), t + k * beat * 2 + 0.28, 0.18 * hb)
            t += bar
            bi += 1
    # last note: one guitar pluck and a glock sparkle at the very end
    add(buf, ks(hz(key - 12), 3.5, 0.998, 0.5), L - 2.6, 0.25)
    add(buf, ks(hz(key + 7), 3.5, 0.998, 0.5), L - 2.4, 0.18)
    add(buf, glock(hz(key + 31), 2.0), L - 2.2, 0.06)
    buf = buf[:, :int(L * SR)]
    fade = np.minimum(1, np.minimum(np.arange(buf.shape[1]) / (0.5 * SR), (buf.shape[1] - np.arange(buf.shape[1])) / (1.2 * SR)))
    buf *= fade
    buf /= max(1e-9, np.abs(buf).max()) / 0.8
    with wave.open(a.out, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((buf.T * 32767).astype('<i2').tobytes())


if __name__ == '__main__':
    main()
