#!/usr/bin/env python3
# esnet.py : take the speed-up off a finished story's lines without re-timing its shots by hand.
#   python audio/esnet.py ../stories/<ad>
# For a story whose lines ses.py once sped up (atempo) to fit their rooms. For each line in story.js LINES, in order:
#   - the recording is trimmed again from voice/ham/<id>.* at its natural speed and saved to voice/satir/<id>.wav;
#   - the line keeps its place, but everything after it moves later by what it grew (new length - old length).
# story.js gets the new LINES (film time), a longer DUR and `export const ZAMAN = [[film time, drawn time], ...]`: the
# engine (src/main.js) draws film time t as drawn time ZAMAN(t), so the picture under a grown line plays slower by the
# same amount (5-25 %), and the shots, mouths, cues, QUIET and the music plan (skor.py) stay as they were written.
# Run it once; afterwards `node render.mjs <ad> --cues` and `python audio/mix.py ../stories/<ad>`. Do not run ses.py again
# on that story (it would place the lines from the plan, without ZAMAN).
import sys, re, json, subprocess, pathlib, wave

story = pathlib.Path(sys.argv[1]).resolve()
V = story / 'voice'; sj = story / 'story.js'; s = sj.read_text(encoding='utf-8')
if re.search(r'export const ZAMAN', s): sys.exit('story.js zaten ZAMAN içeriyor: esnet bir kez çalışır')

def length(p):
    with wave.open(str(p)) as w: return w.getnframes() / w.getframerate()

trim = ('silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,areverse,'
        'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse')
lines = [(a, float(b)) for a, b in re.findall(r"\['([^']+)', ([\d.]+)\]", re.search(r'export const LINES = \[(.*?)\];', s, re.S)[1])]
dur = float(re.search(r'export const DUR = ([\d.]+)', s)[1])

new, knots, shift = [], [], 0.0
for lid, t0 in lines:
    dst = V / 'satir' / f'{lid}.wav'
    old = length(dst)
    src = next((V / 'ham' / f'{lid}{e}' for e in ('.wav', '.mp3', '.m4a') if (V / 'ham' / f'{lid}{e}').exists()), None)
    if not src: sys.exit(f'ham kayıt yok: {lid}')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-af', trim, '-ac', '1', '-ar', '48000', '-c:a', 'pcm_s16le', str(dst)], check=True)
    d = length(dst); grow = d - old
    n0 = t0 + shift
    new.append([lid, round(n0, 3)])
    if grow > .01:
        knots += [[round(n0, 3), t0], [round(n0 + d, 3), round(t0 + old, 3)]]
        print(f'{lid}: {old:.2f} -> {d:.2f} s (+{grow:.2f})')
        shift += grow
    elif grow < -.01: print(f'{lid}: kısaldı {old:.2f} -> {d:.2f} s (yerinde kalıyor)')
if not knots: sys.exit('hiçbir satır uzamadı: ZAMAN gerekmez')

arr = '[' + ', '.join(f"['{a}', {b}]" for a, b in new) + ']'
s = re.sub(r'export const LINES = \[.*?\];', f'export const LINES = {arr};', s, count=1, flags=re.S)
newdur = round(dur + shift, 2)
s = re.sub(r'export const DUR = [\d.]+;?', f'export const DUR = {newdur};', s, count=1)
z = '[' + ', '.join(f'[{a}, {b}]' for a, b in knots) + ']'
s = s.replace(f'export const LINES = {arr};', f'export const LINES = {arr};\n'
              f'// film time -> drawn time (audio/esnet.py: the lines at natural speed; the picture under a grown line is slowed)\n'
              f'export const ZAMAN = {z};', 1)
sj.write_text(s, encoding='utf-8')
print(f'{len(new)} satır, {len(knots) // 2} satır uzadı, toplam +{shift:.2f} s; DUR {dur} -> {newdur}')
