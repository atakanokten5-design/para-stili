# Günlük üretim: her gün 09:00'da bir film, onaysız yayın

Çizgi Evren hesapları (YouTube, Instagram, TikTok) için listelist.com'daki 35 bilgiden her gün bir film yayınlanır. Sıra,
durum ve hesap kimlikleri `uretim/kuyruk.json` dosyasında.

Zamanlanmış görev **Üretim** (günde iki kez) yeni bir oturum açar, bu dosyadaki 0–6. adımları uygular, bir film üretir
ve onu **onay sormadan** kendi gününün 09:00'una planlar (`durum: "planlandi"`). Stokta `stok_hedefi` kadar gelecek
tarihli film varsa yeni film başlatmaz.

**Stok modu (kullanıcı, 2027-01-01: "stoğu üret, limit bitene kadar çalış, gün gün planla, çakışmasın").** Bir çalışma
film bitirip planladıktan sonra durmaz, sıradakine geçer; şunlardan biri olunca durur: ElevenLabs kalan kredisi 3000'in
altında, stok `stok_hedefi` (14) dolu, ya da bu çalışmada 3 film yapıldı. Yayın saatleri ve çakışma kuralı
`otomasyon` dalındaki `OTOMASYON.md` 7c'de: para filmi 09:00, İlk Gün 13:00 (ikisi de Çizgi Evren), Şafak Sayar 11:00
(kendi hesapları). Saatler vidIQ'nun Türkçe Shorts ve TikTok verisine göre seçildi; hesabın kendi verisi henüz yetmiyor.

Kullanıcı 14.12.2026'da "yayın için onay sorma" dedi (`kuyruk.json` → `onay`). Haftalık toplu onay kalktı.

## Önce analiz, sonra metin (kullanıcı, 2027-01-02)

Film seçmeden ve metin yazmadan önce `otomasyon` dalındaki `analiz/AKIS.md` uygulanır (`../para-stili-otomasyon/analiz/AKIS.md` ya da
`git show origin/otomasyon:analiz/AKIS.md`): kanal verisi `analiz/cizgi-evren.md`, niş taraması `analiz/nis.py para-film`, kanca seçimi, başlık ve
açıklama denetimi. `kuyruk.json`'daki `fikir` filmleri analize göre sıralanır, sonra ilki alınır. Film klasörüne `analiz.md` yazılır.

## Video stili: cizgi-hikaye (kullanıcı, 2027-01-01: "bu skill artık para stili yerine, bütün otomasyonlara")

Yeni bölümler ve filmler artık para-stili motoruyla (`engine/`) değil, `cizgi-hikaye` skill'iyle yapılır:
`.claude/skills/cizgi-hikaye/SKILL.md` dosyasını oku ve onun 4. bölümündeki yapım adımlarını uygula. Örnek film:
`stories/eyfel-satan-adam/` (Paris 1925, 28 sn; `web/main.js` dünya, `web/roman.js` kadro, `web/story.js` planlar,
`audio.py` müzik ve efekt, `mix.py` seviye).

