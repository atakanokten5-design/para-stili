# muzik.py : Şafak Sayar, Patates. Mutfak marşı (sentez): zıplayan bas, tahta blok, kısa pizzicato, Fa majör. Kazan açılınca susar; gece piyanosu hem başta hem sonda, film başa bağlanır.
import numpy as np
def build(L, cfg):
    N, SR, put, hz, DUR, C = L.N, L.SR, L.put, L.hz, L.DUR, cfg["cekim"]; m = np.zeros(N); beat = 60 / 118; bar = beat * 4
    prog = [(['F2', 'A2', 'C3'], 'F1'), (['D2', 'F2', 'A2'], 'D1'), (['A#1', 'D2', 'F2'], 'A#0'), (['C2', 'E2', 'G2'], 'C1')]; mel = ['C5', 'A4', None, 'F4', 'A4', None, 'C5', None, 'D5', None, 'A#4', 'G4', None, 'E4', 'G4', None]
    def nese(t0, t1, amp, i0=0, hizli=1):
        t, i = t0, i0; b = beat / hizli
        while t < t1 - .05:
            ch, root = prog[i % 4]
            for k in range(4):
                tt = t + k * b
                if tt >= t1: break
                if k % 2 == 0: put(m, tt, L.pluck(hz(root) * 2 * (1 if k == 0 else 1.5), .42, .3, .34 * amp))
                else: [put(m, tt, L.pluck(hz(n) * 2, .22, .55, .09 * amp)) for n in ch]
                if tt + b / 2 < t1: put(m, tt + b / 2, L.woodblock(1400 if k % 2 else 1100, .07 * amp))
            for k, n in enumerate(mel[(i % 2) * 8:(i % 2) * 8 + 8]):
                tt = t + k * b / 2
                if n and i % 4 != 0 and tt < t1 - .1: put(m, tt, L.pluck(hz(n), .32, .75, .11 * amp))
            t += b * 4; i += 1
    def piyano(t0, t1, k0=1):
        t, i = t0, 0
        while t < t1 - .1:
            ch, root = prog[(i * 3 + k0) % 4]; put(m, t, L.piano(hz(root) * 2, 2.2, .45))
            for k, n in enumerate(ch + [ch[1]]):
                if t + k * beat < t1 - .1: put(m, t + k * beat, L.piano(hz(n) * 4, 1.6, .34))
            t += bar; i += 1
    piyano(0, C["soru1"]); put(m, C["soru1"], L.sweep(520, 180, .45, 1.2) * L.env(int(.45 * SR), .02, .28) * .07)
    nese(C["soru1"] + .1, C["dort"], .9, 1); nese(C["dort"], C["kapak"], 1.05, 1, 1.12)     # Murat işe girince tempo artar
    for k in range(9): put(m, C["kapak"] + .1 + k * .17, L.pluck(hz('C3') * 2 ** (k / 12), .2, .6, .10 + .008 * k))     # kapak kalkarken yarım ses yarım ses
    nese(C["nerede"] + .1, C["bak1"], .6, 2)
    for k in range(20):
        if C["bak1"] + k * beat * .5 < C["bura"]: put(m, C["bak1"] + k * beat * .5, L.woodblock(980 if k % 2 else 1250, .09))
    nese(C["bura"], C["sok"], .8, 1); piyano(C["uyku"], DUR - .02, 1); return m * 1.7
