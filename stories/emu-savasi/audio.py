"""Music bed + SFX stems for "Emu Savaşı" (1425 frames, loops). Writes music.wav and sfx.wav; mix.py sets the levels."""
import numpy as np, subprocess, wave

SR = 48000
DUR = 1425 / 30
N = int(DUR * SR)
rng = np.random.default_rng(7)
t_all = np.arange(N) / SR

def load_voice():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "voice.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    v = np.frombuffer(raw, np.float32).copy()
    out = np.zeros(N, np.float32); out[:min(N, len(v))] = v[:N]; return out

def env(n, a=0.005, r=0.2, sus=None):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / r)
    return e

def lp(x, k):  # one-pole low-pass, k in (0,1)
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)): acc += k * (x[i] - acc); y[i] = acc
    return y

def lp_fast(x, cutoff):
    # FFT brick-ish low-pass (fast, fine for beds)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cutoff) ** 4); return np.fft.irfft(X, len(x)).astype(np.float32)

def hp_fast(x, cutoff):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 - 1 / (1 + (f / cutoff) ** 4); return np.fft.irfft(X, len(x)).astype(np.float32)

def place(buf, sig, t0, gain=1.0):
    i = int(t0 * SR); j = min(N, i + len(sig))
    if i < N and j > i: buf[i:j] += sig[: j - i] * gain

midi = lambda m: 440 * 2 ** ((m - 69) / 12)

# ---------------- music: a bouncy comic march in 2/4 (our own) ----------------
music = np.zeros(N, np.float32)
BPM = 132; beat = 60 / BPM
prog = [(55, [59, 62, 67]), (50, [54, 57, 62]), (55, [59, 62, 67]), (48, [52, 55, 60]), (55, [59, 62, 67]), (50, [54, 57, 62]), (52, [55, 59, 64]), (50, [54, 57, 62])]
mel = [79, 74, 71, 74, 78, 74, 69, 74, 79, 83, 81, 79, 76, 72, 76, 79, 79, 74, 71, 74, 76, 78, 79, 74]
def accordion(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for det in (1.0, 1.004):
        ph = 2 * np.pi * f * det * t
        s += sum(np.sin((k + 1) * ph) * (0.75 ** k) for k in range(7))
    s *= (1 + 0.18 * np.sin(2 * np.pi * 6 * t)); a = np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.06).clip(0)
    return lp_fast((s * a).astype(np.float32), 3200) * 0.25
def oom(f):
    n = int(0.3 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + 0.3 * np.sin(4 * np.pi * f * t) * np.exp(-t * 12)).astype(np.float32)
SECTIONS = [(0.0, 23.55), (25.9, DUR)]   # a beat of silence when the gun jams
for s0, s1 in SECTIONS:
    tt = s0; bar = 0
    while tt < s1 - 0.05:
        root, ch = prog[bar % len(prog)]
        place(music, oom(midi(root - 12)), tt, 0.5)
        place(music, oom(midi(root - 5)), tt + beat, 0.35)
        for b in (0.5, 1.5):
            if tt + b * beat < s1: place(music, accordion(midi(ch[1]), beat * 0.35) + accordion(midi(ch[2]), beat * 0.35), tt + b * beat, 0.14)
        for b in range(2):
            if tt + b * beat < s1: place(music, accordion(midi(mel[(bar * 2 + b) % len(mel)]), beat * 0.7), tt + b * beat, 0.28)
        bar += 1; tt += beat * 2
    i1 = min(N, int(s1 * SR)); i0 = max(0, i1 - int(0.2 * SR)); music[i0:i1] *= np.linspace(1, 0, i1 - i0)
music[int(23.55 * SR):int(25.9 * SR)] = 0
# loop seam: short fades so the end flows into the start
k = int(0.08 * SR); music[:k] *= np.linspace(0, 1, k); music[-k:] *= np.linspace(1, 0, k)
# ---------------- sfx ----------------
sfx = np.zeros(N, np.float32)
def noise(d): return rng.standard_normal(int(d * SR)).astype(np.float32)
def thunk(f0=90, d=0.3):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f0 * t * (1 + 0.6 * np.exp(-t * 40))) * np.exp(-t * 14) + lp_fast(noise(d), 1200) * np.exp(-t * 30) * 0.5).astype(np.float32)
def rumble(d):
    n = int(d * SR); t = np.arange(n) / SR
    s = lp_fast(noise(d), 160) * 3 * np.minimum(1, t / 0.15) * np.exp(-t / (d * 0.45))
    return s.astype(np.float32)
def crash(d=1.2):
    n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n, np.float32)
    for k in range(14):
        tk = rng.uniform(0, d * 0.6); i = int(tk * SR); g = thunk(rng.uniform(60, 160), 0.35) * rng.uniform(0.3, 0.9)
        s[i:i + len(g)] += g[: n - i]
    s += lp_fast(noise(d), 2500) * np.exp(-t * 3) * 0.25
    return s
