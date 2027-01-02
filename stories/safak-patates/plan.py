# plan.py : Şafak Sayar, Patates. Satırlar ve çekimler -> patates_timing.txt, patates_altyazi.h, audio/cues.json, voice/satir/*.wav
import pathlib, sys; D = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(D / "../../kutuphane")); from plan_ortak import W, Zaman, kur
S = {"C1": ("cavus", "c", 0, 1.38, .12, W("Bitmeden:0:.64 uyku:.72:.88 yok!:.96:1.28")),
 "N1": ("anlatici", "n", 0, 2.58, .14, W("Askerde:0:.56 patates:.64:1.12 en:1.2:1.28 hızlı:1.36:1.6 nasıl:1.68:1.92 soyulur?:2:2.48")),
 "N2": ("anlatici", "n", 2.92, 3.88, .10, W("Mutfak:2.96:3.28 nöbeti.:3.36:3.76")),
 "N3": ("anlatici", "n", 4.28, 6.94, .12, W("Kemal'le:4.32:4.72 Murat'a:4.8:5.28 üç_çuval:5.32:5.76 patates:5.84:6.24 düştü.:6.32:6.84")),
 "C2": ("cavus", "c", 1.47, 3.14, .12, W("Akşama:1.52:1.92 bu_kazan:2:2.4 dolacak!:2.48:3.04")),
 "N4": ("anlatici", "n", 7.0, 9.06, .12, W("Kemal:7.04:7.36 kabuğu:7.52:7.84 tül_gibi:7.92:8.4 soyuyor.:8.48:9")),
 "M1": ("murat", "m", 0, 1.5, .10, W("Sen:0:.24 dantel_mi:.4:.88 örüyorsun?:.96:1.36")),
 "M2": ("murat", "m", 1.64, 3.36, .18, W("Bak,:1.68:2.08 dört:2.16:2.32 hamlede:2.4:2.68 bitti!:2.72:3.24")),
 "N5": ("anlatici", "n", 9.08, 10.6, .12, W("Patates:9.12:9.6 zara:9.64:9.84 döndü.:9.92:10.48")),
 "M3": ("murat", "m", 3.4, 5.22, .78, W("İkincisi,:3.44:4.2 iki:4.32:4.56 hamle!:4.68:5.12")),
 "M4": ("murat", "m", 5.24, 6.98, .62, W("Buna:5.28:5.52 bıçak:5.573:5.84 bile:5.88:6.08 lazım:6.12:6.4 değil!:6.48:6.88")),
 "N6": ("anlatici", "n", 10.68, 14.2, .12, W("Kemal_bir:10.72:11.28 çuvalı:11.36:11.6 bitirene:11.68:12 kadar,:12.08:12.48 Murat_iki:12.56:13.04 çuvalı:13.12:13.4 bitirdi.:13.44:14.08")),
 "M5": ("murat", "m", 7.0, 8.62, .15, W("Hız,:7.04:7.44 yetenek:7.68:8 işi.:8.08:8.52")),
 "N7": ("anlatici", "n", 14.28, 16.35, .95, W("Çavuş:14.32:14.72 kazanın:14.8:15.12 kapağını:15.16:15.52 açtı.:15.6:16.32")),
 "C3": ("cavus", "c", 3.38, 4.56, .12, W("Nerede:3.44:3.72 bu:3.76:3.84 patates?:3.92:4.4")),
 "M6": ("murat", "m", 8.68, 10.1, .15, W("Küçük:8.72:8.96 çıktılar:9:9.36 komutanım.:9.44:10.1")),
 "N8": ("anlatici", "n", 16.355, 17.6, .12, W("Önce:16.36:16.56 kazana:16.64:16.96 baktı.:17:17.52")),
 "N9": ("anlatici", "n", 17.64, 19.74, .30, W("Sonra:17.68:18 Murat'ın:18.08:18.4 kabuk:18.48:18.72 dağına:18.76:19.04 baktı.:19.12:19.64")),
 "C4": ("cavus", "c", 4.84, 6.22, .10, W("Patates:4.88:5.28 buradaymış.:5.36:6.12")),
 "C5": ("cavus", "c", 6.28, 7.62, .85, W("Soy:6.32:6.48 bakalım:6.56:6.88 kabukları!:6.92:7.6")),
 "N10": ("anlatici", "n", 19.8, 21.28, .12, W("Kemal:19.84:20.24 çoktan:20.32:20.72 uyudu.:20.76:21.2")),
 "N11": ("anlatici", "n", 21.32, 23.79, .55, W("Murat:21.36:21.68 hâlâ,:21.76:22.24 kabuğun:22.28:22.56 kabuğunu:22.64:23.04 soyuyor.:23.12:23.78"))}
z = Zaman(S, .05); a, s = z.at, z.son
C = [("kesit1", a("C1", .68), [("muhur", .02)]), ("kesit2", s("C1"), [("damla", .35, .1)]), ("soru1", a("N1", 1.16), [("whip", 0)]), ("soru2", s("N1", .08), [("tik", .5)]),
 ("nobet1", s("N2"), [("kart", 0)]), ("nobet2", a("N3", 5.28), []), ("nobet3", s("N3", .09), [("muhur", .22), ("muhur", .55), ("muhur", .88)]), ("emir", s("C2", .08), []),
 ("tul1", a("N4", 7.88), [("whip", 0)]), ("tul2", s("N4", .07), [("parilti", .1)]), ("dantel", s("M1", .05), []), ("dort", s("M2", .14), [("muhur", .5), ("muhur", .78), ("muhur", 1.06), ("muhur", 1.34)]), ("zar", s("N5", .07), [("tik", .1), ("parilti", .3)]),
 ("iki", s("M3", .03), [("muhur", .95), ("muhur", 1.3)]), ("cop", a("M4", 5.18), [("cam", .05)]), ("at1", s("M4", -.02), [("whip", 1.05)]), ("at2", a("N6", 10.64), [("muhur", .12), ("muhur", .3), ("muhur", .48)]),
 ("yarim", a("N6", 12.5), []), ("dag", s("N6", .06), [("muhur", .1)]), ("hiz", s("M5", .08), []), ("kapak", a("N7", 15.9), [("kapi", .55)]), ("dip", a("C3", 3.36), [("cam", .5), ("saat", .85)]), ("nerede", s("C3", .05), []), ("kucuk", s("M6", .08), [("damla", .5, .1)]),
 ("bak1", s("N8", .06), []), ("bak2", s("N9", .2), [("dive", .3)]), ("bura", s("C4", .05), [("tik", .1)]), ("soy", s("C5", .04), []), ("sok", a("N10", 19.78), [("el", .05), ("sonme", .1)]), ("uyku", s("N10", .05), [("cam", .1)]), ("dis", a("N11", 22.25), []), ("son", s("N11", .55), [("damla", .9, .1)])]
if __name__ == "__main__": kur(D, "patates", z, C, {"anlatici": "COdkz4ChuvAg2K6SjDgy", "murat": "JLJv5u1SSuJtCgq35Lbi", "cavus": "TjttUIReS7ilMpFyC37H"}, "ElevenLabs eleven_v4, kütüphane sesleri, akış qugxctR2LBpf8HiZ3JcR (610 kredi)")
