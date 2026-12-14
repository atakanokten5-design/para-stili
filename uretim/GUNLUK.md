# Günlük üretim: her gün bir film, ertesi gün 12:00'de yayında

Çizgi Evren hesapları (YouTube, Instagram, TikTok) için listelist.com'daki 35 bilgiden her gün bir film. Sıra, durum ve
hesap kimlikleri `uretim/kuyruk.json` dosyasında. Zamanlanmış görev her gün öğleden sonra yeni bir oturum açar. O oturum
bu dosyayı baştan sona uygular.

## 0. Hazırlık

- `AGENTS.md`, `SKILL.md` ve `STIL_KITABI.md` dosyalarını oku. Bütün kurallar geçerli: kaynak kontrolü, "Asla alma"
  listesi, inanç-nötr setler ve karelere bakmadan plan bitirmemek.
- `git checkout claude/festive-turing-ftkna3 && git pull`. Bu dal yoksa kullanıcının oturuma verdiği dalı kullan.
- `cd engine && npm ci` (node_modules yoksa).
- `uretim/kuyruk.json` içinden film seç:
  - Önce `durum` değeri `hazir` olan film var mı bak (taslağı var, onay bekliyor). Varsa yeni taslak **açma**:
    `vidiq_social_post_status` ile `post_id` taslağına bak. Hâlâ taslaksa videoyu ve metni yeniden göster, onayı yeniden
    sor; yayın saati geçtiyse önce `vidiq_social_post_draft_update` ile `publishAt` değerini yarın 12:00 yap. Sonra bu
    oturumda yeni filme de başlayabilirsin.
  - Durumu `planlandi` olup yayın saati geçmiş filmleri `vidiq_social_post_status` ile kontrol et; yayınlandıysa
    `durum: "yayinda"` yap, hata varsa kullanıcıya yaz.
  - Yoksa `metin` ya da `hazirlaniyor` durumundaki ilk filmi seç.
  - O da yoksa `bekliyor` durumundaki ilk filmi seç.

## 1. Kaynaklar ve metin (bekliyor → metin)

- Bilgiyi web'de en az iki kaynaktan kontrol et. Listelist'teki pek çok bilgi abartılı ya da yanlış. Yanlışsa film doğrusunu
  anlatır: "İnternette dolaşan bilgi şu. Gerçek şu." Bu kanal için iyi bir kanca.
- Para açısı varsa onu bul: fiyat, maliyet, pazar, ceza ya da ticaret. Yoksa zorlama, hikâyeyi aynı üslupla anlat.
- `stories/_sablon/` klasörünü `stories/<klasor>/` olarak kopyala ve şunları yaz:
  - `KAYNAKLAR.md`
  - `voice/satirlar.json`: `plan` alanlı satırlar. Hedef 60–90 sn ve 150–200 kelime.
    Sayılar `text` içinde okunuşla yazılır ("bin dokuz yüz on üç"). Böyle satırlara rakamlı `altyazi` alanı ekle
    ("1913"): dikey videonun altyazısı onu kullanır.
  - `SCRIPT.md`: plan tablosu.
- İskelet `STIL_KITABI.md` "Kurgu" bölümünden gelir: 0–2 sn sahne, ilk 8 sn'de kart, skeç ve bölüm kartı.
- Son plan açılış planına bağlanır: döngü. Örnek: `stories/postayla-bebek/shots/kapi.js`.
- Sağlık, fobi ya da ruh sağlığı konularında alay etme, saygılı anlat.

## 2. Setler ve sahneler (metin → hazirlaniyor)

- Setleri ve kuklaları `stories/postayla-bebek/` ile `stories/laleden-yapay-zekaya/` klasörlerinden ödünç al.
- Her planı `node render.mjs <klasor> --stills=...` ile kontrol et. Okunmayan yazı, kesilen kafa ya da patlayan ışık
  bırakma.

## 3. Ses (lisanslı hazır yapay ses; klon yok, gerçek kişi taklidi yok)

- Ses aracı ElevenLabs. Kullanılacak ses `kuyruk.json` → `ses.voice_id`: "Alparslan", Türkçe belgesel anlatıcısı,
  kütüphane sesi. Başka sesi yalnızca kullanıcı seçer.
- `satirlar.json` içindeki her satır için `creative_generate_speech` çağır:
  - `model_id`: `ses.model`, `generations_count`: 1, `prompt`: satırın metni.
  - Sayıları metinde yazıldığı gibi bırak; satırlar zaten okunuşla yazıldı.
  - Bütün satırları aynı flow'da üret: ilk çağrının `flow_id` değerini sonrakilere ver.