Bu dosyadaki kurallar aynen geçerli: konu seçimi, kaynak kontrolü, süre ve kanca, merak kesiti ve hızlı akış (satırın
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
- Bir çalışmada en fazla 2 film (render süresi yüzünden); stok hedefi ve kredi sınırı değişmedi.

## 0. Hazırlık

- `AGENTS.md` ve `.claude/skills/cizgi-hikaye/SKILL.md` dosyalarını oku (`SKILL.md` ve `STIL_KITABI.md` yalnız eski filmler için). Bütün kurallar geçerli: kaynak kontrolü, "Asla alma"
  listesi, inanç-nötr setler ve karelere bakmadan plan bitirmemek.
- `git checkout claude/festive-turing-ftkna3 && git pull`. Bu dal yoksa kullanıcının oturuma verdiği dalı kullan.
- `cd engine && npm ci` (node_modules yoksa).
- Kuyruğu güncel tut:
  - Durumu `planlandi` olup yayın saati geçmiş filmleri `vidiq_social_post_status` ile kontrol et. Yayınlandıysa
    `durum: "yayinda"` yap, hata varsa kullanıcıya yaz.
  - Durumu `hazir` olan eski taslak varsa (onaysız yayından önce kalmış): yayın saati gelecekteyse
    `vidiq_social_post_publish` ile planla ve `planlandi` yap; geçmişse onu ve sonrakileri birer gün ileri kaydır
    (`vidiq_social_post_draft_update`), sonra planla.
- Stok: `yayin` tarihi gelecekte olan `hazir` ve `planlandi` filmleri say. Sayı `stok_hedefi` veya üstündeyse yeni film
  başlatma; kısa rapor yaz ve bitir.
- Film seç: önce `metin` ya da `hazirlaniyor` durumundaki ilk film, yoksa `bekliyor` durumundaki ilk film.

## 1. Kaynaklar ve metin (bekliyor → metin)

Bütün filmlerin metni yazıldı (Aralık 2026): durumu `metin` olan filmin klasöründe `SCRIPT.md`, `KAYNAKLAR.md`,
`voice/satirlar.json` ve `voice/ses.json` hazır; bu adımı atla, yalnız "kontrol" notlu olguları kaynağından bir kez daha
doğrula. Ama süre ve kanca kuralı (aşağıda, "Süre ve kanca") hazır metinler için de geçerli: `voice/satirlar.json`
135 kelimeden uzunsa ya da açılış kuralına uymuyorsa, sesi üretmeden önce metni kısalt ve açılışı düzelt; `SCRIPT.md`'yi de
güncelle. Metnin kaynağı `uretim/metin/filmler_*.py`; değiştirirsen `python uretim/metin/gen.py . ` klasörleri yeniden yazar
(`story.js` ve setlere dokunmaz).

- Bilgiyi web'de en az iki kaynaktan kontrol et. Listelist'teki pek çok bilgi abartılı ya da yanlış. Yanlışsa film doğrusunu
  anlatır: "İnternette dolaşan bilgi şu. Gerçek şu." Bu kanal için iyi bir kanca.
- Para açısı varsa onu bul: fiyat, maliyet, pazar, ceza ya da ticaret. Yoksa zorlama, hikâyeyi aynı üslupla anlat.
- `stories/_sablon/` klasörünü `stories/<klasor>/` olarak kopyala ve şunları yaz:
  - `KAYNAKLAR.md`
  - `voice/satirlar.json`: `plan` alanlı satırlar. Hedef 50–60 sn ve 110–135 kelime.
    Sayılar `text` içinde okunuşla yazılır ("bin dokuz yüz on üç"). Böyle satırlara rakamlı `altyazi` alanı ekle
    ("1913"): dikey videonun altyazısı onu kullanır.
  - `SCRIPT.md`: plan tablosu.
- **Süre ve kanca (kullanıcı, 15.12.2026: "izleyici kaydırmayıp videomuzu izlesin").**
  - Film 50–60 sn. Bizim veride 63–77 sn'lik videolar neredeyse hiç sonuna kadar izlenmedi.
  - İlk cümle (0–2 sn) iddiayı doğrudan söyler: "Bunu biliyor muydun?", "Hiç düşündün mü?" gibi girişler yok. Örnek:
    "Frizbinin mucidinin külleri frizbi oldu."
  - Hemen ardından (2–3 sn) ekranda "YANLIŞ" ya da "DOĞRU AMA…" kartı. Düzeltme kancası bu kanalın en güçlü yanı.
  - İlk 3 sn'de görüntü hareketli olur; boş set, yavaş açılış ya da logo yok.
  - Giriş, arka plan ya da tekrar eden cümle kes. Her cümle yeni bilgi ya da yeni görüntü getirir.
- İskelet `STIL_KITABI.md` "Kurgu" bölümünden gelir: 0–2 sn sahne, ilk 8 sn'de kart, skeç ve bölüm kartı.
- **Merak kesiti ve hızlı akış (kullanıcı, 2027-01-01; onaylanan örnek `otomasyon` dalında `stories/ilk-gun-asci-hizli`).**
  - Film, hikâyenin en merak uyandıran görüntüsünden 2–3 sn'lik bir kesitle açılır (iddia cümlesi bu kesitin üstünde
    söylenir), sonra "YANLIŞ" / "DOĞRU AMA…" kartı ve hikâye baştan. Kesit sonucu tam vermez.
  - Planlar satırın etrafında sıkı kesilir: satırdan önce en fazla 0,15 sn, sonra en fazla 0,2 sn. Satır arası boşluk yok,
    konuşmasız plan en fazla 2 sn, kart 1,5 sn. Görüntünün zaten gösterdiğini anlatan cümle çıkar. Ses hızlandırılmaz.
  - Kurulum kalıbı: hikâyeyi doğrusal yaz, `story.js` kaynaktan parçaları sırayla oynatsın (`SEG`); örnek dosya
    `otomasyon` dalında `stories/ilk-gun-asci-hizli/story.js` (`git show origin/otomasyon:stories/ilk-gun-asci-hizli/story.js`).
