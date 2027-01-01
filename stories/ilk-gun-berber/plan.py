# plan.py : çekim listesi -> berber_timing.txt, berber_altyazi.h, audio/cues.json, voice/satir/*.wav, voice/satirlar.json
import json, subprocess, pathlib; D = pathlib.Path(__file__).resolve().parent
W = lambda s: [(a.replace("_", " "), float(b), float(c)) for a, b, c in (x.rsplit(":", 2) for x in s.split())]
# satır: kim, kaynak, kesme başı, sonu, altyazı parçaları (kaynaktaki saniyeler)
S = {"L01": ("anlatici", "n", 0, 2.22, W("Bu_adamın:0:.52 başında:.56:1.0 tek_tel:1.04:1.48 saç_yok.:1.52:2.2")), "L02": ("anlatici", "n", 2.46, 4.9, W("Atakan_onu:2.48:3.24 yarım:3.28:3.56 saattir:3.6:4.02 tıraş_ediyor.:4.04:4.9")),
 "L03": ("anlatici", "n", 5.08, 7.24, W("Atakan'ın:5.12:5.56 berberlikte:5.6:6.36 ilk_günü.:6.4:7.24")), "L04": ("anlatici", "n", 7.3, 9.92, W("Usta_Ferhat_ise:7.36:8.36 saçıyla:8.4:8.92 gurur:8.96:9.16 duyuyor.:9.2:9.92")),
 "L05": ("anlatici", "n", 9.97, 11.64, W("Atakan_hiç:10:10.84 gülmüyor.:10.88:11.64")), "L06": ("anlatici", "n", 11.66, 13.45, W("Makası_alıp:11.68:12.36 havayı:12.4:12.68 kesiyor.:12.72:13.45")),
 "L07": ("anlatici", "n", 13.58, 14.38, W("Bak_şimdi.:13.6:14.38")), "L08": ("anlatici", "n", 14.5, 17.15, W("Altı_yıldır:14.56:15.3 her_berber:15.36:15.96 onu_geri:16:16.38 çevirmiş.:16.4:17.15")), "L09": ("anlatici", "n", 17.3, 19.8, W("Adam_saçı:17.36:17.96 değil,:18:18.42 bu_koltuğu:18.44:19.0 özlemiş.:19.04:19.8")),
 "L10": ("anlatici", "n", 19.95, 21.64, W("Ferhat:20:20.44 kahkahayı:20.48:21.16 bastı.:21.2:21.64")), "L11": ("anlatici", "n", 21.8, 23.6, W("O_sırada:21.84:22.36 vantilatör:22.4:22.98 döndü.:23:23.6")),
 "F01": ("ferhat", "f", 0, 2.06, W("Bu_çocuk:0:.6 bir_haftaya:.64:1.32 kovulur!:1.36:2.06")), "F02": ("ferhat", "f", 2.2, 3.64, W("Amca,:2.24:2.76 neyi:2.8:3.04 keselim?:3.08:3.64")), "F03": ("ferhat", "f", 3.69, 4.72, W("Cam_bezi:3.8:4.2 vereyim!:4.24:4.72")), "F04": ("ferhat", "f", 4.92, 7.6, W("Atakan...:4.96:5.9 benim_ense:6:6.68 de_kısa:6.72:7.12 olsun.:7.16:7.6")),
 "A01": ("atakan", "a", 0, 1.8, W("Ense_nasıl:0:.95 olsun:1:1.24 amca?:1.28:1.8")), "H01": ("hasan", "h", 0, 1.9, W("Saç_tıraşı:0:.74 olacağım:.76:1.16 evladım.:1.2:1.9")), "H02": ("hasan", "h", 2.0, 2.96, W("Kısa:2.08:2.36 olsun.:2.4:2.96"))}
