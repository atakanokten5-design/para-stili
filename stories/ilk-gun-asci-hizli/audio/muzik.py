# muzik.py : İlk Gün / Aşçı (hızlı kurgu) için hafif komik fon müziği (sentez; Veresiye Defteri'nin müziğiyle aynı tarz).
# F majör, 116 bpm: zıplayan bas, tahta blok, pizzicato ezgi. Açıklama bölümünde (43-57 sn) daha yumuşak,
# finalde (62 sn'den) biraz daha dolu; patronun fişinde kısa bir duraklama ve "sönen" vuruş, sonda döngü: son iki ölçü filmin başına dikişsiz bağlanır.
import numpy as np

def build(L, cfg):
    N, SR, put, hz = L.N, L.SR, L.put, L.hz
    m = np.zeros(N); DUR = L.DUR
    bpm = 116; beat = 60 / bpm; bar = beat * 4
    prog = [(['F2', 'A2', 'C3'], 'F1'), (['D2', 'F2', 'A2'], 'D1'), (['A#1', 'D2', 'F2'], 'A#0'), (['C2', 'E2', 'G2'], 'C1')]
    mel = ['A4', None, 'C5', 'A4', 'G4', None, 'F4', None, 'D4', 'F4', None, 'G4', 'A4', None, 'G4', None]
    def section(t0, t1, amp, melody=True, i0=0):
        t = t0; i = i0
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
    # hızlı kurgu (ilk-gun-asci-hizli, 55.1 sn): merak kesiti 0-3.15, hikâye 3.15-25.6, açıklama 25.6-38.7,
    # kız ve tabağın dönüşü 38.7-47.9, patronun fişi 47.9'da duraklama, final 51.05'ten.
    section(0.0, 3.15, .8, melody=False)              # merak kesiti: sade
    put(m, 3.1, L.sweep(300, 900, .35, 1.2) * L.env(int(.35 * SR), .02, .2) * .06)   # "1 SAAT ÖNCE" geçişi
    section(3.15, 25.6, 1.0)
    section(25.6, 38.7, .6, melody=False)             # açıklama: sade, alçak
    section(38.7, 47.9, 1.1)                          # kız gülümser, tabak geri gelir
    put(m, 47.95, L.sweep(520, 180, .9, 1.2) * L.env(int(.9 * SR), .02, .4) * .08)
    section(51.05, DUR, .8, melody=False)             # "yarın senin de ilk günün"
    return m * 1.7