- `creative_get_flow_run_status` ile bitmesini bekle. Ses dosyasını curl ile `stories/<klasor>/voice/ham/<id>.mp3`
  olarak indir. `elevenlabsusercontent.com` adresine ağ izni var.
- Aynı üretimi tekrar başlatma. Başarısız olan satırı bir kez yeniden üret.
- Skeçteki karakter replikleri de aynı sesle üretilir; perdeyi `voice/ses.json` değiştirir.
- `python audio/ses.py ../stories/<klasor>` çalıştır.
  - Sesleri kırpar, yerleştirir ve `story.js` içindeki LINES değerini yazar.
  - "UYARI" çıkarsa son planı uzat ve DUR değerini güncelle.

## 4. Render ve dikey format

Komutlar `engine/` içinde çalışır:

```
node render.mjs <klasor> --cues
python audio/mix.py ../stories/<klasor>
node render.mjs <klasor> --name=<ad>                     # 1920x1080
python dikey.py ../stories/<klasor> ../stories/<klasor>/out/<ad>.mp4 ../stories/<klasor>/out/<ad>_dikey.mp4 --baslik "<Kısa başlık>" --alt "<tarih · yer>"
```

- Dikey video 1080x1920 olur. Film olduğu gibi ortada durur; altyazı altta, başlık üstte. Shorts, Reels ve TikTok'ta
  bozulmadan görünür.
- `ffprobe` ile süreye, sese ve çözünürlüğe bak.
- Dikey videodan 4 kare çıkar ve hepsine bak.
- Bir şey bozuksa yayına gönderme. Düzelt, düzeltemiyorsan kullanıcıya yaz.

## 5. Yayın taslağı ve onay (12:00, Europe/Istanbul)

- Yayın zamanı: kuyruktaki son `yayin` tarihinden sonraki ilk boş gün, saat 12:00. O tarih geçmişse yarın 12:00. Format:
  `YYYY-MM-DDT12:00:00+03:00`.
- `vidiq_video_upload` aracına `localFile` ile dikey videoyu ver. Aracın verdiği komutu çalıştır, sonra aynı araca
  `uploadId` ver.
- `vidiq_social_post_draft_create` ile tek taslak oluştur. Medya bu video, `publishAt` yukarıdaki saat. Hedefler:
  - **YOUTUBE**:
    - `title`: 100 karakterden kısa, sonunda `#Shorts`.
    - `privacyStatus`: `public`.
    - `text`: 2–3 cümle özet, "Kaynaklar:" ve 2–3 bağlantı.
    - `tags`.
  - **INSTAGRAM**: `text` = kısa açıklama ve 3–5 etiket.
  - **TIKTOK**:
    - `privacyLevel`: `PUBLIC_TO_EVERYONE`, `allowComment`: true.
    - `musicUsageConfirmed`: `kuyruk.json` → `tiktok` içindeki değer.
    - `isAiGenerated`: aynı yerdeki değer.
- Yayınlama aracı (`vidiq_social_post_publish`) her gönderi için kullanıcının taslağı görüp onaylamasını istiyor. Bu
  yüzden:
  - `SendUserFile` ile dikey videoyu gönder: `status: "proactive"`, kısa başlık ve yayın saati.
  - Taslağın metnini ve saatini yaz.
  - Sor: "Yarın 12:00'de üç hesapta yayınlansın mı?"
  - Kullanıcı bu oturumda onaylayınca `vidiq_social_post_publish` çağır, `postId` ve `revision` ile.
- Kuyruğu güncelle:
  - Onaydan önce: `durum: "hazir"` ve `post_id`.
  - Onaydan sonra: `durum: "planlandi"` ve `yayin: "<tarih saat>"`.

## 6. Kayıt

- Değişiklikleri commit'le ve aynı dala gönder. Videolar git'e girmez.
- Kısa bir rapor yaz:
  - Hangi film hazırlandı ve ne zaman yayınlanacak.
  - Hangi iddia düzeltildi.
  - Bozuk ya da atlanan bir şey var mı.

## Sınırlar

- Bir oturum tek film yapar. Film bitmezse durumu `hazirlaniyor` kalır, ertesi gün kaldığı yerden devam edilir. O gün
  yayın olmaz, bunu kullanıcıya söyle.
- Kaynakla doğrulanamayan bir rakamı filme koyma. "Anlatılana göre" ancak iddia gerçekten yaygın anlatılıyorsa kullanılır.
- Referans kanalın karakterleri, haritaları, grafikleri, adı ve sloganı kullanılmaz.
