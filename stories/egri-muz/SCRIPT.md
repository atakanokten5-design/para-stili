# Eğri muz ve AB yönetmeliği — çekim planı (taslak)

~67 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 128 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Büyük ölçüde doğru: meyve önce aşağı sarkar, sonra 'negatif geotropizma' (yerçekiminin tersine büyüme, oksin hormonuyla) ile ucunu yukarı çevirir; ışık da rol oynar. Para açısı: AB'nin 2257/94 sayılı yönetmeliği 'anormal eğrilik' kuralı; 'Brüksel eğri muzu yasakladı' efsanesi; 2011'de 1333/2011 ile değişti.

**Kanca:** Bir yönetmelik, muzun ne kadar eğri olabileceğini yazıyor.

**Para açısı:** Muz sınıfları (Ekstra, I, II) fiyatı belirliyor; 'anormal eğrilik' kuralı ticarette standart sağlamak içindi, yasak değil.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Muz ağacı (kâğıt, yukarı dönen salkım), kâğıt cetvel ve iletki, Brüksel ofisi (bayrak yok, sade masa), pazar kasaları.

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | muz salkımı · muzlar yukarı doğru kıvrılıyor; güneş ışığı | L01, L02 | 0.0 | 8.2 |
| a02 | yakın plan · tek bir muz; ucunda küçük ok yukarı | L03 | 8.2 | 13.0 |
| s01 | pazar · tüccar bir kasa muzu tezgâha koyuyor, memur iletkiyle ölçüyor | K01, K02, K03 | 13.0 | 20.2 |
| k02 | kart: 'Bir eğri, bir kural.' | L04 | 20.2 | 25.2 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Eğrilik' | — | 25.2 | 27.9 |
| d01 | muz ağacı · çiçek sapı aşağı sarkıyor; meyveler küçük | D01 | 27.9 | 32.8 |
| d02 | kâğıt şema · 'OKSİN' etiketli oklar; meyvenin alt yüzü daha hızlı büyüyor | D02, D03 | 32.8 | 43.4 |
| d03 | ofis · bir yönetmelik kâğıdı '2257/94'; satırda 'anormal eğrilik' | D04 | 43.4 | 51.4 |
| d04 | gazete manşetleri · 'BRÜKSEL EĞRİ MUZU YASAKLADI!' ve üstüne kırmızı 'EFSANE' damgası | D05, D06 | 51.4 | 62.4 |
| e01 | muz salkımı · güneş ışığı; muzlar yukarı -> kararır, açılışa bağlanır | D07 | 62.4 | 67.1 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Bir muz salkımı. Muzlar yere değil, yukarı bakıyor. |  |
| L02 | anlatici | 4.2 | Bu eğrinin bir sebebi var; ve bir yönetmeliği. |  |
| L03 | anlatici | 8.2 | İnternetteki bilgi: muz güneşe döndüğü için eğri. Büyük ölçüde doğru. |  |
| K01 | memur | 13.0 | Bu muz fazla eğri. |  |
| K02 | tuccar | 15.3 | Muz zaten eğri! |  |
| K03 | memur | 17.1 | Ama bu kadarı ekstra sınıfa girmez. |  |
| L04 | anlatici | 20.2 | Bu bir eğrinin, ve onun etrafında doğan bir efsanenin hikâyesi. |  |
| D01 | anlatici | 27.9 | Muz salkımı önce aşağı sarkar. Sonra meyveler uçlarını yukarı çevirir. |  |
| D02 | anlatici | 32.8 | Buna negatif geotropizma deniyor: yerçekiminin tersine büyüme. Bitki hormonu oksin bir yanı daha hızlı büyütüyor. |  |
| D03 | anlatici | 39.9 | Işık da rol oynuyor. Sonuç: eğri muz. |  |
| D04 | anlatici | 43.4 | Bin dokuz yüz doksan dörtte Avrupa Birliği muz standartları yazıyor: en iyi sınıftaki muzlarda 'anormal eğrilik' olmamalı. | 1994'te Avrupa Birliği muz standartları yazıyor: en iyi sınıftaki muzlarda 'anormal eğrilik' olmamalı. |
| D05 | anlatici | 51.4 | Gazeteler hemen yazıyor: Brüksel eğri muzu yasakladı. Bu doğru değildi; kural sadece sınıflandırmaydı. |  |
| D06 | anlatici | 57.6 | Yönetmelik iki bin on birde yenisiyle değişti. Efsane ise kaldı. | Yönetmelik 2011'de yenisiyle değişti. Efsane ise kaldı. |
| D07 | anlatici | 62.4 | Bir muz salkımı. Muzlar hâlâ yukarı bakıyor. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif C majör, bossa nova benzeri gitar (sentez).
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
