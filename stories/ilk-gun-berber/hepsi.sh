#!/bin/bash
# Bütün arka planlar tam kalitede, sonra videolar, sonra rozetler.
cd "$(dirname "$0")"; ../../kutuphane/film.sh plaka berber.cpp && ../../kutuphane/film.sh video berber.cpp && rm -rf plan/ham && python3 rozet.py && echo BITTI
