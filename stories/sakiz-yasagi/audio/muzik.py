# muzik.py : the score of "Sakız yasağı" (original, synthesized; read by engine/audio/mix.py through engine/audio/skor.py).
# D minor, one four-note motif (D-F-A-G) everywhere; the 1983 office leans to G minor; the last shot fades into the loop.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / 'engine' / 'audio'))
from skor import score

PLAN = [
    (0.0, 14.2, 'lute', {'bpm': 96, 'prog': ['Dm', 'Bb', 'F', 'A'], 'amp': .19}),
    (14.2, 16.4, 'hit', {'notes': ['D1', 'A1', 'F2']}),
    (16.4, 22.8, 'lute', {'bpm': 104, 'prog': ['Dm', 'Bb', 'C', 'A'], 'amp': .18, 'kick': True}),
    (22.8, 31.6, 'lute', {'bpm': 112, 'prog': ['Dm', 'C', 'Bb', 'A'], 'amp': .15, 'motif': 0}),
    (31.6, 36.0, 'piano', {'bpm': 92, 'prog': ['Dm', 'Bb', 'F', 'A']}),
    (36.0, 38.4, 'hit', {'notes': ['D1', 'A1', 'F2']}),
    (38.4, 43.4, 'drone', {'notes': ['D1', 'A1', 'D2', 'Eb2'], 'ticks': .5}),
    (43.4, 45.8, 'note', {'note': 'D2'}),
    (45.8, 54.0, 'lute', {'bpm': 92, 'prog': ['Gm', 'Dm', 'Bb', 'A'], 'amp': .17}),
    (54.0, 59.4, 'lute', {'bpm': 100, 'prog': ['F', 'C', 'Dm', 'A'], 'amp': .18, 'kick': True}),
    (59.4, 66.4, 'drone', {'notes': ['D1', 'A1', 'D2', 'Eb2'], 'ticks': .5}),
    (66.4, 68.8, 'piano', {'bpm': 96, 'prog': ['Bb', 'A']}),
    (68.8, 72.4, 'hit', {'notes': ['Bb1', 'F2', 'D3']}),
    (72.4, 79.0, 'lute', {'bpm': 104, 'prog': ['F', 'C', 'Dm', 'Bb'], 'amp': .17, 'kick': True}),
    (79.0, 86.4, 'piano', {'bpm': 96, 'prog': ['F', 'C', 'Dm', 'Bb']}),
    (86.4, 91.0, 'lute', {'bpm': 96, 'prog': ['Dm', 'Bb', 'F', 'C'], 'amp': .17}),
    (91.0, 96.0, 'lute', {'bpm': 96, 'prog': ['Dm', 'Bb', 'F', 'A'], 'amp': .17, 'motif': 1}),
    (95.0, 96.0, 'fade', {}),
]

def build(L, cfg):
    return score(L, cfg, PLAN, motif=['D5', 'F5', 'A5', 'G5'])
