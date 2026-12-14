#!/bin/bash
# paralel.sh — the vertical film in parallel parts: one headless Chrome per CPU core, each rendering its own stretch of the
# film (Chrome draws WebGL in software here and fills one core, so one process alone leaves the other cores idle).
# Parts are joined without re-encoding, the full mix is laid under them, then dikey.py --yerel burns the subtitles.
#   bash paralel.sh <story> [parts]        (run in engine/; parts defaults to the number of cores)
#   -> stories/<story>/out/<story>_dikey.mp4   (1080x1920, sound, subtitles)
# Needs audio/mix.wav (python audio/mix.py ../stories/<story>) and the DIKEY table in story.js.
set -e
S=$1; P=${2:-$(nproc)}
[ -n "$S" ] || { echo "kullanım: bash paralel.sh <story> [parça]"; exit 1; }
cd "$(dirname "$0")"
O=../stories/$S/out; mkdir -p $O
[ -f ../stories/$S/audio/mix.wav ] || { echo "önce: python audio/mix.py ../stories/$S"; exit 1; }
node render.mjs $S --cues > /dev/null
read DUR FPS < <(python3 -c "import json;c=json.load(open('../stories/$S/audio/cues.json'));print(c['DUR'], c.get('fps', 30))")
N=$(python3 -c "print(round($DUR*$FPS))")
echo "$S: $N kare, $P parça"
pids=()
for ((i=0; i<P; i++)); do
  a=$(( N*i/P )); b=$(( N*(i+1)/P ))
  F=$(python3 -c "print($a/$FPS)"); T=$(python3 -c "print($b/$FPS)")
  node render.mjs $S --dikey --scale=0.75 --from=$F --to=$T --name=${S}_p$i > $O/${S}_p$i.log 2>&1 &
  pids+=($!)
done
for p in "${pids[@]}"; do wait $p || { echo "bir parça başarısız; günlükler: $O/${S}_p*.log"; exit 1; }; done
: > $O/${S}_parcalar.txt
for ((i=0; i<P; i++)); do
  # a part with sound already muxed (mix.wav exists) -> take only its picture
  ffmpeg -y -loglevel error -i $O/${S}_p$i.mp4 -c:v copy -an $O/${S}_p${i}v.mp4
  echo "file '$(realpath $O/${S}_p${i}v.mp4)'" >> $O/${S}_parcalar.txt
done
ffmpeg -y -loglevel error -f concat -safe 0 -i $O/${S}_parcalar.txt -i ../stories/$S/audio/mix.wav -map 0:v:0 -map 1:a:0 \
  -c:v copy -c:a aac -b:a 256k -shortest $O/${S}_dikey_ham.mp4
python3 dikey.py ../stories/$S $O/${S}_dikey_ham.mp4 $O/${S}_dikey.mp4 --yerel
rm -f $O/${S}_p*.mp4 $O/${S}_parcalar.txt
echo "-> $O/${S}_dikey.mp4"
