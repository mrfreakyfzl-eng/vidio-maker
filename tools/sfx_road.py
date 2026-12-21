#!/usr/bin/env python3
"""Road-trip sound effects, synthesized (free to use): birds, engine, wind, seat belt, door,
turn signal, ting, padlock, pencil, pebbles, rain, crickets, spoon, footsteps, engine start.
usage: python3 tools/sfx_road.py <out_dir>"""
import os, sys, wave
import numpy as np
from scipy.signal import butter, lfilter

SR = 48000
R = np.random.default_rng(3)


def t_(d):
    return np.arange(int(d * SR)) / SR


def bp(x, lo, hi):
    b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band')
    return lfilter(b, a, x)


def lp(x, f):
    b, a = butter(2, f / (SR / 2))
    return lfilter(b, a, x)


def hp(x, f):
    b, a = butter(2, f / (SR / 2), 'high')
    return lfilter(b, a, x)


def env(n, a, r):
    i = np.arange(n) / SR
    return np.minimum(1, i / max(a, 1e-4)) * np.exp(-i / max(r, 1e-4))


def put(buf, x, at, g=1.0):
    i = int(at * SR)
    x = x[:max(0, len(buf) - i)]
    buf[i:i + len(x)] += x * g


def fade(x, a=0.05, b=0.2):
    n = len(x)
    i = np.arange(n)
    return x * np.minimum(1, np.minimum(i / (a * SR), (n - i) / (b * SR)))


def click(f=3000, d=0.03, decay=0.006):
    t = t_(d)
    return (np.sin(2 * np.pi * f * t) * 0.6 + R.uniform(-1, 1, len(t)) * 0.5) * env(len(t), 0.0005, decay)


def birds(d=7):
    buf = np.zeros(int(d * SR))
    for k in range(int(d * 3.2)):
        at = R.uniform(0, d - 0.4)
        f0, f1 = R.uniform(2800, 4200), R.uniform(3500, 6000)
        for j in range(R.integers(2, 5)):
            t = t_(0.07)
            f = f0 + (f1 - f0) * (t / 0.07) ** 0.6
            ch = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.07)
            put(buf, ch, at + j * 0.11, R.uniform(0.15, 0.4))
    return fade(buf, 0.4, 0.6)


def engine(d=12, base=58, heavy=0.0):
    t = t_(d)
    f = base * (1 + 0.02 * np.sin(2 * np.pi * 0.3 * t) + 0.01 * np.sin(2 * np.pi * 1.7 * t))
    ph = np.cumsum(f) / SR
    x = sum((0.7 ** h) * np.sin(2 * np.pi * (h + 1) * ph + h) for h in range(6))
    x = lp(x, 500 + 300 * heavy)
    rumble = lp(R.standard_normal(len(t)), 180) * (2 + 3 * heavy)
    tyre = bp(R.standard_normal(len(t)), 300, 1500) * 0.25
    return fade((x * (0.5 + 0.3 * heavy) + rumble * 0.4 + tyre) * 0.5, 0.5, 0.6)


def wind(d=10, k=1.0):
    t = t_(d)
    n = R.standard_normal(len(t))
    m = 0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * t) * np.sin(2 * np.pi * 0.07 * t + 1)
    return fade(bp(n, 250, 1200 + 800 * k) * m * 0.6 * k, 0.8, 1.0)


def belt():
    buf = np.zeros(int(0.5 * SR))
    put(buf, click(2400, 0.05, 0.01), 0.0, 0.7)
    put(buf, click(3600, 0.04, 0.006), 0.09, 1.0)
    put(buf, lp(R.standard_normal(int(0.03 * SR)), 900) * env(int(0.03 * SR), 0.001, 0.01), 0.09, 0.8)
    return buf


def door():
    n = int(0.6 * SR)
    th = lp(R.standard_normal(n), 220) * env(n, 0.002, 0.07) * 3
    t = t_(0.6)
    body = np.sin(2 * np.pi * 70 * t) * env(n, 0.002, 0.09) * 0.8
    buf = th + body
    put(buf, click(1800, 0.04, 0.008), 0.0, 0.6)
    return buf


