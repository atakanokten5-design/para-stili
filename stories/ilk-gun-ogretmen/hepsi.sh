#!/bin/bash
# Bütün arka planlar tam kalitede, sonra videolar, sonra rozetler.
cd "$(dirname "$0")"; ../../kutuphane/film.sh plaka ogretmen.cpp && ../../kutuphane/film.sh video ogretmen.cpp && rm -rf plan/ham && python3 rozet.py && echo BITTI
