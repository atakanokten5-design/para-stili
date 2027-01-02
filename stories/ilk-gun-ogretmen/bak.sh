#!/bin/bash
# bak.sh cikti.jpg sutun çekim:sn ... : kontrol karelerini tek sayfada toplar
O=$1; N=$2; shift 2; L=$(echo $* | tr ' ' ','); ../../kutuphane/film.sh kare ogretmen.cpp $L > /tmp/claude-0/bak.log 2>&1 || tail -5 /tmp/claude-0/bak.log
python3 - "$O" "$N" $* <<'P'
import sys, glob; from PIL import Image, ImageDraw
o, n, L = sys.argv[1], int(sys.argv[2]), sys.argv[3:]; w = 400; h = 711; im = Image.new("RGB", (w * n, h * ((len(L) + n - 1) // n)))
for i, s in enumerate(L): im.paste(Image.open(glob.glob("out/ogretmen/stills/" + "%s_%g*.png" % (s.split(":")[0], float(s.split(":")[1])))[0]).convert("RGB").resize((w, h)), (i % n * w, i // n * h)); ImageDraw.Draw(im).text((i % n * w + 6, i // n * h + 4), s, fill="red")
im.save(o)
P
