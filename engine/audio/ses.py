#!/usr/bin/env python3
# ses.py : raw line recordings -> voice/satir/<id>.wav, fitted to the planned starts, and story.js LINES written.
#   python audio/ses.py ../stories/<ad>
# Reads voice/satirlar.json (id, text, plan = planned start in s) and voice/ham/<id>.{mp3,wav} (one recording per line,
# e.g. downloaded from the text-to-speech tool). For each line, in order:
#   - trims the silence at both ends and saves voice/satir/<id>.wav (48 kHz mono);
#   - lines keep their natural speed (MAX_TEMPO 1.0: a sped-up narrator sounded rushed, user feedback 2026-12): a line
#     longer than its room pushes the next ones later (the drift is reported; lengthen the shots to match);
#   - its start is max(plan, end of the line before + .08 s), so lines never overlap; the drift is reported.
# Then replaces the `export const LINES = [...]` line in story.js with [[id, start], ...] (DUR is left as it is: if the
# last line ends after DUR - .6 s the script says so, and the story's last shot has to be lengthened).
import sys, json, re, subprocess, pathlib, wave

MAX_TEMPO, GAP, PAD = 1.0, .08, .12
story = pathlib.Path(sys.argv[1]).resolve()
V = story / 'voice'; (V / 'satir').mkdir(exist_ok=True)
lines = json.load(open(V / 'satirlar.json', encoding='utf-8'))

def length(p):
    with wave.open(str(p)) as w: return w.getnframes() / w.getframerate()

def ff(src, dst, af):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-af', af, '-ac', '1', '-ar', '48000', '-c:a', 'pcm_s16le', str(dst)], check=True)

trim = ('silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,'
        'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse')
out, prev_end, worst = [], 0.0, 0.0
for i, L in enumerate(lines):
    src = next((V / 'ham' / f"{L['id']}{e}" for e in ('.wav', '.mp3', '.m4a') if (V / 'ham' / f"{L['id']}{e}").exists()), None)
    if not src: print('ses yok:', L['id']); continue
    dst = V / 'satir' / f"{L['id']}.wav"
    ff(src, dst, trim)
    d = length(dst)
    nxt = lines[i + 1]['plan'] if i + 1 < len(lines) else None
    room = (nxt - L['plan'] - PAD) if nxt is not None else None
    if room and d > room and MAX_TEMPO > 1:
        k = min(MAX_TEMPO, d / room)
        ff(src, dst, trim + f',atempo={k:.3f}'); d = length(dst)
    t0 = max(L['plan'], prev_end + GAP)
    drift = t0 - L['plan']; worst = max(worst, drift)
    if drift > .25: print(f"{L['id']}: plandan {drift:.2f} s geç")
    out.append([L['id'], round(t0, 2)]); prev_end = t0 + d

sj = story / 'story.js'; s = sj.read_text(encoding='utf-8')
arr = '[' + ', '.join(f"['{a}', {b}]" for a, b in out) + ']'
s2, n = re.subn(r'export const LINES = \[.*?\];', f'export const LINES = {arr};', s, count=1, flags=re.S)
if not n: sys.exit('story.js içinde "export const LINES = [...];" bulunamadı')
sj.write_text(s2, encoding='utf-8')
m = re.search(r'export const DUR = ([\d.]+)', s2)
if m and prev_end > float(m[1]) - .6: print(f'UYARI: son satır {prev_end:.2f} s\'de bitiyor, DUR {m[1]}: son planı uzat')
print(f'{len(out)} satır yerleşti, en büyük kayma {worst:.2f} s, son satır {prev_end:.2f} s\'de bitiyor')
