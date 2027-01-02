# plan.py : satırlar ve çekimler -> dans_timing.txt, dans_altyazi.h, audio/cues.json, voice/satir/*.wav, voice/satirlar.json, voice/ses.json
import json, subprocess, pathlib; D = pathlib.Path(__file__).resolve().parent
W = lambda s: [(a, float(b), float(c)) for a, b, c in (x.rsplit(":", 2) for x in s.split())]
# satır: kim, kaynak dosya, kesme başı, sonu (sessizlik içinden), sonraki satırdan önceki boşluk, kelimeler (kaynaktaki saniyeler)
S = {"N1": ("anlatici", "n", 0, 3.22, .10, W("Bu:0:.16 şehir,:.24:.72 dans:.8:1.04 edenleri:1.16:1.44 durdurmak:1.52:1.92 için:2:2.24 çalgıcı:2.32:2.72 tuttu.:2.76:3.2")),
 "N2": ("anlatici", "n", 3.64, 5.68, .08, W("1518,:3.68:5.04 Strazburg.:5.12:5.66")), "N3": ("anlatici", "n", 6.26, 9.24, .10, W("Bir:6.32:6.4 kadın:6.48:6.72 sokağa:6.8:7.12 çıkıyor:7.2:7.6 ve:7.76:7.92 dans:8:8.24 etmeye:8.32:8.56 başlıyor.:8.64:9.2")),
 "K1": ("koca", "k", 0, 1.6, .12, W("Hanım,:0:.56 çorba:.64:.96 taşıyor!:1.04:1.58")), "W1": ("kadin", "w", 0, 1.55, .30, W("Duramıyorum:0:.72 ki!:.8:1.5")),
 "N4": ("anlatici", "n", 9.48, 11.0, .10, W("Günlerce:9.6:10.16 dans:10.24:10.48 ediyor.:10.56:10.98")), "N5": ("anlatici", "n", 11.3, 14.06, .10, W("Bir:11.36:11.44 hafta:11.52:11.76 içinde:11.84:12.24 onlarca:12.4:12.96 kişi:13.04:13.2 ona:13.28:13.44 katılıyor.:13.52:14.04")),
 "N6": ("anlatici", "n", 14.32, 16.38, .12, W("Şehir:14.4:14.64 meclisi:14.72:15.2 hekimlere:15.28:15.68 danışıyor.:15.76:16.36")), "H1": ("hekim", "h", 0, 2.75, .12, W("Kanları:0:.4 kaynamış.:.48:1.24 Daha:1.44:1.6 çok:1.68:1.76 dans:1.84:2.08 etsinler!:2.16:2.72")),
 "N7": ("anlatici", "n", 16.58, 20.72, .10, W("Meclis:16.64:17.04 de:17.12:17.2 meydana:17.36:17.68 bir:17.76:17.84 sahne:17.92:18.16 kurduruyor,:18.24:19.04 üstüne:19.16:19.44 de:19.48:19.52 çalgıcı:19.6:20 getirtiyor.:20.08:20.7")),
 "N8": ("anlatici", "n", 20.98, 24.7, .12, W("Ama:21.04:21.2 plan:21.28:21.52 ters:21.6:21.84 tepiyor.:21.92:22.4 Seyretmeye:22.62:23.12 gelen:23.2:23.52 bile:23.56:23.76 dansa:23.8:24.08 katılıyor.:24.16:24.68")), "M1": ("uye", "m", 0, 1.4, .95, W("Durdurun:0:.56 şu:.6:.68 müziği!:.72:1.4")),
 "N9": ("anlatici", "n", 24.98, 28.7, .10, W("Bu:25.04:25.12 kez:25.2:25.44 şehirde:25.52:25.92 neredeyse:26:26.56 bütün:26.72:27.04 müzik:27.12:27.44 ve:27.48:27.52 dans:27.6:27.84 yasaklanıyor.:27.92:28.68")), "N10": ("anlatici", "n", 28.92, 30.94, .15, W("Yorgunluktan:28.96:29.68 yığılıp:29.76:30.08 kalanlar:30.16:30.56 var.:30.64:30.92")),
 "N11": ("anlatici", "n", 31.22, 34.68, .10, W("Sonunda:31.28:31.76 dansçılar:31.84:32.4 arabalara:32.48:32.88 bindirilip:32.96:33.52 dağlara:33.6:33.92 götürülüyor.:34:34.66")), "N12": ("anlatici", "n", 34.92, 36.88, .14, W("Yaz:34.96:35.12 biterken:35.2:35.76 dans:36:36.24 da:36.28:36.32 bitiyor.:36.4:36.86")),
 "N13": ("anlatici", "n", 37.12, 39.24, .10, W("Sebebi:37.2:37.6 bugün:37.68:38 bile:38.05:38.16 kesin:38.24:38.56 bilinmiyor.:38.64:39.22")), "N14": ("anlatici", "n", 39.47, 40.34, .0, W("Bildiğimiz:39.52:40 şu:40.08:40.32"))}
