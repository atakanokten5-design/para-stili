# Eyfel Kulesi'ni satan adam — plan (cizgi-hikaye deneme filmi)

Ses: `voice.mp3`, Barış (ElevenLabs eleven_v4, 410 kredi), 27,87 sn → 837 kare, 30 fps. Zamanlar ElevenLabs `words` alanından.

| plan | kare | ses | görüntü |
|---|---|---|---|
| hook | 0–71 | "Bir adam Eyfel Kulesi'ni sattı." | Lustig'in yüzü, şapka selamı, kamera geri çekilip kuleyi açar |
| paris | 72–143 | "Bin dokuz yüz yirmi beş, Paris." | nehir, rıhtım, kule, şehir blokları |
| lustig | 144–251 | "...bakanlık yetkilisi diye tanıtıyor." | mühürlü mektup, şapka selamı |
| hotel | 252–328 | "Hurdacıları lüks bir otele çağırıyor:" | otel kapısı, üç hurdacı yürür |
| secret | 329–413 | "Kule hurdaya çıkıyor. Kimseye söylemeyin." | hurdacılar şaşkın, Lustig "şşş" |
| buyer | 414–500 | "Biri teklifi kapıyor, parayı peşin ödüyor." | para kesesi el değiştirir |
| train | 501–566 | "Lustig o gece trene biniyor." | gece, peron, vagon kalkar |
| police | 567–628 | "Ama alıcı polise gitmiyor." | alıcı jandarma kulübesine yürür, durur |
| shame | 629–712 | "Neden mi? Kandırıldığını söylemeye utanıyor." | alıcı kızarır, elleri yanağında |
| again | 713–836 | "Lustig de geri dönüyor ve kuleyi bir kez daha satmaya kalkıyor." | yeni hurdacılar, son kare ilk kareye bağlanır |

Kaynaklar: Smithsonian ("The Smoothest Con Man That Ever Lived"), Tour Eiffel resmi sitesi ("Who sold the Eiffel Tower?"),
Wikipedia "Victor Lustig". Alıcının adı ve ödenen tutar kaynaklarda farklı; filmde ad ve rakam yok. İkinci denemede
alıcının polise gittiği anlatılır; filmde yalnız "satmaya kalkıyor" denir.

Yeniden render: `bash ../../.claude/skills/cizgi-hikaye/kit/tools/setup.sh` yalnız `web/lib/three.module.js` için gerekir
(setup.sh `story.js` ve `audio.py`'yi örnekle ezer; önce yedekle). Sonra `python3 audio.py && python3 mix.py voice.mp3 music.wav sfx.wav`,
3 paralel `node render.mjs frames a-b`, `bash finish.sh "Eyfel Kulesini Satan Adam"`.
