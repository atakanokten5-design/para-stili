# Profil: İlk Gün (Çizgi Evren serisi)

Ortak adımlar `OTOMASYON.md` içinde. Bu dosya yalnız "İlk Gün" serisine özgü olanları söyler.

- **Stil (kullanıcı, 2027-01-01): cartoon-shorts + gerçekçi dünya.** OTOMASYON.md "Video stili" bölümü uygulanır. Bu dosyadaki `spec`, `hangTag`, `paralel.sh`, `dikey.py`, `web/roman.js` ve eski set notları yalnız eski bölümler içindir.

- Stok modu (kullanıcı, 2027-01-01; OTOMASYON.md 7c): bölümler önceden üretilir, her biri kendi gününe Çizgi Evren'in 3 hesabında (Instagram, TikTok, YouTube) vidIQ ile **19:00**'e zamanlanır. Biçim OTOMASYON.md 7: tam ekran dikey, merak kesiti, hızlı akış; örnek `stories/ilk-gun-asci-hizli`.
  Kullanıcı otomatik yayını onayladı. Meslek izleyici yorumlarından seçilir (zamanlanmış görevin istemi).
- Süre 45–55 sn (dikey Shorts), metin ~110–135 kelime. Kullanıcı 14.12.2026: uzun bölümler sonuna kadar izlenmiyor (Kurye 63 sn, sonuna kadar izleyen %0,5). Render'ı 4 parçaya bölüp paralel çalıştır. Fon müziği zorunlu (OTOMASYON.md 6), döngülü son yapılabiliyorsa (OTOMASYON.md 7).
- Ses bütçesi günde en fazla 500 kredi.
- ElevenLabs akış adı: `İlk Gün — Bölüm <N> — <Meslek>`.
- Dikey video: `bash engine/paralel.sh <ad> 4` (OTOMASYON.md 7b). Merak kesitinde üstte "İLK GÜN: <MESLEK>" rozeti.

## Seri

Atakan her bölümde yeni bir mesleğin ilk gününe başlar. Kıdemli Ferhat (kalın bıyıklı, kendinden çok emin) ona güler.
Atakan sakin kalır, açıklama yapmaz. Sonunda Atakan'ın tuhaf hareketinin mantığı ortaya çıkar ve iş Ferhat'ın başına patlar.
Son cümle en büyük sürpriz olur, ders verilmez. Final planının üstünde şu yazı durur (sesli değil):
"Sıradaki meslek ne olsun? Yorumlara yaz!" Ardından döngülü son: anlatıcının ilk cümleye bağlanan sorusu ve ilk plana dönüş.

Meslek seçimi, senaryo dokümanı ve yapılan bölümlerin kaydı zamanlanmış görevin kendi isteminde anlatılır. Senaryoyu
para-stili filmine çevirirken:

- Kanca (0–2 sn): ilk saniyede Ferhat'ın "Bu çocuk bir haftaya kovulur" cümlesi (ya da mesleğe uyan benzeri) ve ekranda
  "1. GÜN" sayacı. Sonra anlatıcı + 1. yazı kartı. Kullanıcı 15.12.2026: "izleyici kaydırmayıp videomuzu izlesin". İlk 3 sn'de
  hareket olur; boş set ya da yavaş giriş yok. Giriş ve tekrar eden cümle kesilir.
- Kurulum, Dalga geçen, Kahraman, Tırmanış → Atakan ve Ferhat'ın replikleri, anlatıcı aralarda.
- "Bak şimdi" ile başlayan Açıklama → anlatıcı; ekranda mantığı gösteren tek bir kahraman nesne.
- Final → son vurucu replik + yorum çağrısı yazısı, ardından döngü planı (ilk planın setinde `loop: true`).
- Senaryodaki 2,5 sn'lik çekim listesi plan sırasına rehberdir; birebir uymak zorunda değil, her plan 2–6 sn olabilir.

## Karakterler ve sesler

| kim | ekranda | spec | voice_id |
|---|---|---|---|
| anlatici | — | — | cr2lC2WaRs7cWjykJZFc (enerjik, hızlı) |
| atakan | Atakan | genç, `hair short` koyu, `hat: { style: 'kep', col: '#c0392b' }` (kırmızı kep), mesleğin kıyafeti + mesleğe uygun bir el nesnesi | 0yPH5QBdN7W2kpLjfaL4 (sakin) |
| ferhat | Kıdemli Ferhat | kalın `moustache`, `brows: 'sly'`, biraz geniş gövde (`bodyW`), mesleğin kıyafeti | xtPlXcRNvdlUVw2QsITM (kendinden emin, komik) |
| garson | Garson | ince, siyah yelek (`GARSON` in `stories/ilk-gun-asci/shots/_ortak.js`) | BYEWHFyDLw2N4T4XAVh8 (Mert, doğal) |
| hasan | Hasan amca (yaşlı müşteri) | kel, gözlük, ince kır bıyık, kahverengi hırka, kasket (`amca` in `stories/ilk-gun-berber/berber.cpp`) | V6jwrhELTameIoMZ1qOx (Dede Hasan, tatlı) |
| nermin | Nermin teyze, telefondaki müşteri (4. bölüm) | topuz, çiçekli elbise | 2w5twzryiFg9VNnXphRP (Deniz) |
| mufettis | Müfettiş (5. bölüm) | | uvU9jrgGLWNPeNA4NgNT (İrem) |
| elif | Elif, Ferhat'ın kızı, bebekli anne (6. bölüm) | kahküllü küt saç, yeşil mont | yLicw52DLpAN2Snhr13z (Bade) |

