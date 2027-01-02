# plan.py : çekim listesi -> taksi_timing.txt, taksi_altyazi.h, audio/cues.json, voice/satir/*.wav, voice/satirlar.json
import json, subprocess, pathlib; D = pathlib.Path(__file__).resolve().parent; AD = "taksi"
W = lambda s: [(a.replace("_", " "), float(b), float(c)) for a, b, c in (x.rsplit(":", 2) for x in s.split())]
# satır: kim, kaynak, kesme başı, sonu, altyazı parçaları (kaynaktaki saniyeler)
S = {"L01": ("anlatici", "n", 0, 3.14, W("Atakan:0:.52 aynı_sokakta:.56:1.76 on_ikinci:1.8:2.28 kez_dönüyor.:2.32:3.02")), "L02": ("anlatici", "n", 3.33, 4.9, W("Üstelik:3.36:3.72 taksimetre:3.76:4.28 kapalı.:4.32:4.8")), "L03": ("anlatici", "n", 5.17, 7.4, W("Atakan'ın:5.2:5.8 taksicilikte:5.84:6.64 ilk_günü.:6.68:7.3")),
 "L04": ("anlatici", "n", 7.49, 8.2, W("Bak_şimdi.:7.52:8.15")), "L05": ("anlatici", "n", 8.45, 9.84, W("Arkada:8.48:8.9 bir_bebek:8.92:9.45 var.:9.5:9.78")), "L06": ("anlatici", "n", 10.05, 12.45, W("Üç_gecedir:10.08:10.7 yalnız:10.72:11.1 araba:11.12:11.44 giderken:11.46:11.9 uyuyor.:11.92:12.35")),
 "L07": ("anlatici", "n", 12.53, 14.58, W("O_yüzden:12.56:13.1 Atakan:13.12:13.58 hiç:13.6:13.9 durmuyor.:13.92:14.5")), "L08": ("anlatici", "n", 14.85, 16.82, W("Ferhat:14.88:15.4 gülerek:15.44:15.82 kornaya:15.84:16.36 bastı.:16.4:16.74")), "L09": ("anlatici", "n", 17.09, 18.93, W("Şimdi:17.12:17.38 sokakta:17.4:17.9 Ferhat:17.92:18.3 dönüyor.:18.32:18.9")),
 "F01": ("ferhat", "f", 0, 2.02, W("Bu_çocuk:0:.6 bir_haftaya:.64:1.25 kovulur!:1.28:1.95")), "F02": ("ferhat", "f", 2.13, 2.8, W("Çaylak!:2.16:2.72")), "F03": ("ferhat", "f", 2.93, 4.12, W("Yolu_mu:2.96:3.3 kaybettin?:3.33:4.05")), "F04": ("ferhat", "f", 4.29, 6.16, W("Kızım...:4.32:5.1 torunum:5.28:5.66 mu_o?:5.68:6.14")),
 "Y01": ("elif", "y", 0, 2.6, W("Nereye:0:.45 olursa,:.48:1.15 yeter_ki:1.24:1.8 durma!:1.84:2.5")), "Y02": ("elif", "y", 2.77, 5.04, W("Baba!:2.8:3.36 Yine_mi:3.68:4.05 uyandırdın?:4.08:5.0"))}
# çekim: ad, süre, [(satır, çekim içi başlangıç)], [(ses, an[, süre])]
P = [("kesit1", 3.2, [("L01", .03)], [("motor", 0, 3.1)]), ("kesit2", 1.63, [("L02", .04)], [("tik", .1), ("motor", 0, 1.6)]), ("dis1", 2.13, [("F01", .08)], [("whip", 0)]), ("tanit1", 2.33, [("L03", .05)], [("kart", 0), ("korna", 1.5, .14)]), ("biner", 2.1, [], [("motor", 0, 1.3), ("parilti", .2)]), ("yolcu1", 2.7, [("Y01", .05)], [("kapi", 0)]),
 ("kapat", 1.5, [], [("tik", .38), ("motor", .7, .8)]), ("tur", 1.9, [], [("motor", 0, 1.75), ("cam", .1)]), ("alay1", .73, [("F02", .03)], []), ("alay2", 1.27, [("F03", .04)], []), ("sus", 1.33, [], [("motor", 0, 1.3), ("whip", .15)]), ("sabir", 1.27, [("L04", .42)], [("motor", 0, 1.2)]), ("bebek1", 1.53, [("L05", .05)], [("parilti", .2)]),
 ("gece1", 2.5, [("L06", .04)], [("el", .15), ("aglama", .22, 1.0), ("motor", 1.05, 1.4)]), ("durmaz", 2.13, [("L07", .04)], [("motor", 0, 2.1), ("tik", 1.25)]), ("yanas", 1.27, [], [("motor", 0, 1.2), ("whip", .3)]), ("korna", 2.03, [("L08", .03)], [("korna", 1.0, .62)]), ("uyandi", 1.9, [], [("muhur", .1), ("aglama", .62, 1.05)]), ("baba1", 2.37, [("Y02", .04)], [("aglama", .62, .3)]),
 ("saskin", 2.0, [("F04", .05)], []), ("torun", 1.9, [], [("aglama", 0, 1.6)]), ("son1", 2.3, [("L09", .05)], [("motor", 0, 2.3)]), ("son2", 3.0, [], [("motor", .2, 2.2), ("tik", .15), ("cam", 1.7)])]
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
(D / "voice/satirlar.json").write_text(json.dumps([dict(id=l, kim=v[0], text=" ".join(w[0] for w in v[4])) for l, v in S.items()], ensure_ascii=False, indent=1)); (D / "voice/ses.json").write_text(json.dumps({"kaynak": "ElevenLabs eleven_v4. Anlatıcı cr2lC2WaRs7cWjykJZFc, Ferhat xtPlXcRNvdlUVw2QsITM, Elif yLicw52DLpAN2Snhr13z (Bade).", "ayri_sesler": True, "perde": {}}, ensure_ascii=False))
print(f"{t:.2f} sn, {len(P)} çekim, {len(lines)} satır")
