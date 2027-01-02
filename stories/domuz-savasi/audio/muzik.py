# muzik.py : 1859 Domuz Savaşı. Sentez: fifre ve trampet marşı (sol majör, 112,5 bpm, vuruş 16 kare); domuzda yaylı çalgı gibi tıngırtı, gerilimde alçak trampet, beklerken uykulu marş, sonda açılışa bağlanır.
import numpy as np
def build(L, cfg):
    N, SR, put, hz, DUR, C = L.N, L.SR, L.put, L.hz, L.DUR, cfg["cekim"]; m = np.zeros(N); b = 16 / 30; rg = np.random.default_rng(7)
    def fifre(f, dur, amp): n = int(dur * SR); t = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + .004 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t / .12))) / SR; x = np.sin(ph) + .28 * np.sin(2 * ph) + .1 * np.sin(3 * ph) + .05 * L.band(rg.normal(0, 1, n), 1500, 6000); return x * np.clip(np.minimum(t / .02, (dur - t) / .05), 0, 1) * amp
    def trampet(amp, d=.11): n = int(.2 * SR); t = np.arange(n) / SR; return (L.band(rg.normal(0, 1, n), 900, 7000) * np.exp(-t / d * 2.6) + .7 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 32)) * amp
    EZ = ['G5', 'G5', 'B5', 'D6', 'B5', 'G5', 'A5', None, 'A5', 'C6', 'A5', 'F#5', 'G5', 'B5', 'D5', None, 'E5', 'G5', 'C6', 'B5', 'A5', 'G5', 'F#5', 'D5', 'G5', 'B5', 'A5', 'F#5', 'G5', None, 'G5', None]
    def mars(t0, t1, amp=1., ezgi=True, i0=0, ikili=.5):
        t, i = t0, i0
        while t < t1 - .05:
            for o, g in ((0, .15), (.5, .06), (.75, .05)) if i % 2 == 0 else ((0, .12), (.25, .05), (.5, .09), (.75, .05)):
                if t + o * b < t1: put(m, t + o * b, trampet(g * amp))
            put(m, t, L.boom(.3, 82, 52, .2 * amp)) if i % 2 == 0 else None; put(m, t, L.pluck(hz(['G2', 'D3', 'C3', 'D3'][(i // 2) % 4]), .5, .35, .2 * amp))
            if ezgi:
                for k in (0, 1):
                    n = EZ[(i * 2 + k) % 32]
                    if n and t + k * b / 2 < t1 - .05: put(m, t + k * b / 2, fifre(hz(n), min(b * .46, t1 - t), .075 * amp))
            t += b; i += 1
    def tingir(t0, t1, notalar, adim, amp=.2):
        t, i = t0, 0
        while t < t1 - .05: n = notalar[i % len(notalar)]; n and put(m, t, L.pluck(hz(n), min(.9, t1 - t + .25), .6, amp)); t += adim; i += 1
    YU = ['G3', 'D4', 'G4', 'D4', 'B3', 'D4', 'G4', None, 'C4', 'E4', 'G4', 'E4', 'D4', 'F#4', 'A4', None]
    mars(0, C["ada1"], 1.); tingir(C["ada1"], C["ada2"], YU, b / 2); mars(C["ada2"], C["sabah"], .8, True, 4); tingir(C["sabah"], C["tak"] + .28, YU, b / 2); tingir(C["tak"] + .9, C["kavga1"], ['E3', None, 'G3', None, 'B3', None], b / 2, .18); tingir(C["kavga1"], C["tehdit1"], ['G3', 'B3', 'D4', 'B3', 'C4', 'A3', 'D4', None], b / 2, .15)
    mars(C["tehdit1"], C["asker1"], .5, False); mars(C["asker1"], C["top1"], 1., True, 0); t = C["top1"]
    while t < C["amiral2"] - .05: put(m, t, trampet(.045 + .05 * (t - C["top1"]) / 4.3)); t += b / 8
    [put(m, C[k] + .05, L.boom(.9, 70, 38, .35)) for k in ("top1", "amiral1")]; tingir(C["amiral2"], C["bekle"], ['G2', None, 'D3', None], b / 2, .15)
    mars(C["bekle"], C["paylas"], .4, False); tingir(C["paylas"], C["imparator"], YU, b / 2, .22); put(m, C["imparator"], L.pad([hz('G3'), hz('D4'), hz('B4')], 2.6, .1, 1500, att=.3, rel=.6)); tingir(C["imparator"], C["kalan"], ['G2', 'D3', 'G3', 'D3'], b, .18); mars(C["kalan"], C["soru"], .9, True, 8); tingir(C["soru"], C["dongu"], ['G3', None, 'F#3', None, 'E3', None], b / 2, .18); mars(C["dongu"], DUR, .9, True, 14); return m * 1.3
