# Günlük para-stili skeç filmleri

Kullanıcının skeç videoları bu depodaki para-stili motoruyla, kâğıt kukla stilinde yapılır. İki seri var, her biri
her gün bir zamanlanmış görevle bir bölüm çeker: Çizgi Evren'in "İlk Gün" serisi (`kanallar/ilk-gun.md`, 10:47) ve Şafak
Sayar (`kanallar/safak-sayar.md`, 16:41). Profilde sesler, karakterler, setler ve teslim yazar. Profil bu dosyayla çelişirse profil geçerlidir.

Önce `SKILL.md` ve `STIL_KITABI.md` dosyalarını oku. Örnek film: `stories/laleden-yapay-zekaya/`; yeni hikâye `stories/_sablon/` kopyalanarak başlar.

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

## 7. Render ve dikey video

```bash
cd engine
node render.mjs <ad> --cues && python3 audio/mix.py ../stories/<ad>
node render.mjs <ad> --name=<ad>
cd .. && python3 tools/shorts.py stories/<ad> stories/<ad>/out/<ad>.mp4 stories/<ad>/out/<ad>_shorts.mp4 \
  --baslik "<Skeç adı>" --kanal "<KANAL ADI>"
```

- `render.mjs` çıktısı `out/<ad>.mp4` değilse, `out/` içindeki en yeni mp4'ü kullan.
- Tam boy render yaklaşık 1,7 sn/kare sürer (30 sn film ≈ 26 dk). Uzun komutu arka planda çalıştır ve bitmesini bekle.
- **Siyah yazı kartında ve bölüm kartında altyazı yok** (kullanıcı, 15.12.2026): `tools/shorts.py` bu planlarda altyazıyı
  kendisi atlar. Videoda kartları ve her konuşan karakterin sesini kontrol et; biri bozuksa paylaşma.
- Shorts videosundan 3 kare alıp bak. `ffprobe` ile süre ve ses akışını kontrol et.

## 8. Yükleme

Profildeki "Yükleme" bölümüne göre. Dosya barındırma her kanalda aynı:
`vidiq_video_upload` (localFile) ile `_shorts.mp4` dosyasını yükle, verilen komutu çalıştır, hazır olana kadar uploadId'yi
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
