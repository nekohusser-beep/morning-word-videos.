"""Divide Trap Short: voice bus + procedural bed (drone, heartbeat, hits, riser, dawn pad, bells). Adapted from trend-hell3days audio.py."""
import numpy as np, soundfile as sf, math
from scipy import signal
from common import START, AL, ORDER, wt, lend, LEAD, TOTAL

SR = 48000; END = TOTAL + 0.10; N = int(SR * END)
rng = np.random.default_rng(3)
tTRI = wt('v2', 3) + LEAD            # "broken"


def T(n): return np.arange(n) / SR


def lp(x, fc, o=2):
    b, a = signal.butter(o, fc / (SR / 2), 'low'); return signal.lfilter(b, a, x)


def hp(x, fc, o=2):
    b, a = signal.butter(o, fc / (SR / 2), 'high'); return signal.lfilter(b, a, x)


def put(bus, x, t0, g=1.0):
    i = int(t0 * SR)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(bus) - i)
    if n > 0: bus[i:i + n] += x[:n] * g


def fade(x, a=0.01, r=0.05):
    na, nr = int(a * SR), int(r * SR); y = x.copy()
    if na: y[:na] *= np.linspace(0, 1, na)
    if nr: y[-nr:] *= np.linspace(1, 0, nr)
    return y


def ramp(n, t0, t1, a=0.0, b=1.0):
    tt = T(n); return np.clip((tt - t0) / max(t1 - t0, 1e-6), 0, 1) * (b - a) + a


# ---------------- voice (one batch, same settings; 24k -> 48k) ----------------
vo = np.zeros(N)
for k in ORDER:
    a, sr = sf.read(f'vo/{k}.wav', dtype='float32')
    a = signal.resample_poly(a, 2, 1)
    put(vo, fade(a.astype(np.float64), 0.004, 0.02), START[k])
vo = hp(vo, 80)
# presence lift so the voice cuts through (wide bell around 3 kHz, +2.5 dB)
bb, aa = signal.iirpeak(3000 / (SR / 2), 1.2); vo = vo + 0.33 * signal.lfilter(bb, aa, vo)
vo *= 0.89 / np.max(np.abs(vo))
room = lp(rng.normal(0, 1, N), 900) * 0.0011                      # low room tone, never dead digital silence
venv = lp(np.abs(vo), 7, 1); venv = np.clip(venv / 0.22, 0, 1)
duck = 1 - 0.72 * venv

# ---------------- act I: drone + tension strings ----------------
def saw(f, n, harm=9):
    t = T(n); x = np.zeros(n)
    for h in range(1, harm + 1): x += np.sin(2 * np.pi * f * h * t + rng.uniform(0, 6.28)) / h
    return x


t = T(N)
drone = lp(saw(55.0, N) + saw(55.35, N) + 0.7 * saw(82.41, N) + 0.6 * saw(82.0, N) + 0.5 * saw(110.3, N), 420, 2)
drone *= (0.75 + 0.25 * np.sin(2 * np.pi * 0.07 * t)) / np.max(np.abs(drone))
# tense string cluster above 220 Hz (minor second rub), tremolo
strs = sum(lp(saw(f, N, 6), 2200, 2) * g for f, g in [(220.0, 1.0), (233.08, 0.8), (329.63, 0.55), (440.0, 0.35)])
strs *= (0.62 + 0.38 * np.sin(2 * np.pi * 5.6 * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.13 * t + 1.0)); strs /= np.max(np.abs(strs))
eerie = (np.sin(2 * np.pi * 880 * t) + np.sin(2 * np.pi * 932.33 * t) + 0.6 * np.sin(2 * np.pi * 1318.5 * t)) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.19 * t))
denv = np.ones(N) * ramp(N, 0.0, 0.25)
denv *= 1 - ramp(N, tTRI - 0.5, tTRI + 1.0)                       # gives way to the major pad
a0, a1 = int(START['v1'] * SR), int(START['s8'] * SR)
denv[a0:a1] *= 0.50                                               # verse + "the one beside you": it opens up
denv = lp(denv, 6, 1)
senv = denv * (0.35 + 0.65 * ramp(N, START['s2'], START['s4']))    # strings climb into the trap
L = np.zeros(N); R = np.zeros(N)
put(L, drone * denv, 0, 0.24); put(R, np.roll(drone, 331) * denv, 0, 0.24)
put(L, strs * senv, 0, 0.075); put(R, np.roll(strs, 577) * senv, 0, 0.075)
put(L, eerie * denv, 0, 0.012); put(R, np.roll(eerie, 977) * denv, 0, 0.012)


def boom(amp=1.0, dur=0.9, f0=95, f1=34):
    n = int(dur * SR); tt = T(n); f = f1 + (f0 - f1) * np.exp(-tt * 9)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 4.2)
    c = lp(rng.normal(0, 1, n), 1800) * np.exp(-tt * 38) * 0.6
    return fade((x + c) * amp, 0.002, 0.08)


def thump(amp):
    n = int(0.3 * SR); tt = T(n); f = 38 + 22 * np.exp(-tt * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 15) * amp


def whoosh(dur=0.45, amp=1.0):
    n = int(dur * SR); tt = T(n) / dur
    x = lp(hp(rng.normal(0, 1, n), 500), 5200) * np.sin(np.pi * tt) ** 2 * (0.3 + 0.7 * tt)
    return x * amp


