# Vücudun en küçük kemiği — çekim planı (taslak)

~66 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 126 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Doğru: üzengi kemiği (stapes) en küçük kemik; boyu ~2,6–3,4 mm, ağırlığı ~2–4 mg. Para açısı: kemik kireçlenince (otoskleroz) yerine konan protezle ameliyat (stapedektomi); ABD'de cepten ~7–15 bin $ (kaynağa göre değişiyor).

**Kanca:** Bir pirinç tanesinden küçük bir kemik, binlerce dolarlık bir ameliyatın konusu.

**Para açısı:** Otosklerozda üzengi kemiği sertleşir; cerrah onu birkaç milimetrelik bir protezle değiştirir. Fiyatlar ülkeye göre çok değişir; rakamlar ABD tahmini.

**Saygı / dikkat:** İşitme kaybı saygıyla anlatılır; ameliyat kan göstermeden, kâğıt şema ile.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Kâğıt kulak kesiti (üç kemik), pirinç tanesi ve cetvel, ameliyat masası şeması (kan yok), fatura kâğıdı.

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | cetvel · bir pirinç tanesinin yanında daha küçük bir kemik; büyüteç | L01, L02 | 0.0 | 6.8 |
| a02 | kâğıt kulak kesiti · üç küçük kemik; en içtekinde etiket 'ÜZENGİ' | L03 | 6.8 | 12.1 |
| s01 | muayene odası · doktor bir kulak şemasını gösteriyor, hasta dinliyor | K01, K02, K03, K04 | 12.1 | 22.9 |
| k02 | kart: 'Küçük kemik, büyük fatura.' | L04 | 22.9 | 27.9 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Üzengi' | — | 27.9 | 30.6 |
| d01 | kulak kesiti · ses dalgası kulak zarına çarpıyor, üç kemik sırayla titriyor | D01 | 30.6 | 37.2 |
| d02 | terazi · '2–4 MİLİGRAM' | D02 | 37.2 | 43.0 |
| d03 | kulak kesiti · üzengi kemiği griye dönüyor, titreşim duruyor | D03 | 43.0 | 47.9 |
| d04 | ameliyat şeması · küçük metal bir protez kemiğin yerine konuyor | D04 | 47.9 | 52.7 |
| d05 | fatura kâğıdı · 'ABD · 7.000–15.000 $' | D05 | 52.7 | 61.2 |
| e01 | cetvel · pirinç tanesi ve kemik yan yana -> kararır, açılışa bağlanır | D06 | 61.2 | 66.3 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Bir pirinç tanesi. Yanında, ondan küçük bir kemik. |  |
| L02 | anlatici | 4.2 | Vücudumuzun en küçük kemiği: üzengi. |  |
| L03 | anlatici | 6.8 | İnternetteki bilgi doğru: üzengi kemiği kulağın içinde ve yaklaşık üç milimetre. |  |
| K01 | hasta | 12.1 | Bu kadar küçük bir kemik mi sorun? |  |
| K02 | doktor | 15.7 | Küçük ama tıkanınca bütün ses duruyor. |  |
| K03 | hasta | 18.9 | Peki tamiri? |  |
| K04 | doktor | 20.2 | Tamiri, kendisinden çok daha pahalı. |  |
| L04 | anlatici | 22.9 | Bu küçük bir kemiğin, ve onun yerine konan parçanın hikâyesi. |  |
| D01 | anlatici | 30.6 | Ses kulak zarını titretir. Üç küçük kemik bu titreşimi iç kulağa taşır. Sonuncusu üzengi. |  |
| D02 | anlatici | 37.2 | Boyu üç milimetre kadar, ağırlığı iki dört miligram. Bir kum tanesi gibi. |  |
| D03 | anlatici | 43.0 | Bazen bu kemik sertleşir ve titreyemez. Adı otoskleroz. İşitme azalır. |  |
| D04 | anlatici | 47.9 | Çözümlerden biri, kemiği birkaç milimetrelik bir protezle değiştiren bir ameliyat. |  |
| D05 | anlatici | 52.7 | Amerika'da sigortasız fiyatı yaklaşık yedi ile on beş bin dolar arasında. Parçanın kendisi ise bunun küçük bir kısmı. |  |
| D06 | anlatici | 61.2 | Bir pirinç tanesi. Yanında, ondan küçük bir kemik. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif F majör, ince çan ve flüt.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
