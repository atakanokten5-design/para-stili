# Eşya ve sahne kütüphanesi

Her şey bir kez yapılır, sonra buradan çağrılır. Eşyalar Blender 4.0 ile modellendi.

## Gerçekçi görünüm (bütün yeni videolarda bu kullanılır)
Eşyalar `gercek.py` içinde gerçek malzeme ve ayrıntı alır, `sahne.py` her çekimi Blender Cycles ile çizer. Karakterler çizgi kalır, gölgeleri gerçek ışıkla yere düşer.
1. Sahnede `bake(...)` yerine `kutuphane::kur(...)`, hareketli eşyada `w.add(...)` yerine `kutuphane::elde(w, eşya)` kullan; `hold` bunu kendi yapar. Çekimleri `joinShots` içine `kutuphane::basla(ad)` ile ekle (örnek: `ornek/onlar.cpp`).
2. `GERCEK=1 PLAKA=<klasör>` ile bir kez `stills` al: her çekimin eşya listesi `<klasör>/<çekim>.json` olur.
3. `python sahne.py <klasör> <çekim>... [--hizli]` arka planı ve eldeki eşyaları çizer (`--hizli` taslak).
4. Aynı değişkenlerle videoyu çiz. Kamera, eşya ya da yer değişirse 2 ve 3 yinelenir.

Kurulum: Python 3.13 içinde `pip install bpy==5.2.6 pillow numpy`. Yeni eşyanın malzemeleri `gercek.py` içindeki `T` tablosuna yazılır. Gerçekçi Blender dosyaları `blend_gercek/`, önizlemeler `onizleme/gercek/` içinde.

## Yeni sahnede kullanım
1. Sahne dosyasının başına: `#include "../kutuphane/ortak.h"` (üniformalar, avlu, oda, tabela, `hold`, çakışma denetimi hepsi içinde)
2. Durağan eşya: `g->add(esya("kazan", {x, y, z}, 0.95, {}, true));`
3. Elde tutulan eşya: `hold(*s.w, kisi, esya("kova"), false, [](double) { return vec3{0.5, 0.5, -0.25}; }, {0, 0.34, 0});` Sondaki değer tutma noktası.
4. Renk değiştirme: `esya("ranza", yer, 1, {}, true, {{"#cc3426", "#3f8f5a"}})`

## Eşyalar
| Ad | Nedir | Köken ve ölçü | Tutma noktası |
|---|---|---|---|
| kova | metal kova, ahşap saplı | ortası, 39 cm çap | {0, 0.34, 0} |
| cam | çam ağacı, 4,9 m | dibi | gövde yarıçapı 10 cm |
| agac | yapraklı ağaç, 4,2 m | dibi | |
| kozalak | çam kozalağı | ortası | |
| bot | bağcıklı asker botu, burnu +z | tabanın üstü | {0.06, -0.03, 0} |
| valiz | deri kayışlı valiz | ortası | {0, 0.26, 0} |
| takvim | yaprakları koparılmış takvim, yazısı ayrıca `decal` | ortası | {0.14, -0.2, 0.03} |
| pano | kıskaçlı yazı altlığı, kalemli | ortası | {0.08, -0.16, 0.03} |
| pano_bos | aynı altlık, kâğıdı düz ve boş: yazılı yakın plan için | ortası | {0.08, -0.16, 0.03} |
| cetvel | 62 cm cetvel | ortası | {0.08, -0.2, 0} |
| tabak | pilav ve kuru fasulye | ortası | {0.08, -0.01, 0} |
| saat | çalar saat, 05.30 | ortası | {0.15, -0.03, 0} |
| ranza | iki katlı, yataklı ve merdivenli, 2 m | dibi | |
| fener | el feneri, ışık -x yönünde | ortası | {0.03, 0, 0} |
| supurge | sap ve kıl süpürge | dibi | {0.03, 0.86, 0} |
| kazan | çorbalı karavana kazanı, kepçeli | dibi | |
| kelebek_kanat, kelebek_govde | kanat tek taraf; öbürü `scl = {-1, 1, 1}` | gövde | |
| tabela | ahşap çerçeve, `hang(...)` kullanır | ortası | |
| direk, direk_dip | tabela direği, dibinde taş ve çim | dibi | |
| cay | ince belli çay, tabağı ve kaşığıyla | dibi | {-0.03, 0, 0} |
| kavanoz | etiketli kavanoz | dibi | |
| cuval | patates çuvalı, ağzı açık | dibi | |
| rulo | boya rulosu, sapı aşağıda | rulo ortası | sapın alt yarısı |
| saksi | yapraklı saksı bitkisi | dibi | |