hits = np.zeros(N)
HITS = [(0.02, 0.80), (wt('hook', 5) + LEAD, 1.00), (wt('s1', 0) + LEAD, 0.55), (wt('s3', 2) + LEAD, 0.90),
        (wt('s4', 4) + LEAD, 0.70), (wt('s4', 5) + LEAD, 1.20),
        (wt('s6', 6) + LEAD, 0.60), (wt('s6', 8) + LEAD, 0.60), (wt('s6', 11) + LEAD, 0.75), (tTRI, 1.15)]
for t0, a in HITS: put(hits, boom(a), t0)
# heartbeat: lub-dub under the well, stops dead on the title, comes back under the enemy lines, dies at the verse
tb = START['s1'] + 0.1
while tb < START['v1'] - 0.3:
    a = 0.50 if tb < START['s4'] - 0.2 else (0.0 if tb < START['s5'] else 0.42)
    if a > 0.01:
        put(hits, thump(a), tb); put(hits, thump(a * 0.6), tb + 0.23)
    tb += 0.80 if tb < START['s4'] else 0.72
L += hits * 0.50; R += hits * 0.50
sw = np.zeros(N)
for t0 in [START['s1'] - 0.30, START['s3'] - 0.28, START['s4'] - 0.32, START['s5'] - 0.25, wt('s6', 5) - 0.20, wt('s6', 7) - 0.22, wt('s6', 9) - 0.22, START['v1'] - 0.3]:
    put(sw, whoosh(), t0)
L += sw * 0.085; R += np.roll(sw, 157) * 0.085

# ---------------- riser into the turn ("look up" -> "the snare is broken") ----------------
r0 = START['s8'] - 0.05
nr = int((tTRI - r0) * SR); tr = T(nr)
noise = lp(rng.normal(0, 1, nr), 3500, 2) * (tr / tr[-1]) ** 2.2
sweep = np.sin(2 * np.pi * np.cumsum(180 + 900 * (tr / tr[-1]) ** 2) / SR) * (tr / tr[-1]) ** 2.5
riser = fade(noise * 0.35 + sweep * 0.30, 0.2, 0.01)
put(L, riser, r0, 0.24); put(R, np.roll(riser, 211), r0, 0.24)

# ---------------- major pad (the way out) ----------------
def pad_note(f, n, det=0.0):
    tt = T(n); x = np.zeros(n)
    for h, a in [(1, 1.0), (2, 0.5), (3, 0.25), (4, 0.12)]:
        x += a * np.sin(2 * np.pi * f * h * (1 + det) * tt + rng.uniform(0, 6.28))
    return x


notes = [110.0, 164.81, 220.0, 277.18, 329.63, 440.0]
padL = sum(pad_note(f, N, 0.0006) * g for f, g in zip(notes, [1.0, 0.8, 0.7, 0.45, 0.45, 0.25]))
padR = sum(pad_note(f, N, -0.0006) * g for f, g in zip(notes, [1.0, 0.8, 0.7, 0.45, 0.45, 0.25]))
padL = lp(padL, 1400, 2); padR = lp(padR, 1400, 2)
pm = max(np.max(np.abs(padL)), np.max(np.abs(padR))); padL /= pm; padR /= pm
# a soft hint of the pad under verse 1, full from the turn
penv = 0.22 * (ramp(N, START['v1'], START['v1'] + 1.2) - ramp(N, START['s8'] - 0.4, START['s8'] + 0.3))
penv = penv + ramp(N, tTRI - 0.4, tTRI + 1.8) * (0.9 + 0.1 * np.sin(2 * np.pi * 0.11 * t))
penv *= 1 - ramp(N, END - 1.5, END - 0.05)
L += padL * penv * 0.29; R += padR * penv * 0.29
sh = (np.sin(2 * np.pi * 1760 * t) + 0.7 * np.sin(2 * np.pi * 2217.5 * t) + 0.5 * np.sin(2 * np.pi * 2637 * t)) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.23 * t + 1.0))
shenv = ramp(N, tTRI, tTRI + 2.5) * (1 - ramp(N, END - 1.5, END - 0.05))
L += sh * shenv * 0.012; R += np.roll(sh, 1301) * shenv * 0.012


def bell(f, dur=2.6):
    n = int(dur * SR); tt = T(n)
    return (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(2 * np.pi * f * 2.01 * tt)) * np.exp(-tt * 1.8)


for t0, f, g in [(wt('v2', 7) + LEAD, 880.0, 0.10), (wt('pr', 14) + LEAD, 659.26, 0.10), (wt('cta', 1) + LEAD, 880.0, 0.12)]:
    b = bell(f); put(L, b, t0, g); put(R, b, t0 + 0.012, g)

# ---------------- mix ----------------
mwin = np.ones(N)
for w0, w1 in [(START['v1'] - 0.2, START['s7']), (START['pr'] - 0.2, START['cta'])]:
    mwin *= 1 - 0.40 * (ramp(N, w0, w0 + 0.5) - ramp(N, w1 - 0.1, w1 + 0.5))
bedL = L * duck * mwin; bedR = R * duck * mwin
fo = 1 - ramp(N, END - 0.5, END - 0.02)
mixL = (vo + room + bedL * 0.95) * fo; mixR = (vo + np.roll(room, 4001) + bedR * 0.95) * fo
pk = max(np.max(np.abs(mixL)), np.max(np.abs(mixR)))
out = np.stack([mixL, mixR], 1) * (0.93 / pk)
sf.write('mix.wav', out.astype(np.float32), SR)
sf.write('voice_only.wav', (vo * (0.93 / pk)).astype(np.float32), SR)
print('mix', round(len(out) / SR, 2), 's', 'tTRI', round(tTRI, 2))
