#!/bin/bash
# paralel.sh — render a story in parallel parts (one headless Chrome per core; Chrome draws WebGL in software and fills
# one core, so a single process leaves the others idle: 4 parts ≈ 2–3× faster). Parts are joined without re-encoding and
# the full mix is laid under them.
#   bash tools/paralel.sh <story> [parts] [scale]      (run in the repo root; needs stories/<story>/audio/mix.wav)
#   -> stories/<story>/out/<story>.mp4   (then tools/shorts.py makes the vertical video)
set -e
S=$1; P=${2:-$(nproc)}; SC=${3:-1}
[ -n "$S" ] || { echo "kullanım: bash tools/paralel.sh <story> [parça] [ölçek]"; exit 1; }
cd "$(dirname "$0")/../engine"
O=../stories/$S/out; mkdir -p $O
[ -f ../stories/$S/audio/mix.wav ] || { echo "önce: python3 audio/mix.py ../stories/$S"; exit 1; }
node render.mjs $S --cues > /dev/null
read DUR FPS < <(python3 -c "import json;c=json.load(open('../stories/$S/audio/cues.json'));print(c['DUR'], c.get('fps', 30))")
N=$(python3 -c "print(round($DUR*$FPS))")
echo "$S: $N kare, $P parça, ölçek $SC"
pids=()
for ((i=0; i<P; i++)); do
  a=$(( N*i/P )); b=$(( N*(i+1)/P ))
  F=$(python3 -c "print($a/$FPS)"); T=$(python3 -c "print($b/$FPS)")
  node render.mjs $S --scale=$SC --from=$F --to=$T --name=${S}_p$i > $O/${S}_p$i.log 2>&1 &
  pids+=($!)
done
for p in "${pids[@]}"; do wait $p || { echo "bir parça başarısız; günlükler: $O/${S}_p*.log"; exit 1; }; done
: > $O/${S}_parcalar.txt
for ((i=0; i<P; i++)); do
  ffmpeg -y -loglevel error -i $O/${S}_p$i.mp4 -c:v copy -an $O/${S}_p${i}v.mp4
  echo "file '$(realpath $O/${S}_p${i}v.mp4)'" >> $O/${S}_parcalar.txt
done
ffmpeg -y -loglevel error -f concat -safe 0 -i $O/${S}_parcalar.txt -i ../stories/$S/audio/mix.wav -map 0:v:0 -map 1:a:0 \
  -c:v copy -c:a aac -b:a 256k -shortest $O/$S.mp4
rm -f $O/${S}_p*.mp4 $O/${S}_p*.log $O/${S}_parcalar.txt
echo "-> $O/$S.mp4"
