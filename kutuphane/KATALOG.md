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

Yeni hayvan: `hayvan.py` içine anatomiyi yaz, `python3 hayvan.py <ad>`, `mekanlar.py` ve `gercek.py` (OZEL) içine ekle.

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
