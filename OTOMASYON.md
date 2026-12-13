# Günlük para-stili skeç filmleri

Kullanıcının bütün skeç videoları bu depodaki para-stili motoruyla, kâğıt kukla stilinde yapılır. Her gün bir zamanlanmış görev
bir kanal için bir film çeker. Görev hangi kanal için çalıştığını söyler; o kanalın profilini `kanallar/` içinde oku:

| profil | kanal | skeç kaynağı | nereye |
|---|---|---|---|
| `kanallar/safak-sayar.md` | Şafak Sayar (askerlik) | Claude Doc "Şafak Sayar skeç fikirleri" | yalnız YouTube Shorts, Zapier ile |
| `kanallar/cizgi-evren.md` | Çizgi Evren (okul) | Claude Doc "Sınıf Hâlleri — Skeç Serisi" | Instagram + TikTok + YouTube, vidIQ ile zamanlanır |
| `kanallar/ilk-gun.md` | Çizgi Evren, "İlk Gün" serisi | Claude Docs senaryosu | paylaşılmaz, kullanıcıya indirme linki |

Bu dosya ortak adımları anlatır. Ses tablosu, karakterler, setler, başlık ve yükleme profildedir; profil bu dosyayla
çelişirse profil geçerlidir.

Önce `SKILL.md` ve `STIL_KITABI.md` dosyalarını oku. Örnek film: `stories/veresiye-defteri/` (Şafak Sayar skeç 21, 30,6 sn).

## 1. Kurulum

Önce depoyu `add_repo` (owner `atakanokten5-design`, repo `para-stili`, access `push`) ile ekle, sonra:

```bash
git clone https://github.com/atakanokten5-design/para-stili && cd para-stili && git checkout otomasyon
bash tools/kurulum.sh
```

## 2. Bütçe

- ElevenLabs `account_get_usage`: kalan kredi 3000'den azsa hiçbir şey üretme, bildir ve dur. Kredi üç görev arasında ortak.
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

- Önce `creative_create_flow` ile bir akış aç (adı profilde) ve bütün üretimleri o akışa koy.
- Her karakterin replikleri için bir üretim yap; anlatıcı cümlelerini tek üretimde birleştir.
- Duygu etiketlerini az kullan (`[shocked]`, `[calmly]`). Etiket okunuşu bozuyorsa kullanma: Veresiye Defteri'nde Ahmet Amca'nın
  etiketli replikleri yanlış okundu ve yeniden yapılmak zorunda kalındı. Yaşlı / ağır karakterlerde etiket kullanma.
- `creative_get_flow_run_status` ile bekle, mp3'leri indir (elevenlabsusercontent.com erişilebilir).
- Kelime zamanlarına göre ffmpeg ile satırlara kes: `voice/satir/<id>.wav`, mono, 48 kHz.
- `story.js` içindeki `LINES` ve konuşma pencereleri bu gerçek zamanlara göre yazılır.

## 5. Sahneler

- `stories/_sablon/` klasörünü `stories/<ad>/` olarak kopyala (`<ad>`: küçük harf, Türkçe karaktersiz, tireli).
- Seti en yakın mevcut setten türet. Örnek: `stories/veresiye-defteri/shots/kantin.js`. Kanalın setleri profilde.
  Daha önce yapılmış bir kanal setini (`stories/*/shots/*.js`) yeniden kullanmak serbest ve hızlıdır.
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

## 6. Render ve dikey video

```bash
cd engine
node render.mjs <ad> --cues && python3 audio/mix.py ../stories/<ad>
node render.mjs <ad> --name=<ad>
cd .. && python3 tools/shorts.py stories/<ad> stories/<ad>/out/<ad>.mp4 stories/<ad>/out/<ad>_shorts.mp4 \
  --baslik "<Skeç adı>" --kanal "<KANAL ADI>"
```

- `render.mjs` çıktısı `out/<ad>.mp4` değilse, `out/` içindeki en yeni mp4'ü kullan.
- Tam boy render yaklaşık 1,7 sn/kare sürer (30 sn film ≈ 26 dk). Uzun komutu arka planda çalıştır ve bitmesini bekle.
- Shorts videosundan 3 kare alıp bak. `ffprobe` ile süre ve ses akışını kontrol et.

## 7. Yükleme

Profildeki "Yükleme" bölümüne göre. Dosya barındırma her kanalda aynı:
`vidiq_video_upload` (localFile) ile `_shorts.mp4` dosyasını yükle, verilen komutu çalıştır, hazır olana kadar uploadId'yi
yokla ve `videoUrl` al.

## 8. Kaydet

- `stories/<ad>/` klasörünü `otomasyon` dalına commit'le ve gönder (`git push origin otomasyon`). `out/`, `audio/*.wav` gibi
  üretilen dosyalar `.gitignore` ile dışarıda kalır.
- Commit sonuna iki satır ekle: `Co-Authored-By: Claude <noreply@anthropic.com>` ve oturumun linki.
- Bitirirken kısa bir Türkçe rapor yaz (profilde ne olacağı yazar). Hata varsa yapılanı, hatayı ve kullanıcının ne yapması
  gerektiğini yaz. Ağ engeli çıkarsa ortam ayarını değiştirmeye çalışma, raporla.

## Yapma (bütün kanallar)

- Bir kanalın videosunu başka bir kanala yükleme. Şafak Sayar videosu Çizgi Evren'e, Çizgi Evren videosu Şafak Sayar'a asla.
- vidIQ'nun ücretli araçlarını kullanma.
- Gerçek kişi, marka, gerçek birlik/okul adı, silah, şiddet, siyaset ya da din kullanma.
- Referans kanalın karakterlerini, haritalarını ya da grafiklerini kullanma (`STIL_KITABI.md` "Asla alma").
