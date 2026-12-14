# Louvre'u gezmek kaç gün sürer — çekim planı (taslak)

~82 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 155 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Hesap tutmuyor: sergilenen ~35.000 eserin her birine 30 saniye, günde 8 saat ayırırsanız ~36 gün sürer. 100 gün için eser başına ~1 dakika 20 saniye gerekir. Koleksiyonun tamamı (~500.000) zaten sergilenmiyor.

**Kanca:** Otuz saniye, sonraki tablo: hepsini görmek ne kadar sürer?

**Para açısı:** Bilet: 14 Ocak 2026'dan beri Avrupa Ekonomik Alanı dışından gelene 32 €, AEA vatandaşına 22 €. 36 günlük gezi = 36 bilet = 1.152 € (Türkiye'den gelen için).

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Müze galerisi (kendi çizdiğimiz tablolar; gerçek ünlü eserlerin kopyası yok, yalnız çerçeveler ve soyut lekeler), gişe, kronometre, depo rafları. Cam piramit tek sade siluet olarak olabilir.

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | müze galerisi · bir ziyaretçi her çerçevenin önünde kronometreye basıyor | L01, L02 | 0.0 | 5.9 |
| k01 | kart: '100 gün?' | L03 | 5.9 | 8.5 |
| a02 | masa · kâğıt hesap: '35.000 × 30 sn' ve takvim yaprakları | L04, L05, L06 | 8.5 | 22.7 |
| s01 | bilet gişesi · turist ve görevli | K01, K02, K03, K04 | 22.7 | 30.3 |
| k02 | kart: 'Otuz saniye kaç euro?' | L07 | 30.3 | 35.3 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Otuz Saniye' | — | 35.3 | 38.0 |
| d01 | depo · sonsuz raflar, kutular; küçük bir ışıklı galeri kapısı | D01, D02 | 38.0 | 47.7 |
| d02 | galeri · ziyaretçi kalabalığı tek bir çerçevenin önüne yığılıyor | D03, D04 | 47.7 | 56.9 |
| d03 | gişe · fiyat tabelası değişiyor: '22 €' -> '32 €' (AEA dışı) | D05, D06, D07 | 56.9 | 70.6 |
| d04 | kâğıt hesap · '36 × 32 € = 1.152 €' bilet kopanları yığılıyor | D08 | 70.6 | 78.1 |
| e01 | müze galerisi · kronometre, sonraki çerçeve -> kararır, açılışa bağlanır | D09 | 78.1 | 81.5 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Otuz saniye. Sonraki tablo. |  |
| L02 | anlatici | 2.4 | Louvre'daki her eseri görmek ne kadar sürer? |  |
| L03 | anlatici | 5.9 | İnternete göre yüz gün. Hesaplayalım. | İnternete göre 100 gün. Hesaplayalım. |
| L04 | anlatici | 8.5 | Müzede sergilenen eser sayısı yaklaşık otuz beş bin. | Müzede sergilenen eser sayısı yaklaşık 35.000. |
| L05 | anlatici | 12.5 | Her birine otuz saniye, günde sekiz saat: otuz altı gün. |  |
| L06 | anlatici | 17.4 | Yüz gün için her esere bir dakika yirmi saniye durmanız gerekir. |  |
| K01 | turist | 22.7 | Bir bilet lütfen. |  |
| K02 | gorevli | 24.5 | Avrupa'dan mı geliyorsunuz? |  |
| K03 | turist | 26.3 | Hayır, Türkiye'den. |  |
| K04 | gorevli | 27.6 | O zaman otuz iki euro. | O zaman 32 euro. |
| L07 | anlatici | 30.3 | Bu, dünyanın en çok ziyaret edilen müzesinin bilet hesabının hikâyesi. |  |
| D01 | anlatici | 38.0 | Louvre'un koleksiyonunda yaklaşık beş yüz bin parça var. Çoğu depoda. | Louvre'un koleksiyonunda yaklaşık 500.000 parça var. Çoğu depoda. |
| D02 | anlatici | 42.8 | Sergilenen yaklaşık otuz beş bin. On parçanın biri bile değil. | Sergilenen yaklaşık 35.000. On parçanın biri bile değil. |
| D03 | anlatici | 47.7 | Yüz gün iddiasının nereden çıktığı belli değil. Ama hesap ortada. |  |
| D04 | anlatici | 52.5 | Hepsini görmek isteyen birine en az bir ay lazım. |  |
| D05 | anlatici | 56.9 | Ve bilet. İki bin yirmi altı başından beri Avrupa Ekonomik Alanı dışından gelen otuz iki euro ödüyor. | Ve bilet. 2026 başından beri Avrupa Ekonomik Alanı dışından gelen 32 euro ödüyor. |
| D06 | anlatici | 64.9 | Avrupalılar yirmi iki euro. | Avrupalılar 22 euro. |
| D07 | anlatici | 67.1 | Müze, aradaki farkın yenileme işlerine gideceğini söylüyor. |  |
| D08 | anlatici | 70.6 | Otuz altı günlük gezi, otuz altı bilet demek. Türkiye'den gelen için bin yüz elli iki euro. | Otuz altı günlük gezi, otuz altı bilet demek. Türkiye'den gelen için 1.152 euro. |
| D09 | anlatici | 78.1 | Otuz saniye. Sonraki tablo. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif B♭ majör, metronom tıkırtısı.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
