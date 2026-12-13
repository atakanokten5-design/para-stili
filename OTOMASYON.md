# Şafak Sayar günlük para-stili Shorts

Her gün bir Şafak Sayar skeci bu depodaki para-stili motoruyla filme çekilir ve yalnızca **YouTube Shorts** olarak
Şafak Sayar kanalına yüklenir. Instagram, TikTok ve başka platform yok. Kullanıcı otomatik yayını onayladı.

Önce `SKILL.md` ve `STIL_KITABI.md` dosyalarını oku. Örnek: `stories/veresiye-defteri/` (skeç 21, 30,6 sn).

## 1. Kurulum

```bash
git clone https://github.com/atakanokten5-design/para-stili && cd para-stili && git checkout otomasyon
bash tools/kurulum.sh
```

Önce depoyu `add_repo` (owner `atakanokten5-design`, repo `para-stili`, access `push`) ile ekle.

## 2. Skeçi seç

- Skeçler Claude Doc "Şafak Sayar skeç fikirleri" içinde: doc id `8597ec0d-5cfe-47f6-9014-8e9efe2c1bd0`, gövde düğümü
  `cff1041c-be12`.
- Başlığının sonunda "🎬" işareti olmayan en küçük numaralı skeçi al.
- Hiç kalmadıysa "Yedek fikirler" listesinin ilk maddesinden 4 sahnelik yeni bir skeç yaz. Kurallar dokümanın "Kurallar" bölümünde.
- Bittikten sonra başlığın sonuna ` 🎬 YYYY-AA-GG` ekle (düz metin ekleme; başka bir şeye dokunma).

## 3. Metin ve satırlar

