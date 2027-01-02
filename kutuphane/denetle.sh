#!/bin/bash
# denetle.sh <film.cpp> [çekim..] : çizimden önce bütün sahneleri denetler (iç içe geçen, boşlukta duran eşya). Plakalara dokunmaz.
K=$(cd "$(dirname "$0")" && pwd); F=$(realpath "$1"); shift; cd "$(dirname "$F")"; A=$(basename "$F" .cpp); L=${*:-$(awk 'NF&&$1!~/^#/{print $1}' ${A}_timing.txt)}; T=$(mktemp -d); mkdir $T/plaka
C=$(grep -hoE "^def \w+" "$(dirname "$0")"/mekanlar.py | sort | uniq -d); [ -z "$C" ] || { echo "HATA: mekanlar.py içinde aynı adla iki işlev: $C" >&2; exit 1; }
S=$(ls -d ~/.claude/skills/cartoon-shorts /root/.claude/plugins/synced/*/cartoon-shorts/skills/cartoon-shorts 2>/dev/null | head -1)
GERCEK=1 PLAKA=$T/plaka EGL_PLATFORM=surfaceless LIBGL_ALWAYS_SOFTWARE=1 RK_ROOT=$S/engine python3 "$S/scripts/short.py" stills "$F" "$(echo $L | sed 's/ /:0,/g;s/$/:0/')" > $T/log 2>&1 || { grep -i error $T/log | head -5; exit 1; }
cd $T; ${BPYV:-$HOME/.bpyenv}/bin/python "$K/sahne.py" plaka $L --denetle 2>&1 | grep "DENET\|Error"; rm -rf "$T"
