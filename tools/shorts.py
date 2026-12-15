# shorts.py : 16:9 filmi YouTube Shorts için dikey (1080 x 1920) videoya çevirir.
#   python3 tools/shorts.py stories/<ad> <film.mp4> <cikti.mp4> --baslik "Veresiye Defteri" [--kanal "İLK GÜN"]
# Arka plan: filmin bulanık, koyulaştırılmış büyütülmüş hâli. Film ortada. Üstte kanal adı ve skeç başlığı,
# altta o an konuşulan satırın altyazısı (konuşanın adı + metin). Satır zamanları story.js LINES, metinler
# voice/satirlar.json, konuşanın ekrandaki adı voice/isimler.json (varsa), süreler voice/satir/<id>.wav dosyalarından gelir. Yazı tipleri depodaki fonts/ klasöründe.
import argparse, json, pathlib, re, subprocess, textwrap

ap = argparse.ArgumentParser()
ap.add_argument('story'); ap.add_argument('film'); ap.add_argument('out')
ap.add_argument('--baslik', required=True); ap.add_argument('--kanal', default='İLK GÜN')
ap.add_argument('--isimler', default='{}', help='kim -> görünen ad, JSON. anlatıcı için ad yazılmaz')
a = ap.parse_args()

root = pathlib.Path(__file__).resolve().parent.parent
story = pathlib.Path(a.story).resolve()
F = lambda n: str(root / 'fonts' / n).replace(':', r'\:')
src = (story / 'story.js').read_text(encoding='utf-8')
lines = re.findall(r"\['([^']+)',\s*([\d.]+)\]", re.search(r'export const LINES\s*=\s*\[(.*?)\];', src, re.S).group(1))
satir = {L['id']: L for L in json.load(open(story / 'voice' / 'satirlar.json', encoding='utf-8'))}
isim = {'atakan': 'Atakan', 'ferhat': 'Kıdemli Ferhat'}
_ij = story / 'voice' / 'isimler.json'
if _ij.exists(): isim.update(json.load(open(_ij, encoding='utf-8')))
isim.update(json.loads(a.isimler))

def dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(p)], capture_output=True, text=True).stdout)

def esc(s):
    return s.replace('\\', '\\\\').replace("'", "’").replace(':', r'\:').replace('%', r'\%').replace(',', r'\,')

tmp = story / 'out' / 'shorts_txt'; tmp.mkdir(parents=True, exist_ok=True)
def denk(text, w):
    """Wrap to at most w characters a row, using as few rows as textwrap would, with rows as even as possible."""
    n = len(textwrap.wrap(text, w))
    for k in range(max(1, len(text) // n), w + 1):
        rows = textwrap.wrap(text, k)
        if len(rows) <= n: return rows
    return textwrap.wrap(text, w)

def txtfile(name, text):
    p = tmp / name; p.write_text(text, encoding='utf-8'); return str(p).replace(':', r'\:')

f = ['[0:v]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.32:saturation=0.7[bg]',
     '[0:v]scale=1080:-2[fg]', '[bg][fg]overlay=0:(H-h)/2-60[v0]']
d = [f"drawtext=fontfile='{F('BarlowCondensed-Bold.ttf')}':textfile='{txtfile('kanal.txt', a.kanal)}':fontsize=58:fontcolor=0xffb648:x=(w-tw)/2:y=250",
     f"drawtext=fontfile='{F('Kalam-Bold.ttf')}':textfile='{txtfile('baslik.txt', a.baslik)}':fontsize=96:fontcolor=0xf3ead8:x=(w-tw)/2:y=330"]
# Siyah yazı kartı ve bölüm kartı üstünde altyazı yok (kullanıcı, 15.12.2026): kartın kendi yazısı ekranda.
# Kartta başlayan satır yazılmaz; karta taşan satır kart başlayınca biter.
kartlar = [(float(x), float(y)) for x, y in re.findall(r"mod:\s*'(?:kart|bolum)'\s*,\s*t0:\s*([\d.]+)\s*,\s*t1:\s*([\d.]+)", src)]
for i, (lid, t0) in enumerate(lines):
    t0 = float(t0); t1 = t0 + dur(story / 'voice' / 'satir' / f'{lid}.wav') + .15
    if any(k0 - .05 <= t0 < k1 for k0, k1 in kartlar): continue
    for k0, k1 in kartlar:
        if t0 < k0 < t1: t1 = k0 - .02
    L = satir[lid]; kim = L.get('kim', 'anlatici')
    wrapped = '\n'.join(denk(L['text'], 36))   # wide, balanced rows (user: lines side by side, not stacked)
    en = f"enable='between(t,{t0:.2f},{t1:.2f})'"
    if kim != 'anlatici' and kim in isim:
        d.append(f"drawtext=fontfile='{F('BarlowCondensed-Bold.ttf')}':textfile='{txtfile(f'k{i}.txt', isim[kim].upper())}':fontsize=44:fontcolor=0xffb648:x=(w-tw)/2:y=1370:{en}")
    for j, row in enumerate(wrapped.split('\n')):   # one drawtext per row, so every row is centred
        d.append(f"drawtext=fontfile='{F('Kalam-Bold.ttf')}':textfile='{txtfile(f's{i}_{j}.txt', row)}':fontsize=56:fontcolor=0xf3ead8:"
                 f"borderw=4:bordercolor=0x000000:x=(w-tw)/2:y={1430 + j * 80}:{en}")
filt = ';'.join(f) + ';[v0]' + ','.join(d) + '[v]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.film, '-filter_complex', filt, '-map', '[v]', '-map', '0:a?',
                '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k',
                '-movflags', '+faststart', a.out], check=True)
print('shorts:', a.out)
