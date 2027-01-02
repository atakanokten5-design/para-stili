# plan.py : çekim listesi -> ogretmen_timing.txt, ogretmen_altyazi.h, audio/cues.json, voice/satir/*.wav, voice/satirlar.json
import json, subprocess, pathlib; D = pathlib.Path(__file__).resolve().parent; AD = "ogretmen"
W = lambda s: [(a.replace("_", " "), float(b), float(c)) for a, b, c in (x.rsplit(":", 2) for x in s.split())]
# satır: kim, kaynak, kesme başı, sonu, altyazı parçaları (kaynaktaki saniyeler)
S = {"L01": ("anlatici", "n", 0, 2.52, W("Atakan:0:.52 sınavda:.56:1.08 kopya:1.12:1.4 kâğıdı:1.44:1.74 dağıtıyor.:1.76:2.4")), "L02": ("anlatici", "n", 2.61, 4.0, W("Hem_de:2.64:2.98 kendi_eliyle.:3:3.9")), "L03": ("anlatici", "n", 4.2, 6.3, W("Atakan'ın:4.24:4.76 öğretmenlikte:4.8:5.68 ilk_günü.:5.72:6.25")),
 "L04": ("anlatici", "n", 6.53, 8.34, W("Sınavda:6.56:7.08 kimse:7.12:7.48 kâğıda:7.52:7.8 bakmadı.:7.84:8.3")), "L05": ("anlatici", "n", 8.69, 9.38, W("Bak_şimdi.:8.72:9.3")), "L06": ("anlatici", "n", 9.65, 13.35, W("Kitabı:9.68:10.12 o_kâğıda:10.16:10.66 sığdırmak:10.68:11.16 için:11.2:11.48 bütün_gece:11.52:12.2 özet:12.24:12.5 çıkarmışlar.:12.52:13.24")),
 "L07": ("anlatici", "n", 13.49, 15.0, W("Yani:13.52:13.88 hepsi:13.92:14.28 çalışmış.:14.32:14.9")), "L08": ("anlatici", "n", 15.31, 16.56, W("Sonra:15.36:15.64 müfettiş:15.68:16.12 geldi.:16.16:16.5")), "L09": ("anlatici", "n", 16.86, 18.7, W("Ferhat'ın:16.88:17.32 kolundan:17.36:17.8 bir_kâğıt:17.84:18.28 düştü.:18.32:18.62")),
 "F01": ("ferhat", "f", 0, 1.84, W("Bu_çocuk:0:.58 bir_haftaya:.64:1.24 kovulur!:1.28:1.76")), "F02": ("ferhat", "f", 2.05, 3.2, W("Hepsi_yüz:2.08:2.6 alacak,:2.64:3.14")), "F03": ("ferhat", "f", 3.2, 4.3, W("rezil:3.28:3.56 olacaksın!:3.6:4.2")), "F04": ("ferhat", "f", 4.63, 7.4, W("Atakan...:4.64:5.3 kopya:5.84:6.16 serbestti,:6.2:6.88 değil_mi?:6.92:7.35")),
 "A01": ("atakan", "a", 0, 1.14, W("Yarın:0:.44 sınav_var.:.48:1.08")), "A02": ("atakan", "a", 1.25, 3.86, W("Kopya:1.28:1.64 serbest.:1.68:2.24 Ama_kâğıt:2.56:3.26 bu_kadar.:3.28:3.84")), "M01": ("mufettis", "m", 0, 1.82, W("Hocam,:0:.5 yedi_kere:.72:1.28 sekiz?:1.32:1.76"))}
# çekim: ad, süre, [(satır, çekim içi başlangıç)], [(ses, an[, süre])]
P = [("kesit1", 2.6, [("L01", .03)], [("kagit", .3), ("parilti", .9)]), ("kesit2", 1.5, [("L02", .04)], [("whip", 0), ("muhur", .55)]), ("dis1", 1.97, [("F01", .08)], [("whip", 0)]), ("tanit1", 2.23, [("L03", .05)], [("kart", 0)]), ("duyuru1", 1.23, [("A01", .05)], [("tebesir", 0, .2)]), ("tepki", 1.2, [], [("muhur", .12), ("tik", .5)]),
 ("duyuru2", 2.73, [("A02", .05)], [("kagit", 1.1), ("tik", 1.3)]), ("sevinc", 1.3, [], [("parilti", .1), ("cam", .4)]), ("alay1", 1.2, [("F02", .03)], []), ("alay2", 1.23, [("F03", .04)], [("whip", 0)]), ("gece1", 1.7, [], [("dive", 0), ("kalem", .1, 1.5)]), ("gece2", 1.57, [], [("kalem", 0, 1.2), ("saat", .3), ("saat", .9)]),
 ("sinav1", 2.0, [("L04", .06)], [("zil", 0), ("kalem", .4, 1.4)]), ("sasir", 1.27, [], [("tik", .25), ("whip", .55)]), ("sabir", 1.27, [("L05", .42)], []), ("ozet1", 1.93, [("L06", .04)], [("dive", 0), ("el", .1)]), ("ozet2", 1.87, [], [("sonme", .2)]), ("calismis", 1.7, [("L07", .05)], [("kagit", .1), ("parilti", .3), ("cam", .9)]),
 ("muf1", 1.43, [("L08", .05)], [("kapi", 0), ("adim", .1), ("adim", .4)]), ("muf2", 2.0, [("M01", .05)], []), ("ter", 1.7, [], [("saat", 0), ("saat", .45), ("saat", .9)]), ("dustu", 2.43, [("L09", .05)], [("kagit", .6), ("kagit", 1.15), ("kagit", 1.35), ("kagit", 1.6), ("muhur", 1.5)]), ("bak", 1.3, [], [("tik", .5)]), ("son1", 2.97, [("F04", .05)], []), ("son2", 2.8, [], [("kalem", 0, 2.2), ("tik", .15), ("cam", 1.1)])]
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
(D / "voice/satirlar.json").write_text(json.dumps([dict(id=l, kim=v[0], text=" ".join(w[0] for w in v[4])) for l, v in S.items()], ensure_ascii=False, indent=1)); (D / "voice/ses.json").write_text(json.dumps({"kaynak": "ElevenLabs eleven_v4. Anlatıcı cr2lC2WaRs7cWjykJZFc, Ferhat xtPlXcRNvdlUVw2QsITM, Atakan 0yPH5QBdN7W2kpLjfaL4, müfettiş uvU9jrgGLWNPeNA4NgNT (İrem).", "ayri_sesler": True, "perde": {}}, ensure_ascii=False))
print(f"{t:.2f} sn, {len(P)} çekim, {len(lines)} satır")
