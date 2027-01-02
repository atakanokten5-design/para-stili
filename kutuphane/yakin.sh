#!/bin/bash
# yakin.sh <film.cpp> <cikti.jpg> <sutun> <x0 y0 x1 y1 (0..1)> çekim:sn ... : tam boy karelerden büyütülmüş kesit. Temas yerleri (el, kablo, masa, tekerlek) buradan kontrol edilir.
K=$(cd "$(dirname "$0")" && pwd); F=$(realpath "$1"); O=$(realpath -m "$2"); N=$3; B="$4 $5 $6 $7"; shift 7; cd "$(dirname "$F")"; A=$(basename "$F" .cpp); rm -rf "out/$A/stills"; S=$(ls -d ~/.claude/skills/cartoon-shorts /root/.claude/plugins/synced/*/cartoon-shorts/skills/cartoon-shorts 2>/dev/null | head -1)
GERCEK=1 PLAKA=$PWD/plaka EGL_PLATFORM=surfaceless LIBGL_ALWAYS_SOFTWARE=1 python3 "$S/scripts/short.py" stills "$F" "$(echo $* | tr ' ' ',')" --full > /tmp/yakin.log 2>&1 || { grep -i error /tmp/yakin.log | head; exit 1; }
python3 - "$A" "$O" $N $B $* <<'P'
import sys, glob; from PIL import Image, ImageDraw
A, o, n = sys.argv[1], sys.argv[2], int(sys.argv[3]); x0, y0, x1, y1 = map(float, sys.argv[4:8]); L = sys.argv[8:]; w = 2000 // n; h = int(w * 1920 * (y1 - y0) / (1080 * (x1 - x0))); im = Image.new("RGB", (w * n, h * ((len(L) + n - 1) // n))); d = ImageDraw.Draw(im)
for i, s in enumerate(L): a, t = s.split(":"); f = Image.open(glob.glob(f"out/{A}/stills/{a}_{float(t):g}*full.png")[0]).convert("RGB"); im.paste(f.crop((int(1080 * x0), int(1920 * y0), int(1080 * x1), int(1920 * y1))).resize((w, h)), (i % n * w, i // n * h)); d.text((i % n * w + 6, i // n * h + 4), s, fill="red")
im.save(o, quality=92)
P
