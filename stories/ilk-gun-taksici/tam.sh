#!/bin/bash
# tam.sh cikti.jpg sutun ust alt çekim:sn ... : tam boy (1080x1920) kareler, ust..alt arası kesit (0..1); küçük kusurları görmek için
cd "$(dirname "$0")"; O=$1; N=$2; U=$3; D=$4; shift 4; S=$(ls -d ~/.claude/skills/cartoon-shorts /root/.claude/plugins/synced/*/cartoon-shorts/skills/cartoon-shorts 2>/dev/null | head -1); rm -rf out/taksi/stills
GERCEK=1 PLAKA=$PWD/plaka EGL_PLATFORM=surfaceless LIBGL_ALWAYS_SOFTWARE=1 python3 $S/scripts/short.py stills taksi.cpp $(echo $* | tr ' ' ',') --full > /dev/null 2>&1
python3 - "$O" $N $U $D $* <<'P'
import sys, glob; from PIL import Image
o, n, u, d, L = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5:]; w = 2000 // n; h = int(w * 16 / 9 * (d - u)); im = Image.new("RGB", (w * n, h * ((len(L) + n - 1) // n)))
for i, s in enumerate(L): a, t = s.split(":"); f = Image.open(glob.glob(f"out/taksi/stills/{a}_{float(t):g}*full.png")[0]).convert("RGB"); im.paste(f.crop((0, int(1920 * u), 1080, int(1920 * d))).resize((w, h)), (i % n * w, i // n * h))
im.save(o, quality=92)
P
