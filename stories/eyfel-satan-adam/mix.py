"""Level lock: music at 50 % (-6 dB) of the voice's gated RMS, SFX at 50 % with peaks capped at 0.7x the voice peak.
One linear gain + a peak limiter on the whole mix. usage: python3 mix.py voice.mp3 music.wav sfx.wav"""
import sys, subprocess, wave, numpy as np
SR = 48000
def load(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()
def grms(x, win=0.4, gate=-45):
    n = int(win * SR); k = len(x) // n
    if k == 0: return float(np.sqrt(np.mean(x ** 2)) + 1e-12)
    b = x[: k * n].reshape(k, n); r = np.sqrt(np.mean(b ** 2, 1)) + 1e-12
    keep = r[20 * np.log10(r) > gate]
    return float(np.sqrt(np.mean(keep ** 2))) if len(keep) else float(r.mean())
db = lambda x: 20 * np.log10(max(x, 1e-12))
v, m, s = (load(p) for p in sys.argv[1:4])
N = max(len(v), len(m), len(s)); pad = lambda x: np.pad(x, (0, N - len(x)))
v, m, s = pad(v), pad(m), pad(s)
rv = grms(v); m *= (0.5 * rv) / grms(m)
s *= (0.5 * rv) / grms(s); cap = 0.7 * np.abs(v).max()
if np.abs(s).max() > cap: s *= cap / np.abs(s).max()
print(f"voice {db(rv):.1f} dBFS | music {db(grms(m)) - db(rv):+.1f} dB vs voice | sfx {db(grms(s)) - db(rv):+.1f} dB vs voice (peak {db(np.abs(s).max()) - db(np.abs(v).max()):+.1f} dB vs voice peak)")
mix = v + m + s
g = 0.89 / max(1e-9, np.abs(mix).max()) if np.abs(mix).max() > 0.89 else 1.0
mix *= g
lim = 0.95; over = np.abs(mix) > lim; mix[over] = np.sign(mix[over]) * (lim + (1 - lim) * np.tanh((np.abs(mix[over]) - lim) / (1 - lim)))
fade = int(0.04 * SR); mix[-fade:] *= np.linspace(1, 0, fade)
with wave.open("mix_raw.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
print("mix_raw.wav", N / SR, "s")
