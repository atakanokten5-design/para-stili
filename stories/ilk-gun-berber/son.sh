cd "$(dirname "$0")"; K=../../kutuphane/film.sh
$K plaka berber.cpp kesit1 kesit2 havayi son2 && $K video berber.cpp kesit1 kesit2 havayi son2 alay1 && rm -f plan/ham/kesit1.mp4 plan/ham/son2.mp4 && python3 rozet.py && $K bitir berber.cpp audio/mix.wav out/ilk_gun_berber_deneme.mp4 && echo BITTI