### Mekân parçaları (`mekanlar.py`)
| Ad | Nedir | Köken ve not |
|---|---|---|
| kisla | iki katlı kışla: kiremit çatı, panjur, perde, çiçeklik, kapı, tente | ön duvar z = 0, kapı x = 1.04; `{"#3f74b0", "#ffc45a!"}` ile pencereler yanar |
| zemin_tas | avlu taşı, 21.6 x 14.4 m, çatlak ve otlarla | üstü y = 0 |
| yemekhane | 27 m tek katlı yemekhane cephesi: boş sıvalı duvar, kapı, yağmur borusu, kiremit | ön yüz z = 0, boş duvar x -3,2..3,6, kapı x = -5,6 |
| islak_boya | duvara sürülmüş sarı ıslak boya şeritleri | sol alt köşe, duvar yüzünde |
| boya_kovasi | sarı boya dolu, kenarından akmış kova | dibi y = -0,16, sap y = 0,34 |
| el_arabasi | çuval yüklü el arabası, +x yönüne gider | tutma yerleri x = 0, y = 0,74, z = ±0,26 |
| soyacak | sebze soyacağı, elde | ortası |
| patates_yigini | patates yığını, çap 1,3 m | dibi |
| zemin_tahta | ahşap döşeme | `room()` rengini kendisi verir |
| oda_duvar | lambrili iç duvar, priz ve silmeler | `room()` rengini kendisi verir |
| pencere | perdeli iç pencere | cam ortası; `window()` radyatörle birlikte koyar |
| radyator, tavan_lambasi | oda eşyaları | dibi / abajurun altı |
| tezgah, raf | yemekhane tezgâhı, duvar rafı | dibi / üst yüzey +3 cm |
| duvar | harpuştalı blok duvar, 4.6 x 2.9 m | dip ortası |
| ilan_panosu, sokak_lambasi, bank, cop_kovasi, kenar_tasi, cimen | avlu eşyaları | dibi |

### Berber dükkânı

| ad | ne | köken ve ölçü |
|---|---|---|
| berber_koltugu | kırmızı deri, krom ayaklı berber koltuğu | dibi; oturak 0.56 m |
| onluk | oturanı örten mavi berber önlüğü, gerçek kumaş düşüşü (`kumas.py`) | koltuk merkezinin 0.76 m önü, zemin; `elde()` ile, karakterin önünde |
| berber_aynasi | ampullü kemerli ayna (gerçekten yansıtır) | cam ortası, duvar arkada |
| berber_tezgahi | mermer üstlü çekmeceli tezgâh, şişeler, havlular | dibi, arkası z = 0; 2.9 m, üstü 0.90 |
| berber_cephe | dükkân cephesi: tuğla, tente, vitrin, kapı; tabelası boş | dibi, ön yüz; tabela yazısı (-0.45, 3.28, z + 0.166), 3.44 x 0.48 |
| berber_diregi | kırmızı, mavi, beyaz berber direği | ortası, duvar |
| zemin_dama | siyah beyaz karo döşeme | üstü y = 0 |
| vantilator | ayaklı eski vantilatör, kanatsız ve ön kafessiz | dibi; kanat ekseni 1.30 m |
| vantilator_kanat, vantilator_kafes | pervane ve ön kafes | göbek ortası; kanat `elde()` ile düz döner |
| vantilator_ayak, vantilator_bas | vantilatörün iki parçası | dibi; baş ayrı döner |
| makas_acik, makas_kapali | berber makası | perçin; ağız +x, sapı x = -0.103 |
| tarak, el_aynasi | bağa tarak, saplı ayna | ortası / cam ortası, sapı -0.27 |
| peruk, kasket | siyah kabarık peruk, yünlü kasket | baş ortası / dip ortası |
| bez, para | sarı cam bezi, dört kâğıt para | tutma yeri |

