# Mutluluktan korkmak — çekim planı (taslak)

~60 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 113 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Kavram olarak doğru, tanı olarak değil: 'çerofobi' DSM-5'te ayrı bir bozukluk değil. Araştırmada 'mutluluk korkusu' ölçülüyor: Mohsen Joshanloo'nun 'Mutluluk Korkusu Ölçeği' 2013'te 14 ülkede geçerli bulundu. Bazı kültürlerde 'çok mutlu olursan başına kötü şey gelir' inancı yaygın.

**Kanca:** Güzel bir gün. Ve içinizden bir ses: 'Bunun bedeli ne olacak?'

**Para açısı:** Zorlama para açısı yok; filmde 'mutluluğun bedeli' bir mecaz olarak geçer (kesin rakam yok).

**Saygı / dikkat:** Ruh sağlığı saygıyla: alay yok, tanı koyma yok; sürekli sıkıntı yaşayana uzman desteği tek cümleyle önerilir.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Sıcak bir mutfak, doğum günü pastası (mum), kâğıt terazi (bir kefede gülümseme, öbüründe soru işareti), 14 kâğıt bayrak YOK: 14 renkli kâğıt şerit.

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | mutfak · bir pasta, mumlar; biri gülümsüyor ama elini masaya vuruyor (tahtaya vur) | L01, L02 | 0.0 | 6.4 |
| a02 | kâğıt terazi · bir kefede gülümseme, öbür kefede soru işareti | L03 | 6.4 | 12.6 |
| s01 | mutfak · arkadaş ve misafir pastanın başında | K01, K02, K03, K04 | 12.6 | 20.2 |
| k02 | kart: 'Bir korku, on dört kültür.' | L04 | 20.2 | 25.2 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Ölçek' | — | 25.2 | 27.9 |
| d01 | kitap rafı · bir el kalın bir kitabı açıyor; sayfada 'ÇEROFOBİ' yok | D01 | 27.9 | 35.9 |
| d02 | anket kâğıdı · 'MUTLULUK KORKUSU ÖLÇEĞİ · 2013' | D02 | 35.9 | 42.1 |
| d03 | renkli kâğıt şeritler · on dört şerit yan yana | D03 | 42.1 | 49.7 |
| d04 | mutfak · mumlar; biri derin bir nefes alıp mumları üflüyor | D04 | 49.7 | 55.0 |
| e01 | mutfak · mumlar sönüyor, gülümseme kalıyor -> kararır, açılışa bağlanır | D05 | 55.0 | 60.1 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Güzel bir gün. Pasta, mumlar, gülen yüzler. |  |
| L02 | anlatici | 3.8 | Ve biri, içinden, tahtaya vuruyor. |  |
| L03 | anlatici | 6.4 | İnternetteki bilgi: çerofobi, mutlu olma korkusu. Kavram gerçek. Ama ayrı bir tanı değil. |  |
| K01 | arkadas | 12.6 | Bugün her şey çok güzel gitti. |  |
| K02 | misafir | 15.8 | Şşş, yüksek sesle söyleme. |  |
| K03 | arkadas | 18.0 | Neden? |  |
| K04 | misafir | 18.9 | Göz değmesin. |  |
| L04 | anlatici | 20.2 | Bu mutluluktan çekinmenin, ve onu ölçmeye çalışan bir ölçeğin hikâyesi. |  |
| D01 | anlatici | 27.9 | Psikiyatrinin tanı kitabında çerofobi diye ayrı bir bozukluk yok. Bazı uzmanlar onu kaygının bir biçimi olarak görüyor. |  |
| D02 | anlatici | 35.9 | İki bin on üçte psikolog Mohsen Joshanloo bir ölçek geliştiriyor: mutluluk korkusu ölçeği. | 2013'te psikolog Mohsen Joshanloo bir ölçek geliştiriyor: mutluluk korkusu ölçeği. |
| D03 | anlatici | 42.1 | Ölçek on dört farklı ülkede güvenilir çıkıyor. 'Çok sevinirsen arkası kötü gelir' düşüncesi birçok kültürde var. | Ölçek 14 farklı ülkede güvenilir çıkıyor. 'Çok sevinirsen arkası kötü gelir' düşüncesi birçok kültürde var. |
| D04 | anlatici | 49.7 | Çoğumuz bunu bazen hissederiz. Hayatı zorlaştırıyorsa, bir uzmanla konuşmak iyi gelir. |  |
| D05 | anlatici | 55.0 | Güzel bir gün. Ve bu kez, tahtaya vurulmuyor. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif F majör, yumuşak piyano.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