def cuckoo():
    out = []
    for f, d in [(740, 0.16), (587, 0.24)]:
        n = int(d * SR); t = np.arange(n) / SR
        out.append(np.sin(2 * np.pi * f * t) * np.minimum(1, t / 0.01) * np.exp(-t * 6)); out.append(np.zeros(int(0.06 * SR)))
    return np.concatenate(out).astype(np.float32)
def scrape(d=0.8):
    n = int(d * SR); t = np.arange(n) / SR
    s = noise(d) * (0.5 + 0.5 * np.sin(2 * np.pi * 13 * t)) * np.sin(np.pi * t / d)
    s = hp_fast(lp_fast(s, 5000), 1500)
    ring = np.sin(2 * np.pi * 1870 * t) * np.exp(-t * 3) * 0.2
    return (s * 0.6 + ring).astype(np.float32)
def ting():
    n = int(1.2 * SR); t = np.arange(n) / SR
    return (sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, k in [(2093, 4), (3136, 6), (4186, 8)]) * 0.3).astype(np.float32)
def brass(fs, dur):
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for f in fs:
        ph = 2 * np.pi * f * t + 0.003 * np.sin(2 * np.pi * 5 * t)
        s += sum(np.sin((k + 1) * ph) / (k + 1) ** 1.3 for k in range(8))
    a = np.minimum(1, t / 0.08) * np.minimum(1, (dur - t) / 0.15).clip(0)
    return lp_fast((s * a).astype(np.float32), 1800) / len(fs)
def sting():
    n = int(2.0 * SR); t = np.arange(n) / SR
    low = np.sin(2 * np.pi * 41 * t) * np.exp(-t * 1.5) * 1.2
    hit = lp_fast(noise(2.0), 900) * np.exp(-t * 6) * 0.8
    stab = brass([midi(45), midi(48), midi(51)], 1.4); s = low + hit; s[: len(stab)] += stab * 2.2 * np.exp(-np.arange(len(stab)) / SR * 2)
    return s.astype(np.float32)
def creak(d=0.6, f0=140):
    n = int(d * SR); t = np.arange(n) / SR
    rate = f0 * (1 + 0.35 * np.sin(2 * np.pi * 1.3 * t / d))
    ph = np.cumsum(rate) / SR; pulses = (np.mod(ph, 1) < 0.08).astype(np.float32)
    s = lp_fast(pulses * (0.6 + 0.4 * rng.random(n).astype(np.float32)), 2200) * np.sin(np.pi * t / d)
    return hp_fast(s, 200) * 2.5
def snap():
    d = 0.5; n = int(d * SR); t = np.arange(n) / SR
    return (hp_fast(noise(d), 800) * np.exp(-t * 18) * 1.4 + np.pad(thunk(120, 0.4), (0, n - int(0.4 * SR))) * 0.6).astype(np.float32)
def splash(d=1.0):
    n = int(d * SR); t = np.arange(n) / SR
    s = lp_fast(noise(d), 4000) * (np.exp(-t * 4) * np.minimum(1, t / 0.01)) + lp_fast(noise(d), 400) * np.exp(-t * 7) * 1.5
    return s.astype(np.float32)
def whoosh(d=0.5):
    n = int(d * SR); t = np.arange(n) / SR
    return (lp_fast(noise(d), 1500) * np.sin(np.pi * t / d) ** 2 * 0.6).astype(np.float32)
def snore(d=1.1):
    n = int(d * SR); t = np.arange(n) / SR
    buzz = (np.mod(np.cumsum(60 + 25 * np.sin(np.pi * t / d)) / SR, 1) < 0.3).astype(np.float32)
    return (lp_fast(buzz * 0.5 + noise(d) * 0.15, 700) * np.sin(np.pi * t / d) ** 2).astype(np.float32)
def leaves(d):
    n = int(d * SR); t = np.arange(n) / SR
    return (hp_fast(lp_fast(noise(d), 6000), 2500) * (0.3 + 0.3 * np.sin(2 * np.pi * 0.7 * t) ** 2) * np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.4)).astype(np.float32)
def water(d):
    n = int(d * SR); t = np.arange(n) / SR
    return (lp_fast(noise(d), 900) * 0.5 + hp_fast(lp_fast(noise(d), 3000), 1200) * 0.15 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.4 * t))).astype(np.float32)

def clink():
    n = int(0.9 * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for k, t0 in enumerate([0, 0.06, 0.13]):
        i = int(t0 * SR); tt = t[: n - i]
        s[i:] += sum(np.sin(2 * np.pi * f * tt) * np.exp(-tt * d) for f, d in [(2637 + k * 90, 9), (3951 + k * 60, 12), (5274, 16)]) * 0.3
    return s.astype(np.float32)
def pop():
    n = int(0.15 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * (600 + 900 * t / 0.15) * t) * np.exp(-t * 30)).astype(np.float32)
def shh(d=0.9):
    n = int(d * SR); t = np.arange(n) / SR
    return (hp_fast(lp_fast(noise(d), 7000), 2500) * np.sin(np.pi * t / d) ** 1.5 * 0.5).astype(np.float32)
