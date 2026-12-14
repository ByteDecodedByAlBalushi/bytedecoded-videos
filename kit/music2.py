# Original soundtrack for Byte Decoded Short #1 (synthesized, no samples)
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 48000
DUR = 55.0
N = int(SR * DUR)
rng = np.random.default_rng(7)
L = np.zeros(N); R = np.zeros(N)

def add(sig, t0, gain=1.0, pan=0.0):
    i = int(t0 * SR)
    if i >= N: return
    sig = sig[:N - i]
    L[i:i+len(sig)] += sig * gain * (1 - max(pan, 0))
    R[i:i+len(sig)] += sig * gain * (1 + min(pan, 0))

def env(n, a, d):
    e = np.ones(n)
    na, nd = int(a*SR), int(d*SR)
    if na: e[:na] = np.linspace(0, 1, na)
    if nd: e[-nd:] *= np.linspace(1, 0, nd)
    return e

def lp(x, f, order=2):
    return sosfilt(butter(order, f, 'low', fs=SR, output='sos'), x)

def hp(x, f):
    return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)

def saw(f, n, ph=0.0):
    t = np.arange(n) / SR
    return 2 * ((t * f + ph) % 1) - 1

def note(m): return 440 * 2 ** ((m - 69) / 12)

BPM = 100; beat = 60 / BPM; bar = beat * 4
# A minor, slightly tense: Am - F - Dm - E
chords = [[57, 60, 64], [53, 57, 60], [50, 53, 57], [52, 56, 59]]
bass = [45, 41, 38, 40]

# pad: detuned saws, filter opens over time
t_all = np.arange(N) / SR
pad = np.zeros(N)
nb = int(np.ceil(DUR / bar))
for b in range(nb):
    t0 = b * bar
    n = int(bar * SR) + int(0.4 * SR)
    ch = chords[b % 4]
    s = np.zeros(n)
    for m in ch + [ch[0] + 12]:
        for det in (-0.12, 0.0, 0.11):
            s += saw(note(m) * 2 ** (det / 12), n, rng.random())
    s *= env(n, 0.35, 0.5) / 12
    i = int(t0 * SR); pad[i:i+n][:N-i] += s[:N-i]
cut = 600 + 1400 * np.clip(t_all / DUR, 0, 1)
# piecewise filter: process in 2 s blocks with rising cutoff
out = np.zeros(N); blk = 2 * SR
for i in range(0, N, blk):
    f = 600 + 1600 * (i / N)
    seg = pad[max(0, i - 4000):i + blk]
    y = lp(seg, f, 2)
    out[i:i+blk] = y[-len(pad[i:i+blk]):]
pad = out
add(pad, 0, 0.55)

# sub bass pulse in 8ths from the "who" scene
for b in range(nb):
    for k in range(8):
        t0 = b * bar + k * beat / 2
        if t0 < 4.4 or t0 > 50.3: continue
        n = int(0.22 * SR)
        f = note(bass[b % 4] - 12)
        s = np.sin(2*np.pi*f*np.arange(n)/SR) * env(n, 0.005, 0.18)
        add(s, t0, 0.28)

# kick on beats from 3.6s, hats from 9.2s
def kick():
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = 50 + 110 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
def hat(d=0.05):
    n = int(d * SR)
    return hp(rng.standard_normal(n), 7000) * np.exp(-np.arange(n) / SR * 70)
k = kick()
t = 0.0
while t < 50.3:
    if t >= 4.4: add(k, t, 0.55)
    if t >= 10.4:
        add(hat(), t + beat / 2, 0.10, 0.3)
        if t >= 31.5: add(hat(0.03), t + beat / 4, 0.05, -0.3); add(hat(0.03), t + 3 * beat / 4, 0.05, -0.3)
    t += beat

# heartbeat in the cold open
for t0 in (0.05, 0.35, 1.25, 1.55, 2.45, 2.75):
    add(kick(), t0, 0.35)

def whoosh(d=0.6):
    n = int(d * SR)
    x = rng.standard_normal(n)
    y = np.zeros(n)
    for j, f in enumerate(np.linspace(400, 5000, 8)):
        a, b2 = j * n // 8, (j + 1) * n // 8
        y[a:b2] = lp(x[a:b2], f, 2)
    return y * np.sin(np.linspace(0, np.pi, n)) ** 2 * 0.8

def boom():
    n = int(1.6 * SR); tt = np.arange(n) / SR
    f = 35 + 60 * np.exp(-tt * 6)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 2.5)
    s += lp(rng.standard_normal(n), 300) * np.exp(-tt * 6) * 0.6
    return s

def blip(f=1200, d=0.08):
    n = int(d * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * f * tt) * np.exp(-tt * 40)

def chime(f):
    n = int(1.2 * SR); tt = np.arange(n) / SR
    return (np.sin(2*np.pi*f*tt) + .4*np.sin(2*np.pi*f*2.01*tt) + .2*np.sin(2*np.pi*f*3*tt)) * np.exp(-tt * 3.5)

def tick():
    n = int(0.018 * SR)
    return hp(rng.standard_normal(n), 2500) * np.exp(-np.arange(n) / SR * 250)

cuts = [4.4, 10.4, 17.0, 24.5, 31.5, 37.5, 43.5, 50.5]
for c in cuts: add(whoosh(), c - 0.45, 0.35)
for c in (0.02, 5.6, 19.1, 31.8, 37.6, 50.6): add(boom(), c, 0.65)
for j in range(24): add(tick(), 4.5 + j * 0.045, 0.25)
for j in range(20): add(tick(), 24.8 + j * 0.045, 0.25)
for j, f in enumerate((660, 784, 523, 523)): add(chime(f), 10.8 + j * 0.8, 0.22)
for j in range(4): add(blip(500 + 120 * j, 0.12), 17.3 + j * 0.6, 0.3)
for j in range(3): add(blip(330, 0.15), 31.7 + j * 0.4, 0.35)
for j, f in enumerate((784, 988, 1175, 1319)): add(chime(f), 44.1 + j * 0.6, 0.2)
for j in range(3): add(blip(1200 + 200 * j), 51.5 + j * 0.2, 0.22)
n = int(1.2 * SR); x = hp(rng.standard_normal(n), 1500) * np.linspace(0, 1, n) ** 2
add(x, 49.3, 0.18)
# final chord
n = int(3.6 * SR); s = np.zeros(n)
for m in (57, 64, 69, 72, 76):
    s += np.sin(2 * np.pi * note(m) * np.arange(n) / SR)
add(s * env(n, 0.05, 2.5) / 5, 50.6, 0.35)

mix = np.stack([L, R], 1)
mix = np.tanh(mix * 1.2)
mix /= np.max(np.abs(mix)) / 0.89
fade = int(2.5 * SR); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
wavfile.write('music2.wav', SR, (mix * 32767).astype(np.int16))
print('ok', mix.shape[0] / SR)
