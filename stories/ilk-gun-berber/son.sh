#!/bin/bash
# son.sh çekim... : değişen çekimleri tam kalitede yeniden çizer, rozetleri basar, filmi birleştirir.
cd "$(dirname "$0")"; K=../../kutuphane/film.sh
$K plaka berber.cpp $* && $K video berber.cpp $* && (cd plan/ham && for p in $*; do rm -f $p.mp4; done) && python3 rozet.py && $K bitir berber.cpp audio/mix.wav out/ilk_gun_berber_deneme.mp4 && echo BITTI
