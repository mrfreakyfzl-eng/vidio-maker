#!/usr/bin/env python3
"""Make a seamless lo-fi loop (keys, bass, drums, vinyl crackle) as a 48 kHz stereo wav.

usage: python3 lofi.py out.wav [--bpm 100] [--bars 8] [--seed 3]
Deterministic: the same arguments always give the same file.
"""
import argparse, wave
import numpy as np

SR = 48000


def note(n):  # MIDI note -> Hz
    return 440.0 * 2 ** ((n - 69) / 12)


def keys(freqs, dur, rng):
    t = np.arange(int(dur * SR)) / SR
    env = np.minimum(1, t / 0.02) * np.exp(-t * 1.1)
    out = np.zeros_like(t)
    for f in freqs:
        f *= 1 + rng.uniform(-0.0015, 0.0015)  # slight detune, like an old keyboard
        out += np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) * np.exp(-t * 3)
    trem = 1 + 0.08 * np.sin(2 * np.pi * 4.5 * t)
    return out * env * trem / len(freqs)


def kick(dur=0.45):
    t = np.arange(int(dur * SR)) / SR
    f = 45 + 75 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)


def snare(rng, dur=0.3):
    t = np.arange(int(dur * SR)) / SR
    n = rng.standard_normal(len(t))
    n = np.convolve(n, np.ones(6) / 6, 'same') - np.convolve(n, np.ones(40) / 40, 'same')
    return (0.7 * n * np.exp(-t * 16) + 0.4 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25))


def hat(rng, dur=0.06):
    t = np.arange(int(dur * SR)) / SR
    n = rng.standard_normal(len(t))
    n = n - np.convolve(n, np.ones(4) / 4, 'same')
    return n * np.exp(-t * 70)


def add(buf, x, at, gain=1.0):
    i = int(at * SR) % len(buf)
    end = i + len(x)
    if end <= len(buf):
        buf[i:end] += gain * x
    else:  # wrap round so the loop is seamless
        k = len(buf) - i
        buf[i:] += gain * x[:k]
        buf[:end - len(buf)] += gain * x[k:]


def make(bpm=100, bars=8, seed=3):
    rng = np.random.default_rng(seed)
    beat = 60 / bpm
    total = bars * 4 * beat
    L = np.zeros(int(total * SR))
    # Fmaj7 - Em7 - Dm7 - Cmaj7, voiced low and warm
    prog = [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [48, 52, 55, 59]]
    for b in range(bars):
        ch = prog[b % 4]
        add(L, keys([note(n) for n in ch], 4 * beat, rng), b * 4 * beat, 0.32)
        add(L, keys([note(ch[0] - 12)], 2 * beat, rng), b * 4 * beat, 0.35)        # bass
        add(L, keys([note(ch[2] - 12)], 2 * beat, rng), b * 4 * beat + 2 * beat, 0.25)
        for q in range(4):
            t0 = (b * 4 + q) * beat
            if q in (0, 2) or (q == 3 and b % 2):
                add(L, kick(), t0 + (0.5 * beat if q == 3 else 0), 0.75)
            if q in (1, 3):
                add(L, snare(rng), t0 + 0.01, 0.32)
            for e in range(2):  # swung eighths
                add(L, hat(rng), t0 + e * beat * 0.58, 0.10 if e else 0.14)
    # vinyl crackle
    pops = rng.random(len(L)) < 3 / SR
    L += np.convolve(pops * rng.uniform(-0.3, 0.3, len(L)), np.exp(-np.arange(60) / 8), 'same')
    L += 0.004 * rng.standard_normal(len(L))
    # soft low-pass (one-pole) and gentle saturation
    y = np.empty_like(L)
    a, acc = 0.25, 0.0
    for i in range(0, len(L)):
        acc += a * (L[i] - acc)
        y[i] = acc
    y = np.tanh(1.4 * y) / np.tanh(1.4)
    y /= np.abs(y).max() / 0.8
    st = np.stack([y, np.roll(y, int(0.012 * SR)) * 0.92 + y * 0.08], 1)
    return (st * 32767).astype(np.int16)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--bpm', type=float, default=100)
    ap.add_argument('--bars', type=int, default=8)
    ap.add_argument('--seed', type=int, default=3)
    a = ap.parse_args()
    data = make(a.bpm, a.bars, a.seed)
    with wave.open(a.out, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())
    print(a.out, f'{len(data) / SR:.1f}s')
