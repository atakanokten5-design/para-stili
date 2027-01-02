# plan.py : çekim listesi -> cagri_timing.txt, cagri_altyazi.h, audio/cues.json, voice/satir/*.wav, voice/satirlar.json
import json, subprocess, pathlib; D = pathlib.Path(__file__).resolve().parent; AD = "cagri"
W = lambda s: [(a.replace("_", " "), float(b), float(c)) for a, b, c in (x.rsplit(":", 2) for x in s.split())]
# satır: kim, kaynak, kesme başı, sonu, altyazı parçaları (kaynaktaki saniyeler)
S = {"L01": ("anlatici", "n", 0, 1.82, W("Telefondaki:0:.6 kadın:.64:.92 bağırıyor.:.96:1.72")), "L02": ("anlatici", "n", 1.87, 4.12, W("Atakan:1.92:2.44 telefonu:2.48:2.84 çiçeğe:2.88:3.24 uzatıyor.:3.28:4.04")),
 "L03": ("anlatici", "n", 4.19, 6.8, W("Atakan'ın:4.24:4.76 çağrı:4.8:5.08 merkezinde:5.12:5.88 ilk_günü.:5.92:6.68")), "L04": ("anlatici", "n", 6.83, 9.25, W("Ferhat:6.88:7.4 on_iki_aydır:7.52:8.28 ayın:8.32:8.62 elemanı.:8.68:9.12")),
 "L05": ("anlatici", "n", 9.39, 11.32, W("Atakan:9.44:9.96 tek_kelime:10:10.6 etmiyor.:10.64:11.2")), "L06": ("anlatici", "n", 11.46, 12.34, W("Bak_şimdi.:11.52:12.24")), "L07": ("anlatici", "n", 12.37, 15.28, W("Üç_gündür:12.4:13.0 kim_açsa:13.04:13.7 kadının:13.76:14.12 sözünü:14.16:14.56 kesmiş.:14.6:15.2")),
 "L08": ("anlatici", "n", 15.31, 17.66, W("Çiçek:15.36:15.86 kimsenin:15.92:16.44 sözünü:16.48:16.88 kesmez.:16.92:17.52")), "L09": ("anlatici", "n", 17.79, 20.2, W("Ay_sonunda:17.84:18.6 yeni:18.64:18.92 ayın:18.96:19.2 elemanı:19.24:19.6 asıldı.:19.64:20.08")), "L10": ("anlatici", "n", 20.35, 22.56, W("Ferhat:20.4:20.98 artık:21.04:21.4 onun:21.44:21.68 yardımcısı.:21.72:22.5")),
 "F01": ("ferhat", "f", 0, 1.93, W("Bu_çocuk:0:.66 bir_haftaya:.72:1.32 kovulur!:1.36:1.84")), "F02": ("ferhat", "f", 2.05, 3.13, W("Hattan:2.08:2.44 ayrılmayın!:2.48:3.04")), "F03": ("ferhat", "f", 3.33, 4.72, W("Al_çaylak,:3.36:4.08 bu_senin.:4.12:4.7")), "F04": ("ferhat", "f", 4.94, 6.5, W("Çiçek_mi:4.96:5.48 cevap:5.52:5.84 verecek?:5.88:6.44")), "F05": ("ferhat", "f", 6.6, 8.38, W("Ama_bu...:6.64:7.55 çiçek!:7.66:8.3")),
 "K01": ("nermin", "k", 0, 1.95, W("Üç_gündür:0:.7 internetim:.92:1.38 yok!:1.4:1.84")), "K02": ("nermin", "k", 2.28, 3.74, W("Oh,:2.32:2.74 içimi:2.8:3.16 döktüm.:3.2:3.66")), "K03": ("nermin", "k", 4.13, 5.55, W("Aa,:4.16:4.68 fiş:4.72:4.92 çıkmış!:4.96:5.5")), "K04": ("nermin", "k", 5.72, 7.8, W("Ne_kibar:5.76:6.36 çocuk,:6.4:6.96 on_puan!:7.08:7.7"))}
