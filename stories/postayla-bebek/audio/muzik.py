# muzik.py : the score of "Postayla bebek" (original, synthesized; read by engine/audio/mix.py through engine/audio/skor.py).
# A minor for the dark winter of 1913, the same four-note motif (A-C-E-D) everywhere; chapter 1 turns to C major in the
# daylight; the last shot fades out into the loop.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / 'engine' / 'audio'))
from skor import score

PLAN = [
    (0.0, 6.0, 'lute', {'bpm': 92, 'prog': ['Am', 'F', 'C', 'E'], 'amp': .19}),
    (6.0, 8.0, 'hit', {'notes': ['A1', 'E2', 'C3']}),
    (8.0, 19.3, 'lute', {'bpm': 92, 'prog': ['Am', 'F', 'C', 'G', 'Am', 'F', 'Dm', 'E'], 'amp': .19}),
    (19.3, 21.3, 'hit', {'notes': ['F1', 'C2', 'A2']}),
    (21.3, 30.6, 'lute', {'bpm': 112, 'prog': ['Am', 'G', 'F', 'E'], 'amp': .16, 'motif': 0}),
    (30.6, 38.4, 'lute', {'bpm': 104, 'prog': ['Am', 'F', 'Dm', 'E'], 'amp': .18, 'kick': True}),
    (38.4, 40.9, 'hit', {'notes': ['A1', 'E2', 'C3']}),
    (40.9, 43.5, 'drone', {'notes': ['A1', 'E2', 'A2', 'Bb2'], 'ticks': .5}),
    (43.5, 45.7, 'note', {'note': 'A2'}),
    (45.7, 64.1, 'lute', {'bpm': 96, 'prog': ['C', 'G', 'Am', 'F'], 'amp': .18}),
    (64.1, 66.1, 'hit', {'notes': ['F1', 'C2', 'A2']}),
    (66.1, 73.4, 'lute', {'bpm': 100, 'prog': ['Am', 'F', 'C', 'G'], 'amp': .17, 'kick': True}),
    (73.4, 79.2, 'piano', {'bpm': 96, 'prog': ['F', 'C', 'Am', 'G']}),
    (79.2, 81.2, 'drone', {'notes': ['A1', 'E2', 'A2', 'Bb2'], 'ticks': .5}),
    (81.2, 83.6, 'hit', {'notes': ['A1', 'E2', 'C3']}),
    (83.6, 88.6, 'lute', {'bpm': 92, 'prog': ['Am', 'F', 'C', 'E'], 'amp': .17, 'motif': 1}),
    (87.6, 88.6, 'fade', {}),
]

def build(L, cfg):
    return score(L, cfg, PLAN, motif=['A4', 'C5', 'E5', 'D5'])
