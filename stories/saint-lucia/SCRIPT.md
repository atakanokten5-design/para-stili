# Bir kadının adını taşıyan ülke — çekim planı (taslak)

~60 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 113 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Doğru (tarihî bir kadın için): adını Sirakuzalı Lucia'dan alır; İrlanda gibi adını bir tanrıçadan alan ülkeler hariç tutulursa tek bağımsız ülke. Ada Fransa ile İngiltere arasında 14 kez el değiştirdi; 'Batı Hint Adalarının Helen'i' dendi; 1814'ten İngiliz, 1979'da bağımsız.

**Kanca:** Bir ada, iki imparatorluk arasında on dört kez el değiştiriyor.

**Para açısı:** Ada, limanı ve konumu yüzünden savaş ganimetiydi: her barış antlaşmasında masaya gelen bir kâğıt parçası.

**Saygı / dikkat:** Aziz figürü çizilmez; ad bir isim etiketi olarak geçer (dinî imge yok). Savaş sahneleri gemi silüeti olarak kalır.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Kâğıt ada (iki sivri dağ silüeti), deniz ve gemi silüetleri, antlaşma masası, bayrak direği (renkli kâğıt şeritler; dinî simge yok).

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | deniz · kâğıt ada iki sivri dağıyla; ufukta iki gemi | L01, L02 | 0.0 | 5.9 |
| a02 | isim etiketi · 'SAINT LUCIA'; altında küçük not 'LUCIA, SİRAKUZA' | L03 | 5.9 | 12.1 |
| s01 | antlaşma masası · iki diplomat bir haritanın iki ucunu çekiştiriyor | K01, K02, K03 | 12.1 | 18.4 |
| k02 | kart: 'Bir ada, iki bayrak.' | L04 | 18.4 | 22.5 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Helen' | — | 22.5 | 25.2 |
| d01 | deniz · gemi silüetleri adanın çevresinde dönüyor; sayaç 1, 2, 3 | D01 | 25.2 | 32.3 |
| d02 | bayrak direği · renkli şeritler hızla değişiyor; sayaç 14'e varıyor | D02, D03 | 32.3 | 43.4 |
| d03 | antlaşma masası · son mühür '1814' | D04 | 43.4 | 48.2 |
| d04 | bayrak direği · yeni bir bayrak yükseliyor; etiket '22 ŞUBAT 1979' | D05 | 48.2 | 55.3 |
| e01 | deniz · ada sakin, gemiler uzaklaşıyor -> kararır, açılışa bağlanır | D06 | 55.3 | 60.0 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Karayipler'de küçük bir ada. |  |
| L02 | anlatici | 2.4 | Dünyada adını bir kadından alan tek ülke. |  |
| L03 | anlatici | 5.9 | Adı Saint Lucia. İnternetteki bilgi doğru: adını tarihî bir kadından, Sirakuzalı Lucia'dan alıyor. |  |
| K01 | diplomat_a | 12.1 | Ada bizim. |  |
| K02 | diplomat_b | 13.5 | Geçen antlaşmada bizimdi. |  |
| K03 | diplomat_a | 15.3 | O zaman bir sonrakinde yine bizim. |  |
| L04 | anlatici | 18.4 | Bu bir adanın, ve bitmeyen bir pazarlığın hikâyesi. |  |
| D01 | anlatici | 25.2 | Adayı Fransa da istiyor, İngiltere de. İyi bir limanı ve tam doğru bir yeri var. |  |
| D02 | anlatici | 32.3 | Ada iki ülke arasında tam on dört kez el değiştiriyor. | Ada iki ülke arasında tam 14 kez el değiştiriyor. |
| D03 | anlatici | 37.1 | Bu yüzden ona bir lakap takılıyor: Batı Hint Adalarının Helen'i. Uğruna savaşılan güzel. |  |
| D04 | anlatici | 43.4 | Bin sekiz yüz on dörtte ada kesin olarak İngiltere'ye kalıyor. | 1814'te ada kesin olarak İngiltere'ye kalıyor. |
| D05 | anlatici | 48.2 | Ve bin dokuz yüz yetmiş dokuzda bağımsız oluyor. Bu kez el değiştirmiyor: kendi elinde kalıyor. | Ve 1979'da bağımsız oluyor. Bu kez el değiştirmiyor: kendi elinde kalıyor. |
| D06 | anlatici | 55.3 | Karayipler'de küçük bir ada. Adı bir kadının. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif F majör, steel-drum benzeri tını (sentez).
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
