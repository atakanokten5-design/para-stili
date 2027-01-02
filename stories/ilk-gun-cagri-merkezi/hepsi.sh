#!/bin/bash
# Bütün arka planlar tam kalitede, sonra videolar, sonra rozetler.
cd "$(dirname "$0")"; ../../kutuphane/film.sh plaka cagri.cpp && ../../kutuphane/film.sh video cagri.cpp && rm -rf plan/ham && python3 rozet.py && echo BITTI
