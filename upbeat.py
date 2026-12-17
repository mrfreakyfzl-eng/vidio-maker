#!/usr/bin/env python3
"""Make a seamless upbeat, positive pop loop (pluck arps, bass, four-on-floor, claps, shaker)
as a 48 kHz stereo wav. Bright but mixed soft, meant to sit under a voice.

usage: python3 upbeat.py out.wav [--bpm 118] [--bars 8] [--seed 5]
Deterministic: the same arguments always give the same file.
"""
import argparse, wave
import numpy as np

SR = 48000


def note(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def pluck(f, dur, bright=1.0):
    t = np.arange(int(dur * SR)) / SR
    env = np.minimum(1, t / 0.004) * np.exp(-t * 9)
    x = sum((0.6 ** h) * np.sin(2 * np.pi * f * (h + 1) * t) * np.exp(-t * (4 + 6 * h / bright)) for h in range(5))
    return x * env


def pad(freqs, dur):
    t = np.arange(int(dur * SR)) / SR
    env = np.minimum(1, t / 0.25) * np.minimum(1, (dur - t) / 0.3).clip(0)
    x = sum(np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 1.003 * t) for f in freqs)
    return x * env / len(freqs)


def bass(f, dur):
    t = np.arange(int(dur * SR)) / SR
    env = np.minimum(1, t / 0.005) * np.exp(-t * 5)
    return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)) * env


def kick(dur=0.35):
    t = np.arange(int(dur * SR)) / SR
    f = 50 + 90 * np.exp(-t * 35)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)


def noise_hit(rng, dur, decay, hp=4):
    t = np.arange(int(dur * SR)) / SR
    n = rng.standard_normal(len(t))
    n = n - np.convolve(n, np.ones(hp) / hp, 'same')
    return n * np.exp(-t * decay)


def clap(rng):
    x = noise_hit(rng, 0.25, 22, 8)
    for d in (0.008, 0.016):  # three quick slaps
        k = int(d * SR)
        x[k:] += 0.7 * x[:-k]
    return x


def add(buf, x, at, gain=1.0):
    i = int(at * SR) % len(buf)
    end = i + len(x)
    if end <= len(buf):
        buf[i:end] += gain * x
    else:
        k = len(buf) - i
        buf[i:] += gain * x[:k]
        buf[:end - len(buf)] += gain * x[k:]


def make(bpm=118, bars=8, seed=5):
    rng = np.random.default_rng(seed)
    beat = 60 / bpm
    total = bars * 4 * beat
    L = np.zeros(int(total * SR))
    R = np.zeros_like(L)
    # C - G - Am - F, the happy pop progression
    prog = [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]]
    arp = [0, 1, 2, 1, 2, 0, 1, 2]
    for b in range(bars):
        ch = prog[b % 4]
        t0 = b * 4 * beat
        p = pad([note(n) for n in ch], 4 * beat)
        add(L, p, t0, 0.10); add(R, p, t0, 0.10)
        for e in range(8):  # eighth-note pluck arp, alternating sides
            n = ch[arp[e]] + 12
            x = pluck(note(n), 0.5)
            add(L, x, t0 + e * beat / 2, 0.20 if e % 2 == 0 else 0.10)
            add(R, x, t0 + e * beat / 2, 0.10 if e % 2 == 0 else 0.20)
        for q in range(4):
            tq = t0 + q * beat
            k = kick(); add(L, k, tq, 0.55); add(R, k, tq, 0.55)
            bs = bass(note(ch[0] - 24), beat * 0.45)
            add(L, bs, tq + beat / 2, 0.40); add(R, bs, tq + beat / 2, 0.40)   # offbeat bass bounce
            if q in (1, 3):
                c = clap(rng); add(L, c, tq, 0.22); add(R, c, tq + 0.004, 0.22)
            oh = noise_hit(rng, 0.18, 18)
            add(L, oh, tq + beat / 2, 0.07); add(R, oh, tq + beat / 2, 0.09)
            for s in range(4):  # shaker 16ths
                sh = noise_hit(rng, 0.05, 80, 3)
                g = 0.05 if s % 2 else 0.03
                add(L, sh, tq + s * beat / 4, g); add(R, sh, tq + s * beat / 4 + 0.003, g * 1.2)
    st = np.stack([L, R], 1)
    st = np.tanh(1.2 * st) / np.tanh(1.2)
    st /= np.abs(st).max() / 0.8
    return (st * 32767).astype(np.int16)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--bpm', type=float, default=118)
    ap.add_argument('--bars', type=int, default=8)
    ap.add_argument('--seed', type=int, default=5)
    a = ap.parse_args()
    data = make(a.bpm, a.bars, a.seed)
    with wave.open(a.out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(data.tobytes())
    print(a.out, f'{len(data) / SR:.1f}s')
