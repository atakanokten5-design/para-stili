# Tüy korkusu ve dünyanın en pahalı tüyü — çekim planı (taslak)

~63 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 119 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Ad olarak var, ama klinik veri yok: 'pteronofobi' internette tüyle gıdıklanma ya da tüy korkusu diye geçiyor; DSM'de ayrı bir tanı değil, yaygınlığına dair çalışma bulunamadı (özgül fobi başlığına girer). Para açısı: dünyanın en pahalı tüyü, İzlanda'nın elle toplanan pufla kuşu tüyü.

**Kanca:** Bazı insanlar tüyden korkuyor. Bazıları ise bir kilo tüye bin dört yüz avro veriyor.

**Para açısı:** İzlanda pufla (eider) tüyü: yuvalardan elle toplanır, temizlenmiş tüy 1.400 €/kg üstü; dünyada yılda en fazla ~4.000 kg toplanıyor, dörtte üçü İzlanda'dan.

**Saygı / dikkat:** Fobi alay konusu yapılmaz; 'korkunç ama komik' tonu yok. Fobisi olana destek alınabileceği tek cümleyle söylenir.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Yatak odası (kâğıt yorgan), tek bir tüy, İzlanda kıyısı (kâğıt çimen ve yuvalar), temizleme masası, terazi.

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | yatak odası · yastıktan tek bir tüy çıkıyor, havada süzülüyor | L01, L02 | 0.0 | 7.8 |
| a02 | tüy yakın plan · havada yavaşça dönüyor | L03, L04 | 7.8 | 21.1 |
| s01 | İzlanda kıyısı · çiftçi yuvalardan tüy topluyor, alıcı terazinin başında | K01, K02, K03, K04 | 21.1 | 28.7 |
| k02 | kart: 'Bin dört yüz avro.' | L05 | 28.7 | 32.8 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Pufla' | — | 32.8 | 35.5 |
| d01 | İzlanda kıyısı · ördek benzeri kuşlar yuvada; yuvaların kenarı gri tüyle kaplı | D01 | 35.5 | 42.6 |
| d02 | temizleme masası · tüy, ot ve kum ayıklanıyor | D02 | 42.6 | 47.4 |
| d03 | terazi · '1 KG · 1.400 € +' | D03 | 47.4 | 52.7 |
| d04 | dünya terazisi · bir kefede 4.000 kg etiketi; dörtte üçü İzlanda bayrağı renginde kâğıt | D04 | 52.7 | 58.9 |
| e01 | yatak odası · tüy yere süzülüyor -> kararır, açılışa bağlanır | D05 | 58.9 | 63.2 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Bir yastıktan tek bir tüy çıkıyor. |  |
| L02 | anlatici | 3.4 | Bazı insanlar için bu küçük şey, gerçek bir korku. |  |
| L03 | anlatici | 7.8 | İnternetteki bilgi: pteronofobi, tüyle gıdıklanma korkusu. Bu ad kullanılıyor, ama onu inceleyen bir çalışma bulamadık. |  |
| L04 | anlatici | 14.8 | Doktorlar bu tür korkuları 'özgül fobi' başlığında ele alıyor. Ve destek almak mümkün. |  |
| K01 | alici | 21.1 | Bir kilo ne kadar? |  |
| K02 | ciftci | 23.3 | Altmış yuva kadar. |  |
| K03 | alici | 25.1 | Fiyat soruyorum. |  |
| K04 | ciftci | 26.5 | Ben de onu söylüyorum. |  |
| L05 | anlatici | 28.7 | Bu bir tüyün hikâyesi: kimine korku, kimine servet. |  |
| D01 | anlatici | 35.5 | İzlanda'da pufla kuşu yuvasını kendi göğüs tüyüyle döşüyor. Yavrular yuvadan ayrılınca bu tüy elle toplanıyor. |  |
| D02 | anlatici | 42.6 | Sonra tek tek ayıklanıyor. Bir kiloyu temizlemek onlarca saat sürebiliyor. |  |
| D03 | anlatici | 47.4 | Temizlenmiş bir kilo pufla tüyü bin dört yüz avronun üstünde satılıyor. |  |
| D04 | anlatici | 52.7 | Dünyada bir yılda toplanan miktar en fazla dört bin kilo. Dörtte üçü İzlanda'dan. |  |
| D05 | anlatici | 58.9 | Bir yastıktan tek bir tüy çıkıyor. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif D majör, hafif rüzgâr tınısı.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
