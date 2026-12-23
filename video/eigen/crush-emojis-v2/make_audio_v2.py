#!/usr/bin/env python3
"""Soundtrack for the crush-emojis ad, synthesised from scratch (no samples).
120 BPM, cuts of the video: gasp 1.9 s, caption 3.5 s, phone 8.0 s, card 13.03 s, end card 16.17 s.
Usage: make_audio.py out.wav
"""
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
DUR = 19.0
N = int(SR * DUR)
BEAT = 0.5
rng = np.random.default_rng(7)

T_GASP, T_CAP, T_DROP, T_CARD, T_END, T_CLICK = 1.90, 3.40, 8.00, 13.50, 16.50, 17.60


def hz(note):
    names = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
    n = names[note[0]]
    rest = note[1:]
    if rest[0] == '#':
        n += 1
        rest = rest[1:]
    return 440.0 * 2 ** ((n - 9 + (int(rest) - 4) * 12) / 12)


def filt(x, kind, fc, order=2):
    sos = butter(order, fc, btype=kind, fs=SR, output='sos')
    return sosfilt(sos, x)


def put(buf, sig, t, gain=1.0, pan=0.0):
    i = int(round(t * SR))
    if i >= N:
        return
    n = min(len(sig), N - i)
    l = gain * np.sqrt(0.5 * (1 - pan))
    r = gain * np.sqrt(0.5 * (1 + pan))
    buf[i:i + n, 0] += sig[:n] * l * 1.4142
    buf[i:i + n, 1] += sig[:n] * r * 1.4142


def pluck(f, dur=0.45, bright=1.0):
    t = np.arange(int(dur * SR)) / SR
    s = np.zeros_like(t)
    for k in range(1, 9):
        s += np.sin(2 * np.pi * f * k * t) / k ** (1.6 / bright) * np.exp(-t * (7 + 5 * k))
    s *= 1 - np.exp(-t * 900)
    return s


def bell(f, dur=0.9, idx=3.0):
    t = np.arange(int(dur * SR)) / SR
    mod = np.sin(2 * np.pi * f * 3.5 * t) * idx * np.exp(-t * 9)
    s = np.sin(2 * np.pi * f * t + mod) * np.exp(-t * 5.5)
    s += 0.35 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t * 8)
    return s * (1 - np.exp(-t * 1500))


def kick(amp=1.0, soft=False):
    t = np.arange(int(0.32 * SR)) / SR
    f = 46 + (150 if not soft else 60) * np.exp(-t * 32)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-t * (9 if not soft else 14))
    if not soft:
        s += 0.35 * filt(rng.standard_normal(len(t)), 'high', 2500) * np.exp(-t * 180)
    return np.tanh(s * 1.6) * amp


def clap():
    n = int(0.28 * SR)
    t = np.arange(n) / SR
    env = np.zeros(n)
    for d in (0.0, 0.011, 0.023):
        k = int(d * SR)
        env[k:] += np.exp(-(t[:n - k]) * 110)
    env += 0.5 * np.exp(-np.maximum(t - 0.03, 0) * 22) * (t > 0.03)
    return filt(filt(rng.standard_normal(n), 'high', 900), 'low', 6500) * env * 0.6


def snap():
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    s = filt(rng.standard_normal(n), 'band', [1800, 4200]) * np.exp(-t * 70)
    return s * 0.9


def hat(open_=False):
    n = int((0.16 if open_ else 0.05) * SR)
    t = np.arange(n) / SR
    return filt(rng.standard_normal(n), 'high', 7500, 4) * np.exp(-t * (22 if open_ else 90)) * 0.35


def bass(f, dur):
    t = np.arange(int(dur * SR)) / SR
    s = np.sin(2 * np.pi * f * t) + 0.45 * np.sin(2 * np.pi * 2 * f * t) + 0.2 * np.sin(2 * np.pi * 3 * f * t)
    env = np.minimum(1, t * 200) * np.exp(-t * 3.5) * np.minimum(1, (dur - t) * 60)
    return np.tanh(s * 1.3) * env


def pop(f0=520.0):
    n = int(0.11 * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 1.4 * np.exp(-t * 55))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 42) * (1 - np.exp(-t * 2500))


def ding():
    a = bell(hz('E6'), 0.7, 1.2)
    b = bell(hz('A6'), 1.1, 1.2)
    out = np.zeros(int(1.3 * SR))
    out[:len(a)] += a
    k = int(0.13 * SR)
    out[k:k + len(b)] += b
    return out