### 1518, Strazburg (dönem filmi; örnek: `claude/festive-turing-ftkna3` dalında `stories/dans-vebasi-1518`)

| ad | ne | köken ve ölçü |
|---|---|---|
| ahsap_evler | ahşap karkaslı, cumbalı üç ev, kurşunlu pencereler, kiremit çatı | dibi, ön duvar z = 0; 13.4 x 7.4 m; kapılar x = -3.35, 1.05, 4.9; gece `{"#3f74b0", "#e08a30!"}`, fenerler `{"#ffe6a8", "#e8983c!"}` |
| arnavut_kaldirimi | taş kaldırım, ot ve saman | üstü y = 0; 12.6 x 11 m |
| tahta_sahne | flamalı meydan sahnesi | dip ortası; 3.9 x 2.0 m, üstü 0.55 |
| meclis_duvari | meşe lambrili oda duvarı, kemerli pencere, kitaplık, tavan kirişleri | yüz z = 0; 9.6 m; `zemin_tahta` ile |
| mese_masa | kitaplı, hokkalı, şamdanlı meclis masası | zemin ortası; 1.9 m, üstü 0.80 |
| dag_yolu | toprak yol, çit, çayır, ormanlı tepeler | yolun ortası; `cimen` ve `cam` ile |
| tahta_araba, araba_tekeri | saman yüklü at arabası, tekeri ayrı döner | zemin ortası, taban 0.66 / göbek; teker yeri (0.05, 0.5, +0.68) |
| trampet, tokmak | ipli davul, tokmağı | ortası / tutma yeri, baş +x |
| zurna | ahşap zurna, ağızlık yukarıda | ortası; 46 cm; karakterin en az 0.3 m önünde, yoksa kararır |
| kepce, cekic, ekmek, fici | çorba kepçesi, marangoz tokmağı, köy ekmeği, meşe fıçı | sap ortası / tutma yeri / ortası / dibi |

Kalabalık: aynı motor kişisi her çizimden önce başka kıyafetle giydirilir (`dans.cpp`, `kadro()` ve `Sahne::bitir`). Dans: `dans(...)`, vuruş 8 kare.

### 1919, Boston (dönem filmi; örnek: `claude/festive-turing-ftkna3` dalında `stories/pekmez-seli`)

| ad | ne | köken ve ölçü |
|---|---|---|
| tugla_evler | yangın merdivenli, dükkânlı, üç katlı tuğla evler | dibi, ön duvar z = 0; 13.3 m; gece `{"#3f74b0", "#3c1603!"}` |
| melas_deposu | perçinli, yarısı kahverengiye boyanmış dev çelik tank | dibi, ön nokta z = 0 |
| boyaci_iskelesi, boya_fircasi, melas_bakraci | asma iskele, geniş fırça, sızan melas dolu bakraç | tahtanın üstü / tutma yeri |
| melas_dalgasi | sokağı dolduran melas dalgası, içinde kalas ve sac | ön eteğin ortası; 9 x 3.4 m; `duruslar` ile kare kare ilerler |
| melas_golu | selden kalan göl, tuğla, kalas, şapka | ortası, üstü y = 0.03 |
| kursu | meşe kürsü, üstünde kâğıtlar | dibi; karakterin 0.5 m önüne `elde()` ile |
| gazete, buyutec | katlı gazete, pirinç büyüteç | tutma yeri |
| percin_parca, sac_levha | fırlayan perçin ve levha | ortası |

### 1859, San Juan Adası (dönem filmi; örnek: `claude/festive-turing-ftkna3` dalında `stories/domuz-savasi`)