Diğer karakterler (müşteri, patron…) gerekirse `creative_list_voices` (languages `tr`) ile seç ve bu tabloya ekleyip commit'le,
böylece sonraki bölümlerde aynı ses kullanılır.

## Setler

Her meslek kendi mekânında: mutfak, dükkân, kurye motoru ve sokak, berber koltuğu, çağrı merkezi masası… Bir sıcak ışık,
bir kahraman nesne (Atakan'ın tuhaf hareketinin nesnesi). Sette mesleği anlatan bir ipli etiket (`hangTag`, ör. "İLK GÜN: AŞÇI").

## Yükleme (vidIQ, Çizgi Evren'in üç hesabı)

- `<ad>_dikey.mp4` dosyasını vidIQ ile barındır (OTOMASYON.md 8) ve `videoUrl` al.
- `vidiq_social_account_list` ile canPublish=true hesapları al. Beklenen: YouTube UCjLhisDN_OhBbDMOW1kd0gw,
  TikTok `_000TLZqtub4UveXjM2u7L1l9a-tCbtWCUFm`, Instagram 29589614000700942.
- `vidiq_social_post_draft_create` ile tek taslak. Ortak metin: bölümü anlatan tek kısa cümle ve alt satırda
  "Atakan'ın sıradaki ilk günü hangi meslek olsun?" (yorumdan meslek seçimi buna bağlı). Açıklama kuralı (kullanıcı, 14.12.2026): sade, insan yazmış gibi. Konuşma dilinde 1 kısa cümle. Hashtag yok
  (#shorts, #reels dahil), YouTube etiketi (tags) yok, emoji yok. Yapay zekâ kokan kalıp yok: "inanılmaz", "işte",
  "kaçırma", "bu videoda", "hiç düşündün mü", ünlem yağmuru, "X değil, Y" kalıbı, üçlü sıralama. Üç hedef de **aynı saatte, bölümün günü 19:00** (Europe/Istanbul, +03:00; gün: OTOMASYON.md 7c):
  - INSTAGRAM: <gün> 19:00
  - TIKTOK: <gün> 19:00, privacyLevel PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true, isAiGenerated true
  - YOUTUBE: <gün> 19:00, privacyStatus public, categoryId 23, başlık `İlk Gün: <Meslek>` (≤100 karakter),
    tags verme
- Taslak hazırsa `vidiq_social_post_publish`. O gün için Çizgi Evren'de zaten bir İlk Gün varsa sonraki boş güne koy. Bir hedef reddedilirse sebebini
  düzeltmeyi dene; düzelmezse kalanları yayınla ve raporla.
- Ücretli vidIQ aracı (compose vb.) kullanma. Yalnız bu üç Çizgi Evren hesabına paylaş.
- Dosyayı ayrıca kullanıcıya da gönder (SendUserFile varsa).

## Rapor

Meslek ve neden seçildiği, senaryo doc linki, film süresi, videonun indirme linki, her platformun zamanlanmış saati ve durumu, harcanan ve kalan ElevenLabs kredisi.

## Yapılan bölümler

| # | meslek | senaryo | film | paylaşım |
|---|---|---|---|---|
| 1 | Kurye | https://claude.ai/artifact/7YMfaW4sfjpKVsRmDNEann | (eski HyperFrames) | 2026-12-13 |
| 2 | Aşçı | https://claude.ai/artifact/EjkG5aBBd5QMsxb7uirdUe | stories/ilk-gun-asci | 2026-12-14 17:00 |
| 3 | Berber | satırlar `stories/ilk-gun-berber/plan.py` içinde | stories/ilk-gun-berber | 2027-01-03 09:00, üç hesap (kullanıcı 02.01.2027: eski videoları iptal et, yenileri en yakın günlere koy) |
| 4 | Çağrı Merkezi | `stories/ilk-gun-cagri-merkezi/senaryo.md` | stories/ilk-gun-cagri-merkezi | 2027-01-04 19:00 |
