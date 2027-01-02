# Kafasız hamam böceği ve böcek fabrikası — çekim planı (taslak)

~64 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 121 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Büyük ölçüde doğru: hamam böceği kafasız haftalarca yaşayabilir (Joseph Kunkel, UMass; Scientific American). Ama ölüm sebebi genelde açlıktan önce susuzluk (su içemez). Para açısı: Çin'de ilaç ve gıda atığı için milyarlarca hamam böceği yetiştiren tesisler.

**Kanca:** Bir binada altı milyar hamam böceği. Ve bu bir fabrika.

**Para açısı:** Gooddoctor (Xichang) geleneksel ilaç için ~6 milyar hamam böceği yetiştiriyor (2018 haberleri); Shandong Qiaobin (Jinan) günde 50 ton yemek atığını hamam böceklerine yediriyor.

**Saygı / dikkat:** Tiksindirici yakın plan yok; böcekler sevimli kâğıt kesik, sayıca kalabalık ama düzenli.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Mutfak tezgâhı (gece), bina silüeti ve raf sistemleri (kâğıt), atık kamyonu, laboratuvar.

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | fabrika koridoru · tavana kadar raflar; raflarda sayısız küçük siyah nokta | L01, L02 | 0.0 | 8.2 |
| a02 | mutfak tezgâhı · gece, kafası olmayan bir böcek yürüyor; soru işareti | L03 | 8.2 | 13.9 |
| s01 | fabrika girişi · bekçi ve mühendis; arkada raflar | K01, K02, K03, K04 | 13.9 | 21.2 |
| k02 | kart: 'Ölmeyen böcek, satılan böcek.' | L04 | 21.2 | 26.1 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Dayanıklılık' | — | 26.1 | 28.8 |
| d01 | kâğıt şema · böcek gövdesinde küçük delikler 'NEFES' | D01, D02 | 28.8 | 41.6 |
| d02 | bina silüeti · 'XICHANG'; raflar | D03 | 41.6 | 48.3 |
| d03 | atık kamyonu · yemek artıkları rampaya dökülüyor; etiket 'GÜNDE 50 TON' | D04, D05 | 48.3 | 58.5 |
| e01 | fabrika koridoru · raflar; ışıklar kararıyor -> kararır, açılışa bağlanır | D06 | 58.5 | 64.0 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Bir bina. Tavana kadar raflar. Raflarda milyarlarca hamam böceği. |  |
| L02 | anlatici | 4.7 | Ve bu bir hata değil, bir fabrika. |  |
| L03 | anlatici | 8.2 | İnternetteki bilgi: hamam böceği kafası olmadan haftalarca yaşar. Bu büyük ölçüde doğru. |  |
| K01 | bekci | 13.9 | Kaç tane var içeride? |  |
| K02 | muhendis | 16.2 | Altı milyar civarı. |  |
| K03 | bekci | 18.0 | Hepsini kim sayıyor? |  |
| K04 | muhendis | 19.8 | Kimse. Tartıyoruz. |  |
| L04 | anlatici | 21.2 | Bu dayanıklı bir böceğin, ve onu işe koşan fabrikaların hikâyesi. |  |
| D01 | anlatici | 28.8 | Hamam böceği burnuyla nefes almaz. Gövdesindeki küçük deliklerle alır. Beyni de tek bir merkezde değil. |  |
| D02 | anlatici | 35.9 | Kafası gidince haftalarca yaşayabilir. Ama su içemez: genelde açlıktan önce susuzluktan ölür. |  |
| D03 | anlatici | 41.6 | Çin'de Xichang'daki bir tesiste yaklaşık altı milyar hamam böceği yetiştiriliyor. Geleneksel ilaç yapımı için. | Çin'de Xichang'daki bir tesiste yaklaşık 6 milyar hamam böceği yetiştiriliyor. Geleneksel ilaç yapımı için. |
| D04 | anlatici | 48.3 | Jinan'da başka bir tesis her gün elli ton yemek atığını hamam böceklerine yediriyor. | Jinan'da başka bir tesis her gün 50 ton yemek atığını hamam böceklerine yediriyor. |
| D05 | anlatici | 54.5 | Böcekler atığı yiyor, sonra kendileri hayvan yemi oluyor. |  |
| D06 | anlatici | 58.5 | Bir bina. Tavana kadar raflar. Ve hiçbiri pes etmiyor. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif B minör, hızlı pizzicato.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
