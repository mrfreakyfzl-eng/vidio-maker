#!/usr/bin/env python3
"""Cheerful explainer score: strummed ukulele, bouncy piano, glockenspiel hook, claps, soft kick
and shaker, applause at the end. Original synthesis, so it is free to use anywhere.

usage: python3 tools/cheer.py out.wav --length 92 [--bpm 118] [--key 62] [--hits 7,15,26]
--hits: seconds where a new section starts (a small fill + crash-free lift lands there).
Deterministic: the same arguments always give the same file.
"""
import argparse, os, sys, wave
import numpy as np
from scipy.signal import lfilter, butter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from warm import SR, hz, ks, piano, glock, add  # noqa: E402

rng = np.random.default_rng(11)

CH = {'I': [0, 4, 7], 'V': [7, 11, 14], 'vi': [9, 12, 16], 'IV': [5, 9, 12], 'ii': [2, 5, 9]}
PROG = ['I', 'V', 'vi', 'IV']
HOOK = [12, 16, 19, 21, 19, 16, 14, 16,   14, 11, 14, 19, 16, 14, 12, None]   # 2 bars of eighths


def band(x, lo, hi):
    b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band')
    return lfilter(b, a, x)


def clap():
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    noise = rng.standard_normal(n)
    env = sum(np.exp(-np.clip(t - d, 0, None) * 60) * (t >= d) for d in (0, 0.009, 0.019)) + 0.6 * np.exp(-t * 22)
    return band(noise, 900, 5200) * env * 0.5


def shaker():
    n = int(0.07 * SR)
    t = np.arange(n) / SR
    return band(rng.standard_normal(n), 5000, 11000) * np.sin(np.pi * t / t[-1]) ** 2 * 0.5


def kick():
    t = np.arange(int(0.35 * SR)) / SR
    f = 50 + 90 * np.exp(-t * 35)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11)


def uke_strum(buf, t, ch, key, down=True, gain=0.1):
    # re-entrant voicing around the 4th octave: G4 C4 E4 A4 feel
    notes = sorted(key + n for n in ch) + [key + ch[0] + 12]
    order = notes if down else notes[::-1]
    for k, n in enumerate(order):
        add(buf, ks(hz(n), 0.9, 0.992, 0.75), t + k * 0.011, gain * (1.0 if down else 0.75), pan=-0.3)


def applause(dur):
    n = int(dur * SR)
    out = np.zeros(n + int(0.2 * SR))
    for _ in range(int(dur * 70)):
        i = int(rng.uniform(0, n))
        c = clap() * rng.uniform(0.3, 1.0)
        out[i:i + len(c)] += c
    t = np.arange(len(out)) / SR
    return out * np.minimum(1, t / 0.4) * np.clip((dur - t) / 1.2, 0, 1) * 0.35


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--length', type=float, required=True)
    ap.add_argument('--bpm', type=float, default=118)
    ap.add_argument('--key', type=int, default=62)  # D
    ap.add_argument('--hits', default='')
    a = ap.parse_args()
    L, key = a.length, a.key
    beat = 60 / a.bpm
    bar = beat * 4
    hits = [float(h) for h in a.hits.split(',') if h.strip()]
    buf = np.zeros((2, int((L + 4) * SR)))
    nbars = int(L / bar) + 1
    end_at = L - 4.5
    for b in range(nbars):
        t = b * bar
        if t > end_at:
            break
        ch = CH[PROG[b % 4]]
        intro = t < 2 * bar
        # ukulele: D . D U . U D U
        for k, d in ((0, 1), (2, 1), (3, 0), (5, 0), (6, 1), (7, 0)):
            uke_strum(buf, t + k * beat / 2 + rng.uniform(0, 0.006), ch, key, bool(d), 0.11)
        # piano: bass on 1 and 3, bouncy off-beat chord stabs
        root = key + ch[0] - 12
        add(buf, piano(hz(root - 12), 0.9, 0.9), t, 0.20)
        add(buf, piano(hz(root - 12 + 7), 0.7, 0.8), t + 2 * beat, 0.15)
        if not intro:
            for k in (1, 3):
                for n in ch:
                    add(buf, piano(hz(key + 12 + n), 0.35, 0.7), t + k * beat + beat / 2, 0.045, pan=0.25)
        # glockenspiel hook every other pair of bars
        if not intro and (b // 2) % 2 == 0:
            for k in range(8):
                n = HOOK[(b % 2) * 8 + k]
                if n is not None:
                    add(buf, glock(hz(key + 12 + n), 0.9), t + k * beat / 2, 0.07, pan=0.35)
        elif intro:
            for k in (0, 3, 6):
                add(buf, glock(hz(key + 24 + ch[k % 3]), 0.9), t + k * beat / 2, 0.05, pan=0.35)
        # rhythm
        if t >= bar:
            for k in (1, 3):
                add(buf, clap(), t + k * beat, 0.32, pan=0.1)
        if not intro:
            for k in (0, 2):
                add(buf, kick(), t + k * beat, 0.32)
            for k in range(8):
                add(buf, shaker(), t + k * beat / 2, 0.06 if k % 2 else 0.035, pan=0.4)
    # section lifts: a quick rising glock run just before each new section
    for h in hits:
        for k, n in enumerate([0, 4, 7, 12]):
            add(buf, glock(hz(key + 24 + n), 0.6), h - 0.32 + k * 0.08, 0.05, pan=0.3)
    # ending: big final strum, low note, glock sparkle, applause
    uke_strum(buf, end_at + 0.1, CH['I'], key, True, 0.16)
    add(buf, piano(hz(key - 24), 3.0, 1.0), end_at + 0.1, 0.25)
    for k, n in enumerate([0, 4, 7, 12, 16, 19, 24]):
        add(buf, glock(hz(key + 24 + n), 1.2), end_at + 0.15 + k * 0.06, 0.05, pan=0.3)
    ap_ = applause(4.2)
    add(buf, ap_, end_at + 0.2, 1.0, pan=0.0)
    buf = buf[:, :int(L * SR)]
    idx = np.arange(buf.shape[1])
    buf *= np.minimum(1, np.minimum(idx / (0.05 * SR), (buf.shape[1] - idx) / (0.8 * SR)))
    buf /= max(1e-9, np.abs(buf).max()) / 0.85
    with wave.open(a.out, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((buf.T * 32767).astype('<i2').tobytes())


if __name__ == '__main__':
    main()