| ad | ne | köken ve ölçü |
|---|---|---|
| domuz_yer, domuz_cigne, domuz_bak | pembe domuz, üç duruş: yerde, çiğner, kameraya bakar; gerçek kıl ve deri | ayaklarının ortası, başı +x; 1.5 m; `elde()` ile (örnek: `domuz(...)`) |
| patates_bahcesi, patates | karıklı tarla, fideler, yarma çit / elde patates | tarlanın ortası, yüzey 0.06; 6.4 x 3.2 m / tutma yeri |
| kutuk_ev | kütük yerleşimci evi, taş baca | ön duvarın dibi, kapı x = -0.9; 5.2 x 4 m |
| sahil | çayır düzlüğü, kumsal, **dalgalı deniz**, ormanlı adalar | düzlüğün ortası, yüzey 0; deniz z < -11 |
| cadir, top | ordu çadırı (kumaş benzetimli), sahra topu | ön yüzün dibi / dingilin altı, namlu +x |
| savas_gemisi | üç direkli, yelkenli savaş gemisi | su hattının ortası, y = -0.98; 11 birim, pruva +x |
| guverte | gemi güvertesi, küpeşte, direk, çarmıh, arkada dalgalı deniz | güvertenin ortası, yüzey 0 |

### 1960'lar, gizli servis (örnek: `claude/festive-turing-ftkna3` dalında `stories/akustik-kedi`)

| ad | ne | köken ve ölçü |
|---|---|---|
| kedi_otur, kedi_bak, kedi_bak2, kedi_uyur, kedi_yuru1..4 | tekir kedi: oturur, sağa ya da sola bakar, uyur, dört kare yürür | dibi, başı +x; oturunca 0.42 m; sahnede 1.15 ölçek |
| minibus | 1960'lar gözetleme minibüsü; gerçek kapı, cam, çamurluk | tekerleklerin altı, burnu +x; 4.3 x 2 m |
| buro_masa | ceviz masa; panel ziyaretçiye (-y), çekmeceler oturana | zemin ortası; üstü 0.76 |
| banker_lambasi, makara_teyp, dosya_dolabi | yeşil camlı lamba, makaralı teyp, dört çekmeceli dolap | dibi |
| ayakli_tahta | ayaklı tahta, yazı yüzü 1.5 x 1.0 m | ayakların ortası; yüz ortası 1.55 m |
| kedi_sepeti, mama_kabi, dosya | hasır sepet, mama kabı, karton dosya (sahnede 0.78 ölçek) | dibi / dibi / ortası |

Model denetimi: `onizleme/denet.py <ad> "x,y,z" "kamera>hedef"` (STYLE 55).

Yeni hayvan: `hayvan.py` içine anatomiyi yaz, `python3 hayvan.py <ad>`, `mekanlar.py` ve `gercek.py` (OZEL) içine ekle.

### Çağrı merkezi ve ev (örnek: `stories/ilk-gun-cagri-merkezi`)

