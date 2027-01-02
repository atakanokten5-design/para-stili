# Günlük skeç filmleri (cartoon-shorts + gerçekçi dünya)

Kullanıcının skeç videoları cartoon-shorts skill'i ve `kutuphane/` ile yapılır. İki seri var, her biri
zamanlanmış görevlerle önceden stoğa bölüm çeker (7c): Çizgi Evren'in "İlk Gün" serisi (`kanallar/ilk-gun.md`, yayın 19:00) ve Şafak
Sayar (`kanallar/safak-sayar.md`, yayın 13:00). Profilde sesler, karakterler, setler ve teslim yazar. Profil bu dosyayla çelişirse profil geçerlidir.

Önce aşağıdaki "Video stili" bölümünü oku.

## Video stili: cartoon-shorts + gerçekçi dünya (kullanıcı, 2027-01-01: "tüm görevleri bu skille göre uygula, saatler aynı kalsın")

Bütün yeni bölümler ve filmler bu stille yapılır. Aşağıdaki "cizgi-hikaye" bölümü ve 5, 6, 7'nin araç notları yalnız eski
videoları düzeltmek içindir. Konu, metin, süre, ses bütçesi, lisanslı sesler, stok, saat ve yükleme kuralları aynen geçerlidir.

- **Önce analiz, sonra metin (kullanıcı, 2027-01-02).** Her çalışma, konu ve metinden önce `analiz/AKIS.md` dosyasını okur ve
  adımlarını uygular: kanal verisi, niş taraması, kanca seçimi, başlık ve açıklama denetimi (`yt-*` ve `ig-*` skill'leri).
- **Skill.** `cartoon-shorts` kullanıcının hesabında özel bir eklentidir. Lisansı paylaşmaya izin vermez: dosyaları bu depoya
  (herkese açık) ya da başka yere **asla** konmaz. Oturumda yoksa dur: kredi harcama, eski stille film yapma, kullanıcıya
  "cartoon-shorts eklentisini hesabına kaydet" de.
- **Önce oku.** Skill'in `SKILL.md`, `reference/directing.md`, `reference/names.md` dosyaları; bu depoda `STYLE.md` (kurallar
  ve sondaki kontrol listesi) ve `kutuphane/KATALOG.md`. Örnek sahne: `kutuphane/ornek/onlar.cpp`.
- **Görünüm.** Karakterler çizgi (skill'in kişileri: gus, ivy, leo, max); karakter dışındaki her şey Blender'da modellenmiş,
  gerçek malzemeli, gerçek gölgeli. Eksik eşya ya da mekân kutu ve silindirle geçiştirilmez: `esyalar.py` / `mekanlar.py` ve
  `gercek.py` (`T`) içinde ayrıntılı modellenir, KATALOG.md'ye yazılır, `otomasyon` dalına gönderilir.
  Kullanıcı 01.01.2027: "Yaptığın her videodaki modelleri kütüphanene ekle". Videoda kullanılan her yeni modelin `model/`, `blend/` dosyası ve
  KATALOG.md satırı dala gönderilmeden video bitmiş sayılmaz; aynı şey ikinci kez modellenmez.
- **Kadro.** Şafak Sayar: Kemal = leo, Murat = max, Çavuş = gus, üniforma `ortak.h` `dress()`. Diğer serilerde `ortak.h`
  kopyalanmaz: sahne dosyası `kutuphane.h`'yi alır ve kendi kıyafet işlevini yazar (Atakan kırmızı kep ve meslek kıyafeti,
  Ferhat kalın bıyık; dönem filminde dönem kıyafeti). Karakterin cinsiyeti sesine uyar.
- **Dosyalar.** `stories/<ad>/<film>.cpp` (`#include "../../kutuphane/ortak.h"`) ve `<film>_timing.txt`. Her plan
  `kutuphane::basla(ad)` ile başlar (örnekteki `C(...)`). `hold` varsayılan olarak 3,1 sn tutar: uzun planda `to` değerini ver.
- **Ses.** Anlatıcı ve replikler ElevenLabs'ten (bütçe ve sesler profilde), sırayla dizilir, hızlandırılmaz. Plan süreleri sese
  göre yazılır. Müzik ve efekt: `kutuphane/ses/`. Sonuç tek `mix.wav`, -14,5 LUFS.
