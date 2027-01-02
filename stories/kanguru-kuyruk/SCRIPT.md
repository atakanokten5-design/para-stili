# Kangurunun beşinci bacağı — çekim planı (taslak)

~69 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 131 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Kanıtsız ve eksik: bunu gösteren bir çalışma bulunamadı (zıplarken kuyruk zaten havada, denge için sallanıyor). Gerçek olan daha ilginç: yavaş yürürken kuyruk beşinci bacak gibi çalışıyor ve ön ve arka bacakların toplamı kadar itiş üretiyor (O'Connor vd. 2014).

**Kanca:** Avustralya'nın bir dolarında beş kanguru var. Hepsinin beş bacağı.

**Para açısı:** 1984'te 1 dolarlık banknotun yerine madenî para geldi; Stuart Devlin'in 'Mob of Roos' tasarımında beş kanguru. 2026'da altıncı kanguru eklenen özel seri.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Kızıl toprak ovası (kâğıt çalılar), kuvvet ölçüm plakası (laboratuvar), madenî para yakın planı (kendi kabartma çizimimiz).

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | madenî para yakın planı · kabartmada beş kanguru sırayla | L01, L02 | 0.0 | 6.4 |
| a02 | ova · bir kanguru zıplıyor; kuyruğu havada sallanıyor | L03, L04 | 6.4 | 14.3 |
| s01 | park yolu · bekçi ve turist; bir kanguru yavaşça otluyor | K01, K02, K03, K04 | 14.3 | 23.8 |
| k02 | kart: 'Bir kuyruk, bir bacak.' | L05 | 23.8 | 28.2 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Ölçüm' | — | 28.2 | 30.9 |
| d01 | laboratuvar · kanguru bir kuvvet plakasının üstünden yavaşça yürüyor; kuyruk plakaya basıyor | D01 | 30.9 | 38.0 |
| d02 | kuvvet çizimi · üç kâğıt ok: ön bacak, arka bacak, kuyruk; kuyruk oku en uzun | D02, D03 | 38.0 | 50.9 |
| d03 | madenî para · 1984; bir kâğıt banknot ortadan kalkıyor | D04, D05 | 50.9 | 64.2 |
| e01 | madenî para · kabartma kangurular dönüyor -> kararır, açılışa bağlanır | D06 | 64.2 | 68.9 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Bir dolar. Üstünde beş kanguru. |  |
| L02 | anlatici | 2.9 | Ve her birinin aslında beş bacağı var. |  |
| L03 | anlatici | 6.4 | İnternetteki bilgi: kuyruğunu yerden kaldırırsanız kanguru zıplayamaz. Bunu gösteren bir çalışma bulamadık. |  |
| L04 | anlatici | 12.2 | Zıplarken kuyruk zaten havada. |  |
| K01 | turist | 14.3 | Kuyruğunu tutsam ne olur? |  |
| K02 | bekci | 16.6 | Size bir tekme olur. |  |
| K03 | turist | 18.8 | Peki kuyruk ne işe yarıyor? |  |
| K04 | bekci | 21.5 | Yürürken bir bacak gibi. |  |
| L05 | anlatici | 23.8 | Bu bir kuyruğun, ve onu ölçen bir deneyin hikâyesi. |  |
| D01 | anlatici | 30.9 | İki bin on dört. Araştırmacılar yavaş yürüyen kanguruların ayaklarının ve kuyruğunun altına kuvvet plakası koyuyor. | 2014. Araştırmacılar yavaş yürüyen kanguruların ayaklarının ve kuyruğunun altına kuvvet plakası koyuyor. |
| D02 | anlatici | 38.0 | Kangurular otlarken ön ayaklarını, arka ayaklarını ve kuyruklarını yere koyuyor. Kuyruk, ön ve arka bacakların toplamı kadar itiyor. |  |
| D03 | anlatici | 46.5 | Yani kuyruk bir denge sopası değil. Beşinci bir bacak. |  |
| D04 | anlatici | 50.9 | Para işine gelince: bin dokuz yüz seksen dörtte Avustralya bir dolarlık banknotu kaldırıp madenî paraya geçiyor. | Para işine gelince: 1984'te Avustralya bir dolarlık banknotu kaldırıp madenî paraya geçiyor. |
| D05 | anlatici | 58.4 | Tasarımcı Stuart Devlin paraya beş kanguru koyuyor. Halk ona 'kanguru sürüsü' diyor. |  |
| D06 | anlatici | 64.2 | Bir dolar. Beş kanguru. Yirmi beş bacak. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif A majör, didgeridoo'yu taklit etmeyen sıcak bas.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
