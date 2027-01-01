#!/bin/bash
while pgrep -f "bash /home/user/yetenek/deneme3/tam.sh" > /dev/null; do sleep 5; done
bash /home/user/yetenek/kutuphane/onizleme/katalog_gercek.sh; ls /home/user/yetenek/kutuphane/blend_gercek | wc -l; ls /home/user/yetenek/kutuphane/onizleme/gercek | wc -l
