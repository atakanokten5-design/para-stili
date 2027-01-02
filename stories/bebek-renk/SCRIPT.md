# Bebekler siyah beyaz mı görür? — çekim planı (taslak)

~65 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 123 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Yanlış: yenidoğanlar soluk renk görür, özellikle yoğun kırmızıyı; görme keskinliği ve kontrast düşüktür. Tam üç renkli görme 2–3 ayda gelişir; 4–6 ayda renkleri kategorilere ayırırlar (Sussex, Skelton 2017).

**Kanca:** Bebek odası için satılan siyah beyaz kartlar. Ama sebep, sanıldığı gibi değil.

**Para açısı:** Siyah-beyaz bebek kartları ve oyuncakları satılıyor: işe yaramalarının sebebi renk körlüğü değil, yüksek kontrast.

**Saygı / dikkat:** Bebekler sevimli, güvenli; ebeveynlere suçlayıcı dil yok.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Bebek odası (kâğıt beşik, mobil), siyah-beyaz kartlar, soluk-renkli dünya efekti (kâğıt filtre), laboratuvar masası.

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | bebek odası · beşiğin üstünde siyah beyaz desenli kartlar sallanıyor | L01, L02 | 0.0 | 7.8 |
| a02 | bebeğin bakışı · dünya soluk renkli ve bulanık; kırmızı bir top net | L03 | 7.8 | 12.6 |
| s01 | bebek odası · anne ve baba beşiğe kırmızı ve gri iki oyuncak tutuyor | K01, K02, K03, K04 | 12.6 | 20.2 |
| k02 | kart: 'İlk renk kırmızı.' | L04 | 20.2 | 24.8 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Kontrast' | — | 24.8 | 27.4 |
| d01 | kâğıt göz şeması · retina hücreleri yavaşça yerine oturuyor | D01 | 27.4 | 33.2 |
| d02 | renk şeridi · önce kırmızı beliriyor, sonra yeşil, sarı, mavi | D02 | 33.2 | 40.3 |
| d03 | laboratuvar · bebek bir ekrana bakıyor; renk kartları gruplara ayrılıyor | D03 | 40.3 | 48.8 |
| d04 | raf · siyah beyaz kartlar paketlerde; etiket 'KONTRAST' | D04 | 48.8 | 57.6 |
| e01 | bebek odası · kartlar sallanıyor; bebeğin eli kırmızı topa uzanıyor -> kararır, açılışa bağlanır | D05 | 57.6 | 64.6 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Bir bebek odası. Beşiğin üstünde siyah beyaz kartlar. |  |
| L02 | anlatici | 4.2 | Çünkü bebekler siyah beyaz görürmüş. Öyle mi? |  |
| L03 | anlatici | 7.8 | İnternetteki bilgi yanlış. Yenidoğanlar renk görür; sadece soluk ve bulanık. |  |
| K01 | baba | 12.6 | Gri olanı alsın, nasılsa renk görmüyor. |  |
| K02 | anne | 15.8 | Bak, kırmızıya dönüyor. |  |
| K03 | baba | 17.6 | Tesadüf. |  |
| K04 | anne | 18.4 | Üç kere mi? |  |
| L04 | anlatici | 20.2 | Bu bir yanlış bilginin, ve gelişen bir gözün hikâyesi. |  |
| D01 | anlatici | 27.4 | Doğduğumuzda gözümüzün ve beynimizin görme bölgesi henüz gelişiyor. Keskinlik düşük, kontrast zayıf. |  |
| D02 | anlatici | 33.2 | Ama renkler orada. Önce yoğun kırmızı fark ediliyor. Tam renkli görme iki üç ayda oturuyor. |  |
| D03 | anlatici | 40.3 | İki bin on yedide Sussex Üniversitesi bir şey daha gösteriyor: dört altı aylık bebekler renkleri gruplara ayırmaya başlıyor. | 2017'de Sussex Üniversitesi bir şey daha gösteriyor: dört altı aylık bebekler renkleri gruplara ayırmaya başlıyor. |
| D04 | anlatici | 48.8 | Peki siyah beyaz kartlar? İşe yarıyorlar, ama renk görmedikleri için değil. Bulanık bir gözde en güçlü işaret, yüksek kontrast. |  |
| D05 | anlatici | 57.6 | Bir bebek odası. Beşiğin üstünde siyah beyaz kartlar. Ve bir kırmızı top. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif C majör, müzik kutusu.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