def sweep_noise(dur, f_from, f_to, shape):
    """Noise through a low-pass whose cutoff glides; shape = amplitude envelope over 0..1."""
    n = int(dur * SR)
    x = rng.standard_normal(n)
    u = np.arange(n) / n
    fc = f_from * (f_to / f_from) ** u
    a = 1 - np.exp(-2 * np.pi * fc / SR)
    y = np.empty(n)
    s1 = s2 = 0.0
    for i in range(n):
        s1 += a[i] * (x[i] - s1)
        s2 += a[i] * (s1 - s2)
        y[i] = s2
    y = filt(y, 'high', 250)
    return y * shape(u)


def shimmer(dur=2.4):
    out = np.zeros(int(dur * SR))
    notes = ['C6', 'E6', 'G6', 'B6', 'D7', 'G7', 'E7', 'C7', 'G6', 'D7', 'B6', 'E7', 'G7', 'C7']
    t0 = 0.0
    for i, nt in enumerate(notes):
        b = bell(hz(nt), 0.8, 1.0) * (0.5 * np.exp(-i * 0.09))
        k = int(t0 * SR)
        m = min(len(b), len(out) - k)
        if m <= 0:
            break
        out[k:k + m] += b[:m]
        t0 += 0.07 + 0.012 * i
    return out


music = np.zeros((N, 2))   # everything that gets ducked by the kick
drums = np.zeros((N, 2))
fx = np.zeros((N, 2))

CH = {
    'Am': (['A3', 'C4', 'E4', 'A4', 'E4', 'C4', 'E4', 'A4'], 'A1'),
    'F': (['F3', 'A3', 'C4', 'F4', 'C4', 'A3', 'C4', 'F4'], 'F1'),
    'C': (['C4', 'E4', 'G4', 'C5', 'G4', 'E4', 'G4', 'C5'], 'C2'),
    'G': (['G3', 'B3', 'D4', 'G4', 'D4', 'B3', 'D4', 'G4'], 'G1'),
}
PROG = ['Am', 'F', 'C', 'G']
MEL = [
    ['E5', None, 'A5', None, 'C6', None, 'B5', 'A5'],
    ['C6', None, 'A5', None, 'F5', None, 'A5', 'C6'],
    ['E6', None, 'D6', None, 'C6', None, 'G5', None],
    ['B5', None, 'D6', None, 'G5', 'A5', 'B5', 'D6'],
]

# ---------- intro, bars 0-3 (0-8 s): suspense, heartbeat, snaps ----------
for bar in range(4):
    arp, root = CH[PROG[bar]]
    t0 = bar * 2.0
    for i, nt in enumerate(arp):
        t = t0 + i * 0.25
        if 7.5 <= t < 8.0:
            continue
        g = 0.20 + 0.035 * bar
        put(music, filt(pluck(hz(nt), 0.4, 0.8), 'low', 1400 + 500 * bar), t, g, pan=(-0.35 if i % 2 else 0.35))
    # heartbeat lub-dub, faster feel after the gasp
    put(drums, kick(0.55, soft=True), t0, 1.0)
    put(drums, kick(0.38, soft=True), t0 + 0.27, 1.0)
    if bar >= 1:
        put(drums, kick(0.5, soft=True), t0 + 1.0, 1.0)
        put(drums, kick(0.34, soft=True), t0 + 1.27, 1.0)
    for b in (1, 3):
        put(drums, snap(), t0 + b * BEAT, 0.5, pan=0.15)
    put(music, bass(hz(root) * 2, 1.9) * 0.0 + filt(bass(hz(root) * 2, 1.9), 'low', 300), t0, 0.22)

# hint of the melody in bars 2-3 so the drop feels like an answer
for bar in (2, 3):
    for i, nt in enumerate(MEL[bar]):
        t = bar * 2.0 + i * 0.25
        if nt and t < 7.5:
            put(music, bell(hz(nt), 0.7, 1.5), t, 0.10, pan=0.2)

# ---------- drop, bars 4-7 (8-16 s) ----------
for bar in range(4):
    arp, root = CH[PROG[bar]]
    t0 = 8.0 + bar * 2.0
    brk = (bar == 2)  # bar 6 = 12-14 s: card appears at 13.03 -> half-bar break
    for i, nt in enumerate(arp):
        put(music, filt(pluck(hz(nt) * 2, 0.35, 1.2), 'low', 5000), t0 + i * 0.25, 0.16, pan=(-0.45 if i % 2 else 0.45))
    for i, nt in enumerate(MEL[bar]):
        if nt:
            put(music, bell(hz(nt), 0.85, 2.6), t0 + i * 0.25, 0.30, pan=-0.1)
            put(music, bell(hz(nt) * 2, 0.5, 1.2), t0 + i * 0.25, 0.07, pan=0.3)
    for b in range(4):
        t = t0 + b * BEAT
        in_break = brk and 0.95 <= b * BEAT < 1.45   # 13.0-13.5 silent drums
        if not in_break:
            put(drums, kick(1.0), t, 0.95)
            put(drums, hat(), t + 0.25, 0.9, pan=0.3)
            put(drums, hat(), t + 0.125, 0.35, pan=-0.3)
            if b in (1, 3):
                put(drums, clap(), t, 0.85)
        # bouncing bass: on the beat and the off-beat
        if not in_break:
            put(music, bass(hz(root) * 2, 0.22), t, 0.50)
            put(music, bass(hz(root) * 2, 0.20), t + 0.25, 0.42)
            if b == 3:
                put(music, bass(hz(root) * 4, 0.10), t + 0.375, 0.30)
    put(drums, hat(True), t0 + 1.75, 0.8, pan=0.2)

