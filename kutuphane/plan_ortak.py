# plan_ortak.py : satır ve çekimlerden timing, altyazı, cues ve kesilmiş sesler. Filmin plan.py dosyası S, C ve kur(...) verir.
#   S[ad] = (kim, dosya, kesme başı, sonu, sonraki satıra boşluk, W("kelime:baş:son ..."))    C = [(çekim, bitiş anı | kare sayısı, [(ses, an[, süre])])]
import json, subprocess
W = lambda s: [(a.replace("_", " "), float(b), float(c)) for a, b, c in (x.rsplit(":", 2) for x in s.split())]
class Zaman:
    def __init__(z, S, bas=.05):
        z.S, z.T = S, {}; t = bas
        for k, v in S.items(): z.T[k] = t; t += v[3] - v[2] + v[4]
    def at(z, l, q): return z.T[l] + q - z.S[l][2]
    def son(z, l, e=.06): return z.T[l] + z.S[l][3] - z.S[l][2] + e
def kur(D, film, z, C, sesler, kaynak, en=11):
    S = z.S; bas, T, cue, cekim, SOZ, cap = 0, [], [], {}, {}, []
    for ad, bit, ses in C:
        n = bit if isinstance(bit, int) else round(bit * 30) - bas; cekim[ad] = bas / 30; T.append(f"{ad} {n / 30:.4f} 1"); cue += [dict(k=s[0], t=round(bas / 30 + s[1], 3), **({"dur": s[2]} if len(s) > 2 else {})) for s in ses]; bas += n
    DUR = bas / 30
    for l, (kim, f, a, b, g, w) in S.items():
        i = 0
        while i < len(w):
            q = [w[i]]
            if i + 1 < len(w) and w[i][0][-1] not in ",.!?:" and len(w[i][0]) + len(w[i + 1][0]) <= en: q.append(w[i + 1])
            cap.append([" ".join(x[0] for x in q), z.at(l, q[0][1]), z.at(l, q[-1][2])]); SOZ[cap[-1][1]] = cap[-1][2]; i += len(q)
    for x, y in zip(cap, cap[1:]): x[2] = y[1] - .005 if y[1] - x[2] < .25 else x[2] + .05
    for c in cap:      # yazı sonraki çekime sarkmasın
        for k in cekim.values():
            if c[1] < k - .2 < k < c[2] and not c[1] <= k <= SOZ[c[1]] - .08: c[2] = k - .01
    cap[-1][2] = min(cap[-1][2], DUR - .01); cap.append(["", 99, 100])
    (D / f"{film}_timing.txt").write_text("\n".join(T) + "\n"); (D / f"{film}_altyazi.h").write_text("f.captions = {" + ", ".join('{"%s", %.3f, %.3f}' % tuple(c) for c in cap) + "};\n")
    for d in ("voice/satir", "audio"): (D / d).mkdir(exist_ok=True, parents=True)
    (D / "audio/cues.json").write_text(json.dumps(dict(DUR=DUR, cues=cue, lines=[[l, round(z.T[l], 3)] for l in S], cekim=cekim)))
    if (D / "voice/ham").exists():
        for l, (k, f, a, b, g, w) in S.items(): subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-t", str(b - a), "-i", str(D / f"voice/ham/{f}.mp3"), "-af", f"afade=t=in:d=0.01,afade=t=out:st={b - a - .03}:d=0.03", "-ac", "1", "-ar", "48000", str(D / f"voice/satir/{l}.wav")], check=True)
    (D / "voice/satirlar.json").write_text(json.dumps([dict(id=l, kim=v[0], text=" ".join(w[0] for w in v[5])) for l, v in S.items()], ensure_ascii=False, indent=1))
    (D / "voice/ses.json").write_text(json.dumps({"kaynak": kaynak, "sesler": sesler, "ayri_sesler": True, "perde": {}}, ensure_ascii=False, indent=1))
    for l in T: print(l, end=" | ")
    print(f"\n{DUR:.2f} sn, {len(C)} çekim")
