#!/bin/bash
# son.sh çekim... : değişen çekimleri tam kalitede yeniden çizer, rozetleri basar, filmi birleştirir.
cd "$(dirname "$0")"; K=../../kutuphane/film.sh
$K plaka cagri.cpp $* && $K video cagri.cpp $* && (cd plan/ham && for p in $*; do rm -f $p.mp4; done) && python3 rozet.py && $K bitir cagri.cpp audio/mix.wav out/"İlk Gün Çağrı Merkezi".mp4 && echo BITTI
