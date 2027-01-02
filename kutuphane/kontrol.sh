#!/bin/bash
# Teslim öncesi zorunlu kontrol: ./kontrol.sh klip.mp4 ...  -> kontrol/<ad>_tum.jpg (saniyede 4 kare) ve <ad>_son.png (her planın sonuna yakın tam boy kare)
mkdir -p kontrol
for f in "$@"; do b=$(basename "${f%.*}"); s=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
ffmpeg -v error -y -i "$f" -vf "fps=4,scale=400:-1,tile=6x2" "kontrol/${b}_tum%02d.jpg"
ffmpeg -v error -y -sseof -0.15 -i "$f" -frames:v 1 "kontrol/${b}_son.png"
echo "$b süre=$s kare=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "$f") $(ffmpeg -hide_banner -i "$f" -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E ' I:|Peak:' | tr -s ' ' | tr '\n' ' ')"; done
