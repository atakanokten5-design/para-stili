#!/bin/bash
# Render kuyruğu bitince planları birleştirir, sesi ekler, temas kareleri çıkarır.
cd /home/user/yetenek/on
i=0; mkdir -p son; for x in "kova kova Bos_Kova" "danisma danisma Danisma" "sayim sayim Sayim" "takvim takvim Safak_Hesabi" "yatak yatak Yatak_Teftisi" "mintika mintika Mintika" "bot bot Bot" "tabak tabak Ikinci_Tabak" "kos kosbekle Kos_Bekle" "sag sagadon Saga_Don"; do set -- $x
printf "file '../plan/%s1.mp4'\nfile '../plan/%s2.mp4'\n" $1 $1 > son/$1.txt
ffmpeg -v error -y -f concat -safe 0 -i son/$1.txt -i ses/$2/audio/mix.wav -map 0:v -map 1:a -frames:v 90 -c:v copy -af afade=t=out:st=2.86:d=0.14 -c:a aac -b:a 192k -t 3 son/$3.mp4
echo $3 $(ffprobe -v error -show_entries stream=width,height,nb_frames:format=duration -of csv=p=0 son/$3.mp4 | tr '\n' ' ')
ffmpeg -v error -y -i son/$3.mp4 -vf "fps=5,scale=270:-1,tile=8x2" -frames:v 1 son/$1.png; done; true