T0 = {}; t = .05
for k, v in S.items(): T0[k] = t; t += v[3] - v[2] + v[4]
at = lambda l, q: T0[l] + q - S[l][2]; son = lambda l, e=.06: T0[l] + S[l][3] - S[l][2] + e
# çekim: ad, bitiş anı, sesler [(ses, çekim içi an[, süre])]
C = [("kesit1", at("N1", 1.48), []), ("kesit2", son("N1"), [("whip", 0)]), ("yil", son("N2", .02), [("parilti", .1)]), ("kadin1", at("N3", 7.7), [("kapi", 0), ("adim", .35), ("adim", .7), ("adim", 1.05)]), ("kadin2", son("N3"), [("tik", .25), ("adim", .6), ("adim", .87), ("adim", 1.14)]),
 ("koca", son("K1"), [("tangir", 0)]), ("duramam", son("W1", .24), [("adim", .27), ("adim", .8), ("adim", 1.33)]), ("gece", son("N4"), [("ruzgar", 0, 1.2), ("adim", .53), ("adim", 1.06)]), ("katil1", at("N5", 12.98), [("whip", 0), ("adim", .27), ("adim", .53), ("adim", .8), ("adim", 1.07)]), ("katil2", son("N5"), [("tik", .3)]),
 ("meclis1", son("N6"), [("kart", 0), ("kagit", .3)]), ("hekim1", at("H1", 1.36), []), ("hekim2", son("H1"), [("muhur", .1)]), ("sahne1", at("N7", 19.08), [("el", .33), ("el", .87), ("el", 1.4), ("el", 1.93)]), ("sahne2", son("N7"), [("whip", 0)]), ("ters1", at("N8", 22.5), [("sonme", .45)]), ("ters2", son("N8"), [("tik", 1.0), ("adim", 1.3), ("adim", 1.57)]),
 ("dur", son("M1", .85), [("whip", 0), ("gulus", 1.55)]), ("yasak1", at("N9", 27.88), [("muhur", .12), ("el", .6), ("el", 1.0)]), ("yasak2", son("N9"), [("dive", 0)]), ("yorgun", son("N10", .1), [("adim", .1)]), ("araba1", at("N11", 33.55), [("kapi", 0), ("adim", .7), ("adim", 1.4)]), ("araba2", son("N11"), [("adim", .4)]), ("yaz", son("N12", .1), [("ruzgar", 0, 1.8)]), ("sebep", son("N13"), [("kagit", .2)]), ("dongu", None, [])]
bas, T, cue, cekim = 0, [], [], {}
for ad, bit, ses in C:
    n = 32 if bit is None else round(bit * 30) - bas; cekim[ad] = bas / 30; T.append(f"{ad} {n / 30:.4f} 1"); cue += [dict(k=s[0], t=round(bas / 30 + s[1], 3), **({"dur": s[2]} if len(s) > 2 else {})) for s in ses]; bas += n
DUR = bas / 30; print("son satır biter", round(son("N14", 0), 2), "film", round(DUR, 2))
SOZ = {}; cap = []; harf = lambda s: len(s)
for l, (kim, f, a, b, g, w) in S.items():
    i = 0
    while i < len(w):
        q = [w[i]]
        if i + 1 < len(w) and w[i][0][-1] not in ",.!:" and harf(w[i][0]) + harf(w[i + 1][0]) <= 11: q.append(w[i + 1])
        cap.append([" ".join(x[0] for x in q), at(l, q[0][1]), at(l, q[-1][2])]); SOZ[cap[-1][1]] = cap[-1][2]; i += len(q)
for x, y in zip(cap, cap[1:]): x[2] = y[1] - .005 if y[1] - x[2] < .25 else x[2] + .05
cut = sorted(cekim.values())
for c in cap:      # yazı sonraki çekime sarkmasın
    for k in cut:
        if c[1] < k - .2 < k < c[2] and not any(a0 <= k <= b0 - .08 for a0, b0 in [(c[1], SOZ[c[1]])]): c[2] = k - .01
cap[-1][2] = DUR - .01; cap.append(["", 99, 100])
(D / "dans_timing.txt").write_text("\n".join(T) + "\n"); (D / "dans_altyazi.h").write_text("f.captions = {" + ", ".join('{"%s", %.3f, %.3f}' % tuple(c) for c in cap) + "};\n")
for d in ("voice/satir", "audio"): (D / d).mkdir(exist_ok=True, parents=True)
(D / "audio/cues.json").write_text(json.dumps(dict(DUR=DUR, cues=cue, lines=[[l, round(T0[l], 3)] for l in S], cekim=cekim)))
if (D / "voice/ham").exists():
    for l, (k, f, a, b, g, w) in S.items(): subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", str(D / f"voice/ham/{f}.mp3"), "-af", f"afade=t=in:d=0.01,afade=t=out:st={b - a - .03}:d=0.03", "-ac", "1", "-ar", "48000", str(D / f"voice/satir/{l}.wav")], check=True)
(D / "voice/satirlar.json").write_text(json.dumps([dict(id=l, kim=v[0], text=" ".join(w[0] for w in v[5])) for l, v in S.items()], ensure_ascii=False, indent=1))
(D / "voice/ses.json").write_text(json.dumps({"kaynak": "ElevenLabs eleven_v4, kütüphane sesleri, akış kU45V5xHFB1EyzzFAeuS", "sesler": {"anlatici": "Baris jSZVCUh9BpcfEReHzuUa", "kadin": "Deniz 2w5twzryiFg9VNnXphRP", "koca": "Cem XGmF8ef40uAmGiSNFK6y", "hekim": "Cemal Amca auSA3hZfh5IbH0t5XlxG", "uye": "Jason xtPlXcRNvdlUVw2QsITM"}, "ayri_sesler": True, "perde": {}}, ensure_ascii=False, indent=1))
