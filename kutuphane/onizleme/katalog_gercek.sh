#!/bin/bash
# Gerçekçi önizlemeler (iki kuyruk), ardından blend_gercek dosyaları ve tek sayfa katalog.
cd /home/user/yetenek/kutuphane/onizleme; Y=../../blender5/v/bin/python
A="kova kozalak bot valiz takvim pano cetvel tabak saat ranza fener supurge kazan tabela direk cay kavanoz kisla zemin_tas cam"
B="kelebek_kanat kelebek_govde direk_dip zemin_tahta oda_duvar pencere tezgah raf ilan_panosu kenar_tasi sokak_lambasi bank cop_kovasi cuval rulo duvar radyator tavan_lambasi saksi agac cimen"
($Y katalog_gercek.py $A; $Y ../gercek.py $A) > g1.log 2>&1 & ($Y katalog_gercek.py $B; $Y ../gercek.py $B) > g2.log 2>&1 & wait
grep -hE "^KAT|^OK|Error" g1.log g2.log | grep -v CUEW
