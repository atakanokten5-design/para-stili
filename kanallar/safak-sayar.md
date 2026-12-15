# Profil: Şafak Sayar (askerlik skeçleri)

Ortak adımlar `OTOMASYON.md` içinde. Bu dosya yalnız Şafak Sayar'a özgü olanları söyler.

- Her gün bir zamanlanmış görev ("Şafak Sayar günlük bölüm", 15:11 Europe/Istanbul) bir bölüm yapar, 17:00'de ve Şafak Sayar
  hesaplarında **sormadan** paylaşır: kullanıcı 14.12.2026'da bunu açıkça istedi. Şafak Sayar videoları Çizgi Evren
  hesaplarına asla gitmez.
- Süre 45–55 sn (dikey Shorts), metin ~110–135 kelime. Kullanıcı 15.12.2026: "izleyici kaydırmayıp videomuzu izlesin";
  63–77 sn'lik bölümler neredeyse hiç sonuna kadar izlenmedi. Fon müziği ve döngülü son zorunlu (OTOMASYON.md 6).
- `shorts.py --kanal "ŞAFAK SAYAR" --baslik "<Başlık>"`.
- Gerçek kişi, mekân veya başka içerik üreticisinin esprisi kullanılmaz; referans videodan yalnız fikir alınır.

## Karakterler ve sesler

| kim | ekranda | voice_id |
|---|---|---|
| anlatici | — | COdkz4ChuvAg2K6SjDgy |
| kemal | Acemi Er Kemal | nhdKQlPtAiGaPMemdVVb |
| murat | Kıdemli Er Murat | JLJv5u1SSuJtCgq35Lbi |
| cavus | Çavuş | TjttUIReS7ilMpFyC37H |

## Set

Koğuş: zeytin yeşili duvar, şafak takvimi, "İÇTİMA 07.00" panosu, pencere, ranzalar, ahşap zemin, sarkan ampul
(`stories/yetenek/shots/kogus.js`).

## Yapılan bölümler

| # | bölüm | klasör | durum |
|---|---|---|---|
| 1 | Veresiye Defteri | (depoda değil) | Instagram Reel: https://www.instagram.com/reel/Dg5ir7nhiNm/ |
| 2 | Yetenek | `stories/yetenek` | 14.12.2026: YouTube https://www.youtube.com/watch?v=tl_GPK-Zm3I, Instagram (safaksayar5); TikTok elle |

## Konu (her gün yeni)

- Kullanıcının isteği: internette anlatılan **komik askerlik anlarından** yola çıkmak. WebSearch ile Türkçe askerlik anısı,
  "askerde başıma gelen komik olay", "acemi birlik komik anılar" gibi aramalar yap; çok kişinin yaşadığı, genel bir durumu seç
  (içtima sayımı, nöbet devri, şafak sayma, kantin sırası, telefon saati, çarşı izni, yemekhane, ranza düzeni, bot boyama,
  tezkere günü, mektup, kıdemli-acemi şakaları...).
- Fikri al, espriyi **kendin yaz**: bir forum yazısının, bir videonun ya da bir içerik üreticisinin esprisini, cümlesini,
  karakterini kopyalama. Gerçek kişi, birlik adı, yer, komutan adı, marka kullanma.
- Askeriyeyi, askerleri, şehitleri ya da devleti küçümseyen, aşağılayan espri yok. Silah, şiddet, yaralanma, siyaset, din yok.
  Mizah iyi niyetli: herkesin "aynısı bizde de oldu" diyeceği türden.
- "Yapılan bölümler" listesindeki konular tekrar etmez. Seçtiğin konunun neden komik olduğunu ve hangi aramalardan çıktığını
  rapora bir cümleyle yaz.

## Kemal formülü (Yetenek'ten öğrenilen)

- Kanca (0–2 sn): bölüm bir soruyla açılır, ekranda da yazılı ("Askerde en tehlikeli kelime hangisi?"). Veride en iyi
  açılış "Yetenek" bölümünün soru açılışı. İlk 3 sn'de karakter hareket eder; boş set ya da yavaş giriş yok.
- Anlatıcı soruyu herkesin bildiği bir askerlik kuralı ya da korkusuyla bağlar.
- Murat kendinden emin, Kemal sakin. Murat'ın akıllılığı başına iş açar; Kemal'in suskunluğu kazanır. Son replik ya da
  son anlatıcı cümlesi sürpriz olur, ders verilmez.
