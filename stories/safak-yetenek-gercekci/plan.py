# Yetenek: çekim süreleri (kare, 30 fps) ve altyazı. Ses ve müzik ilk kurgudan aynen gelir (50,9 sn).
import re, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
C = dict(hook1=59, hook2=75, ictima1=44, ictima2=72, emir1=35, emir2=43, emir3=47, fis1=45, fis2=45, kemal=52, one=61, resim=78, soru1=34, soru2=47,
         yok1=35, yok2=52, gulme=61, is1=44, is2=45, is3=43, liste1=36, liste2=84, duvar1=39, duvar2=69, duvar3=51, izin1=60, izin2=45, izin3=30, final1=45, final2=51)
assert sum(C.values()) == 1527, sum(C.values())
(H / "yetenek2_timing.txt").write_text("".join(f"{k} {v / 30:.4f} 1\n" for k, v in C.items()))
if len(sys.argv) > 1:      # eski altyazı dosyası: üç kelimelikler ikiye bölünür
    out = []
    for c, a, b in re.findall(r'\{"([^"]+)", ([\d.]+), ([\d.]+)\}', open(sys.argv[1]).read()):
        a, b, w = float(a), float(b), c.split(); p = [w] if len(w) < 3 else [w[:-2], w[-2:]] if len(w) == 3 and len(w[0]) > 4 else [w[:2], w[2:]]; n = sum(len(" ".join(q)) for q in p); t = a
        for q in p: d = (b - a) * len(" ".join(q)) / n; out.append((" ".join(q), t, t + d)); t += d
    (H / "yetenek2_altyazi.h").write_text("f.captions = {\n" + "".join('  {"%s", %.3f, %.3f},\n' % x for x in out) + "};\n")