| ad | ne, köken ve ölçü |
|---|---|
| telefon | Masa telefonu, ahizesiz; köken dibi, 0.26 x 0.24, yüzü -y. Yatak üstü 0.085. |
| telefon_kapali | Ahizesi yerinde duran masa telefonu; köken telefonun dibi. |
| ahize | Telefon ahizesi, ortası köken, boyu z yönünde 0.23, kulaklık yukarıda, iç yüzü -x; altında 0.75 m spiral kablo (ucu masanın arkasına iner). |
| ahize_sade | Kablosuz ahize; kablosu sahnede `kablo(...)` ile telefona bağlanır. Yeni sahnede bu kullanılır. |
| telefon_yatak, ahize_yatakta | Çalan telefon: gövde masada sabit, yalnız ahize kartı titrer (`dugum->name = "onde"`). |
| ahize_ev | Ahize, kablosu yana ve aşağı sarkıp telefon sehpasına uzanır (ev sahnesi, ahize 180 derece çevrili). |
| ahize_yatik | Masaya yatırılmış ahize, boyu x yönünde, iç yüzü aşağı; kablosu masada kıvrılır. Köken altı. |
| cagri_masasi | Çağrı merkezi masası 1.5 x 0.72, üstü 0.74; ön yüzü kumaş perde (-y). Köken: ön kenarın dibi; masa arkaya (+y) uzar. Ekran sağda, arkası kameraya. |
| mudur_masasi | Çağrı masasının ekransız hali; köken ön kenarın dibi. |
| ofis_koltugu | Tekerlekli ofis koltuğu, yüzü -y; oturak 0.50, sırt üstü 1.06. |
| cicek | Filmin yıldızı: terakota saksıda kırmızı sardunya, 0.46 m; köken dibi. |
| sulama_kabi | Galvaniz sulama kabı, emziği -x; tutma noktası köken (üst sap). |
| cerceve | Yaldızlı fotoğraf çerçevesi, içi 0.40 x 0.50, ortası köken, duvar arkada; fotoğraf yüzü y = -0.006. |
| zemin_hali | Karo halı 9.6 x 8.6 m, üstü y = 0. #5a6a78 / #50606e karolar. |
| su_sebili | Damacanalı su sebili, 1.35 m; yüzü -y, köken dibi. |
| bolme_sirasi | Arka sıra: 4.4 m uzunluğunda kumaş ofis bölmesi, 1.35 m; iğneli notlar, arkasında iki ekran tepesi. Köken dip ortası, yüzü -y. |
| modem | İnternet modemi, iki antenli; köken dibi, 0.24 m. #4f9a5a! ile ışıkları yanar. |
| priz | Duvar prizi, ortası köken, yüzü -y, 0.10 m. |
| fis | Elektrik fişi, pimleri +y; köken gövde ortası, kablosu aşağı sarkar. |
| fis_ucu | Fişin kablosuz hali; kablosu `kabloDuz()` ile iki ucundan bağlanır (fiş ve priz/modem), boşta uç kalmaz. |
| berjer | Kulaklı berjer koltuk, çiçek düğmeli, yüzü -y; oturak 0.46, sırt 1.12. #b8674a döşeme. |
| sehpa | Yuvarlak ahşap sehpa, dantel örtülü; 0.52 çap, üstü 0.56. |

### Sınıf (örnek: `stories/ilk-gun-ogretmen`)

| ad | ne, köken ve ölçü |
|---|---|
| okul_sirasi | İki kişilik okul sırası masası 1.25 x 0.44, üstü 0.70; ön yüzü ahşap panel (-y). Köken: ön kenarın dibi, masa arkaya uzar. |
| okul_oturagi | Sıranın oturağı, sırtlıklı; 1.15 m, oturak 0.42. Köken dip ortası, yüzü -y. |
| kara_tahta | Yeşil yazı tahtası 2.5 x 1.2 (iç), ahşap çerçeveli, tebeşirli. Köken iç yüzün ortası, duvar arkada; yazı yüzü y = -0.012. |
| ogretmen_masasi | Çekmeceli ahşap masa 1.35 x 0.62, üstü 0.76; ön yüzü (-y) oymalı panel. Köken: ön kenarın dibi, masa arkaya uzar. |
| kitaplar | Altı kitaplık yığın, 0.30 m; köken dibi. |
| ders_kitabi | Dik duran kalın ders kitabı 0.24 x 0.32 x 0.065, kapağı -y; ortası köken, kapak yüzü y = -0.034. |
| kagit | Kıvrık kenarlı kâğıt 0.21 x 0.297, ortası köken, yüzü -y (y = -0.001). |
| kalem | Kurşun kalem 0.19 m, ucu aşağıda (-z); köken tutma yeri. |
| masa_lambasi | Mafsallı masa lambası, 0.44 m; köken dibi, ışığı -x yönüne ve aşağı. |
| yerkure | Ayaklı yerküre, 0.40 m; köken dibi. |
| askilik | Sınıf askılığı 1.9 m: beş kanca, iki okul çantası, mont ve atkı. Köken rayın ortası, duvar arkada. |
| sinif_dolabi | Alçak sınıf dolabı 1.6 x 0.36, üstü 0.82: kitaplar, kavanozlar, oyuncak küpler. Köken dip ortası, arkası duvarda (y = 0). |