- Çavuş kısa ve gür konuşur. Sahne çoğunlukla koğuşta ya da içtima alanında; yeni set gerekirse `stories/yetenek/shots/`
  setlerinden türet.

## Başka filmlerden öğrenilenler (uygula)

- Hep dikey Shorts (1080×1920). Altyazı kutusuz, kenarlıklı; satırlar geniş ve dengeli (`tools/shorts.py`, en çok 36 harf, 56 punto):
  kullanıcı alt alta dizilen dar satırların ekranı kapattığını söyledi.
- Her karakterin kendi kütüphane sesi var (tablo aşağıda); perde kaydırma yok. Sesler **doğal hızında**: satırı
  hızlandırma (atempo yok); satır uzunsa planı uzat.
- Duygu etiketi az; yanlış okunan satırı bir kez yeniden üret, fazlasını değil.
- Fon müziği ve döngülü son zorunlu (OTOMASYON.md 6). Son kare ilk karenin aynısı olmalı: ikisini karşılaştır.
- Render'ı paralel yap: `bash tools/paralel.sh <ad> 4 0.75` (4 parça, aynı anda), sonra `tools/shorts.py`.
- Her planın karesine bak (`--stills`): eller, yazılar, etiketler. Bakmadan bitti deme.

## Bütçe

- ElevenLabs: kalan kredi 3000'den azsa ses üretme, bildir ve dur. Bu seri için günlük en fazla 900 kredi
  (anlatıcı tek üretim, her karakter tek üretim). Görsel üretme. vidIQ'nun ücretli araçlarını kullanma.

## Yükleme (Şafak Sayar hesapları, Windsor.ai; sormadan)

- `_shorts.mp4` dosyasını vidIQ ile barındır (OTOMASYON.md 8: `vidiq_video_upload` localFile) ve `videoUrl` al. Bu yalnız
  barındırmadır: vidIQ'da taslak açma, vidIQ ile paylaşma (vidIQ'daki hesaplar Çizgi Evren'in).
- Windsor `get_connectors` ile hesapları doğrula. Beklenen: Instagram `17841457690325708` (safaksayar5), YouTube `201484`
  (safaksayar055), TikTok `_000WKwpsdqQbifbqT9HOSOVhMme4gqI2Qnu`. Başka hesap kullanma.
- Ortak metin: bölümün durumunu anlatan tek kısa cümle. Açıklama kuralı (kullanıcı, 14.12.2026): sade, insan yazmış gibi. Konuşma dilinde 1 kısa cümle. Hashtag yok
  (#shorts, #reels dahil), YouTube etiketi (tags) yok, emoji yok. Yapay zekâ kokan kalıp yok: "inanılmaz", "işte",
  "kaçırma", "bu videoda", "hiç düşündün mü", ünlem yağmuru, "X değil, Y" kalıbı, üçlü sıralama.
  - INSTAGRAM: `instagram_create_video_post` (account 17841457690325708, video_url, caption = ortak metin, share_to_feed true).
    Hemen yayınlar.
  - YOUTUBE: `youtube_upload_video` (account 201484, video_url, title `Şafak Sayar: <Bölüm>` ≤100 karakter,
    description = ortak metin, tags verme, category_id "23", made_for_kids false, privacy_status public).
  - TIKTOK: Windsor yalnız TikTok'un doğruladığı alan adlarından video çeker; vidIQ bağlantısını reddetti (14.12.2026).
    Bir kez `tiktok_organic_create_video_post` dene (account `_000WKwpsdqQbifbqT9HOSOVhMme4gqI2Qnu`, caption = ortak metin, video_url).
    Reddederse yeniden deneme: `_shorts.mp4` dosyasını kullanıcıya gönder ve raporda "TikTok'a elle yükle" de.
- Bir platform reddederse sebebini yaz, ötekilerle devam et. Aynı videoyu bir hesaba iki kez paylaşma: önce Windsor
  `get_action_history` ile bugün paylaşılmış mı bak.

## Rapor

Kısa Türkçe: bölüm adı ve konusu (hangi aramadan), film süresi, her platformun bağlantısı ya da hatası, TikTok için ne
gerektiği, harcanan ve kalan ElevenLabs kredisi. Sonra "Yapılan bölümler" tablosuna satır ekle ve commit'le.
