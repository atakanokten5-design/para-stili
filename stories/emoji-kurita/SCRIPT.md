# 176 küçük resim — çekim planı (taslak)

~69 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 131 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Doğru: e (絵, resim) + moji (文字, harf/karakter). İngilizce 'emotion' ile ilgisi yok. İlk yaygın set 1999'da NTT DOCOMO'nun i-mode hizmeti için Shigetaka Kurita'nın ekibinin 176 emojisi; MoMA 2016'da koleksiyonuna aldı.

**Kanca:** Bir telefon şirketi, 250 karakterlik mesaja sığmak için 176 küçük resim çizdiriyor.

**Para açısı:** i-mode mesajları 250 karakterle sınırlı: kısa ve anlamlı mesaj, satılan bir hizmetin özelliği oldu. Bir mühendislik kısıtı bugün milyarlarca mesajın dili.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** 1999 Tokyo ofisi (kâğıt masalar, eski telefonlar), 12x12 piksel ızgara kâğıt, bir müze duvarı (kendi çizimimiz; logolar yok).

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | piksel ızgara · bir güneş, bir kalp, bir şemsiye karelerle beliriyor | L01, L02 | 0.0 | 6.8 |
| a02 | kâğıt kartlar · '絵 = RESİM' ve '文字 = HARF' | L03 | 6.8 | 14.8 |
| s01 | ofis 1999 · müdür ve Kurita küçük bir telefon ekranına bakıyor | K01, K02, K03, K04 | 14.8 | 24.8 |
| k02 | kart: 'Bir kısıt, bir dil.' | L04 | 24.8 | 29.3 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Kısıt' | — | 29.3 | 32.0 |
| d01 | ofis · eski telefonlar sıra sıra; etiket 'i-mode · 1999' | D01, D02 | 32.0 | 43.0 |
| d02 | piksel ızgara · Kurita kareleri tek tek dolduruyor | D03, D04 | 43.0 | 52.7 |
| d03 | müze duvarı · çerçevelerde emojiler; ziyaretçi silüetleri | D05 | 52.7 | 59.4 |
| d04 | piksel ızgara · emojiler çoğalıyor, ekranı dolduruyor | D06 | 59.4 | 64.7 |
| e01 | piksel ızgara · tek bir güneş kalıyor -> kararır, açılışa bağlanır | D07 | 64.7 | 68.9 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Bir güneş. Bir kalp. Bir şemsiye. Her biri birkaç kareden. |  |
| L02 | anlatici | 5.1 | Bunlar ilk emojiler. |  |
| L03 | anlatici | 6.8 | İnternetteki bilgi doğru: emoji, Japonca 'e', yani resim, ve 'moji', yani harf. 'Emotion' kelimesiyle bir ilgisi yok. |  |
| K01 | mudur | 14.8 | Mesaj en fazla iki yüz elli karakter. |  |
| K02 | kurita | 18.4 | O zaman kelime yerine resim koyalım. |  |
| K03 | mudur | 21.6 | Kaç tane? |  |
| K04 | kurita | 23.0 | Yüz yetmiş altı. |  |
| L04 | anlatici | 24.8 | Bu bir kısıtın, ve ondan doğan bir dilin hikâyesi. |  |
| D01 | anlatici | 32.0 | Bin dokuz yüz doksan dokuz. Japon telefon şirketi NTT DOCOMO, telefonda internet hizmeti i-mode'u açıyor. | 1999. Japon telefon şirketi NTT DOCOMO, telefonda internet hizmeti i-mode'u açıyor. |
| D02 | anlatici | 39.1 | Mesajlar kısa: en fazla iki yüz elli karakter. |  |
| D03 | anlatici | 43.0 | Hizmetin planlamacılarından Shigetaka Kurita bir tasarımcı değil. Ama ekibiyle küçük resimler çiziyor. |  |
| D04 | anlatici | 48.8 | Hava durumu, trafik, duygular: yüz yetmiş altı emoji. | Hava durumu, trafik, duygular: 176 emoji. |
| D05 | anlatici | 52.7 | İki bin on altıda New York'taki Modern Sanat Müzesi bu ilk seti koleksiyonuna alıyor. | 2016'da New York'taki Modern Sanat Müzesi bu ilk seti koleksiyonuna alıyor. |
| D06 | anlatici | 59.4 | Bugün binlerce emoji var. Hepsi bir mesaj sınırına sığmak için başladı. |  |
| D07 | anlatici | 64.7 | Bir güneş. Bir kalp. Bir şemsiye. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif C majör, 8-bit tını.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
