# Kokmayan koltuk altı, satılan deodorant — çekim planı (taslak)

~71 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 135 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Büyük ölçüde doğru: ABCC11 genindeki rs17822931 varyantının kokusuz (AA) hâli Doğu Asya'da, özellikle Kore'de çok yaygın. Ama '%0,006' rakamı birincil kaynakta bulunamadı; Bristol araştırması Kore'yi değil İngiliz kadınları inceledi.

**Kanca:** Kokmayan insanların çoğu yine de her sabah deodorant sürüyor.

**Para açısı:** Bristol 2013: kokusuz geni taşıyan kadınların %78'i neredeyse her gün deodorant kullanıyor. İhtiyaç olmadan satılan bir ürün; genetik test bunu söyleyebilir.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Banyo rafı, eczane tezgâhı, kulak kiri karşılaştırması için iki kâğıt kart (bal/pirinç kepeği), laboratuvar masası.

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | banyo rafı · sabah, bir el deodorantı alıyor; ayna buğulu | L01, L02 | 0.0 | 6.4 |
| a02 | harita masası · kâğıt kesik Kore yarımadası, üstünde küçük bir etiket 'ABCC11' | L03 | 6.4 | 11.7 |
| s01 | eczane · tezgâhın arkasında eczacı, önünde müşteri | K01, K02, K03 | 11.7 | 17.1 |
| k02 | kart: 'Bir gen, bir alışkanlık.' | L04 | 17.1 | 22.1 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Kulak Kiri' | — | 22.1 | 24.8 |
| d01 | laboratuvar masası · iki kart: 'ISLAK' ve 'KURU'; bir büyüteç | D01, D02 | 24.8 | 35.4 |
| d02 | harita masası · Doğu Asya kâğıdı üstünde 'KURU' kartları çoğalıyor | D03, D04 | 35.4 | 46.4 |
| d03 | anket masası · kâğıt dosya 'BRISTOL 2013', sayaç '6.495' | D05, D06 | 46.4 | 60.6 |
| d04 | eczane rafı · deodorantlar sıra sıra, birinin üstünde etiket 'GEREK YOK?' | D07 | 60.6 | 66.3 |
| e01 | banyo rafı · el deodoranta uzanıyor, duruyor -> kararır, açılışa bağlanır | D08 | 66.3 | 70.6 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Her sabah aynı hareket. Kapak açılır, deodorant sürülür. |  |
| L02 | anlatici | 4.2 | Peki ya hiç kokmuyorsanız? |  |
| L03 | anlatici | 6.4 | İnternetteki bilgi: Korelilerin çoğunda koltuk altı kokusu yok. Bu kısmen doğru. |  |
| K01 | musteri | 11.7 | Bir deodorant alayım. |  |
| K02 | eczaci | 13.5 | Kokuyor musunuz? |  |
| K03 | musteri | 14.8 | Hiç bilmiyorum. Herkes alıyor. |  |
| L04 | anlatici | 17.1 | Bu, bir genin ve onu bilmeden alınan bir ürünün hikâyesi. |  |
| D01 | anlatici | 24.8 | Kokunun anahtarı ABCC11 adlı bir gende. Tek bir harf değişince ter kokusuz oluyor. |  |
| D02 | anlatici | 31.0 | Aynı harf kulak kirini de değiştiriyor: ıslak yerine kuru. |  |
| D03 | anlatici | 35.4 | Bu kokusuz hâl Doğu Asya'da çok yaygın, Kore'de en yaygın yerlerden biri. |  |
| D04 | anlatici | 41.1 | İnternetteki yüzde sıfır virgül sıfır sıfır altı rakamının kaynağını ise bulamadık. | İnternetteki %0,006 rakamının kaynağını ise bulamadık. |
| D05 | anlatici | 46.4 | İki bin on üçte Bristol Üniversitesi İngiltere'de altı bin dört yüz doksan beş kadına bakıyor. | 2013'te Bristol Üniversitesi İngiltere'de 6.495 kadına bakıyor. |
| D06 | anlatici | 53.5 | Yüzde ikisi kokusuz geni taşıyor. Ve onların yüzde yetmiş sekizi neredeyse her gün deodorant kullanıyor. | Yüzde ikisi kokusuz geni taşıyor. Ve onların %78'i neredeyse her gün deodorant kullanıyor. |
| D07 | anlatici | 60.6 | Araştırmacıların önerisi basit: kulak kirine bakın. Kuruysa, belki bu paraya gerek yok. |  |
| D08 | anlatici | 66.3 | Ama her sabah, yine aynı hareket. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif F majör, hafif pizzicato.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
