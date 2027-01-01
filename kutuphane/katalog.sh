#!/bin/bash
# Tüm eşyaların önizlemesini üretir: onizleme/katalog1.png, katalog2.png
cd "$(dirname "$0")/onizleme"; export EGL_PLATFORM=surfaceless LIBGL_ALWAYS_SOFTWARE=1
L=${1:-$(ls ../model | sed 's/.esya//' | sed 's/$/:0/' | paste -sd,)}
python3 ~/.claude/skills/cartoon-shorts/scripts/short.py stills katalog.cpp $L 2>&1 | grep -v "png$"
