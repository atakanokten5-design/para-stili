# Kedinin kuyruğu ve para kedisi — çekim planı (taslak)

~61 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 114 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Kanıtsız: bunu ölçen bir çalışma bulunamadı. Erkekler ortalama biraz daha iri, ama kuyruk boyu büyük ölçüde kalıtsal (kısa kuyruk genleri). Ev kedisinin kuyruğu ~30 cm. Para açısı: el sallayan 'para kedisi' maneki-neko (Japon dükkân tılsımı) ve kısa kuyruklu Japon bobtail.

**Kanca:** Dükkânların vitrininde bir kedi el sallıyor; müşteri ve para çağırıyor.

**Para açısı:** Maneki-neko dükkânlarda para ve müşteri çağıran tılsım; kaldırdığı pati ve tuttuğu sikke (koban) bereketi simgeler. Kısa kuyruk, Japon bobtail ırkından.

**Saygı / dikkat:** Dinî mekân (tapınak) çizilmez; maneki-neko bir dükkân vitrininde.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Dükkân vitrini, el sallayan seramik kedi (kendi çizimimiz; marka yok), cetvel ve kediler, veteriner masası.

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | dükkân vitrini · seramik bir kedi patisini sallıyor; elinde altın sikke | L01, L02 | 0.0 | 6.8 |
| a02 | cetvel · iki gerçek kedi yan yana, kuyrukları ölçülüyor; soru işareti | L03 | 6.8 | 12.6 |
| s01 | veteriner masası · veteriner bir kedinin kuyruğunu ölçüyor, sahibi bakıyor | K01, K02, K03, K04 | 12.6 | 21.6 |
| k02 | kart: 'Bir kuyruk, bir tılsım.' | L04 | 21.6 | 26.1 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Kuyruk' | — | 26.1 | 28.8 |
| d01 | kâğıt şema · kediler; ortalama kuyruk '≈30 CM' | D01, D02 | 28.8 | 40.3 |
| d02 | kısa kuyruklu bir kedi · ponpon gibi kuyruk | D03 | 40.3 | 44.2 |
| d03 | dükkân vitrinleri · sıra sıra el sallayan kediler; bazısı sağ, bazısı sol pati | D04 | 44.2 | 51.4 |
| d04 | dükkân · kasa; bir müşteri giriyor, kedi el sallıyor | D05 | 51.4 | 56.2 |
| e01 | dükkân vitrini · kedi el sallamaya devam ediyor -> kararır, açılışa bağlanır | D06 | 56.2 | 60.9 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Bir dükkân vitrini. Seramik bir kedi el sallıyor. |  |
| L02 | anlatici | 4.2 | Japonya'da buna para kedisi deniyor. |  |
| L03 | anlatici | 6.8 | İnternetteki bilgi: erkek kedilerin kuyruğu dişilerden uzun. Bunu ölçen bir çalışma bulamadık. |  |
| K01 | sahip | 12.6 | Erkek olduğu için mi kuyruğu bu kadar uzun? |  |
| K02 | veteriner | 16.6 | Annesinin kuyruğuna baktınız mı? |  |
| K03 | sahip | 18.9 | O da uzundu. |  |
| K04 | veteriner | 20.7 | İşte. |  |
| L04 | anlatici | 21.6 | Bu bir kuyruğun, ve el sallayan bir kedinin hikâyesi. |  |
| D01 | anlatici | 28.8 | Bir ev kedisinin kuyruğu ortalama otuz santimetre kadar. Erkekler biraz daha iri olabiliyor. |  |
| D02 | anlatici | 35.0 | Ama kuyruk boyunu asıl genler belirliyor. Bazı ırklarda kuyruk doğuştan kısa. |  |
| D03 | anlatici | 40.3 | Japon bobtail bunlardan biri. Kuyruğu bir ponpon kadar. |  |
| D04 | anlatici | 44.2 | Para kedisi de çoğunlukla bu kısa kuyrukla çiziliyor. Kaldırdığı pati müşteri, elindeki sikke bereket demek. |  |
| D05 | anlatici | 51.4 | Japon dükkânlarında yüzyıldan fazladır vitrinde. Bugün dünyanın her yerinde satılıyor. |  |
| D06 | anlatici | 56.2 | Bir dükkân vitrini. Bir kedi, el sallıyor. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif E♭ majör, koto'yu taklit etmeyen pizzicato.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
