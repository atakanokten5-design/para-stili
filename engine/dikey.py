#!/usr/bin/env python3
# dikey.py : the 16:9 film -> a 1080x1920 (9:16) video that shows unchanged on YouTube Shorts, Instagram Reels and TikTok.
# Nothing is cropped or stretched: the whole 16:9 film sits in the middle at full width, a blurred, darkened copy of it fills
# the frame behind, the title is on top and the narration runs as subtitles under the film (most people watch muted).
#
#   python dikey.py ../stories/<ad> <16:9 film.mp4> <cikis.mp4> --baslik "Postayla Bebek"      (old: 16:9 film in a frame)
#   python dikey.py ../stories/<ad> <dikey film.mp4> <cikis.mp4> --yerel                         (the film drawn 9:16 with
#        `node render.mjs <ad> --dikey`: subtitles only, full screen, no title)
#   python dikey.py ../stories/<ad> <kare.png> <cikis.png> --yerel --kare=<saniye>                (test frame: the subtitle
#        shown at that second, burnt on a still from `--dikey --stills`)
#
# --yerel subtitles sit high: their bottom edge is fixed at y 1460 of 1920 (76 %) and they grow upwards, so the apps'
# description, name and music line (the bottom ~25 %) never cover them; the right margin keeps clear of the like/share
# buttons. Narration is white, a character's line is warm yellow with a dash; each line has a thick dark outline and a soft shadow, no box (the box hid too much of the picture).
#
# Subtitles: the text of each line (voice/satirlar.json) from its start in audio/cues.json ("lines", written by
# `node render.mjs <ad> --cues`) to the end of its voice file (voice/satir/<id>.wav). Lines with no voice file are left out.
# Fonts come from engine/fonts (no install needed).
import argparse, json, subprocess, wave, tempfile, textwrap


def denk(text, w):
    # as few lines as a wrap at w gives, but balanced: the narrowest width that still needs no more lines,
    # so no word is left alone on the last line
    n = len(textwrap.wrap(text, w))
    for k in range(max(1, len(text) // n), w + 1):
        lines = textwrap.wrap(text, k)
        if len(lines) <= n: return lines
    return textwrap.wrap(text, w)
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
    ap.add_argument('--baslik', default='', help='"|" breaks the line'); ap.add_argument('--alt', default='')
    ap.add_argument('--yerel', action='store_true', help='input is already 1080x1920 (render.mjs --dikey)')
    ap.add_argument('--kare', type=float, default=None, help='with --yerel: burn the subtitle of this second on a still')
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
    # no subtitle over a black typed card or a chapter card (user, 2026-12-15): the card's own text is on screen.
    # A line that starts on a card is dropped; one that runs into a card ends where the card starts.
    kartlar = cues.get('kartlar', [])
    temiz = []
    for t0, t1, text, kim in ev:
        if any(k0 - .05 <= t0 < k1 for k0, k1 in kartlar): continue
        for k0, k1 in kartlar:
            if t0 < k0 < t1: t1 = k0 - .02
        temiz.append((t0, t1, text, kim))
    ev = temiz
    # a line never overlaps the next one on screen
    for i in range(len(ev) - 1):
        if ev[i][1] > ev[i + 1][0]: ev[i] = (ev[i][0], ev[i + 1][0] - .02, ev[i][2], ev[i][3])

    if a.kare is not None:   # a still: keep only the line on screen at that second, moved to 0
        ev = [(0, 99, x[2], x[3]) for x in ev if x[0] <= a.kare < x[1]]
    sub_y = FILM_Y + FILM_H + 70
    yer = a.yerel
    # --yerel: alignment 2 (bottom centre), MarginV 460 -> bottom edge at y 1460 (76 %); L 60 / R 120 keeps off the side buttons.
    # Size 60 and 36 characters a line: wide, mostly two lines, so the text covers little of the picture.
    satir_st = ('Style: Satir,Patrick Hand,60,&H00FFFFFF,&H00FFFFFF,&H00101216,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,2,60,120,460,1\n'
                'Style: Replik,Patrick Hand,60,&H0070D8FF,&H0070D8FF,&H00101216,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,2,60,120,460,1') if yer else (
                f'Style: Satir,Patrick Hand,66,&H00FFFFFF,&H00FFFFFF,&H00111418,&HA0000000,0,0,0,0,100,100,0,0,1,5,2,8,80,80,{sub_y},1\n'
                f'Style: Replik,Patrick Hand,66,&H0090D8FF,&H0090D8FF,&H00111418,&HA0000000,0,0,0,0,100,100,0,0,1,5,2,8,80,80,{sub_y},1')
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
{satir_st}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    title = esc(a.baslik).replace('|', '\\N')
    rows = [f'Dialogue: 0,{ts(0)},{ts(dur)},Baslik,,0,0,0,,{title}'] if title and not yer else []
    if a.alt and not yer: rows.append(f'Dialogue: 0,{ts(0)},{ts(dur)},Alt,,0,0,0,,{esc(a.alt.upper())}')
    for t0, t1, text, kim in ev:
        body = '\\N'.join(denk(esc(text), 36) if yer else textwrap.wrap(esc(text), 28))
        if kim != 'anlatici': body = f'— {body}'
        fad = '' if a.kare is not None else '{\\fad(120,80)}'
        rows.append(f'Dialogue: 1,{ts(t0)},{ts(t1)},{"Satir" if kim == "anlatici" else "Replik"},,0,0,0,,{fad}{body}')
    with tempfile.NamedTemporaryFile('w', suffix='.ass', delete=False, encoding='utf-8') as f:
        f.write(head + '\n'.join(rows) + '\n'); ass = f.name
    fonts = ENGINE / 'fonts'
    if yer:
        if a.kare is not None:
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', a.film, '-vf', f"scale={W}:{H},ass='{ass}':fontsdir='{fonts}'", '-frames:v', '1', a.out], check=True)
        else:
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', a.film, '-vf', f"scale={W}:{H}:flags=lanczos,ass='{ass}':fontsdir='{fonts}',format=yuv420p",
                            '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-c:a', 'copy', '-movflags', '+faststart', a.out], check=True)
        print('->', a.out, f'{len(ev)} satır altyazı'); return
    vf = (f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=28,eq=brightness=-0.16:saturation=0.8[bg];'
          f'[0:v]scale={W}:{FILM_H}:flags=lanczos[fg];[bg][fg]overlay=0:{FILM_Y},'
          f"ass='{ass}':fontsdir='{fonts}',format=yuv420p[v]")
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-i', a.film, '-filter_complex', vf, '-map', '[v]', '-map', '0:a?',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', a.out]
    subprocess.run(cmd, check=True)
    print('->', a.out, f'{len(ev)} satır altyazı')

if __name__ == '__main__':
    main()
