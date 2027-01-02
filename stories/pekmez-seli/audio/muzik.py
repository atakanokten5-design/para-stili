# muzik.py : Boston 1919. Sentez: salon piyanosu (ragtime, 112,5 bpm, vuruş 8 kare x 2), patlamada kesilir; kayıplarda yalnız yavaş piyano, mahkemede merak, sonda açılışa bağlanır.
import numpy as np
def build(L, cfg):
    N, SR, put, hz, DUR, C = L.N, L.SR, L.put, L.hz, L.DUR, cfg["cekim"]; m = np.zeros(N); b = 16 / 30
    ak = [('C2', ['E3', 'G3', 'C4']), ('G1', ['F3', 'G3', 'B3']), ('A1', ['E3', 'A3', 'C4']), ('D2', ['F#3', 'A3', 'C4']), ('G1', ['F3', 'B3', 'D4']), ('C2', ['E3', 'G3', 'C4'])]
    ez = ['E5', 'G5', None, 'E5', 'C5', None, 'D5', 'E5', 'D5', 'B4', None, 'D5', 'G4', None, 'A4', 'B4', 'C5', 'E5', None, 'A5', 'G5', None, 'E5', 'C5', 'D5', 'F#5', None, 'A5', 'D5', None, 'C5', 'B4', 'D5', 'F5', None, 'D5', 'B4', None, 'G4', 'B4', 'C5', None, 'E5', 'G5', 'C6', None, None, None]
    def rag(t0, t1, amp=1., i0=0, ezgi=True):      # ölçü başına 2 vuruş; ezgi onaltılık, senkoplu
        t, i = t0, i0
        while t < t1 - .05:
            bas, kol = ak[(i // 2) % 6]; put(m, t, L.piano(hz(bas) * (1 if i % 2 == 0 else 1.5), .6, .34 * amp))
            if t + b / 2 < t1: [put(m, t + b / 2, L.piano(hz(n), .35, .13 * amp)) for n in kol]
            if ezgi:
                for k in range(4):
                    n = ez[(i * 4 + k) % 48]; tt = t + k * b / 4
                    if n and tt < t1 - .05: put(m, tt, L.piano(hz(n), .55, .2 * amp))
            t += b; i += 1
    def agir(t0, t1, N_, adim, amp=.3):
        t, i = t0, 0
        while t < t1 - .1: [put(m, t, L.piano(hz(n), 2.6, amp * (1 if k == 0 else .6))) for k, n in enumerate(N_[i % len(N_)])]; t += adim; i += 1
    rag(0, C["ocak"] + 1.5, .95); put(m, C["patla"] + .05, L.pad([hz('D2'), hz('Ab2'), hz('D3')], .9, .16, 700, att=.3, rel=.1))
    for k in range(20):       # dalga: tırmanan alçak tremolo
        tt = C["dalga1"] + k * .27
        if tt < C["saygi1"] - .3: put(m, tt, L.piano(hz(['D2', 'Eb2', 'E2', 'F2', 'F#2', 'G2', 'G#2', 'A2'][min(7, k // 3)]), .5, .3 + .012 * k)); put(m, tt + .135, L.piano(hz('A1'), .4, .22))
    agir(C["saygi1"] + .05, C["sirket"], [['A2', 'E3', 'C4'], ['F2', 'C3', 'A3']], 1.7, .34)
    rag(C["sirket"] + .1, C["dava1"], .6, 4, False); agir(C["dava1"], C["tazminat"], [['D3', 'A3'], ['F3', 'C4'], ['E3', 'B3'], ['G#3', 'B3']], .8, .22); rag(C["tazminat"], C["koku1"], .7, 0); agir(C["koku1"], C["isaret"], [['C3', 'G3', 'E4'], ['A2', 'E3', 'C4'], ['D3', 'A3', 'F#4'], ['G2', 'D3', 'B3']], .95, .24)
    rag(C["isaret"] + .15, DUR, .85, 8); return m * 1.15
