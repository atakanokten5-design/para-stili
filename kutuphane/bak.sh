#!/bin/bash
# bak.sh film cikti.jpg sutun çekim:sn ... : film klasöründe çalışır, kontrol karelerini tek sayfada toplar
F=$1; O=$2; N=$3; shift 3; L=$(echo $* | tr ' ' ','); K=$(cd "$(dirname "$0")" && pwd); "$K/film.sh" kare $F.cpp $L > plaka/bak.log 2>&1 || tail -5 plaka/bak.log
python3 - "$F" "$O" "$N" $* <<'P'
import sys; from PIL import Image, ImageDraw
f, o, n, L = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4:]; w, h = 400, 711; im = Image.new("RGB", (w * n, h * ((len(L) + n - 1) // n)))
for i, s in enumerate(L): a, t = s.split(":"); im.paste(Image.open("out/%s/stills/%s_%g.png" % (f, a, float(t))).convert("RGB").resize((w, h)), (i % n * w, i // n * h)); ImageDraw.Draw(im).text((i % n * w + 6, i // n * h + 4), s, fill="red")
im.save(o)
P
