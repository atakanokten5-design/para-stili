# Uluyan fare ve ağrı kesici — çekim planı (taslak)

~64 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 120 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Doğru: çekirge faresi (Onychomys) başını kaldırıp yüksek sesle uluyarak bölgesini duyurur. Düzeltme: akrep ve kırkayak sürüngen değil. Bu fare kabuk akrebinin acı veren zehrine dayanıklı: zehir onun Nav1.8 ağrı kanalını tıkıyor (Rowe vd. 2013, Science).

**Kanca:** Çölde bir fare, bir kurt gibi uluyor; sonra akrep yiyor.

**Para açısı:** Nav1.8 kanalı ağrı ilaçları için hedef: ABD'de 2025'te onaylanan opioid dışı ağrı kesici suzetrigin bu kanalı engelliyor. Bir faredeki tuhaflık, milyar dolarlık bir ilaç yarışının parçası.

**Saygı / dikkat:** Avlanma sahnesi kısa ve kansız; ağrı abartılmadan anlatılır.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Gece çölü (kâğıt kaktüs, ay), küçük fare, akrep silüeti, laboratuvar tezgâhı, eczane rafı (marka adı yok).

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | gece çölü · ay; küçük bir fare kayanın üstünde başını kaldırıp uluyor | L01, L02 | 0.0 | 5.9 |
| a02 | kâğıt ses dalgası · ince, uzun bir çizgi | L03 | 5.9 | 12.6 |
| s01 | çöl kampı · biyolog ve asistan fenerle; fare bir akrebin karşısında | K01, K02, K03, K04 | 12.6 | 18.4 |
| k02 | kart: 'Bir zehir, bir kanal.' | L04 | 18.4 | 23.4 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Ağrı' | — | 23.4 | 26.1 |
| d01 | gece çölü · fare akrebi yakalıyor; akrep kuyruğunu kaldırıyor | D01 | 26.1 | 34.5 |
| d02 | laboratuvar · kâğıt sinir hücresi şeması; kapı biçimli bir kanal 'NAV1.8' | D02, D03 | 34.5 | 47.8 |
| d03 | eczane rafı · sade bir ilaç kutusu; etiket 'NAV1.8 · 2025' | D04, D05 | 47.8 | 59.3 |
| e01 | gece çölü · fare yine kayada uluyor -> kararır, açılışa bağlanır | D06 | 59.3 | 63.6 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Gece, Arizona çölü. Bir kaya. Üstünde bir fare uluyor. |  |
| L02 | anlatici | 4.7 | Evet, uluyor. |  |
| L03 | anlatici | 5.9 | İnternetteki bilgi doğru: çekirge faresi bölgesini uluyarak duyuruyor. Ama bir düzeltme: akrep sürüngen değil. |  |
| K01 | asistan | 12.6 | Akrep onu soktu! |  |
| K02 | biyolog | 14.4 | Bekle. |  |
| K03 | asistan | 15.3 | Neden kaçmıyor? |  |
| K04 | biyolog | 16.6 | Çünkü acıyı hissetmiyor. |  |
| L04 | anlatici | 18.4 | Bu bir farenin, ve acıyı kapatan bir sinir kanalının hikâyesi. |  |
| D01 | anlatici | 26.1 | Çekirge faresi etçil. Böcek, kırkayak, hatta akrep yiyor. Kabuk akrebi dahil: sokması insan için bile çok acı verici. |  |
| D02 | anlatici | 34.5 | İki bin on üçte biyolog Ashlee Rowe ve ekibi sebebini buluyor. Zehir, farenin ağrı sinyalini taşıyan bir kanala yapışıp onu tıkıyor. | 2013'te biyolog Ashlee Rowe ve ekibi sebebini buluyor. Zehir, farenin ağrı sinyalini taşıyan bir kanala yapışıp onu tıkıyor. |
| D03 | anlatici | 44.3 | Yani zehir, farede ağrı kesici gibi çalışıyor. |  |
| D04 | anlatici | 47.8 | Bu kanalın adı Nav1.8. İlaç şirketleri yıllardır onu hedefliyor. |  |
| D05 | anlatici | 52.2 | İki bin yirmi beşte Amerika'da bu kanalı engelleyen, opioid olmayan ilk ağrı kesicilerden biri onaylanıyor. | 2025'te Amerika'da bu kanalı engelleyen, opioid olmayan ilk ağrı kesicilerden biri onaylanıyor. |
| D06 | anlatici | 59.3 | Gece, Arizona çölü. Bir fare uluyor. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif F minör, uzun ıslık tınısı.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