V = [("vizilti", 0)]
# çekim: ad, süre, [(satır, çekim içi başlangıç)], [(ses, an[, süre])]
P = [("kesit1", 1.87, [("L01", .03)], [("bagir", 0, 1.8)]), ("kesit2", 2.3, [("L02", .04)], [("bagir", 0, 1.6), ("parilti", .9)]), ("dis1", 2.03, [("F01", .08)], [("whip", 0)]), ("tanit1", 2.67, [("L03", .05)], [("kart", 0)]), ("tanit2", 2.47, [("L04", .04)], [("parilti", .6)]),
 ("hat1", 1.27, [("F02", .1)], []), ("hat2", 1.0, [], [("tik", .05), ("cam", .5)]), ("calar", 1.27, [], [("zil", 0), ("zil", .62)]), ("kadin1", 2.03, [("K01", .05)], [("whip", 0)]), ("ver", 1.5, [("F03", .06)], []), ("sus", 2.03, [("L05", .06)], [("bagir", 0, 1.9)]),
 ("uzat", 1.5, [], [("bagir", 0, 1.0), ("whip", .15), ("tik", .75)]), ("alay", 1.67, [("F04", .06)], []), ("cicek1", 1.23, [], [("bagir", 0, 1.1), ("saat", .1), ("saat", .6)]), ("sabir", 1.3, [("L06", .38)], []), ("gecmis1", 1.43, [("L07", .03)], [("dive", 0)]), ("gecmis2", 1.53, [], [("muhur", .25)]),
 ("cicek2", 2.43, [("L08", .04)], [("parilti", 1.0)]), ("rahat", 1.53, [("K02", .04)], []), ("fis", 1.57, [("K03", .04)], [("tik", 1.0), ("parilti", 1.1)]), ("puan", 2.17, [("K04", .05)], [("cam", 1.4), ("cam", 1.55)]), ("donuk", 1.13, [], [("el", .05), ("muhur", .2)]), ("liste", 2.5, [("L09", .05)], [("whip", 0), ("parilti", .9), ("muhur", 1.5)]),
 ("sok", 1.93, [("F05", .08)], []), ("son1", 2.4, [("L10", .08)], [("sulama", .5, 1.7)]), ("son2", 2.5, [], [("damla", 0, .1), ("tik", .15), ("cam", 1.1)])]
t = 0; cap, cue, lines, T = [], [], [], []
(D / "voice/satir").mkdir(exist_ok=True); (D / "audio").mkdir(exist_ok=True)
for ad, sure, sat, ses in P:
    n = round(sure * 30); sure = n / 30; T.append(f"{ad} {sure:.4f} 1")
    for l, o in sat: k, f, a, b, w = S[l]; lines.append([l, round(t + o, 3)]); cap += [[q, t + o + x - a, t + o + y - a] for q, x, y in w]
    cue += [dict(k=s[0], t=round(t + s[1], 3), **({"dur": s[2]} if len(s) > 2 else {})) for s in ses]; t += sure
for x, y in zip(cap, cap[1:]): x[2] = y[1] - .005 if y[1] - x[2] < .18 else x[2]
cap.append(["", 99, 100]); (D / f"{AD}_timing.txt").write_text("\n".join(T) + "\n")
(D / f"{AD}_altyazi.h").write_text("f.captions = {" + ", ".join('{"%s", %.3f, %.3f}' % tuple(c) for c in cap) + "};\n")
(D / "audio/cues.json").write_text(json.dumps(dict(DUR=round(t, 4), cues=cue, lines=lines, cekim={p[0]: round(sum(round(q[1] * 30) / 30 for q in P[:i]), 4) for i, p in enumerate(P)})))
for l, (k, f, a, b, w) in S.items():
    if (D / f"voice/ham/{f}.mp3").exists(): subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", str(D / f"voice/ham/{f}.mp3"), "-af", f"afade=t=in:d=0.012,afade=t=out:st={b - a - .03}:d=0.03", "-ac", "1", "-ar", "48000", str(D / f"voice/satir/{l}.wav")], check=True)
(D / "voice/satirlar.json").write_text(json.dumps([dict(id=l, kim=v[0], text=" ".join(w[0] for w in v[4])) for l, v in S.items()], ensure_ascii=False, indent=1)); (D / "voice/ses.json").write_text(json.dumps({"kaynak": "ElevenLabs eleven_v4. Anlatıcı cr2lC2WaRs7cWjykJZFc, Ferhat xtPlXcRNvdlUVw2QsITM, Nermin teyze 2w5twzryiFg9VNnXphRP (Deniz).", "ayri_sesler": True, "perde": {}}, ensure_ascii=False))
print(f"{t:.2f} sn, {len(P)} çekim, {len(lines)} satır")
