# muzik.py : 1518 dans salgını. Sentez: davul ve zurna havası (re mixolidyen), vuruş 8 kare = 112,5 bpm, dansla aynı.
# Gecede ve yasakta susar, mecliste lavta, dağ yolunda yavaşlar, sonda açılıştaki ezgiye bağlanır.
import numpy as np
def build(L, cfg):
    N, SR, put, hz, DUR, C = L.N, L.SR, L.put, L.hz, L.DUR, cfg["cekim"]; m = np.zeros(N); b = 8 / 30
    def zurna(f, dur, amp):        # kamışlı, parlak; hafif titreşim
        n = int(dur * SR); t = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + .006 * np.sin(2 * np.pi * 5.6 * t) * np.minimum(1, t / .15))) / SR
        x = sum(np.sin(k * ph) * a for k, a in ((1, .5), (2, .8), (3, .55), (4, .3), (5, .2), (6, .1))); return L.band(x, 250, 3200) * np.minimum(1, np.minimum(t / .018, (dur - t) / .05)).clip(0, 1) * amp
    A = ['D5', 'E5', 'F#5', 'D5', 'G5', 'F#5', 'E5', 'F#5', 'D5', 'E5', 'F#5', 'A5', 'G5', 'E5', 'D5', None]; B = ['A5', 'A5', 'G5', 'F#5', 'G5', 'E5', 'C5', 'E5', 'F#5', 'G5', 'E5', 'F#5', 'D5', 'D5', 'D5', None]
    def halay(t0, t1, amp=1., ezgi=True, i0=0):
        i = i0; t = t0
        while t < t1 - .04:
            k = i % 4; put(m, t, L.kick((.36 if k == 0 else .24) * amp) if k % 2 == 0 else L.woodblock(620, .07 * amp)); put(m, t, L.pluck(hz('D3' if k < 2 else 'A2'), .3, .3, .16 * amp)) if k % 2 == 0 else None
            if t + b / 2 < t1: put(m, t + b / 2, L.woodblock(980, .035 * amp))
            n = (A if (i // 16) % 2 == 0 else B)[i % 16]
            if ezgi and n: put(m, t, zurna(hz(n), min(b * .92, t1 - t), .042 * amp))
            t += b; i += 1
    def lavta(t0, t1, notalar, adim, amp=.15):
        t, i = t0, 0
        while t < t1 - .05:
            n = notalar[i % len(notalar)]
            if n: put(m, t, L.pluck(hz(n), min(1.1, t1 - t + .3), .55, amp))
            t += adim; i += 1
    halay(0, C["yil"], 1.); lavta(C["yil"], C["kadin2"] + .3, ['D4', 'A4', 'F#4', 'A4', 'G4', 'B4', 'E4', 'A4'], b, .16); halay(C["kadin2"] + .55, C["gece"], .85)
    lavta(C["gece"], C["katil1"], ['D4', None, 'F4', None, 'A4', None], b, .17); halay(C["katil1"], C["meclis1"], 1., True, 16)
    lavta(C["meclis1"], C["sahne1"], ['D3', 'A3', 'D4', 'F4', 'C4', 'G3', 'A3', 'E4'], b, .16); halay(C["sahne1"], C["sahne2"], .6, False); halay(C["sahne2"], C["yasak1"], 1.05, True, 0)
    put(m, C["yasak1"] + .1, L.bell(hz('D3'), 1.6, .5)); lavta(C["yasak1"] + .9, C["araba1"], ['A3', None, 'G3', None, 'F3', None, 'E3', None], b, .17)
    lavta(C["araba1"], C["sebep"], ['D3', 'A3', 'D4', 'A3', 'C3', 'G3', 'E4', 'G3', 'G3', 'D4', 'B3', 'D4', 'D3', 'A3', 'F#4', 'A3'], b, .17); lavta(C["sebep"], C["dongu"], ['D4', 'A4', 'C4', 'G4', 'A3', 'E4', 'A4', None], b, .15); halay(C["dongu"], DUR, .8, True, 12); return m * 1.55
