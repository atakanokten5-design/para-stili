# Ahtapot yavrusu ve ilk ahtapot çiftliği — çekim planı (taslak)

~62 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 117 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Türe göre değişir: dev Pasifik ahtapotunun yumurtası pirinç tanesi kadar, yavrular birkaç milimetre; bazı akvaryumlar bezelye boyunda yavrulardan söz ediyor. Anne on binlerce yumurtayı aylarca korur ve yavrular çıkınca ölür. Para açısı: dünyanın ilk ticari ahtapot çiftliği planı ve buna karşı yasaklar.

**Kanca:** Bir anne aylarca yemek yemeden yumurtalarını koruyor. Bir şirket ise bu yavruları satmak istiyor.

**Para açısı:** İspanyol Nueva Pescanova, Gran Canaria'da yılda binlerce ton ahtapot üretecek ilk ticari çiftliği planladı; Washington eyaleti 13 Mart 2024'te ahtapot çiftliğini yasakladı, Kaliforniya izledi; şirket başvurusunu Temmuz 2026'da geri çekti.

**Saygı / dikkat:** Hayvanlara eziyet gösterilmez; çiftlik tartışması iki taraflı ve sakin.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Kaya oyuğu (kâğıt), asılı beyaz yumurta salkımları, akvaryum, bir yasama salonu (sade sıralar), liman binası.

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | kaya oyuğu · tavandan beyaz yumurta salkımları sarkıyor; anne ahtapot su üflüyor | L01, L02 | 0.0 | 6.8 |
| a02 | akvaryum · minicik yavrular suda dağılıyor | L03 | 6.8 | 13.5 |
| s01 | akvaryum önü · bakıcı ve ziyaretçi camın önünde | K01, K02, K03, K04 | 13.5 | 20.3 |
| k02 | kart: 'Bir anne, bir çiftlik.' | L04 | 20.3 | 24.8 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Çiftlik' | — | 24.8 | 27.5 |
| d01 | kaya oyuğu · yumurtalar; sayaç on binlere çıkıyor | D01, D02 | 27.5 | 36.7 |
| d02 | liman binası · planlar masada; etiket 'GRAN CANARIA' | D03 | 36.7 | 44.2 |
| d03 | yasama salonu · bir el kâğıda imza atıyor; etiket '13 MART 2024' | D04 | 44.2 | 53.6 |
| d04 | liman binası · planlar katlanıp kaldırılıyor; etiket 'TEMMUZ 2026' | D05 | 53.6 | 58.0 |
| e01 | kaya oyuğu · anne yumurtalara su üflüyor -> kararır, açılışa bağlanır | D06 | 58.0 | 62.2 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Bir kaya oyuğu. Tavanda binlerce pirinç tanesi gibi yumurta. |  |
| L02 | anlatici | 4.7 | Anne aylardır yanlarından ayrılmıyor. |  |
| L03 | anlatici | 6.8 | İnternetteki bilgi: ahtapotlar pire büyüklüğünde doğar. Bu türe göre değişiyor; ama hepsi çok küçük. |  |
| K01 | ziyaretci | 13.5 | Anne ne yiyor? |  |
| K02 | bakici | 15.3 | Hiçbir şey. |  |
| K03 | ziyaretci | 16.7 | Ne zamana kadar? |  |
| K04 | bakici | 18.5 | Yavrular çıkana kadar. |  |
| L04 | anlatici | 20.3 | Bu bir annenin, ve ahtapotu çiftlikte üretme fikrinin hikâyesi. |  |
| D01 | anlatici | 27.5 | Dev Pasifik ahtapotu tek seferde on binlerce yumurta bırakıyor. Anne onları aylarca temizliyor, koruyor. |  |
| D02 | anlatici | 34.1 | Yavrular çıktıktan sonra ise ölüyor. |  |
| D03 | anlatici | 36.7 | Bir İspanyol balık şirketi, Nueva Pescanova, ahtapotu ilk kez büyük ölçekte çiftlikte üretmek istiyor. Kanarya Adaları'nda. |  |
| D04 | anlatici | 44.2 | Karşı çıkanlar da var. On üç Mart iki bin yirmi dörtte Amerika'da Washington eyaleti ahtapot çiftliğini yasaklıyor. Kaliforniya da izliyor. | Karşı çıkanlar da var. 13 Mart 2024'te Amerika'da Washington eyaleti ahtapot çiftliğini yasaklıyor. Kaliforniya da izliyor. |
| D05 | anlatici | 53.6 | İki bin yirmi altı Temmuzunda şirket başvurusunu geri çekiyor. | Temmuz 2026'da şirket başvurusunu geri çekiyor. |
| D06 | anlatici | 58.0 | Kaya oyuğunda ise anne hâlâ bekliyor. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif D minör, su altı pad.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
