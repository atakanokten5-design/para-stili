# muzik.py : İlk Gün / Aşçı için hafif komik fon müziği (sentez; Veresiye Defteri'nin müziğiyle aynı tarz).
# F majör, 116 bpm: zıplayan bas, tahta blok, pizzicato ezgi. Açıklama bölümünde (43-57 sn) daha yumuşak,
# finalde (62 sn'den) biraz daha dolu; patronun fişinde kısa bir duraklama ve "sönen" vuruş, kapanış kartında sakin bitiş.
import numpy as np

def build(L, cfg):
    N, SR, put, hz = L.N, L.SR, L.put, L.hz
    m = np.zeros(N); DUR = L.DUR
    bpm = 116; beat = 60 / bpm; bar = beat * 4
    prog = [(['F2', 'A2', 'C3'], 'F1'), (['D2', 'F2', 'A2'], 'D1'), (['A#1', 'D2', 'F2'], 'A#0'), (['C2', 'E2', 'G2'], 'C1')]
    mel = ['A4', None, 'C5', 'A4', 'G4', None, 'F4', None, 'D4', 'F4', None, 'G4', 'A4', None, 'G4', None]
    STOP = 66.4                     # patronun fişi: müzik bir an durur
    def section(t0, t1, amp, melody=True):
        t = t0; i = 0
        while t < t1 - .05:
            ch, root = prog[i % 4]
            for k in range(4):
                tt = t + k * beat
                if tt >= t1: break
                if k % 2 == 0: put(m, tt, L.pluck(hz(root) * 2 * (1 if k == 0 else 1.5), .45, .3, .34 * amp))
                else:
                    for n in ch: put(m, tt, L.pluck(hz(n) * 2, .25, .55, .09 * amp))
                put(m, tt + beat / 2, L.woodblock(1400 if k % 2 else 1100, .07 * amp))
            if melody and (i % 2 == 1 or i >= 4):
                for k, n in enumerate(mel[(i % 2) * 8:(i % 2) * 8 + 8]):
                    tt = t + k * beat / 2
                    if n and tt < t1 - .1: put(m, tt, L.pluck(hz(n), .35, .75, .11 * amp))
            t += bar; i += 1
    section(0.0, 43.25, 1.0)
    section(43.25, 57.05, .6, melody=False)          # açıklama: sade, alçak
    section(57.05, STOP, 1.1)                        # kız gülümser, tabak geri gelir
    put(m, STOP + .05, L.sweep(520, 180, .9, 1.2) * L.env(int(.9 * SR), .02, .4) * .08)
    section(70.15, 74.25, .7, melody=False)          # "yarın senin de ilk günün"
    put(m, 74.3, L.pluck(hz('C3'), .5, .3, .25)); put(m, 74.75, L.pluck(hz('F2'), 1.4, .3, .3))
    section(75.2, DUR, .45, melody=False)            # kapanış kartı, sakin
    tail = int(1.5 * SR); m[-tail:] *= np.linspace(1, 0, tail)
    return m * 1.7
