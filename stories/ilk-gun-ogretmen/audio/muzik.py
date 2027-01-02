# muzik.py : İlk Gün, Öğretmen. Neşeli okul müziği (sentez): zıplayan bas, tahta blok, kısa pizzicato. Açıklamada piyanoya iner.
import numpy as np
def build(L, cfg):
    N, SR, put, hz, DUR, C = L.N, L.SR, L.put, L.hz, L.DUR, cfg["cekim"]; m = np.zeros(N); beat = 60 / 122; bar = beat * 4
    prog = [(['G2', 'B2', 'D3'], 'G1'), (['E2', 'G2', 'B2'], 'E1'), (['C2', 'E2', 'G2'], 'C1'), (['D2', 'F#2', 'A2'], 'D1')]; mel = ['B4', None, 'D5', 'B4', 'A4', None, 'G4', None, 'E4', 'G4', None, 'A4', 'B4', 'A4', 'F#4', None]
    def neseli(t0, t1, amp, i0=0):
        t, i = t0, i0
        while t < t1 - .05:
            ch, root = prog[i % 4]
            for k in range(4):
                tt = t + k * beat
                if tt >= t1: break
                if k % 2 == 0: put(m, tt, L.pluck(hz(root) * 2 * (1 if k == 0 else 1.5), .42, .3, .34 * amp))
                else: [put(m, tt, L.pluck(hz(n) * 2, .22, .55, .09 * amp)) for n in ch]
                if tt + beat / 2 < t1: put(m, tt + beat / 2, L.woodblock(1400 if k % 2 else 1100, .07 * amp))
            for k, n in enumerate(mel[(i % 2) * 8:(i % 2) * 8 + 8]):
                tt = t + k * beat / 2
                if n and i % 4 != 0 and tt < t1 - .1: put(m, tt, L.pluck(hz(n), .32, .75, .11 * amp))
            t += bar; i += 1
    def piyano(t0, t1):
        t, i = t0, 0
        while t < t1 - .1:
            ch, root = prog[(i * 3 + 1) % 4]; put(m, t, L.piano(hz(root) * 2, 2.2, .45))
            for k, n in enumerate(ch + [ch[1]]):
                if t + k * beat < t1 - .1: put(m, t + k * beat, L.piano(hz(n) * 4, 1.6, .34))
            t += bar; i += 1
    neseli(0, C["dis1"], 1.); put(m, C["dis1"], L.sweep(520, 180, .45, 1.2) * L.env(int(.45 * SR), .02, .28) * .08); neseli(C["dis1"] + .25, C["gece1"], 1., 1); piyano(C["gece1"], C["sinav1"]); neseli(C["sinav1"], C["sabir"], .8, 1)
    piyano(C["ozet1"], C["calismis"]); neseli(C["calismis"], C["muf1"], 1., 1)
    for k in range(18): put(m, C["muf1"] + .1 + k * .27, L.pluck(hz('D3') * 2 ** (k / 12), .2, .6, .09 + .005 * k))     # müfettiş: gerilim, yarım ses yarım ses çıkar
    put(m, C["dustu"] + 1.5, L.bell(hz('G3'), 1.2, .5)); neseli(C["son1"] + .1, DUR - .02, .9, 2); return m * 1.7