# fill into the end card: 15.5 -> 16.17
for k, t in enumerate(np.linspace(16.0, 16.42, 7)):
    put(drums, clap() * (0.4 + 0.09 * k), t, 0.7, pan=(-0.3 + 0.1 * k))
put(drums, kick(1.0), 16.0, 0.9)
put(drums, kick(1.0), 16.25, 0.9)
arp, root = CH['Am']
put(music, bass(hz(root) * 2, 0.22), 16.0, 0.5)
put(music, bass(hz(root) * 2, 0.20), 16.25, 0.45)
for i, nt in enumerate(['A5', 'C6', 'E6', 'A6']):
    put(music, bell(hz(nt), 0.5, 2.2), 16.0 + i * 0.125, 0.26)
# 'and the winner is' roll in the break
for k, t in enumerate(np.arange(13.0, 13.47, 0.0625)):
    put(drums, clap() * 0.5, t, 0.3 + 0.07 * k)

# ---------- end card 16.17: one bright chord that rings out ----------
for nt, g in (('C3', 0.5), ('C4', 0.28), ('G4', 0.24), ('E5', 0.26), ('D6', 0.16), ('G6', 0.12)):
    f = hz(nt)
    if nt == 'C3':
        put(music, bass(f, 2.4), T_END, g)
    else:
        put(music, bell(f, 2.5, 1.8), T_END, g, pan=(0.3 if nt in ('E5', 'G6') else -0.3))
        put(music, pluck(f, 1.2, 1.3), T_END, g * 0.7)
put(drums, kick(1.0), T_END, 1.0)
put(drums, clap(), T_END, 0.8)

# ---------- sound effects on what happens in the picture ----------
put(fx, ding(), 0.06, 0.42, pan=-0.1)                              # message comes in
# gasp: quick swell into a sparkle run + tiny stop in the music
put(fx, sweep_noise(0.55, 900, 9000, lambda u: u ** 2.5), T_GASP - 0.55, 0.55)
for i, nt in enumerate(['E6', 'A6', 'C7', 'E7']):
    put(fx, bell(hz(nt), 0.7, 1.0), T_GASP + i * 0.055, 0.30 - 0.04 * i, pan=-0.4 + 0.27 * i)
put(fx, pop(430), T_GASP, 0.55)
put(fx, pop(560), T_CAP, 0.5, pan=0.1)                             # new caption pops in
put(fx, pop(480), 5.10, 0.3, pan=-0.2)                             # cut to the pillow
# riser + roll into the phone reveal
put(fx, sweep_noise(2.0, 300, 11000, lambda u: u ** 2.2), 5.95, 0.60)
tt = np.arange(int(2.0 * SR)) / SR
ris = np.sin(2 * np.pi * np.cumsum(220 * 2 ** (tt / 2.0 * 2)) / SR) * (tt / 2.0) ** 2 * 0.18
put(fx, ris * np.minimum(1, (2.0 - tt) * 30), 5.95, 0.6)
roll_t = list(np.arange(7.0, 7.5, 0.125)) + list(np.arange(7.5, 7.78, 0.0625))
for k, t in enumerate(roll_t):
    put(drums, clap() * 0.55, t, 0.35 + 0.05 * k)
# whoosh + impact exactly on the reveal
put(fx, sweep_noise(0.5, 6000, 500, lambda u: np.sin(np.pi * u) ** 1.5), T_DROP - 0.12, 0.8)
put(fx, shimmer(1.6), T_DROP + 0.02, 0.30, pan=0.2)
def zip_(dur=0.28, f0=700, f1=2600):
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / dur)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / dur) ** 2 * 0.5 + sweep_noise(dur, 1500, 8000, lambda u: np.sin(np.pi * u) ** 2) * 0.6

def tick(f):
    n = int(0.03 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 160)

def thud():
    n = int(0.22 * SR); t = np.arange(n) / SR
    return np.tanh(np.sin(2 * np.pi * np.cumsum(60 + 120 * np.exp(-t * 40)) / SR) * 2) * np.exp(-t * 16)

def screen_whoosh(t, g=0.55):
    put(fx, sweep_noise(0.32, 700, 6000, lambda u: np.sin(np.pi * u) ** 1.3), t - 0.2, g)