def whistle(d=1.1):
    n = int(d * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t) for f in (587, 740, 880)) * np.minimum(1, t / 0.08) * np.minimum(1, (d - t) / 0.2) * (1 + 0.05 * np.sin(2 * np.pi * 7 * t))
    return (s * 0.25 + hp_fast(noise(d), 3000) * 0.05).astype(np.float32)
def chug(d):
    n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n, np.float32)
    rate = 2 + 3 * (t / d); ph = np.cumsum(rate) / SR; k = np.mod(ph, 1)
    return (lp_fast(noise(d), 1400) * np.exp(-k * 9) * 0.8).astype(np.float32)
def steps(d, rate=2.0, f0=900):
    n = int(d * SR); s = np.zeros(n, np.float32); k = 0
    while k / rate < d - 0.1:
        g = hp_fast(lp_fast(noise(0.09), f0 * 2), f0 / 3) * np.exp(-np.arange(int(0.09 * SR)) / SR * 50); place_local = int(k / rate * SR); s[place_local:place_local + len(g)] += g[: n - place_local]; k += 1
    return s
def bell():
    n = int(1.4 * SR); t = np.arange(n) / SR
    return (sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in [(1319, 3), (1976, 4), (2637, 6)]) * 0.3).astype(np.float32)
def gasp():
    d = 0.45; n = int(d * SR); t = np.arange(n) / SR
    return (hp_fast(lp_fast(noise(d), 3500), 600) * np.sin(np.pi * t / d) * np.exp(-t * 3) * 0.6).astype(np.float32)
def blush():
    n = int(0.9 * SR); t = np.arange(n) / SR; f = 300 + 500 * t / 0.9
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.9) * 0.4).astype(np.float32)
def night(d):
    n = int(d * SR); t = np.arange(n) / SR
    s = np.zeros(n, np.float32)
    for k in range(int(d * 3)):
        t0 = rng.uniform(0, d - 0.2); i = int(t0 * SR); m = int(0.05 * SR); tt = np.arange(m) / SR
        s[i:i + m] += (np.sin(2 * np.pi * 4200 * tt) * np.sin(np.pi * tt / 0.05) * 0.15)[: n - i]
    return s

F = lambda f: f / 30
gallop = lambda d: steps(d, 6.0, 500)
place(sfx, gallop(F(92)), 0, 0.35)                       # emus running past (hook)
place(sfx, gasp(), F(8), 0.5)
place(sfx, whoosh(0.5), F(90), 0.5)                      # cut to 1932
place(sfx, leaves(F(174 - 93)), F(93), 0.15)
place(sfx, whoosh(0.5), F(172), 0.5)
place(sfx, gallop(F(296 - 175)), F(175), 0.45)           # twenty thousand emus
place(sfx, snap(), F(296), 0.9); place(sfx, crash(0.9), F(298), 0.5)   # fence goes down
for fr in range(338, 376, 7): place(sfx, pop(), F(fr), 0.25)          # pecking wheat
place(sfx, whoosh(0.4), F(375), 0.45)
place(sfx, clink(), F(430), 0.4)                         # the letter
place(sfx, chug(F(545 - 471)), F(471), 0.6)              # army truck arrives
place(sfx, thunk(70, 0.4), F(545), 0.6)
place(sfx, whistle(1.0), F(552), 0.5)
place(sfx, leaves(F(705 - 593)), F(593), 0.3)            # ambush in the bush
place(sfx, water(F(705 - 593)), F(593), 0.2)
place(sfx, gallop(F(700 - 640)), F(640), 0.3)
for fr in (722, 726, 730): place(sfx, thunk(160, 0.12), F(fr), 0.7)   # a few shots...
place(sfx, clink(), F(736), 0.9); place(sfx, ting(), F(737), 0.5)    # ...and it jams
place(sfx, pop(), F(746), 0.6)
place(sfx, chug(F(935 - 772)), F(772), 0.55)             # truck chase
place(sfx, rumble(F(935 - 772)), F(772), 0.5)
for fr in range(790, 930, 11): place(sfx, thunk(150 + (fr % 3) * 30, 0.1), F(fr), 0.55)
place(sfx, gallop(F(935 - 772)), F(772), 0.3)
place(sfx, whoosh(0.6), F(936), 0.6)                     # they scatter
place(sfx, gallop(F(1027 - 936)), F(936), 0.4)
place(sfx, scrape(1.2), F(1040), 0.35)                   # the report
place(sfx, sting(), F(1081), 0.5)
place(sfx, chug(F(1255 - 1176)), F(1176), 0.35)          # retreat
place(sfx, blush(), F(1230), 0.4)
for fr in range(1262, 1326, 8): place(sfx, pop(), F(fr), 0.22)       # still eating
place(sfx, ting(), F(1292), 0.5)
place(sfx, whoosh(0.6), F(1326), 0.5)
place(sfx, gallop(F(1425 - 1340)), F(1340), 0.35)        # runs on into the opening

def save(name, x):
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(name, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
pk = lambda x: max(1e-9, float(np.abs(x).max()))
save("music.wav", music / pk(music) * 0.9); save("sfx.wav", sfx / pk(sfx) * 0.9)
print("ok", N / SR)
