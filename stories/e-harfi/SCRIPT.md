# E harfinin değeri — çekim planı (taslak)

~66 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 127 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Doğru: metinlerde harflerin ~%12,7'si E; sözlük kelimelerinde ~%11. Para açısı: Morse alfabesinde E tek nokta (en sık harf en kısa kod: zaman = para) ve Scrabble'da 1 puan, 12 taş (Butts 1938, gazete harf sayımı).

**Kanca:** Bir harf ne kadar sıksa o kadar ucuz.

**Para açısı:** Telgrafta kısa kod daha hızlı = daha ucuz mesaj; Scrabble'da sık harf az puan. Kıtlık değer belirler: Q ve Z 10 puan.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Matbaa kasası (harf gözleri), telgraf masası, oyun tahtası ve harf taşları (kendi tasarımımız; marka logosu yok), gazete sayfası.

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | oyun tahtası · bir 'E' taşı tahtaya konuyor; köşesinde '1' | L01, L02 | 0.0 | 7.3 |
| a02 | gazete sayfası · E harfleri sarıya boyanıyor; her sekiz harften biri | L03 | 7.3 | 12.2 |
| s01 | telgraf masası · telgrafçı tuşa basıyor, müşteri parasını sayıyor | K01, K02, K03 | 12.2 | 18.5 |
| k02 | kart: 'Bir nokta, bir puan.' | L04 | 18.5 | 23.0 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Kod' | — | 23.0 | 25.7 |
| d01 | matbaa kasası · harf gözleri; E gözü en büyük ve dolu | D01 | 25.7 | 32.8 |
| d02 | telgraf şeridi · tek bir nokta: 'E = ·' | D02, D03 | 32.8 | 45.1 |
| d03 | gazete · 1938; bir el harfleri sayıp çetele tutuyor | D04 | 45.1 | 53.1 |
| d04 | oyun taşları · on iki E taşı yan yana; yanlarında tek Q ve tek Z, '10' | D05 | 53.1 | 61.1 |
| e01 | oyun tahtası · E taşı yerinde -> kararır, açılışa bağlanır | D06 | 61.1 | 66.3 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Bir harf taşı. Üstünde E. Değeri: bir puan. |  |
| L02 | anlatici | 4.2 | Çünkü E, İngilizcenin en sık harfi. |  |
| L03 | anlatici | 7.3 | İnternetteki bilgi doğru: metinlerde harflerin yaklaşık yüzde on üçü E. | İnternetteki bilgi doğru: metinlerde harflerin yaklaşık %12,7'si E. |
| K01 | musteri | 12.2 | Mesaj ne kadar? |  |
| K02 | telgrafci | 14.0 | Kelime başına. |  |
| K03 | musteri | 15.3 | O zaman hep E'li kelimeler yazayım. |  |
| L04 | anlatici | 18.5 | Bu bir harfin, ve sıklığın nasıl fiyata dönüştüğünün hikâyesi. |  |
| D01 | anlatici | 25.7 | Telgraf alfabesi hazırlanırken, anlatıldığına göre, bir matbaanın harf kasasına bakılıyor: hangi harften kaç tane var? |  |
| D02 | anlatici | 32.8 | En çok E var. Ona en kısa kod veriliyor: tek bir nokta. |  |
| D03 | anlatici | 38.5 | Sık harf kısa kod demek. Kısa kod hızlı mesaj, hızlı mesaj da ucuz telgraf. |  |
| D04 | anlatici | 45.1 | Bin dokuz yüz otuz sekiz. Mimar Alfred Butts bir kelime oyunu tasarlıyor. O da gazetelerdeki harfleri sayıyor. | 1938. Mimar Alfred Butts bir kelime oyunu tasarlıyor. O da gazetelerdeki harfleri sayıyor. |
| D05 | anlatici | 53.1 | E'ye on iki taş ve bir puan veriyor. En nadir harfler Q ve Z ise on puan. | E'ye 12 taş ve bir puan veriyor. En nadir harfler Q ve Z ise on puan. |
| D06 | anlatici | 61.1 | Bir harf taşı. Üstünde E. Değeri: bir puan. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif D majör, telgraf tıkırtısı ritmi.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
