# Profil: Şafak Sayar (askerlik skeçleri)

Ortak adımlar `OTOMASYON.md` içinde. Bu dosya yalnız Şafak Sayar'a özgü olanları söyler.

- Günde 1 film, yalnız **YouTube Shorts**, Şafak Sayar kanalına. Instagram, TikTok ve başka platform yok.
- Kullanıcı otomatik yayını onayladı.
- Süre 25–45 sn; 58 sn'yi asla geçme.
- Ses bütçesi günde en fazla 350 kredi.
- ElevenLabs akış adı: `Şafak Sayar — YYYY-AA-GG — <Skeç adı>`.
- `shorts.py --kanal "ŞAFAK SAYAR"`.

## Skeç seçimi

- Skeçler Claude Doc "Şafak Sayar skeç fikirleri" içinde: doc id `8597ec0d-5cfe-47f6-9014-8e9efe2c1bd0`, gövde düğümü
  `cff1041c-be12`. Önce Docs `guide(items=["topic.index"])` oku.
- Başlığının sonunda "🎬" işareti olmayan en küçük numaralı skeçi al.
- Hiç kalmadıysa "Yedek fikirler" listesinin ilk maddesinden 4 sahnelik yeni bir skeç yaz. Kurallar dokümanın "Kurallar"
  bölümünde.
- Yükleme başarılı olunca başlığın sonuna ` 🎬 YYYY-AA-GG` ekle (düz metin ekleme; başka bir şeye dokunma).

## Sesler

| kim | ekranda | voice_id |
|---|---|---|
| anlatici | — | COdkz4ChuvAg2K6SjDgy |
| kemal | Kemal | nhdKQlPtAiGaPMemdVVb |
| murat | Murat | JLJv5u1SSuJtCgq35Lbi |
| cavus | Çavuş Yılmaz | TjttUIReS7ilMpFyC37H |
| komutan | Komutan | EuXxf1RPMiSQu5kjqwZR |
| hasan | Hasan | 1FFHhxRxzSk9CuIG2VS6 |
| bora | Bora | N2FBE4YTmkEcLbmsoKSy |
| sinan | Sinan | tgCTGyLaXXWb5TN6sS6N |
| emre | Emre | NDwg6QapgJ6ruwE4JhiC |
| fatih | Onbaşı Fatih | wmrNHrMYqaw87bEKol5t |
| selin | Doktor Selin | FZJ4zgeZglyoYfEXB25q |
| ahmet | Ahmet Amca | jSZVCUh9BpcfEReHzuUa |
| anne | Anne | 3TVN4XRI2DCgooGeRXCC |

Pamuk (kedi) için ses üretme. Ekranda "Miyav." yazısı yeter.

## Setler

Mekânlar:
- koğuş: ranzalar, dolaplar
- içtima alanı: akşamüstü ya da sabah ışığı
- yemekhane: tepsi, kazan
- nöbet kulübesi: gece, tek lamba
- revir, telefon kulübesi, kantin (`stories/veresiye-defteri/shots/kantin.js`)

Gündüz sahnesi de kullan. Hep gece olmasın. Kahraman nesne örnekleri: çay bardağı, telefon ekranı, postal, tencere.

## Karakterler (spec)

- **Askerler:** `hat: { style: 'kep', col: '#5a5a3a' }`, haki gövde `#5c5c3c`.
- **Kemal:** genç, saçı kısa.
- **Murat:** kısa koyu saç.
- **Çavuş Yılmaz:** bıyıklı, `brows: 'flat'`, kep biraz daha koyu.
- **Komutan:** gri saç, koyu yeşil-gri ceket `#3f4632`, kep `#3a3f2c`.
- **Hasan:** önlük (`apron`), şapkasız.
- **Ahmet Amca:** kantin örneğindeki gibi.
- **Doktor Selin:** beyaz önlük ceket `#ecebe6`, uzun saç.
- **Anne:** başörtüsüz, sıcak renkli hırka.

## Yükleme (yalnız YouTube)

- Zapier `YouTubeV4CLIAPI` → `upload_video` (önce `inspect_zapier_actions` ile şemayı al), `video` = vidIQ `videoUrl`:
  - kanal: @safaksayar5, UCSw9bYyTfMEpe0WAJG5Bing; bağlantı 029fdb14-140d-821f-a27a-ec696ab89d0e
  - başlık: `<Skeç adı> 😂 #Shorts #askerlik #şafaksayar`, en fazla 100 karakter
  - açıklama: iki satır özet ve `#Shorts #askerlik #asker #şafak #komedi`
  - gizlilik: `public`, kategori: Comedy (23), çocuklar için yapılmadı
- Yükleme başarısız olursa bir kez daha dene. Yine olmazsa videonun indirme linkini raporda ver.

## Rapor

Skeç no ve başlığı, film süresi, YouTube linki, harcanan ve kalan ElevenLabs kredisi, ElevenLabs akış linki.