- **Altyazı.** Var: en çok 2 kelime, STYLE.md 22, 23 ve 42. Rozet ve kartlar tabela ya da 2B yazı olarak.
- **Yapım sırası** (`kutuphane/film.sh`, uzun komutlar arka planda):
  1. `film.sh kur`
  1b. `denetle.sh <film.cpp>`: iç içe geçen ve boşlukta duran eşyayı bulur; 0 hatalı olmadan çizime geçilmez (STYLE 56).
  2. `film.sh plaka <film.cpp> --hizli`, sonra `film.sh kare <film.cpp> plan:0,plan:orta,plan:son`. Kareler tek tek incelenir,
     düzeltilir. Kompozisyon oturmadan tam kaliteye geçilmez.
  3. `film.sh plaka <film.cpp>` (tam kalite; iki kuyrukta toplam ~3 dk/plan), `film.sh video <film.cpp>` (~1,5 kare/sn).
  3b. Planlamadan önce `yakin.sh` ile her çekimin başı, ortası ve sonu büyütülür, temas yerleri tek tek kontrol edilir (STYLE 57 ve 58).
  4. `film.sh bitir <film.cpp> <mix.wav> "out/<Başlık>.mp4"`. Çıkan `kontrol/` sayfalarının **hepsine** bakılır (STYLE.md 40).
     Hata varsa yalnız o planın 3. adımı yinelenir. Kontrolden geçmeyen film yayınlanmaz.
- Aynı mekânda geçen planlar az sayıda set kullanır; 55 sn'lik film yaklaşık 2-3 saat sürer. Bir çalışmada en fazla 2 film;
  ikincisine yalnız ilki planlandıysa ve oturumda zaman varsa başlanır.
- Git'e girmez: `plaka/`, `plan/`, `out/`, `kontrol/`, mp4, skill dosyaları.

## ESKİ stil: cizgi-hikaye (yeni videoda kullanılmaz)

Yeni bölümler ve filmler artık para-stili motoruyla (`engine/`) değil, `cizgi-hikaye` skill'iyle yapılır:
`.claude/skills/cizgi-hikaye/SKILL.md` dosyasını oku ve onun 4. bölümündeki yapım adımlarını uygula. Örnek film:
`stories/eyfel-satan-adam/` (Paris 1925, 28 sn; `web/main.js` dünya, `web/roman.js` kadro, `web/story.js` planlar,
`audio.py` müzik ve efekt, `mix.py` seviye).

Bu dosyadaki ve profillerdeki kurallar aynen geçerli: konu seçimi, kaynak kontrolü, süre ve kanca, merak kesiti ve hızlı akış (satırın
etrafında sıkı kesim), ses bütçesi, lisanslı kütüphane sesleri, kuklanın cinsiyeti sesine uyar, stok ve yayın saatleri,
yükleme ve açıklama kuralları, "Asla alma" listesi. Değişen kısımlar şunlar:

- **Görünüm.** Dikey 1080x1920, 30 fps. Düz 2B fasulye kafalı karakter kartları, boyalı ve mürekkep çizgili 3B dünya
  (three.js, alan derinliği). Kâğıt kukla, `engine/render.mjs`, `paralel.sh`, `dikey.py` ve `DIKEY` pan/k tablosu artık
  kullanılmaz.
- **Kurulum.** `bash .claude/skills/cizgi-hikaye/kit/tools/setup.sh stories/<klasor>`. Kadro `web/roman.js`
  içindeki `OUTFITS` ile çizilir; her değişiklikten sonra `cat web/toonbase.js web/roman.js > web/toon.js`. Eyfel
  örneğinde silindir şapka, takım elbise ve kravat, el nesnesi (`holdR`/`holdL`: `letter`, `bag`), `shh`, `tip`,
  `give` pozları ve `blush` hazır.
- **Ses tek parça.** Anlatıcı (Barış, `eleven_v4`, `generations_count` 1) ve karakter replikleri ayrı kütüphane
  sesleriyle üretilir, sonra metin sırasıyla tek `voice.mp3` dosyasında art arda dizilir (aralar en fazla 0,15 sn).
  Sesler kesilmez, hızlandırılmaz, yeniden zamanlanmaz. Kelime zamanları ElevenLabs sonucundaki `words` alanından ya da
  `python3 timing.py voice.mp3 script.txt --out work` ile alınır. Film tam olarak ses kadar sürer (`TOTAL` = süre × 30).