- Son plan açılış planına bağlanabiliyorsa bağla (döngü). Örnek: `stories/postayla-bebek/shots/kapi.js`.
- Sağlık, fobi ya da ruh sağlığı konularında alay etme, saygılı anlat.

## 2. Setler ve sahneler (metin → hazirlaniyor)

- Setleri ve kuklaları `stories/postayla-bebek/` ile `stories/laleden-yapay-zekaya/` klasörlerinden ödünç al.
- Film **hep dikey** çizilir (kullanıcının kararı, 2026-12-14). Her planı dikey kontrol et:
  `node render.mjs <klasor> --dikey --stills=... --cols=9`. Okunmayan yazı, kesilen kafa ya da patlayan ışık bırakma.
- Dikey pencere 16:9 sahnenin ortasındaki dar bir dilimi gösterir (k=1,5'te genişliğin %47'si). Özne ortada değilse
  `story.js` içindeki `DIKEY` tablosuna planın `[pan, k]` değerini yaz:
  - `pan`: pencerenin merkezini 1920'nin `pan` katı kaydırır (özne x=1300'deyse pan ≈ (1300-960)/1920 = .18).
  - `k`: iki kişi uzak duruyorsa 1,8–2,0 (genişliğin %57–63'ü). 2,0'ı geçme: setin üstü ve altı biter, siyah şerit çıkar.
  - Önce yatay temas sayfası al (`--stills`, `--dikey` olmadan), öznenin yerini oradan ölç.
- **Kuklanın cinsiyeti sesine uyar** (kullanıcı, 15.12.2026: frizbide erkek kukla kadın sesiyle konuştu). `voice/ses.json`
  her karaktere `cinsiyet` yazar (`kadin` ya da `erkek`). `kadin` olan karakteri kadın kukla çiz (uzun saç, etek ya da
  elbise); `erkek` olanı erkek kukla. Rol açıkça erkekse (usta, kaptan, Morrison gibi gerçek bir adam) ve sesi `kadin`
  ise, sesi bir erkek sesiyle değiştir (Cem, Efe, Murat, Mustafa); tersi de geçerli. Kukla ile sesi ses üretmeden önce
  karşılaştır.
- İsim etiketleri, yazı kartları ve bölüm kartları dikeyde kendiliğinden yerleşir (kit.js). Sahneye elle yazdığın yazıları
  pencerenin içinde tut.

## 3. Ses (lisanslı hazır yapay ses; klon yok, gerçek kişi taklidi yok)

- Ses aracı ElevenLabs. Kullanılacak ses `kuyruk.json` → `ses.voice_id`: "Barış" (Baris - Warm and Unhurried, 14.12.2026'dan beri; önceki Alparslan), Türkçe anlatıcı,
  kütüphane sesi. Başka sesi yalnızca kullanıcı seçer.
- `satirlar.json` içindeki her satır için `creative_generate_speech` çağır:
  - `model_id`: `ses.model`, `generations_count`: 1, `prompt`: satırın metni.
  - Sayıları metinde yazıldığı gibi bırak; satırlar zaten okunuşla yazıldı.
  - Bütün satırları aynı flow'da üret: ilk çağrının `flow_id` değerini sonrakilere ver.
- `creative_get_flow_run_status` ile bitmesini bekle. Ses dosyasını curl ile `stories/<klasor>/voice/ham/<id>.mp3`
  olarak indir. `elevenlabsusercontent.com` adresine ağ izni var.
- Aynı üretimi tekrar başlatma. Başarısız olan satırı bir kez yeniden üret.
- Skeçteki her karakterin **kendi kütüphane sesi** var (perde kaydırma yok; kullanıcı "karakter sesleri kötü" dedi).
  `voice/ses.json`: `{"ayri_sesler": true, "sesler": {"<kim>": {"voice_id": "...", "ad": "..."}}}`. Seçilmiş sesler
  (Türkçe, kütüphane): Deniz 2w5twzryiFg9VNnXphRP (kadın), Cem XGmF8ef40uAmGiSNFK6y (rahat erkek), Murat
  exRx32NL158PW5v9XGp1 (orta yaşlı erkek), Efe nhdKQlPtAiGaPMemdVVb (genç erkek), Mustafa TjttUIReS7ilMpFyC37H (kalın),
  Ayse 3TVN4XRI2DCgooGeRXCC, Bade yLicw52DLpAN2Snhr13z. Örnek: `stories/postayla-bebek/voice/ses.json`.
- `python audio/ses.py ../stories/<klasor>` çalıştır.
  - Sesleri kırpar, yerleştirir ve `story.js` içindeki LINES değerini yazar.
  - Satırlar **hızlandırılmaz** (kullanıcı: hızlanmış anlatıcı kötü). Satır planından uzunsa sonrakiler kayar; "plandan
    geç" diyen satırlara göre planları ve DUR değerini uzat, `ses.py`'yi yeniden çalıştır.

## 4. Render ve dikey format

Komutlar `engine/` içinde çalışır:

```
node render.mjs <klasor> --cues
python audio/mix.py ../stories/<klasor>
bash paralel.sh <klasor>          # hızlı yol: çekirdek başına bir Chrome, parçalar birleşir, altyazı basılır
                                   # -> out/<klasor>_dikey.mp4 (aşağıdaki iki satırın işi; 4 çekirdekte ~3 kat hızlı)
# tek süreçle (yavaş, bir çekirdek):
node render.mjs <klasor> --dikey --scale=0.75 --name=<ad>_dikey_ham     # 810x1440, sesli; ~1,8 sn/kare
python dikey.py ../stories/<klasor> ../stories/<klasor>/out/<ad>_dikey_ham.mp4 ../stories/<klasor>/out/<ad>_dikey.mp4 --yerel
```

- Dikey video 1080x1920, tam ekran. Altyazı yukarıda: alt kenarı y 1460'ta (%76), 60 punto, satır başı 36 harf, platformların açıklama alanının ve
  sağdaki butonların dışında, koyu yarı saydam kutu üstünde. Başlık yok.
- Yayından önce deneme karesi: `node render.mjs <klasor> --dikey --stills=<t>` ve
  `python dikey.py ../stories/<klasor> ../stories/<klasor>/out/stills/s_<t>.png <cikis>.png --yerel --kare=<t>`.
- **Siyah yazı kartında ve bölüm kartında altyazı yok** (kullanıcı, 15.12.2026). `dikey.py` bu planlardaki altyazıyı
  kendisi atlar (`cues.json` → `kartlar`); `node render.mjs <klasor> --cues` güncel olmalı. Videoda kartları kontrol et.
- Yayından önce videoyu baştan sona kontrol et: her karakter konuşurken kuklası ile sesi aynı cinsiyette mi, kartlarda
  altyazı var mı, süre 60 sn'yi geçiyor mu. Biri bozuksa yayına gönderme.
- `ffprobe` ile süreye, sese ve çözünürlüğe bak.
- Dikey videodan 4 kare çıkar ve hepsine bak.
- Bir şey bozuksa yayına gönderme. Düzelt, düzeltemiyorsan kullanıcıya yaz.

## 5. Yayın taslağı (09:00, Europe/Istanbul)

- Yayın zamanı: kuyruktaki en son `yayin` tarihinden sonraki ilk gün, saat 09:00. O tarih yarından önceyse yarın 09:00.
  Format: `YYYY-MM-DDT09:00:00+03:00`. Üç hedefin **her birine** bu `publishAt` verilir.
- YouTube de o gün çıkmalı, üretildiği gün değil (eskiden YouTube hedefi taslak açılınca hemen yayınlandı, Instagram ve
  TikTok günler sonra). Yayından sonra YouTube hedefinin `scheduled` ve `scheduledFor` değerinin o gün olduğuna bak. vidIQ
  YouTube'u hemen yayınladıysa ya da ileri tarihe alamıyorsa, YouTube hedefini taslağa koyma; onun yerine Windsor
  `youtube_upload_video` (account 188008, video_url = vidIQ videoUrl, privacy_status "private", publish_at o gün 09:00+03:00,
  category_id "23", made_for_kids false, tags yok) kullan.
- `vidiq_video_upload` aracına `localFile` ile dikey videoyu ver. Aracın verdiği komutu çalıştır, sonra aynı araca
  `uploadId` ver.
- Açıklama kuralı (kullanıcı, 14.12.2026): sade, insan yazmış gibi, konuşma dilinde. Hashtag yok (`#Shorts` dahil),
  YouTube etiketi (`tags`) yok, emoji yok. Yapay zekâ kokan kalıp yok: "inanılmaz", "işte", "kaçırma", "bu videoda",
  "hiç düşündün mü", ünlem yağmuru, "X değil, Y" kalıbı, üçlü sıralama.
- `vidiq_social_post_draft_create` ile tek taslak oluştur. Medya bu video, `publishAt` yukarıdaki saat. Hedefler:
  - **YOUTUBE**:
    - `title`: 100 karakterden kısa, düz cümle.
    - `privacyStatus`: `public`.
    - `text`: 1–2 sade cümle, sonra "Kaynaklar:" ve 2–3 bağlantı.
  - **INSTAGRAM** ve **TIKTOK** `text`: tek kısa cümle.
  - **TIKTOK**:
    - `privacyLevel`: `PUBLIC_TO_EVERYONE`, `allowComment`: true.
    - `privacyLevel`, `allowComment`, `musicUsageConfirmed`, `isAiGenerated`: `kuyruk.json` → `tiktok` içindeki değerler
      (müzik onaylı, YZ etiketi kapalı; kullanıcının seçimi).
- Onay sorma: taslağı açar açmaz `vidiq_social_post_publish` çağır (`postId`, `revision`; kullanıcı 14.12.2026'da
  onaysız yayını istedi). Sonuçta üç hedefin de `scheduled` olduğuna bak; reddedilen hedefi bir kez düzeltip yeniden dene,
  olmazsa kullanıcıya yaz.
- Kuyruğu güncelle: `durum: "planlandi"`, `post_id`, `yayin: "<tarih saat>"`.
- `SendUserFile` ile dikey videoyu gönder (`status: "proactive"`): kısa başlık ve "<gün> 09:00'a planlandı" notu.

## 6. Kayıt

- Değişiklikleri commit'le ve aynı dala gönder. Videolar git'e girmez.
- Kısa bir rapor yaz:
  - Hangi film hazırlandı ve ne zaman yayınlanacak.
  - Hangi iddia düzeltildi.
  - Bozuk ya da atlanan bir şey var mı.

## Sınırlar

- Bir oturum tek film yapar. Film bitmezse durumu `hazirlaniyor` kalır, sonraki üretim oturumu kaldığı yerden devam
  eder. Stok biterse o gün yayın olmaz; bunu kullanıcıya söyle.
- Kaynakla doğrulanamayan bir rakamı filme koyma. "Anlatılana göre" ancak iddia gerçekten yaygın anlatılıyorsa kullanılır.
- Referans kanalın karakterleri, haritaları, grafikleri, adı ve sloganı kullanılmaz.
