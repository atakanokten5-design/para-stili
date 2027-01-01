#!/bin/bash
# Gerçekçi dünya + çizgi karakter filmi, tek araç. Sahne dosyası stories/<ad>/<film>.cpp, yanında <film>_timing.txt ("plan saniye 1" satırları).
#   film.sh kur                                 bir kez: Blender modülü, derleyici ve skill denetimi
#   film.sh plaka <film.cpp> [--hizli] [plan..]  arka planlar (iki kuyruk, tam kalite ~6 dk/plan, --hizli ~40 sn/plan)
#   film.sh kare  <film.cpp> plan:sn,plan:sn     kontrol kareleri (önce plaka gerekir)
#   film.sh video <film.cpp> [plan..]            planların videosu (iki kuyruk, ~0,8 kare/sn her biri)
#   film.sh bitir <film.cpp> <mix.wav> <cikti.mp4>  birleştirir, sesi ekler, sonda kısar
# Kamera, eşya ya da oyuncu yeri değişen plan için plaka ve video yeniden çalıştırılır; yalnız değişen planın adı verilir.
K=$(cd "$(dirname "$0")" && pwd); V=${BPYV:-$HOME/.bpyenv}; IS=$1; shift; P0=$PWD
die() { echo "HATA: $*" >&2; exit 1; }
S=$(ls -d ~/.claude/skills/cartoon-shorts 2>/dev/null || find / -path /proc -prune -o -path '*cartoon-shorts/scripts/short.py' -print 2>/dev/null | head -1 | sed 's#/scripts/short.py##'); [ -d "$S" ] || die "cartoon-shorts skill'i bu oturumda yok"
export GERCEK=1 EGL_PLATFORM=surfaceless LIBGL_ALWAYS_SOFTWARE=1 RK_ROOT=$S/engine
if [ "$IS" = kur ]; then
  command -v clang++ g++ ffmpeg > /dev/null && [ -e /usr/include/EGL/egl.h ] || { apt-get update -qq; apt-get install -y -qq clang libegl-dev libopengl-dev zlib1g-dev libegl1 libgl1 libegl-mesa0 libgl1-mesa-dri ffmpeg > /dev/null; }
  [ -x "$V/bin/python" ] || { command -v uv > /dev/null || pip install -q uv; uv venv -q --python 3.13 "$V" && uv pip install -q --python "$V/bin/python" bpy==5.2.6 pillow numpy; }
  "$V/bin/python" -c "import bpy; print('Blender', bpy.app.version_string)" || die "Blender modülü kurulamadı"; python3 "$S/scripts/short.py" check; exit
fi
F=$(realpath "$1") || die "sahne dosyası yok"; shift; D=$(dirname "$F"); A=$(basename "$F" .cpp); export PLAKA=$D/plaka; cd "$D"; mkdir -p plaka plan
HEP=$(awk 'NF&&$1!~/^#/{print $1}' "${A}_timing.txt"); [ -n "$HEP" ] || die "${A}_timing.txt boş"
case $IS in
plaka) H=; [ "$1" = --hizli ] && { H=--hizli; shift; }; L=${*:-$HEP}; python3 "$S/scripts/short.py" stills "$F" "$(echo $L | sed 's/ /:0,/g;s/$/:0/')" > plaka/dokum.log 2>&1 || { tail -20 plaka/dokum.log; die "sahne derlenmedi ya da durdu"; }
  set -- $L; Y=(); Z=(); while [ $# -gt 0 ]; do Y+=($1); [ -n "$2" ] && Z+=($2); shift 2 2>/dev/null || shift; done
  for p in $L; do rm -f plaka/$p.png plaka/$p.bin; done
  "$V/bin/python" "$K/sahne.py" plaka ${Y[*]} $H > plaka/a.log 2>&1 & [ ${#Z[@]} -gt 0 ] && "$V/bin/python" "$K/sahne.py" plaka ${Z[*]} $H > plaka/b.log 2>&1 & wait
  for p in $L; do [ -s plaka/$p.bin ] && echo "$p hazır" || { grep -h Error plaka/[ab].log | tail -3; die "$p arka planı çizilmedi (plaka/a.log, b.log)"; }; done ;;
kare) python3 "$S/scripts/short.py" stills "$F" "$1" ;;
video) L=${*:-$HEP}; for p in $L; do [ -s plaka/$p.bin ] || die "$p için önce plaka"; rm -f plan/$p.mp4; done; python3 "$S/scripts/short.py" build "$F" || exit 1; B=$D/out/.build/$A
  cd "$RK_ROOT"; echo $L | tr ' ' '\n' | LP_NUM_THREADS=2 xargs -P 2 -I{} sh -c "'$B' video $A '$D/plan/{}.mp4' --shot {} --draft > '$D/plan/{}.log' 2>&1"; cd "$D"
  for p in $L; do [ -s plan/$p.mp4 ] && echo "$p $(ffprobe -v error -show_entries stream=nb_frames -of csv=p=0 plan/$p.mp4) kare" || die "$p videosu yok: $(tail -2 plan/$p.log)"; done ;;
bitir) M=$(cd "$P0" && realpath -e "$1") || die "ses dosyası yok"; O=$(cd "$P0" && realpath -m "$2"); for p in $HEP; do [ -s plan/$p.mp4 ] || die "$p videosu yok"; echo "file '$D/plan/$p.mp4'"; done > plan/liste.txt; T=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$M"); mkdir -p "$(dirname "$O")"
  ffmpeg -v error -y -f concat -safe 0 -i plan/liste.txt -i "$M" -map 0:v -map 1:a -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -af "afade=t=out:st=$(echo "$T" | awk '{print $1-.15}'):d=0.15" -c:a aac -b:a 192k -shortest -movflags +faststart "$O" && "$K/kontrol.sh" "$O" ;;
*) die "kur | plaka | kare | video | bitir" ;; esac