- **Plan.** `work/PLAN.md`, sonra dünya (`web/main.js` içinde `// ---------- world ----------` ile
  `// ---------- cards ----------` arası), kadro ve `web/story.js` (SHOTS, kameralar, lens, oyuncular, efektler).
  Dar dikey kadraj: 4 m'de ve 40 derecede yatay genişlik yalnız ±0,8 m; karakterleri derinlikte diz.
- **Kareler.** `node render.mjs stills/a "<her planın ortası>"` ve `python3 sheet.py stills/a stills/sheet_a.jpg`.
  Temas sayfasına bak: kesik kafa, kadraj dışında kalan karakter, karanlık gece planı. Düzeltmeden render alma.
- **Yazı.** Altyazı yok (skill kuralı; kullanıcı isterse eklenir). "YANLIŞ" / "DOĞRU AMA…" kancası anlatıcının
  cümlesiyle ve görüntüyle verilir; kart gerekirse `fxAt` içinde 2B kart olarak 1,5 sn çizilir, üstünde altyazı olmaz.
- **Müzik ve efekt.** `audio.py` müziği (`music.wav`) ve efektleri (`sfx.wav`) yazar, sonra
  `python3 mix.py voice.mp3 music.wav sfx.wav`: müzik sesin tam −6 dB altında, efektler −6 dB ya da altında
  (çıktıdaki ölçümü kontrol et). Seriye uyan müzik: hafif, komik, majör (İlk Gün, Şafak Sayar), dönem filminde dönem
  havası (Eyfel'de musette valsi).
- **Render.** `mkdir frames` ve 3 paralel süreç: `node render.mjs frames 0-<N/3>` … (4 çekirdekte ~17 kare/dk,
  28 sn'lik film ~50 dk, 55 sn'lik film ~1,5 saat). Bitince Blender geçişi (aşağıda), sonra `finish.sh` → `out/<Başlık>.mp4`
  (loudnorm −14, CRF 17) ve `out/qa_sheet.jpg`. QA sayfasına ve videodan 4 kareye bak. Yükleme bu `out/*.mp4` ile yapılır.
- **Blender efekt geçişi (kullanıcı, 2027-01-01: "Blenderlıyı seçelim"; her filmde zorunlu).** Kareler bitince
  `pip install bpy` ve `apt-get install -y libegl1 libgl1 libegl-mesa0` (yoksa), sonra 3 paralel süreç:
  `python3 .claude/skills/cizgi-hikaye/kit/tools/canli.py frames frames_canli 0-<N/3>` … (kare başına ~1,4 sn).
  Parlama, sis parıltısı, renk canlılığı, hafif lens renk kayması ekler. Sonra `FRAMES=frames_canli bash
  .claude/skills/cizgi-hikaye/kit/tools/finish.sh "<Başlık>"`. Yayına giden video bu sürümdür. Gece planında bir kareye
  bak: parlama yüzü ya da yazıyı yutmamalı. `frames_canli/` git'e girmez.
- Bir çalışmada en fazla 2 bölüm (render süresi yüzünden); stok hedefi ve kredi sınırı değişmedi.

Bu yüzden aşağıda 5 (Sahneler), 6 (müzik dosyası `audio/muzik.py`), 7 (`--dikey`, `SEG`, rozetler `__VIEW`) ve 7b (Render) yalnız eski para-stili bölümleri düzeltmek içindir; yeni bölümde yerlerine yukarıdaki adımlar geçer. 7'deki merak kesiti ve hızlı akış kuralları geçerlidir.

## 1. Kurulum

Önce depoyu `add_repo` (owner `atakanokten5-design`, repo `para-stili`, access `push`) ile ekle, sonra:

```bash
git clone https://github.com/atakanokten5-design/para-stili && cd para-stili && git checkout otomasyon
bash tools/kurulum.sh
```

## 2. Bütçe

- ElevenLabs `account_get_usage`: kalan kredi 3000'den azsa hiçbir şey üretme, bildir ve dur. 
- `generations_count` 1. Bir üretimi asla tekrar başlatma: her başlatma ayrıca ücretlendirilir.
- Günlük ses bütçesi profilde yazar. Görsel üretme. vidIQ'nun ücretli araçlarını kullanma.

## 3. Metin ve satırlar

- Yapı (profildeki süreye uy):
  - Anlatıcı 1–2 cümleyle sahneyi kurar.
  - 1. yazı kartı vurucu cümleyi yazar.
  - Skeçin replikleri. Kaynak bir dokümansa **kelimesi kelimesine** oradaki gibi.
  - Sonda 2. yazı kartı ve anlatıcının tek cümlelik kapanışı.
- Sayılar yazıyla söylenir ("iki yüz kırk yedi").
- Parantez içi sahne notları seslendirilmez; kuklanın hareketine çevrilir.
- `voice/satirlar.json`: her satır `{id, kim, text}`. `kim` değerleri profildeki ses tablosundaki adlardır.
- `voice/ses.json` içinde `"ayri_sesler": true`.
- `voice/isimler.json`: `kim` → ekranda görünen ad (ör. `{"ogretmen_t02": "Kemal Hoca"}`). Dikey videoda konuşanın adı buradan
  yazılır. Anlatıcıya ad yazılmaz.

## 4. Sesler (ElevenLabs, model `eleven_v4`, `generations_count` 1)

- **Kuklanın cinsiyeti sesine uyar** (kullanıcı, 15.12.2026: bir filmde erkek kukla kadın sesiyle konuştu). Ses üretmeden
  önce her karakterin kuklasıyla sesini karşılaştır: erkek kuklaya erkek ses, kadın kuklaya kadın ses.
- Önce `creative_create_flow` ile bir akış aç (adı profilde) ve bütün üretimleri o akışa koy.
- Her karakterin replikleri için bir üretim yap; anlatıcı cümlelerini tek üretimde birleştir.
- Duygu etiketlerini az kullan (`[shocked]`, `[calmly]`). Etiket okunuşu bozuyorsa kullanma; etiketli bir replik bir kez yanlış okunup
  yeniden yapılmak zorunda kalındı. Yaşlı / ağır karakterlerde etiket kullanma.
- `creative_get_flow_run_status` ile bekle, mp3'leri indir (elevenlabsusercontent.com erişilebilir).
- Kelime zamanlarına göre ffmpeg ile satırlara kes: `voice/satir/<id>.wav`, mono, 48 kHz.
- `story.js` içindeki `LINES` ve konuşma pencereleri bu gerçek zamanlara göre yazılır.

## 5. Sahneler

- `stories/_sablon/` klasörünü `stories/<ad>/` olarak kopyala (`<ad>`: küçük harf, Türkçe karaktersiz, tireli).
- Seti en yakın mevcut setten türet. Setler profilde.
  Daha önce yapılmış bir seti (`stories/*/shots/*.js`) yeniden kullanmak serbest ve hızlıdır.
- Kukla görünümleri (spec) `engine/src/kukla.js` biçimindedir: `hair {style: short|side|fringe|curly|long, col}`,
  `hat {style: kep|skullcap|wide|..., col}` ya da `null`, `collar`, `coat`, `shirt`, `apron`, `pants`, `shoes`, `moustache`,
  `beard`, `glasses`, `brows: flat|sly|up`, `cheeks`. Karakterlerin spec'i profilde.
- Her sahnede tek sıcak ışık ve parlayan tek bir kahraman nesne olmalı.
- İsim etiketi (`nameLabel`) ve ipli etiket (`hangTag`) kullan. Yazı kartları `kart`.
- `node render.mjs <ad> --stills=...` ile her planın karesini al ve **bak**:
  - eller doğru yerde mi?
  - yazı okunuyor mu?
  - etiketler bir şeyin üstüne biniyor mu?
  Sorun varsa düzelt.

## 6. Fon müziği (her filmde zorunlu)

Kullanıcı Aşçı bölümünün müziğini beğendi ve bütün videolarda bu yaklaşımın kullanılmasını istedi.

- `stories/ilk-gun-asci/audio/muzik.py` dosyasını `stories/<ad>/audio/muzik.py` olarak kopyala. `mix.py` onu kendiliğinden okur.
- Tarz: sentezlenmiş, hafif komik fon müziği. Majör ton, 110–120 bpm, zıplayan bas (oom-pah), tahta blok, pizzicato ezgi.
- Müzik hikâyeyi izler: `section(t0, t1, şiddet, melody)` aralıklarını yeni filmin `SHOTS` zamanlarına göre yeniden yaz.
  - Açıklama ya da duygusal anda melodi çekilir, şiddet ~0,6.
  - Doruk ve mutlu anda ~1,1.
  - Vurucu sürprizden hemen önce müzik bir an durur ve "sönen" bir sweep çalar.
  - Kapanışta sakin (~0,45).
- Sonuçtaki çarpan `m * 1.7` kalsın. `mix.py` konuşma altında müziği zaten kısar.
- Kontrol: `ffmpeg -i audio/music.wav -af volumedetect` ortalaması konuşmadan ~10 dB aşağıda olmalı (ses ≈ −20 dB, müzik ≈ −30 dB).
- Döngülü sonda müziğin son iki ölçüsü tam `DUR`'da biter ve başa bağlanır, sönme yapılmaz (aşağıya bak).

### Döngülü son (her filmde)

Shorts sonunda video fark edilmeden başa dönsün, izleyici yeniden izlesin. Örnek: `stories/ilk-gun-asci/` (shot `d01`).

- Anlatıcının son cümlesi filmin ilk cümlesine bağlanan bir sorudur ("Peki bütün bunlar nasıl mı başladı?").
  Son cümlenin bitişiyle `DUR` arası ~0,15 sn; ilk satır 0,3 sn'de başlar.
- Son plan ilk planın setinde `loop: true` ile çekilir: story.js oyunculuğa `t - DUR` verir, kamera ilk planın ilk
  pozunda durur. Yani son kare, ilk karenin aynısıdır. `DUR × 30` tam sayı olmalı.
- Yorum çağrısı ("Sıradaki meslek ne olsun? Yorumlara yaz!") sesli değil, bir önceki planın üstünde yazı olarak durur.
- İlk planın sesi (cızırtı vb.) son planda da çalar, böylece ses de dikişsiz geçer.

## 7. Biçim: tam ekran dikey, merak kesiti, hızlı akış (kullanıcı, 2027-01-01)

Kullanıcı örnek `stories/ilk-gun-asci-hizli/` kurgusunu onayladı: "bu biçimde stoğu üret". Her bölüm böyle yapılır.

- **Tam ekran 9:16.** Film ortada küçük kutu değil, bütün ekranı kaplar: `node render.mjs <ad> --dikey`. Her plan
  `SHOTS[i].dikey = { pan, k }` ile kadrajlanır (pan: 16:9 genişliğinin kesri, + = sağ; k varsayılan 1.5, küçük k daha
  yakın). Konuşan yüz ve kahraman nesne pencerenin içinde kalır. 2B yazılar (etiket, rozet, yorum çağrısı) `globalThis.__VIEW`
  ile pencerenin içine yerleşir (örnek: `ilk-gun-asci-hizli/story.js` `rozet`, `kaynak.js` `ctaBanner`).
- **Merak kesiti (0–3 sn).** Film, hikâyenin en merak uyandıran anından 2–3,5 sn'lik bir kesitle açılır (örnekte patronun
  fişi). Kesit sonucu tam vermez, soru bırakır. Sonra kısa bir rozet ("1 SAAT ÖNCE", "SABAH", "3 GÜN ÖNCE") ve hikâye baştan.
  O an, hikâyede geldiğinde yeniden oynar. Serinin kendi kancası (İlk Gün: Ferhat'ın cümlesi ve "1. GÜN"; Şafak Sayar: soru)
  kesitten hemen sonra gelir.
- **Hızlı akış.** Plan, satırın etrafında sıkı kesilir: satır başlamadan en fazla 0,15 sn önce, bitince en fazla 0,2 sn sonra.
  Satırlar arasında boşluk yok; konuşmasız aksiyon planı en fazla 2 sn. Sahneyi yalnız tarif eden anlatıcı cümlesi
  (görüntü zaten gösteriyorsa) çıkar. Kart 1,5 sn. Her kesmede kısa kayma geçişi. Sesler asla hızlandırılmaz.
- **Nasıl kurulur.** Hikâyeyi önce doğrusal yaz (`kaynak.js`: planlar, satırlar, oyunculuk mutlak zamanla). `story.js`
  yalnız kaynaktan parçaları sırayla oynatır (`SEG = [[t0, t1, {pan, k}], ...]`; satırlar, efektler ve kart zamanları
  parçalara göre kendiliğinden taşınır). Kalıp: `stories/ilk-gun-asci-hizli/story.js`; onu kopyala, yalnız `SEG`'i yaz.
  Müzik (`audio/muzik.py`) yeni zamanlara göre yazılır. `DUR × 30` tam sayı olmalı.
- Döngülü son isteğe bağlı: son plan kesitin ilk karesine bağlanabiliyorsa yap; yoksa film finalde biter.

## 7b. Render

```bash
cd engine
node render.mjs <ad> --dikey --scale=0.5 --stills=<her parçanın ortası> --cols=7   # kadrajlara BAK
node render.mjs <ad> --cues && python3 audio/mix.py ../stories/<ad>
bash paralel.sh <ad> 4            # 4 parça paralel, 1080x1920, altyazı dikey.py --yerel ile
# -> stories/<ad>/out/<ad>_dikey.mp4
```

- Altyazı altta, uygulama düğmelerinin üstünde; siyah kart ve bölüm kartında altyazı yok (dikey.py bunu kendisi yapar).
- `tools/shorts.py` (kutulu eski biçim) artık kullanılmaz.
- Videodan 5 kare al ve bak: yüz kesik mi, yazı taşıyor mu, altyazı yazının üstüne biniyor mu. `ffprobe` ile süre ve ses.

## 7c. Stok ve yayın takvimi (kullanıcı, 2027-01-01: "stok yap, gün gün planla, çakışmasın")

Bölümler önceden üretilir ve her biri kendi gününe planlanır. Bir çalışma, aşağıdakilerden biri gerçekleşene kadar bölüm
üretmeye devam eder (her bölüm tamamlanıp commit'lenip planlandıktan sonra sıradakine geçilir):
ElevenLabs kalan kredisi 3000'in altına inerse, serinin stoku 14 günü doldurursa (`yayin` tarihi gelecekte olan bölümler)
ya da bu çalışmada 3 bölüm yapıldıysa.

Yeni bölümün günü: serinin planlı son bölümünden sonraki ilk gün (bugün değil; en erken yarın). Yayın saatleri
(Europe/Istanbul). Saatler vidIQ'nun Türkçe YouTube Shorts ve TikTok verisine göre seçildi (2027-01-01; hesabın kendi
verisi henüz yetmiyor, hepsi aynı saatte paylaşıldı):

| seri | hesaplar | saat |
|---|---|---|
| Para filmleri | Çizgi Evren (YouTube, Instagram, TikTok) | 09:00 |
| İlk Gün | Çizgi Evren (YouTube, Instagram, TikTok) | 19:00 |
| Şafak Sayar | Şafak Sayar (YouTube, Instagram, TikTok) | 13:00 |

Aynı hesapta iki paylaşım arası en az 4 saat. vidIQ'nun ücretsiz planı YouTube'a günde 3 yükleme izin verir; TikTok'ta da
bir limit var. Bir hedef limit yüzünden reddedilirse başka araca geçme, raporla.

## 8. Yükleme

Profildeki "Yükleme" bölümüne göre. Dosya barındırma her kanalda aynı:
`vidiq_video_upload` (localFile) ile `<ad>_dikey.mp4` dosyasını yükle, verilen komutu çalıştır, hazır olana kadar uploadId'yi
yokla ve `videoUrl` al.

## 9. Kaydet

- `stories/<ad>/` klasörünü `otomasyon` dalına commit'le ve gönder (`git push origin otomasyon`). `out/`, `audio/*.wav` gibi
  üretilen dosyalar `.gitignore` ile dışarıda kalır.
- Commit sonuna iki satır ekle: `Co-Authored-By: Claude <noreply@anthropic.com>` ve oturumun linki.
- Bitirirken kısa bir Türkçe rapor yaz (profilde ne olacağı yazar). Hata varsa yapılanı, hatayı ve kullanıcının ne yapması
  gerektiğini yaz. Ağ engeli çıkarsa ortam ayarını değiştirmeye çalışma, raporla.

## Yapma (bütün kanallar)

- Profilde yazan hesaplar dışında hiçbir yere paylaşım yapma.
- vidIQ'nun ücretli araçlarını kullanma.
- Gerçek kişi, marka, silah, şiddet, siyaset ya da din kullanma.
- Referans kanalın karakterlerini, haritalarını ya da grafiklerini kullanma (`STIL_KITABI.md` "Asla alma").