### Taksi ve cadde (örnek: `stories/ilk-gun-taksici`)

| ad | ne, köken ve ölçü |
|---|---|
| araba | Sıradan sokak arabası, farları ve stopları yanar; boya #f2b51e değiştirilir. Köken zemin ortası, burnu -y. |
| apartman_a, _b, _c, _d | Mahalle apartmanları (8.4, 7.4, 9.0, 8.0 m; 4, 5, 3, 4 kat): dükkân, balkon, çamaşır, ışıklı pencere. Ön yüz y = 0, köken dip ortası. |
| cephe_penceresi, _b, _c | Boş tuğla duvarı dolduran ev pencereleri: ışıklı kırmızı ve krem perdeli, karanlık mavi perdeli; çiçeklikli, 1.15 x 1.45. |
| sokak_yolu | On metrelik yol parçası: asfalt, bordür, kaldırım, şerit. |
| taksi | Sarı taksi, tamamı; 3.9 m, tavanı 1.86 m, burnu -y. Köken zemin ortası. Tavan lambası yazısı (0, -0.137, 2.015), 0.44 x 0.11; plaka yazısı (0, -2.072, 0.41). |
| taksi_ic | Yandan görünüşte karakterlerin arkasında kalan kabin: koltuklar, direksiyon, tavan, öbür yanın direkleri. Dış gövde yok: gövde yalnız taksi_yan'da, yoksa araba kayarken burun çift görünür. |
| taksi_on | Taksinin ön yarısı (burun, ön cam çerçevesi, torpido, ön tavan): karakterlerin önünde durur. |
| taksi_arka | Taksinin arka yarısı ve koltuklar: karakterlerin arkasında kalır. |
| taksi_kabin | Arka koltuk çekimleri: kamera ön camın yerinde (y = -1.15, z = 1.42), arkaya bakar. Gövdenin arka yarısı, bütün iç döşeme ve tavanın tamamı; ön koltuk yok. |
| bebek_koltugu | Bebek oto koltuğu, yüzü -y; 0.38 en, 0.62 boy; köken altı, oturağın üstü 0.15, oturağın ön kenarı y = -0.17. |
| taksi_koltuk | Taksinin iki ön koltuğu, yerinde: şoför (x = 0.36) başlıklı, yanı alçak. |
| taksi_yan | Yandan görünüşte karakterlerin önünde duran kabuk: gövde, kapı çizgileri, iki yanın direkleri. Tekersiz (taksi_tekeri ayrı döner). |
| taksi_tekeri | Dönen teker, ortası köken, yüzü -y. |
| direksiyon | Direksiyon simidi, ortası köken, yüzü -y, 0.40 m; iki kollu. |
| taksimetre | Taksimetre 0.24 x 0.15, ekranı -y (yüz y = -0.046, ortası (0, 0.012), 0.19 x 0.075); köken dibi değil ortası. Bayrağı inik. |
| cadde | Cadde parçası: önde 12.6 x 3.6 m asfalt (üstü y = 0), arkada bordür ve 2.4 m kaldırım (üstü 0.12). Köken kaldırım kenarının altı; yol -y yönünde. |

Taksinin bütün çizgileri (omuz kromu, kapı altı kromu, çamurluk çıtası, kapı aralığı, dama şeridi) `_hatlar` ile gövde eğrisinden hesaplanır; önden ve yandan modeller aynı hattı kullanır. Yeni çizgi oraya eklenir, elle koordinat verilmez. `taksi_tekeri` gövdedeki kesik boşluğa (`_camurluk`) oturur.

Arabada oturan: gövde alt ucu 0,72 m (minder 0,75), karakter düzlemi minderin ön kenarının hemen önünde (z = -0,725), bacak 100 birim; bacak koltuğun kenarından sarkar. Bebek `bebek_koltugu`na oturur.

