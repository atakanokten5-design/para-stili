# Solaklar ve maaş bordrosu — çekim planı (taslak)

~63 sn · 9:16 dikey (`render.mjs --dikey`) · kâğıt kukla · 119 kelime · döngü: son plan açılış sahnesine döner ve kararır; film a01 ile yeniden başlar. Setler henüz yazılmadı; bu tablo metnin resim planıdır. Satır zamanları `plan` değerleridir (0,45 sn/kelime tahmini), ses gelince `ses.py` kaydırır (hızlandırma yok). Her planın dikey kadrajı `story.js` → `DIKEY`.

**Karar:** Doğru: Papadatou-Pastou vd. 2008 meta-analizinde erkeklerin solak olma olasılık oranı kadınlara göre 1,23. Para açısı: Harvard'dan Joshua Goodman 2014'te solakların %10–12 daha az kazandığını buldu; ama fark, hesap yöntemine duyarlı.

**Kanca:** Bir maaş bordrosu, hangi elle imzaladığınıza göre değişir mi?

**Para açısı:** Goodman (2014, Journal of Economic Perspectives): solakların yıllık kazancı %10–12 düşük çıktı; fark modele göre değişiyor, kesin bir 'solak cezası' değil.

**Saygı / dikkat:** Solaklar alay konusu yapılmaz; tarihî baskı (sağ ele zorlama) tek cümleyle, şiddet göstermeden.

**Stil sınırları:** referans kanalın karakterleri, haritaları, grafik tasarımları, yeşil çip parıltısı yok; harita gerekirse kendi kâğıt kesik çizimimiz (koyu harita + ışık sütunu, iğne + iplik + sayaç rozeti, açık mavi harita + kesikli uçuş yayı yasak). Setlerde ibadet yeri, kubbe, çan kulesi, haç, hilal yok.

**Set notu:** Ofis masası, bordro kâğıtları, sağ elle yapılmış makas ve defter (sol el için ters), iki kâğıt terazi.

## Planlar

| Plan | Ne görünüyor | Satırlar | Başlangıç | Bitiş |
|---|---|---|---|---|
| a01 | ofis masası · sol elle imza atan bir el; mürekkep bulaşıyor | L01, L02 | 0.0 | 7.3 |
| a02 | kâğıt terazi · bir kefede erkek, bir kefede kadın figürü; etiket '1,23' | L03 | 7.3 | 13.5 |
| s01 | muhasebe · muhasebeci bordroları dağıtıyor, çalışan zarfına bakıyor | K01, K02, K03 | 13.5 | 19.8 |
| k02 | kart: 'Bir el, bir bordro.' | L04 | 19.8 | 23.9 |
| c00 | bölüm kartı: '1. BÖLÜM' / 'Bordro' | — | 23.9 | 26.6 |
| d01 | dosya · 'META-ANALİZ 2008'; yüzlerce küçük kâğıt bir yığında | D01, D02 | 26.6 | 36.2 |
| d02 | ofis · sağ elle yapılmış makas, defter, fare; hepsi ters | D03 | 36.2 | 41.1 |
| d03 | bordro kâğıtları · iki sütun; solak sütunu biraz kısa | D04 | 41.1 | 50.9 |
| d04 | terazi · kefeler dengeye yaklaşıyor; etiket 'YÖNTEME BAĞLI' | D05 | 50.9 | 57.1 |
| e01 | ofis masası · imza tamam, mürekkep kuruyor -> kararır, açılışa bağlanır | D06 | 57.1 | 62.7 |

## Metin

| Satır | Kim | Plan (sn) | Metin | Altyazı |
|---|---|---|---|---|
| L01 | anlatici | 0.3 | Sol elle atılan bir imza. Mürekkep yine bulaştı. |  |
| L02 | anlatici | 4.2 | Dünyada her on kişiden biri solak. |  |
| L03 | anlatici | 7.3 | İnternetteki bilgi: erkeklerin solak olma olasılığı yüzde yirmi üç daha fazla. Bu doğru. |  |
| K01 | calisan | 13.5 | Benimki neden daha az? |  |
| K02 | muhasebeci | 15.8 | Bilmem. Belki solaksınızdır. |  |
| K03 | calisan | 17.6 | Bu bir sebep mi? |  |
| L04 | anlatici | 19.8 | Bu bir elin, ve bir maaş araştırmasının hikâyesi. |  |
| D01 | anlatici | 26.6 | İki bin sekizde yüzlerce çalışmayı birleştiren bir analiz yapılıyor. | 2008'de yüzlerce çalışmayı birleştiren bir analiz yapılıyor. |
| D02 | anlatici | 30.9 | Sonuç: erkeklerin solak olma olasılığı kadınlarınkinin bir virgül yirmi üç katı. | Sonuç: erkeklerin solak olma olasılığı kadınlarınkinin 1,23 katı. |
| D03 | anlatici | 36.2 | Dünya ise sağ eller için yapılmış. Makas, defter, kapı kolu. |  |
| D04 | anlatici | 41.1 | İki bin on dörtte Harvard'dan iktisatçı Joshua Goodman bir şey daha buluyor: solaklar ortalama yüzde on, on iki daha az kazanıyor. | 2014'te Harvard'dan iktisatçı Joshua Goodman bir şey daha buluyor: solaklar ortalama yüzde on, on iki daha az kazanıyor. |
| D05 | anlatici | 50.9 | Ama dikkat: fark, hesabın nasıl yapıldığına göre küçülüyor. Kesin bir 'solak cezası' yok. |  |
| D06 | anlatici | 57.1 | Sol elle atılan bir imza. Mürekkep, her zamanki gibi. |  |

Skeç bir canlandırmadır (gerçek bir konuşmanın aktarımı değil). Karakter sesleri `voice/ses.json` içinde (her karaktere ayrı kütüphane sesi).

## Kartlar ve müzik

- Yazı kartı ilk sekiz saniyede (k01). Bölüm kartı c00 (ses ~7 dB düşer, `QUIET`).
- Müzik: `audio/muzik.py` yazılırken sakız/bebek planları örnek alınır; motif G majör, hafif caz piyano.
- Kapanış: son satırdan sonra ~1 sn sessiz plan, kararma, açılış planına bağlanır.
