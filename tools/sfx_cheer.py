#!/usr/bin/env python3
"""Bright explainer SFX, synthesized (free to use). usage: python3 tools/sfx_cheer.py <out_dir>
Writes: dum blip flip tiktok beep cling swish shuffle pff sparkle check pop2 step"""
import os, sys, wave
import numpy as np
from scipy.signal import butter, lfilter

SR = 48000
rng = np.random.default_rng(21)


def T(d):
    return np.arange(int(d * SR)) / SR


def band(x, lo, hi):
    b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band')
    return lfilter(b, a, x)


def env(t, a, d):
    return np.minimum(1, t / a) * np.exp(-t * d)


def save(d, name, x):
    x = x / max(1e-9, np.abs(x).max()) * 0.9
    with wave.open(os.path.join(d, name + '.wav'), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype('<i2').tobytes())


def main():
    d = sys.argv[1]
    os.makedirs(d, exist_ok=True)
    t = T(0.5)  # dum: soft low thud with a little body
    f = 70 + 110 * np.exp(-t * 28)
    save(d, 'dum', np.sin(2 * np.pi * np.cumsum(f) / SR) * env(t, 0.002, 9) + 0.15 * band(rng.standard_normal(len(t)), 200, 1200) * np.exp(-t * 40))
    t = T(0.14)  # blip: rising sine
    save(d, 'blip', np.sin(2 * np.pi * np.cumsum(700 + 900 * t / t[-1]) / SR) * env(t, 0.003, 22))
    t = T(0.3)  # flip: paper flick
    n = band(rng.standard_normal(len(t)), 1500, 7000)
    save(d, 'flip', n * (np.exp(-((t - 0.05) / 0.025) ** 2) + 0.7 * np.exp(-((t - 0.14) / 0.03) ** 2)))
    x = np.zeros(int(1.6 * SR))  # tiktok: clock, 4 ticks
    for k in range(4):
        tt = T(0.05)
        c = band(rng.standard_normal(len(tt)), 2500 if k % 2 else 1800, 6000) * np.exp(-tt * 140) + 0.4 * np.sin(2 * np.pi * (2200 if k % 2 else 1700) * tt) * np.exp(-tt * 90)
        i = int(k * 0.4 * SR); x[i:i + len(c)] += c
    save(d, 'tiktok', x)
    t = T(0.09)  # beep: calculator key
    save(d, 'beep', (np.sin(2 * np.pi * 1900 * t) + 0.3 * np.sin(2 * np.pi * 3800 * t)) * env(t, 0.002, 35))
    t = T(0.9)  # cling: coin
    save(d, 'cling', sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * dd) for f, a, dd in ((2093, 1, 6), (3136, 0.6, 8), (4186, 0.4, 10), (5274, 0.25, 14))) * np.minimum(1, t / 0.001))
    t = T(0.45)  # swish: filtered noise sweep
    n = rng.standard_normal(len(t)); out = np.zeros_like(n)
    for k in range(6):
        lo = 600 + k * 900
        out += band(n, lo, lo + 900) * np.exp(-((t - 0.08 - k * 0.035) / 0.05) ** 2)
    save(d, 'swish', out)
    x = np.zeros(int(0.9 * SR))  # shuffle: paper riffle "brrrt"
    for k in range(22):
        tt = T(0.03)
        c = band(rng.standard_normal(len(tt)), 1800, 8000) * np.exp(-tt * 120) * (0.6 + 0.4 * rng.random())
        i = int((0.03 + k * 0.034) * SR); x[i:i + len(c)] += c
    save(d, 'shuffle', x)
    t = T(0.5)  # pff: confetti popper
    save(d, 'pff', band(rng.standard_normal(len(t)), 400, 5000) * env(t, 0.002, 14) + 0.5 * np.sin(2 * np.pi * np.cumsum(180 + 300 * np.exp(-t * 30)) / SR) * np.exp(-t * 25))
    t = T(1.2)  # sparkle: quick glock-ish arpeggio
    x = np.zeros(len(t))
    for k, f in enumerate([1568, 2093, 2637, 3136, 4186]):
        i = int(k * 0.05 * SR); tt = T(1.2 - k * 0.05)
        x[i:i + len(tt)] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 6) * 0.8
    save(d, 'sparkle', x)
    t = T(0.6)  # check: bright two-note "ding" (G6 then C7)
    a = np.sin(2 * np.pi * 1568 * t) * np.exp(-t * 7) + 0.3 * np.sin(2 * np.pi * 4327 * t) * np.exp(-t * 14)
    b = np.zeros_like(t); i = int(0.08 * SR); tt = T(0.6 - 0.08)
    b[i:] = (np.sin(2 * np.pi * 2093 * tt) + 0.3 * np.sin(2 * np.pi * 5776 * tt)) * np.exp(-tt * 6)
    save(d, 'check', (a * 0.7 + b) * np.minimum(1, t / 0.001))
    t = T(0.16)  # pop2: round bubble pop
    save(d, 'pop2', np.sin(2 * np.pi * np.cumsum(420 + 900 * np.exp(-t * 40)) / SR) * env(t, 0.002, 30))
    t = T(0.12)  # step: soft sneaker step
    save(d, 'step', band(rng.standard_normal(len(t)), 150, 1800) * env(t, 0.004, 40) + 0.4 * np.sin(2 * np.pi * 90 * t) * np.exp(-t * 50))


if __name__ == '__main__':
    main()
