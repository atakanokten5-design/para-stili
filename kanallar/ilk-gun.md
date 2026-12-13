# Profil: İlk Gün (Çizgi Evren serisi)

Ortak adımlar `OTOMASYON.md` içinde. Bu dosya yalnız "İlk Gün" serisine özgü olanları söyler.

- Günde 1 bölüm. **Paylaşım yapılmaz**: kullanıcı videoyu indirip kendisi paylaşır.
- Süre 45–60 sn (dikey Shorts). Uzun olduğu için render ~50 dk sürebilir; arka planda çalıştır.
- Ses bütçesi günde en fazla 500 kredi.
- ElevenLabs akış adı: `İlk Gün — Bölüm <N> — <Meslek>`.
- `shorts.py --kanal "İLK GÜN" --baslik "<Meslek>"`.

## Seri

Atakan her bölümde yeni bir mesleğin ilk gününe başlar. Kıdemli Ferhat (kalın bıyıklı, kendinden çok emin) ona güler.
Atakan sakin kalır, açıklama yapmaz. Sonunda Atakan'ın tuhaf hareketinin mantığı ortaya çıkar ve iş Ferhat'ın başına patlar.
Son cümle en büyük sürpriz olur, ders verilmez. Her bölüm şu yazı kartıyla biter:
"Atakan'ın sıradaki ilk günü hangi meslek olsun? Yorumlara yaz!"

Meslek seçimi, senaryo dokümanı ve yapılan bölümlerin kaydı zamanlanmış görevin kendi isteminde anlatılır. Senaryoyu
para-stili filmine çevirirken:

- Kanca (0–3 sn) → anlatıcı + 1. yazı kartı.
- Kurulum, Dalga geçen, Kahraman, Tırmanış → Atakan ve Ferhat'ın replikleri, anlatıcı aralarda.
- "Bak şimdi" ile başlayan Açıklama → anlatıcı; ekranda mantığı gösteren tek bir kahraman nesne.
- Final → son vurucu replik, ardından kapanış kartı (2. yazı kartı).
- Senaryodaki 2,5 sn'lik çekim listesi plan sırasına rehberdir; birebir uymak zorunda değil, her plan 2–6 sn olabilir.

## Karakterler ve sesler

| kim | ekranda | spec | voice_id |
|---|---|---|---|
| anlatici | — | — | cr2lC2WaRs7cWjykJZFc (enerjik, hızlı) |
| atakan | Atakan | genç, `hair short` koyu, `hat: { style: 'kep', col: '#c0392b' }` (kırmızı kep), mesleğin kıyafeti + mesleğe uygun bir el nesnesi | 0yPH5QBdN7W2kpLjfaL4 (sakin) |
| ferhat | Kıdemli Ferhat | kalın `moustache`, `brows: 'sly'`, biraz geniş gövde (`bodyW`), mesleğin kıyafeti | xtPlXcRNvdlUVw2QsITM (kendinden emin, komik) |

Diğer karakterler (müşteri, patron…) gerekirse `creative_list_voices` (languages `tr`) ile seç ve bu tabloya ekleyip commit'le,
böylece sonraki bölümlerde aynı ses kullanılır.

## Setler

Her meslek kendi mekânında: mutfak, dükkân, kurye motoru ve sokak, berber koltuğu, çağrı merkezi masası… Bir sıcak ışık,
bir kahraman nesne (Atakan'ın tuhaf hareketinin nesnesi). Sette mesleği anlatan bir ipli etiket (`hangTag`, ör. "İLK GÜN: AŞÇI").

## Teslim (paylaşım yok)

- `_shorts.mp4` dosyasını vidIQ ile barındır (OTOMASYON.md 7) ve `videoUrl` indirme linkini al.
- Dosyayı kullanıcıya da gönder (SendUserFile varsa).
- vidIQ'da gönderi açma, hiçbir yere yayınlama.

## Rapor

Meslek ve neden seçildiği, senaryo doc linki, film süresi, videonun indirme linki, harcanan ve kalan ElevenLabs kredisi.