def start():
    t = t_(2.5)
    f = 30 + 40 * np.minimum(1, t / 0.9) + 25 * np.exp(-((t - 1.0) / 0.25) ** 2)
    x = sum((0.7 ** h) * np.sin(2 * np.pi * (h + 1) * np.cumsum(f) / SR) for h in range(6))
    starter = bp(R.standard_normal(len(t)), 400, 1400) * (t < 0.8) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 14 * t)))
    return fade(lp(x, 600) * 0.6 + starter * 0.3, 0.02, 0.8)


def signal(d=4.0):
    buf = np.zeros(int(d * SR))
    k = 0
    while k * 0.4 < d - 0.05:
        put(buf, click(1500 if k % 2 == 0 else 1150, 0.03, 0.005), k * 0.4, 0.8)
        k += 1
    return buf


def bell(f=1760, d=1.6, g=0.5):
    t = t_(d)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * 2.8) + 0.3 * np.sin(2 * np.pi * f * 2.4 * t) * np.exp(-t * 6)
    return x * env(len(t), 0.002, 9) * g


def padlock():
    buf = np.zeros(int(0.5 * SR))
    put(buf, click(4200, 0.03, 0.004), 0.0, 0.8)
    put(buf, click(2600, 0.05, 0.012), 0.07, 1.0)
    put(buf, bell(3300, 0.4, 0.15), 0.07)
    return buf


def pencil(d=1.6):
    t = t_(d)
    n = bp(R.standard_normal(len(t)), 2500, 7000)
    strokes = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 3.3 * t + np.sin(2 * np.pi * 0.7 * t)))
    return fade(n * strokes * 0.35, 0.03, 0.1)


def pebbles(d=2.0):
    buf = np.zeros(int(d * SR))
    at = 0.0
    while at < d - 0.1:
        put(buf, click(R.uniform(1800, 4200), 0.03, 0.004), at, R.uniform(0.2, 0.6))
        at += R.uniform(0.05, 0.22)
    return fade(buf, 0.01, 0.3)


def rain(d=4.0):
    t = t_(d)
    hiss = hp(R.standard_normal(len(t)), 2500) * 0.12
    buf = hiss.copy()
    for _ in range(int(d * 60)):
        put(buf, click(R.uniform(2500, 6000), 0.02, 0.003), R.uniform(0, d - 0.03), R.uniform(0.05, 0.2))
    return fade(buf, 0.5, 0.8)


def crickets(d=6.0):
    buf = np.zeros(int(d * SR))
    at = 0.2
    while at < d - 0.3:
        for j in range(3):
            t = t_(0.025)
            put(buf, np.sin(2 * np.pi * 4600 * t) * np.sin(np.pi * t / 0.025), at + j * 0.04, 0.18)
        at += R.uniform(0.35, 0.6)
    return fade(buf, 0.5, 0.6)


def spoon():
    buf = np.zeros(int(1.2 * SR))
    put(buf, bell(2900, 1.0, 0.35), 0.0)
    put(buf, bell(3500, 0.8, 0.25), 0.18)
    return buf


def steps(d=1.6):
    buf = np.zeros(int(d * SR))
    at = 0.0
    while at < d - 0.1:
        n = int(0.06 * SR)
        put(buf, lp(R.standard_normal(n), 900) * env(n, 0.001, 0.015) * 1.2, at, R.uniform(0.5, 0.8))
        at += 0.19
    return buf


def save(path, x, gain=0.9):
    x = x / max(1e-9, np.abs(x).max()) * gain
    with wave.open(path, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        s = (np.stack([x, x], 1) * 32767).astype('<i2')
        w.writeframes(s.tobytes())


if __name__ == '__main__':
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for name, fn, g in [('birds', birds, 0.6), ('engine', engine, 0.7), ('engine-heavy', lambda: engine(12, 46, 1.0), 0.8),
                        ('wind', wind, 0.6), ('wind-soft', lambda: wind(10, 0.5), 0.4), ('belt', belt, 0.8), ('door', door, 0.9),
                        ('start', start, 0.8), ('signal', signal, 0.7), ('ting', lambda: bell(1760, 1.8, 1), 0.6),
                        ('padlock', padlock, 0.85), ('pencil', pencil, 0.6), ('pebbles', pebbles, 0.6), ('rain', rain, 0.6),
                        ('crickets', crickets, 0.5), ('spoon', spoon, 0.6), ('steps', steps, 0.7)]:
        save(os.path.join(out, name + '.wav'), fn(), g)
        print(name)