Giden arabanın çevresi: `kutuphane::YOL` doluysa `sahne.py` arkaya `sokak.py` mahallesini kare kare çizer (`taksi.cpp` içindeki `araba`).

Yandan geçen araba üç karttır: `taksi_ic` (karakterlerin arkası), `taksi_yan` (önü) ve iki `taksi_tekeri`; `taksi.cpp` içindeki `yanTaksi` kurar. Dış gövde yalnız `taksi_yan`'dadır. Kartın düzlemi `sahne.py` içindeki `DUZLEM`, karakterin önünde duran büyük eşya `ONDE` listesindedir.

`ilkgun.h`: İlk Gün serisinin ortak karakterleri (kırmızı kep, Ferhat'ın bıyığı), kıyafet giydirme (`giy`), oturtma (`otur`), elde tutma (`tut`, `tutD`) ve sahne kurma (`bos`, `kamera`).

## Ortak araçlar (dönem filmi)

- `cizgi.h`: kadro (`KADRO["ad"] = {motor kişisi, Cast}`), dönem kıyafetleri (elbise, tunik, takim, tulum, palto, asker), şapkalar (bone, bere, hasir, kasket, fotr, kep), `Sahne` (kim / bitir), `kamera`, `tut`, `duruslar`, `salla`. Örnek: `pekmez.cpp`.
- `plan_ortak.py`: seslendirme parçalarından çekim süresi, altyazı ve ses işaretleri (`plan.py` içinden `kur(...)`).
- `bak.sh <film> <çıktı.jpg> <sütun> çekim:saniye ...`: istenen karelerden kontrol sayfası.

Hazır avlunun tamamı tek satır: `kutuphane::avlu(s, gece)` ya da `yard(...)`. Hazır oda: `room(...)`, `window(...)`, `bunk(...)`.

Önizleme: `onizleme/katalog1.png`, `katalog2.png`, `katalog3.png`

## Yeni eşya ekleme
`esyalar.py` (mekân ise `mekanlar.py`) içine bir fonksiyon yaz, `ALL` listesine ekle, sonra:
`blender -b -P esyalar.py -- yeni_ad` ve `./katalog.sh yeni_ad:0` ile bak.
Blender yoksa: `apt-get install -y --no-install-recommends blender python3-numpy`

## Dosyalar
- `esyalar.py`, `mekanlar.py`: bütün modellerin tarifi, `blend/`: Blender dosyaları, `model/`: motorun okuduğu dosyalar
- `kumas.py`, `kumas/`: kumaş benzetimi ve sonucu (`blender -b -P kumas.py`)
- `kutuphane.h`: model okuyucu, `ortak.h`: karakter kıyafetleri, mekânlar, tutma ve çakışma kuralları
- `ses/`: müzik ve ses karışımı, `ornek/`: 10 sahnenin kodu, `STYLE.md`: ölçüler ve kurallar
- Sahneleri render etmek için ayrıca `cartoon-shorts` skill'i gerekir, bu pakette yok.

### Patates nöbeti (örnek: `stories/safak-patates`)

| ad | ne | köken ve ölçü |
|---|---|---|
| kabuk_dagi, kabuk_tepesi | kalın kesilmiş patates kabuğu yığını, içinde atılmış bütün patatesler | zemin ortası; 1.5 x 0.82 m / 0.9 x 0.34 m |
| kabuk_kalin, kabuk_serit | tek kalın kabuk parçası (kabuklu yüzü -y); tül gibi sarkan sarmal kabuk | ortası, 14 cm / üst ucu, 0.62 m |
| patates_soyuk, patates_zar, patates_copu | soyulmuş bütün patates; zar kadar küp; kibrit çöpü kadar | ortası / ortası, 3.2 cm / alt ucu, 7.5 cm |
| kazan_bos, kazan_kapak | dibinde üç küp patates olan boş kazan; kulplu kapağı | dibi, kazan ile aynı ölçü / kenar hizası, kulp +0.10; kapak yeri dip + 0.41 |
