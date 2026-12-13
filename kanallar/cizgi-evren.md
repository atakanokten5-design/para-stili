# Profil: Çizgi Evren (okul skeçleri)

Ortak adımlar `OTOMASYON.md` içinde. Bu dosya yalnız Çizgi Evren günlük okul skecine özgü olanları söyler.

- Günde 1 film. Instagram, TikTok ve YouTube'da (Çizgi Evren hesapları) vidIQ ile zamanlanır.
- Kullanıcı otomatik yayını onayladı.
- Süre 30–45 sn; 58 sn'yi asla geçme.
- Ses bütçesi günde en fazla 450 kredi.
- ElevenLabs akış adı: `Çizgi Evren — YYYY-AA-GG — <Başlık>`.
- `shorts.py --kanal "ÇİZGİ EVREN"`.

## Konu

- `creative_list_flows` ile adı "Çizgi Evren —" ile başlayan önceki akışlara ve `stories/` klasörlerine bak; aynı konuyu tekrarlama.
- Okul ve aile temalı, her yaşa uygun temiz mizah (ör. "Pizza Matematiği", "Geç Kalma Bahanesi").
- 2–3 karakter (bir öğretmen + 1–2 öğrenci), 8–10 kısa replik, sonda bir punchline. Günden güne farklı karakterler kullan.
- Siyaset, din, gerçek kişi ya da marka yok.

## Karakterler ve sesler

Kullanıcının çöp adam çizimlerindeki karakterler kukla olarak çizilir. Kodlar çizim numaralarıyla aynıdır.
Öğrencileri öğretmenlerden küçük çiz (baş yarıçapı öğretmenin yaklaşık %85'i).

| kim | kim olduğu | spec ipucu | voice_id |
|---|---|---|---|
| anlatici | anlatıcı | — | YrlrmEiliSdbYAzQjOWi |
| t02 | erkek öğretmen, kravatlı, gözlüklü, işaret çubuğu + kitap | `hair short` koyu, `glasses`, `collar: 'shirt'`, lacivert ceket | exRx32NL158PW5v9XGp1 |
| t03 | kadın öğretmen, topuzlu, fularlı, gözlüklü | `hair long` toplu görünüm, `glasses`, bordo ceket | 9qwBNIvACdPAhDJU7Ig6 |
| t04 | erkek öğretmen, papyonlu, bıyıklı | `moustache`, `brows: 'flat'`, kahverengi ceket | exRx32NL158PW5v9XGp1 |
| t05 | kadın öğretmen, uzun saçlı, kahve fincanlı | `hair long`, el nesnesi fincan | 9qwBNIvACdPAhDJU7Ig6 |
| t06 | erkek öğretmen, sakallı, kravatlı, gönyeli | `beard: 'full'`, kısa saç | exRx32NL158PW5v9XGp1 |
| t07 | kadın öğretmen, kıvırcık saçlı, yaka kartlı | `hair curly`, açık renk ceket | 9qwBNIvACdPAhDJU7Ig6 |
| s08 | erkek öğrenci, sırt çantalı, diken saçlı | `hair short`, `cheeks`, parlak tişört | TLaYWc7CycsdzMebMUym |
| s09 | kız öğrenci, örgülü, gözlüklü, çalışkan | `hair long`, `glasses` | hlUWkpYImm6GeTddXpJF |
| s10 | erkek öğrenci, şapkalı | `hat: { style: 'kep' }` canlı renk | wRfRD9nLN4QfAuuFAyqY |
| s11 | kız öğrenci, atkuyruklu, kulaklıklı | `hair long`, kulaklık çizgisi | hlUWkpYImm6GeTddXpJF |
| s12 | erkek öğrenci, kıvırcık, gözlüklü, laptoplu | `hair curly`, `glasses` | TLaYWc7CycsdzMebMUym |
| s13 | erkek öğrenci, bereli, çantalı | `hat: { style: 'skullcap' }` | wRfRD9nLN4QfAuuFAyqY |

- Aynı sesi kullanan iki karakter aynı skeçte olmasın (ör. iki erkek öğretmen ya da s08 ile s12 birlikte olmaz).
  İki kız öğrenci gerekirse ikincisi için `creative_list_voices` (languages `tr`) ile genç ve farklı bir kız sesi seç.
- `voice/isimler.json` içinde skeçteki adları yaz (ör. `{"t02": "Kemal Hoca", "s08": "Ali"}`).

## Setler

- sınıf: yeşil tahta, sıralar, pencere, duvar saati (kahraman nesne: tebeşir, karne, sınav kâğıdı…)
- koridor: dolaplar, ilan panosu
- okul bahçesi: gündüz ışığı, top
- kantin, müzik odası, spor salonu, öğretmenler odası, ev mutfağı (aile skeçleri)

İlk okul seti yapılınca (`stories/<ad>/shots/sinif.js`) sonraki günler onu kopyalayıp değiştir.

## Yükleme (vidIQ, üç hesap)

- `vidiq_social_account_list` ile canPublish=true hesapları al. Beklenen: YouTube UCjLhisDN_OhBbDMOW1kd0gw,
  TikTok `_000TLZqtub4UveXjM2u7L1l9a-tCbtWCUFm`, Instagram 29589614000700942.
- `vidiq_social_post_draft_create` ile tek taslak. Ortak metin: 1–2 cümlelik komik açıklama ve 5–6 Türkçe hashtag
  (#çizgievren #komedi #okul … #shorts). Saatler Europe/Istanbul (+03:00):
  - INSTAGRAM: bugün 13:30
  - TIKTOK: bugün 21:30, privacyLevel PUBLIC_TO_EVERYONE, allowComment true, musicUsageConfirmed true, isAiGenerated true
  - YOUTUBE: yarın 09:00, privacyStatus public, categoryId 23, başlık uygun emoji ve #shorts ile (≤100 karakter), 5–7 etiket
- Taslak hazırsa `vidiq_social_post_publish`. Saat geçmişse o hedefi 15 dk sonrasına koy. Bir hedef reddedilirse sebebini
  düzeltmeyi dene; düzelmezse kalanları yayınla ve raporla.

## Rapor

Skeç başlığı, karakterler, replikler, film süresi, harcanan ve kalan ElevenLabs kredisi, her platformun zamanlanmış saati
ve durumu, ElevenLabs akış linki.
