#!/usr/bin/env bash
# Linux kurulumu: serbest yazı tipleri (OFL) + Windows yazı tipi adlarına takma adlar, motor paketleri, numpy.
# Depo kökünden çalıştır:  bash tools/kurulum.sh
set -e
cd "$(dirname "$0")/.."
mkdir -p ~/.local/share/fonts/para ~/.config/fontconfig
cp fonts/*.ttf ~/.local/share/fonts/para/
cp fonts/fonts.conf ~/.config/fontconfig/fonts.conf
fc-cache -f >/dev/null
(cd engine && npm install --silent)
python3 -c "import numpy" 2>/dev/null || pip install -q -r requirements.txt
echo "kurulum tamam: $(fc-match 'Segoe Print:bold')"
