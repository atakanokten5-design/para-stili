# Penguen dışkısı ve uzaydan sayım — çekim planı (taslak)

~64 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 121 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Yanlış: bu rakamın kaynağı yok. Penguenlerin idrar kesesi yoktur; atığı ürik asit olarak beyaz bir macun hâlinde (guano) çıkarır. Bu lekeler o kadar belirgin ki imparator penguen kolonileri uydudan sayılıyor.

**Kanca:** Uzaydan bakınca buzun üstünde kahverengi lekeler: penguenler.

**Para açısı:** Guano 19. yüzyılda gübre olarak altın değerindeydi: Peru'nun 'guano çağı', ABD'nin 1856 Guano Adaları Yasası.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Buz ovası, kâğıt uydu, kahverengi lekeli harita (kendi çizimimiz: açık mavi harita + kesikli yay YOK), 19. yüzyıl liman ve çuvallar.

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | uzay · kâğıt uydu buzun üstünden geçiyor; aşağıda kahverengi lekeler | L01, L02 | 0.0 | 5.5 |
| a02 | buz ovası · penguen sürüsü; buz beyaz, kenarlarda kahverengi | L03 | 5.5 | 11.7 |
| s01 | araştırma çadırı · araştırmacı ve pilot bir uydu fotoğrafına bakıyor | K01, K02, K03, K04 | 11.7 | 18.9 |
| k02 | kart: 'Değerli bir leke.' | L04 | 18.9 | 24.3 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Guano' | — | 24.3 | 27.0 |
| d01 | kesit çizimi · bir penguenin içinden kâğıt şema: 'İDRAR KESESİ YOK' | D01, D02 | 27.0 | 35.4 |
| d02 | uydu fotoğrafı · kahverengi lekelerin çevresine kâğıt çerçeveler konuyor; sayaç | D03 | 35.4 | 41.6 |
| d03 | 19. yüzyıl limanı · çuvallar, gemiler; çuvalda 'GUANO' | D04, D05 | 41.6 | 57.1 |
| d04 | buz ovası · penguenler yürüyor; arkalarında beyaz izler | D06 | 57.1 | 60.2 |
| e01 | uzay · uydu yeniden geçiyor; lekeler -> kararır, açılışa bağlanır | D07 | 60.2 | 64.4 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Uzaydan Antarktika. Beyazın ortasında kahverengi lekeler. |  |
| L02 | anlatici | 3.4 | Bunlar kaya değil. Penguenler. |  |
| L03 | anlatici | 5.5 | İnternetteki bilgi: Antarktika buzlarının yüzde üçü penguen idrarı. Bu rakamın bir kaynağı yok. |  |
| K01 | pilot | 11.7 | Bu leke ne? |  |
| K02 | arastirmaci | 13.5 | Bir penguen kolonisi. |  |
| K03 | pilot | 15.3 | Penguenleri mi görüyoruz? |  |
| K04 | arastirmaci | 17.1 | Hayır. Arkalarında bıraktıklarını. |  |
| L04 | anlatici | 18.9 | Bu bir lekenin hikâyesi: bilim için de, para için de değerli. |  |
| D01 | anlatici | 27.0 | Penguenler idrar etmez. İdrar keseleri yok. |  |
| D02 | anlatici | 30.1 | Atıklarını ürik asit olarak, beyaz bir macun hâlinde çıkarırlar. Adı guano. |  |
| D03 | anlatici | 35.4 | Guano buzu boyar. İngiliz Antarktika Araştırmaları bu lekelerden imparator penguen kolonilerini uydudan buluyor. |  |
| D04 | anlatici | 41.6 | Guanonun bir de altın çağı var. On dokuzuncu yüzyılda deniz kuşlarının guanosu en değerli gübre. |  |
| D05 | anlatici | 48.7 | Peru zenginleşiyor. ABD bin sekiz yüz elli altıda sahipsiz guano adalarına el koymasına izin veren bir yasa çıkarıyor. | Peru zenginleşiyor. ABD 1856'da sahipsiz guano adalarına el koymasına izin veren bir yasa çıkarıyor. |
| D06 | anlatici | 57.1 | Antarktika'da ise guano satılmıyor. Sadece sayılıyor. |  |
| D07 | anlatici | 60.2 | Uzaydan bakınca, buzun üstünde kahverengi lekeler. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif C majör, buzlu çan.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
