#!/usr/bin/env python3
# dikey.py : the 16:9 film -> a 1080x1920 (9:16) video that shows unchanged on YouTube Shorts, Instagram Reels and TikTok.
# Nothing is cropped or stretched: the whole 16:9 film sits in the middle at full width, a blurred, darkened copy of it fills
# the frame behind, the title is on top and the narration runs as subtitles under the film (most people watch muted).
#
#   python dikey.py ../stories/<ad> <16:9 film.mp4> <cikis.mp4> --baslik "Postayla Bebek"
#
# Subtitles: the text of each line (voice/satirlar.json) from its start in audio/cues.json ("lines", written by
# `node render.mjs <ad> --cues`) to the end of its voice file (voice/satir/<id>.wav). Lines with no voice file are left out.
# Fonts come from engine/fonts (no install needed).
import argparse, json, subprocess, wave, tempfile, textwrap
from pathlib import Path

ENGINE = Path(__file__).resolve().parent
W, H = 1080, 1920
FILM_H = W * 9 // 16              # 607: the film at full width
FILM_Y = (H - FILM_H) // 2 - 60   # a little above the middle: the apps' buttons cover the bottom

def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'

def esc(s):
    return s.replace('\\', '\\\\').replace('{', '(').replace('}', ')')

def wav_len(p):
    with wave.open(str(p)) as w: return w.getnframes() / w.getframerate()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('story'); ap.add_argument('film'); ap.add_argument('out')
    ap.add_argument('--baslik', required=True, help='"|" breaks the line'); ap.add_argument('--alt', default='')
    a = ap.parse_args()
    story = Path(a.story)
    satir = {L['id']: L for L in json.load(open(story / 'voice' / 'satirlar.json', encoding='utf-8'))}
    cues = json.load(open(story / 'audio' / 'cues.json', encoding='utf-8'))
    dur = cues['DUR']
    ev = []
    for lid, t0 in cues.get('lines', []):
        p = story / 'voice' / 'satir' / f'{lid}.wav'
        if lid not in satir or not p.exists(): continue
        ev.append((t0, t0 + wav_len(p) + .15, satir[lid].get('altyazi', satir[lid]['text']), satir[lid].get('kim', 'anlatici')))
    ev.sort()
    # a line never overlaps the next one on screen
    for i in range(len(ev) - 1):
        if ev[i][1] > ev[i + 1][0]: ev[i] = (ev[i][0], ev[i + 1][0] - .02, ev[i][2], ev[i][3])

    sub_y = FILM_Y + FILM_H + 70
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Baslik,Kalam,92,&H00D8EAF3,&H00D8EAF3,&H00111418,&H64000000,1,0,0,0,100,100,0,0,1,5,3,8,70,70,{FILM_Y - 330},1
Style: Alt,Oswald,40,&H0048B6FF,&H0048B6FF,&H00111418,&H64000000,1,0,0,0,100,100,2,0,1,3,0,8,70,70,{FILM_Y - 120},1
Style: Satir,Patrick Hand,66,&H00FFFFFF,&H00FFFFFF,&H00111418,&HA0000000,0,0,0,0,100,100,0,0,1,5,2,8,80,80,{sub_y},1
Style: Replik,Patrick Hand,66,&H0090D8FF,&H0090D8FF,&H00111418,&HA0000000,0,0,0,0,100,100,0,0,1,5,2,8,80,80,{sub_y},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    title = esc(a.baslik).replace('|', '\\N')
    rows = [f'Dialogue: 0,{ts(0)},{ts(dur)},Baslik,,0,0,0,,{title}']
    if a.alt: rows.append(f'Dialogue: 0,{ts(0)},{ts(dur)},Alt,,0,0,0,,{esc(a.alt.upper())}')
    for t0, t1, text, kim in ev:
        body = '\\N'.join(textwrap.wrap(esc(text), 28))
        if kim != 'anlatici': body = f'— {body}'
        rows.append(f'Dialogue: 1,{ts(t0)},{ts(t1)},{"Satir" if kim == "anlatici" else "Replik"},,0,0,0,,{{\\fad(120,80)}}{body}')
    with tempfile.NamedTemporaryFile('w', suffix='.ass', delete=False, encoding='utf-8') as f:
        f.write(head + '\n'.join(rows) + '\n'); ass = f.name
    fonts = ENGINE / 'fonts'
    vf = (f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=28,eq=brightness=-0.16:saturation=0.8[bg];'
          f'[0:v]scale={W}:{FILM_H}:flags=lanczos[fg];[bg][fg]overlay=0:{FILM_Y},'
          f"ass='{ass}':fontsdir='{fonts}',format=yuv420p[v]")
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', a.film, '-filter_complex', vf, '-map', '[v]', '-map', '0:a?',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', a.out]
    subprocess.run(cmd, check=True)
    print('->', a.out, f'{len(ev)} satır altyazı')

if __name__ == '__main__':
    main()
