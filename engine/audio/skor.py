# skor.py : a small score builder for a story's audio/muzik.py (original, synthesized; no samples).
# The reference keeps music under the narration all the time, changes tempo by section and goes quiet only at the chapter
# card. A story describes its sections as a plan and calls score(L, plan):
#
#   from skor import score            # (muzik.py adds engine/audio to sys.path, see the stories' muzik.py)
#   def build(L, cfg): return score(L, cfg, PLAN, motif=['D4', 'F4', 'A4', 'G4'])
#
# PLAN items (t0, t1, kind, opts):
#   'lute'   plucked eighth-note arpeggios + pad + bass; opts bpm, prog, amp, motif (every n bars, 0 = never), kick
#   'pulse'  synth sixteenths + bass + kick; opts bpm, prog, amp, kick, motif
#   'piano'  piano arpeggios + pad; opts bpm, prog, amp
#   'drone'  a held pad, optional clock ticks; opts notes, ticks (s between ticks, 0 = none), amp
#   'hit'    a low boom + a pad under a typed card; opts notes
#   'note'   the chapter card: one piano note + a bell; opts note
#   'fade'   fade the music out from t0 to t1 (the loop's end)
# Chords: Am Dm Bb F C Gm A E Em G (minor/major triads in a low register).
import numpy as np

CH = {'Am': ['A2', 'C3', 'E3'], 'Dm': ['D3', 'F3', 'A3'], 'Bb': ['Bb2', 'D3', 'F3'], 'F': ['F3', 'A3', 'C4'], 'C': ['C3', 'E3', 'G3'],
      'Gm': ['G2', 'Bb2', 'D3'], 'A': ['A2', 'C#3', 'E3'], 'E': ['E2', 'G#2', 'B2'], 'Em': ['E2', 'G2', 'B2'], 'G': ['G2', 'B2', 'D3']}
ROOT = {'Am': 'A1', 'Dm': 'D2', 'Bb': 'Bb1', 'F': 'F2', 'C': 'C2', 'Gm': 'G1', 'A': 'A1', 'E': 'E2', 'Em': 'E2', 'G': 'G1'}
ARP = [0, 1, 2, 1, 0, 2, 1, 2]


def score(L, cfg, plan, motif=('D4', 'F4', 'A4', 'G4'), gain=1.0):
    N, SR, put, hz = L.N, L.SR, L.put, L.hz
    m = np.zeros(N)
    Z = (cfg or {}).get('zaman') if isinstance(cfg, dict) else None
    if Z:   # the plan is in drawn time (as the shots); cues.json's ZAMAN maps it to film time (audio/esnet.py)
        zf, zd = [k[1] for k in Z], [k[0] for k in Z]
        f = lambda t: float(np.interp(t, zf, zd, left=t - zf[0] + zd[0], right=t - zf[-1] + zd[-1])) if not (zf[0] <= t <= zf[-1]) else float(np.interp(t, zf, zd))
        plan = [(round(f(a), 3), round(f(b), 3), k, o) for a, b, k, o in plan]

    def bars(t0, t1, bpm):
        beat = 60 / bpm; t = t0; i = 0
        while t < t1 - .05:
            yield i, t, beat, min(beat * 4, t1 - t)
            t += beat * 4; i += 1

    for t0, t1, kind, o in plan:
        prog = o.get('prog', ['Dm']); amp = o.get('amp')
        if kind == 'lute':
            amp = amp or .2
            for i, t, beat, bl in bars(t0, t1, o.get('bpm', 96)):
                notes = CH[prog[i % len(prog)]]
                put(m, t, L.pad([hz(n) for n in notes], bl + .3, .035, 900, att=.4, rel=.4))
                put(m, t, L.sub(hz(ROOT[prog[i % len(prog)]]) * 2, bl, .1))
                for k in range(8):
                    tt = t + k * beat / 2
                    if tt >= t1 - .05: break
                    put(m, tt, L.pluck(hz(notes[ARP[k]]) * 2, .7, .45, amp * (1.0 if k % 2 == 0 else .7)))
                    if o.get('kick') and k % 4 == 0: put(m, tt, L.kick(.14 if k == 0 else .09))
                ev = o.get('motif', 2)
                if ev and i % ev == ev - 1:
                    for k, n in enumerate(motif):
                        tt = t + k * beat
                        if tt < t1 - .1: put(m, tt, L.pluck(hz(n) * 2, .9, .7, amp * .9))
        elif kind == 'pulse':
            amp = amp or .1
            for i, t, beat, bl in bars(t0, t1, o.get('bpm', 104)):
                ch = prog[i % len(prog)]; notes = CH[ch]
                put(m, t, L.pad([hz(n) for n in notes], bl + .3, .04, 1600, att=.3, rel=.4))
                for k in range(16):
                    tt = t + k * beat / 4
                    if tt >= t1 - .03: break
                    put(m, tt, L.synth(hz(notes[k % 3]) * 4, .18, amp * (1 if k % 4 == 0 else .55)))
                    if k % 4 == 0: put(m, tt, L.sub(hz(ROOT[ch]), beat * .9, .16))
                    if o.get('kick', True) and k % 8 == 0: put(m, tt, L.kick(.3))
                ev = o.get('motif', 2)
                if ev and i % ev == ev - 1:
                    for k, n in enumerate(motif):
                        tt = t + k * beat
                        if tt < t1 - .1: put(m, tt, L.synth(hz(n) * 2, .45, amp * 1.2, 3200))
        elif kind == 'piano':
            amp = amp or .45
            for i, t, beat, bl in bars(t0, t1, o.get('bpm', 96)):
                notes = CH[prog[i % len(prog)]]
                put(m, t, L.pad([hz(n) for n in notes], bl + .3, .03, 1000, att=.3, rel=.3))
                for k in range(8):
                    tt = t + k * beat / 2
                    if tt < t1 - .05: put(m, tt, L.piano(hz(notes[ARP[k]]) * 2, 1.4, amp))
        elif kind == 'drone':
            notes = o.get('notes', ['D2', 'A2', 'D3', 'Eb3'])
            put(m, t0, L.pad([hz(n) for n in notes], t1 - t0 + .3, amp or .05, 700, att=.2, rel=.6))
            tk = o.get('ticks', 0)
            if tk:
                k = 0; t = t0 + .1
                while t < t1 - .05: put(m, t, L.woodblock(1400 if k % 2 == 0 else 1050, .08)); t += tk; k += 1
        elif kind == 'hit':
            notes = o.get('notes', ['D2', 'A2', 'F3'])
            put(m, t0, L.boom(min(2.2, t1 - t0 + .4), 60, 31, amp or .45)); put(m, t0, L.pad([hz(n) for n in notes], t1 - t0 + .3, .05, 900, att=.05, rel=.8))
        elif kind == 'note':
            n = o.get('note', 'D3')
            put(m, t0, L.piano(hz(n), t1 - t0, 1.0)); put(m, t0, L.bell(hz(n) * 4, t1 - t0, .5)); put(m, t0, L.pad([hz(n) / 2, hz(n) * .75], t1 - t0, .04, 500, att=.05, rel=.8))
        elif kind == 'fade':
            a, b = int(t0 * SR), min(N, int(t1 * SR))
            m[a:b] *= np.linspace(1, 0, b - a) ** 2; m[b:] = 0
    return m * gain
