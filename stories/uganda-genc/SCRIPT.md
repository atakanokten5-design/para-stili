# Uganda: yarısı çocuk bir ülke — çekim planı (taslak)

~67 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 127 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Yaklaşık doğru: kaynağa göre 15 yaş altı %43–48; 2024 sayımına göre nüfusun yarısı 18 yaş altında, ortanca yaş ~16. Nüfus 1950'de ~5,2 milyon, 2024 sayımında 45.935.046 (listelistteki 43 milyon eskimiş).

**Kanca:** Bir ülkenin yarısı, oy kullanacak yaşta değil.

**Para açısı:** Çok genç bir nüfus: her yıl yeni okul sırası, yeni iş ihtiyacı. Sayım bütçe planının temeli. (Rakam uydurulmaz; yalnız sayım verisi.)

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Kâğıt kalabalık (çocuklar ve yetişkinler, yaş renkleriyle), bir sayım memurunun defteri, okul sırası, kâğıt nüfus piramidi (kendi tasarımımız).

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | kalabalık · kâğıt figürler sıra sıra; çocuklar turuncu, yetişkinler gri; yarısı turuncu | L01, L02 | 0.0 | 6.0 |
| a02 | rakam kâğıdı · '%48 · 15 YAŞ ALTI' | L03 | 6.0 | 14.9 |
| s01 | kapı önü · sayım memuru defterle; kapıda bir çocuk | K01, K02, K03, K04 | 14.9 | 21.6 |
| k02 | kart: 'Bir sayım, bir gelecek.' | L04 | 21.6 | 25.7 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Sayım' | — | 25.7 | 28.4 |
| d01 | defter · sayfa '1950 · ~5 MİLYON' | D01 | 28.4 | 33.2 |
| d02 | defter · sayfalar çevriliyor, sayılar büyüyor; son sayfa '2024 · 45.935.046' | D02 | 33.2 | 41.7 |
| d03 | kâğıt piramit · alt basamaklar çok geniş, üst basamaklar ince | D03, D04 | 41.7 | 49.6 |
| d04 | okul sırası · sıralar uzayıp ufka kadar gidiyor | D05, D06 | 49.6 | 62.0 |
| e01 | kalabalık · turuncu figürler bir adım öne çıkıyor -> kararır, açılışa bağlanır | D07 | 62.0 | 67.1 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Bir ülke düşünün. Her iki kişiden biri çocuk. |  |
| L02 | anlatici | 4.2 | Bu ülke Uganda. |  |
| L03 | anlatici | 6.0 | İnternetteki bilgi: nüfusun yüzde kırk sekizi on beş yaşın altında. Kaynağa göre yüzde kırk üç ile kırk sekiz arasında. |  |
| K01 | memur | 14.9 | Evde kaç kişi var? |  |
| K02 | cocuk | 17.1 | Sekiz. |  |
| K03 | memur | 18.0 | Kaçı yetişkin? |  |
| K04 | cocuk | 19.4 | İki. Bir de dedem. |  |
| L04 | anlatici | 21.6 | Bu bir sayımın, ve onun gösterdiği geleceğin hikâyesi. |  |
| D01 | anlatici | 28.4 | Bin dokuz yüz elli. Uganda'da yaklaşık beş milyon kişi yaşıyor. | 1950. Uganda'da yaklaşık beş milyon kişi yaşıyor. |
| D02 | anlatici | 33.2 | İki bin yirmi dört sayımı: kırk beş milyon dokuz yüz otuz beş bin kırk altı kişi. Dokuz kat. | 2024 sayımı: 45.935.046 kişi. Dokuz kat. |
| D03 | anlatici | 41.7 | Nüfusun yarısı on sekiz yaşın altında. Ortanca yaş yaklaşık on altı. |  |
| D04 | anlatici | 47.0 | Türkiye'de bu yaş otuzların üstünde. |  |
| D05 | anlatici | 49.6 | Bu her yıl yeni okul sırası demek. Birkaç yıl sonra da yeni iş. |  |
| D06 | anlatici | 55.8 | Sayımın asıl işi bu: kaç sıra, kaç öğretmen, kaç iş gerektiğini önceden görmek. |  |
| D07 | anlatici | 62.0 | Her iki kişiden biri çocuk. Ve hepsi büyüyor. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif D majör, sıcak marimba (sentez).
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