# S1 6.5: Ollie pops in, counter runs up to 41,908
put(fx, pop(520), 6.5, 0.6)
put(fx, pop(640), 6.62, 0.45)
for k, t in enumerate(np.geomspace(0.05, 1.25, 26)):
    put(fx, tick(1400 + 55 * k), 6.55 + 1.25 - t, 0.22, pan=(-0.3 if k % 2 else 0.3))
# S2 8.0 verdict: highlight swipe + chips
put(fx, thud(), T_DROP, 0.7)
put(fx, zip_(), 8.43, 0.5)
put(fx, pop(700), 8.75, 0.5, pan=-0.2)
put(fx, pop(820), 8.95, 0.5, pan=0.2)
# S3 10.0
screen_whoosh(10.0)
put(fx, pop(560), 10.08, 0.65, pan=-0.15)
put(fx, pop(660), 10.9, 0.65, pan=0.15)
# S4 12.0 finalists 1-2-3, rising
screen_whoosh(12.0)
put(fx, pop(520), 12.12, 0.65)
put(fx, pop(620), 12.5, 0.65)
put(fx, pop(740), 13.0, 0.7)
# S5 13.5 winner
put(fx, sweep_noise(0.5, 6000, 500, lambda u: np.sin(np.pi * u) ** 1.5), T_CARD - 0.12, 0.8)
put(fx, thud(), T_CARD, 0.8)
put(fx, shimmer(1.5), T_CARD + 0.03, 0.34, pan=-0.2)
put(fx, zip_(0.4, 600, 2400), 13.98, 0.55)
put(fx, thud(), 14.45, 0.75)
put(fx, pop(380), 14.45, 0.5)
# S6 15.0 exact text + lock
screen_whoosh(15.0)
put(fx, pop(900) * 0.8, 15.4, 0.55)
put(fx, tick(2400), 15.43, 0.5)
put(fx, pop(600), 15.75, 0.6)
# end card + button tap
put(fx, sweep_noise(0.45, 5000, 600, lambda u: np.sin(np.pi * u) ** 1.5), T_END - 0.15, 0.6)
put(fx, shimmer(2.4), T_END + 0.03, 0.42)
put(fx, pop(900) * 0.8, T_CLICK, 0.65)
put(fx, bell(hz('G6'), 0.5, 0.8), T_CLICK + 0.02, 0.2)

# ---------- mix ----------
# sidechain: duck music under each kick of the drop
duck = np.ones(N)
env_t = np.arange(int(0.22 * SR)) / SR
shape = 1 - 0.55 * np.exp(-env_t * 14)
for b in np.arange(8.0, 16.4, 0.25 if False else 0.5):
    i = int(b * SR)
    m = min(len(shape), N - i)
    duck[i:i + m] = np.minimum(duck[i:i + m], shape[:m])
music *= duck[:, None]

# tiny stop right before the gasp and silence gap before the drop
gate = np.ones(N)
def dip(t0, t1, depth):
    a, b = int(t0 * SR), int(t1 * SR)
    r = int(0.012 * SR)
    gate[a:b] = depth
    gate[a - r:a] = np.linspace(1, depth, r)
    gate[b:b + r] = np.linspace(depth, 1, r)
dip(T_GASP - 0.16, T_GASP - 0.01, 0.15)
dip(7.80, 7.985, 0.0)
music *= gate[:, None]
drums *= gate[:, None]

# reverb: decaying noise impulse response
ir_n = int(1.6 * SR)
ir_t = np.arange(ir_n) / SR
ir = np.stack([rng.standard_normal(ir_n), rng.standard_normal(ir_n)], 1) * np.exp(-ir_t * 3.8)[:, None]
ir = np.stack([filt(ir[:, c], 'band', [300, 7000]) for c in range(2)], 1)
ir /= np.sqrt((ir ** 2).sum(0)).mean()
send = music * 0.55 + fx * 0.8 + drums * 0.08
wet = np.stack([fftconvolve(send[:, c], ir[:, c])[:N] for c in range(2)], 1)

mix = music + drums + fx * 0.9 + wet * 0.16
# section levels: intro a bit quieter so the drop lands
t_all = np.arange(N) / SR
lvl = np.where(t_all < 7.8, 1.55, 1.0)
mix *= lvl[:, None]
# fades
fi = int(0.01 * SR)
mix[:fi] *= np.linspace(0, 1, fi)[:, None]
fo = int(0.9 * SR)
mix[-fo:] *= (np.linspace(1, 0, fo) ** 1.5)[:, None]
mix = np.stack([filt(mix[:, c], 'high', 32) for c in range(2)], 1)
mix = np.tanh(mix * 1.15) / np.tanh(1.15)
mix = mix / np.abs(mix).max() * 0.89

import wave
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1], round(len(mix) / SR, 3), 's')