M = lambda *a: [("makas", x) for x in a]
# çekim: ad, süre, [(satır, çekim içi başlangıç)], [(ses, an[, süre])]
P = [("kesit1", 2.4, [("L01", .06)], M(.3, .8, 1.3, 1.8)), ("kesit2", 2.57, [("L02", .04)], M(.25, .6, .95, 1.3, 1.65, 2.0, 2.3)),
 ("dis1", 2.17, [("F01", .1)], [("whip", 0)]), ("tanit1", 2.27, [("L03", .06)], [("kart", 0)]), ("tanit2", 2.7, [("L04", .05)], [("parilti", 1.3)]),
 ("giris", 1.7, [], [("adim", .1), ("adim", .45), ("adim", .8), ("cam", 1.0), ("cam", 1.15)]), ("sapka", 2.07, [("H01", .12)], [("parilti", .05)]), ("alay1", 1.57, [("F02", .06)], []), ("alay2", 1.23, [("F03", .05)], [("whip", 0)]),
 ("ciddi", 1.73, [("L05", .05)], []), ("havayi", 1.9, [("L06", .04)], M(.75, 1.05, 1.35, 1.65)), ("ense", 1.9, [("A01", .06)], [("tik", 0)]), ("kisa", 1.3, [("H02", .1)], []),
 ("sabir", 1.43, [("L07", .5)], M(.05, .25)), ("gecmis1", 1.43, [("L08", .03)], [("dive", 0)]), ("gecmis2", 1.33, [], [("kapi", 0), ("muhur", .25)]), ("ozlem", 2.6, [("L09", .05)], [("parilti", 1.1)]),
 ("ayna", 1.6, [], M(.0) + [("cam", .35)]), ("veda", 2.0, [], [("kagit", .25), ("cam", .4), ("tik", .6)]), ("kahkaha", 1.8, [("L10", .05)], [("gulus", .35)]), ("fan", 1.93, [("L11", .05)], [("pervane", .55, 1.4), ("tik", .15), ("tik", .4)]),
 ("ucus", 1.73, [], [("pervane", 0, 1.3), ("ruzgar", .1, 1.2), ("whip", .45)]), ("kel", 1.37, [], [("muhur", .15)]), ("son1", 2.83, [("F04", .1)], []), ("son2", 2.5, [], M(.2, .7, 1.2, 1.7, 2.2) + [("tik", .15)])]
t = 0; cap, cue, lines, T = [], [], [], []
(D / "voice/satir").mkdir(exist_ok=True)
for ad, sure, sat, ses in P:
    n = round(sure * 30); sure = n / 30; T.append(f"{ad} {sure:.4f} 1")
    for l, o in sat:
        k, f, a, b, w = S[l]; lines.append([l, round(t + o, 3)]); cap += [[q, t + o + x - a, t + o + y - a] for q, x, y in w]
    cue += [dict(k=s[0], t=round(t + s[1], 3), **({"dur": s[2]} if len(s) > 2 else {})) for s in ses]; t += sure
for x, y in zip(cap, cap[1:]): x[2] = y[1] - .005 if y[1] - x[2] < .18 else x[2]
cap.append(["", 99, 100])
(D / "berber_timing.txt").write_text("\n".join(T) + "\n"); [c.__setitem__(2, c[2] - .11) for c in cap if c[0] == "evladım."]     # yazı sonraki çekime sarkmasın
(D / "berber_altyazi.h").write_text("f.captions = {" + ", ".join('{"%s", %.3f, %.3f}' % tuple(c) for c in cap) + "};\n")
(D / "audio/cues.json").write_text(json.dumps(dict(DUR=round(t, 4), cues=cue, lines=lines, cekim={p[0]: round(sum(round(q[1] * 30) / 30 for q in P[:i]), 4) for i, p in enumerate(P)})))
for l, (k, f, a, b, w) in S.items(): subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", str(D / f"voice/ham/{f}.mp3"), "-af", f"afade=t=in:d=0.012,afade=t=out:st={b - a - .03}:d=0.03", "-ac", "1", "-ar", "48000", str(D / f"voice/satir/{l}.wav")], check=True)
(D / "voice/satirlar.json").write_text(json.dumps([dict(id=l, kim=v[0], text=" ".join(w[0] for w in v[4])) for l, v in S.items()], ensure_ascii=False, indent=1)); (D / "voice/ses.json").write_text(json.dumps({"kaynak": "ElevenLabs eleven_v4. Anlatıcı cr2lC2WaRs7cWjykJZFc, Ferhat xtPlXcRNvdlUVw2QsITM, Atakan 0yPH5QBdN7W2kpLjfaL4, Hasan amca V6jwrhELTameIoMZ1qOx (Dede Hasan).", "ayri_sesler": True, "perde": {}}, ensure_ascii=False))
print(f"{t:.2f} sn, {len(P)} çekim, {len(lines)} satır")