- Yapı (25–45 sn, Shorts için 58 sn'yi asla geçme):
  - Anlatıcı 1–2 cümleyle sahneyi kurar.
  - 1. yazı kartı vurucu cümleyi yazar.
  - Skeçin replikleri **kelimesi kelimesine** dokümandaki gibidir.
  - Sonda 2. yazı kartı ve anlatıcının tek cümlelik kapanışı gelir.
- Sayılar yazıyla söylenir ("iki yüz kırk yedi").
- Parantez içi sahne notları (bayılır, ağlayarak…) seslendirilmez; kuklanın hareketine çevrilir.
- `voice/satirlar.json`: `kim` alanları `anlatici`, `kemal`, `murat`, `cavus`, `komutan`, `hasan`, `bora`, `sinan`, `emre`,
  `fatih`, `selin`, `ahmet`, `anne`, `pamuk`.
- `voice/ses.json` içinde `"ayri_sesler": true`.

## 4. Sesler (ElevenLabs, model `eleven_v4`, `generations_count` 1)

| kim | voice_id |
|---|---|
| anlatıcı | COdkz4ChuvAg2K6SjDgy |
| kemal | nhdKQlPtAiGaPMemdVVb |
| murat | JLJv5u1SSuJtCgq35Lbi |
| cavus | TjttUIReS7ilMpFyC37H |
| komutan | EuXxf1RPMiSQu5kjqwZR |
| hasan | 1FFHhxRxzSk9CuIG2VS6 |
| bora | N2FBE4YTmkEcLbmsoKSy |
| sinan | tgCTGyLaXXWb5TN6sS6N |
| emre | NDwg6QapgJ6ruwE4JhiC |
| fatih | wmrNHrMYqaw87bEKol5t |
| selin | FZJ4zgeZglyoYfEXB25q |
| ahmet | jSZVCUh9BpcfEReHzuUa |
| anne | 3TVN4XRI2DCgooGeRXCC |

- Önce `creative_create_flow` ile bir akış aç ve bütün üretimleri o akışa koy.
- Her karakterin replikleri için bir üretim yap; anlatıcı cümlelerini tek üretimde birleştir.
- Duygu etiketleri kullanılabilir: `[shocked]`, `[calmly]`, `[chuckles]`.
- Bir üretimi asla tekrar başlatma: her başlatma ayrıca ücretlendirilir.
- Pamuk için ses üretme. Ekranda "Miyav." yazısı yeter.
- Kredi bütçesi günde en fazla 350.
- `creative_get_flow_run_status` ile bekle, mp3'leri indir (elevenlabsusercontent.com erişilebilir).
- Kelime zamanlarına göre ffmpeg ile satırlara kes: `voice/satir/<id>.wav`, mono, 48 kHz.
- `story.js` içindeki `LINES` ve konuşma pencereleri bu gerçek zamanlara göre yazılır.

## 5. Sahneler

- `stories/_sablon/` klasörünü `stories/<skec-adi>/` olarak kopyala.
- Seti en yakın mevcut setten türet: `stories/veresiye-defteri/shots/kantin.js` örneği. Mekânlar:
  - koğuş: ranzalar, dolaplar
  - içtima alanı: akşamüstü ya da sabah ışığı
  - yemekhane: tepsi, kazan
  - nöbet kulübesi: gece, tek lamba
  - revir, telefon kulübesi, kantin
- Gündüz sahnesi de kullan. Hep gece olmasın.
- Karakter görünümleri (spec):
  - **Askerler:** `hat: { style: 'kep', col: '#5a5a3a' }`, haki gövde `#5c5c3c`.
  - **Kemal:** genç, saçı kısa.
  - **Murat:** kısa koyu saç.
  - **Çavuş Yılmaz:** bıyıklı, `brows: 'flat'`, kep biraz daha koyu.
  - **Komutan:** gri saç, koyu yeşil-gri ceket `#3f4632`, kep `#3a3f2c`.
  - **Hasan:** önlük (`apron`), şapkasız.
  - **Ahmet Amca:** kantin örneğindeki gibi.
  - **Doktor Selin:** beyaz önlük ceket `#ecebe6`, uzun saç.
  - **Anne:** başörtüsüz, sıcak renkli hırka.
- Her sahnede tek sıcak ışık ve parlayan tek bir kahraman nesne olmalı (çay bardağı, telefon ekranı, postal, tencere…).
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
cd .. && python3 tools/shorts.py stories/<ad> stories/<ad>/out/<ad>.mp4 stories/<ad>/out/<ad>_shorts.mp4 --baslik "<Skeç adı>"
```

`render.mjs` çıktısı `out/<ad>.mp4` değilse, `out/` içindeki en yeni mp4'ü kullan. Shorts videosundan 3 kare alıp bak.

## 7. Yükleme (yalnız YouTube)

- `vidiq_video_upload` (localFile) ile `_shorts.mp4` dosyasını yükle. Verilen komutu çalıştır, hazır olana kadar
  uploadId'yi yokla ve indirme URL'sini al. Bu adım yalnız dosya barındırmak için; vidIQ'da gönderi açma.
- Zapier `YouTubeV4CLIAPI` → `upload_video` ile Şafak Sayar kanalına yükle:
  - kanal: @safaksayar5, UCSw9bYyTfMEpe0WAJG5Bing; bağlantı 029fdb14-140d-821f-a27a-ec696ab89d0e
  - başlık: `<Skeç adı> 😂 #Shorts #askerlik #şafaksayar`, en fazla 100 karakter
  - açıklama: iki satır özet ve `#Shorts #askerlik #asker #şafak #komedi`
  - gizlilik: `public`, kategori: Comedy (23), çocuklar için yapılmadı
- Yükleme başarısız olursa bir kez daha dene. Yine olmazsa videonun vidIQ indirme linkini bildirimde ver.

## 8. Kaydet

- `stories/<ad>/` klasörünü `otomasyon` dalına commit'le ve gönder. `out/`, `audio/*.wav` gibi üretilen dosyalar
  `.gitignore` ile dışarıda kalır.
- Commit sonuna iki satır ekle:
  - `Co-Authored-By: Claude <noreply@anthropic.com>`
  - oturumun linki
- Bitirirken kısa bir Türkçe özet yaz: skeç, süre, YouTube linki, harcanan ElevenLabs kredisi.

## Yapma

- Instagram'a, TikTok'a ya da başka bir platforma yükleme.
- vidIQ'nun ücretli araçlarını kullanma.
- Gerçek kişi, gerçek birlik adı, silah, şiddet, siyaset ya da din kullanma.
- Referans kanalın karakterlerini, haritalarını ya da grafiklerini kullanma (`STIL_KITABI.md` "Asla alma").
