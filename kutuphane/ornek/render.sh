#!/bin/bash
H=/home/user/yetenek/on; export GERCEK=1 PLAKA=$H/plaka EGL_PLATFORM=surfaceless LIBGL_ALWAYS_SOFTWARE=1 LP_NUM_THREADS=2 RK_ROOT=$HOME/.claude/skills/cartoon-shorts/engine; cd $RK_ROOT
[ -n "$1" ] && L="$*" || L=$(cut -d' ' -f1 $H/onlar_timing.txt)
echo $L | tr ' ' '\n' | xargs -P 2 -I{} sh -c "$H/out/.build/onlar video onlar $H/plan/{}.mp4 --shot {} --draft > $H/plan/{}.log 2>&1; echo bitti {}"
