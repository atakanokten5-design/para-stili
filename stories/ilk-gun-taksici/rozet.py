# rozet.py : video kliplerinin üstüne rozet, son yazı ve geçmiş tonu. film.sh video'dan sonra, bitir'den önce; her çalıştırmada aslından (plan/ham) yeniden yazar.
import subprocess, pathlib, shutil, glob, sys; from PIL import Image, ImageDraw, ImageFont
D = pathlib.Path(__file__).parent; P = D / "plan"; H = P / "ham"; H.mkdir(exist_ok=True); F = (glob.glob("/root/.claude/skills/cartoon-shorts/engine/assets/fonts/ArchivoBlack-Regular.ttf") + glob.glob("/root/.claude/plugins/**/cartoon-shorts/engine/assets/fonts/ArchivoBlack-Regular.ttf", recursive=True))[0]
def rozet(ad, satir, y, px, zemin, renk):
    K = 3; f = ImageFont.truetype(F, px * K); w = max(f.getlength(s) for s in satir) / K + px * 1.3; h = px * 1.28 * len(satir) + px * .55; im = Image.new("RGBA", (1080 * K, int(h + 60) * K)); d = ImageDraw.Draw(im); x0, x1 = (540 - w / 2) * K, (540 + w / 2) * K
    d.rounded_rectangle((x0 + 5 * K, 27 * K, x1 + 5 * K, (28 + h) * K), 26 * K, fill=(0, 0, 0, 120)); d.rounded_rectangle((x0, 20 * K, x1, (20 + h) * K), 26 * K, fill=zemin, outline=(34, 26, 28, 255), width=6 * K)
    for i, s in enumerate(satir): d.text((540 * K, (20 + px * .28 + px * 1.28 * (i + .5)) * K), s, font=f, fill=renk, anchor="mm")
    t = Image.new("RGBA", (1080, 1920)); t.paste(im.resize((1080, im.height // K), Image.LANCZOS), (0, int(y - h / 2 - 20))); t.save(P / f"{ad}.png")
SARI, KOYU = (255, 209, 64, 255), (34, 26, 28, 255)
ROZ = {"kesit1": (["İLK GÜN: TAKSİCİ"], 145, 62, .0), "dis1": (["5 SAAT ÖNCE"], 205, 62, .0), "tanit1": (["1. GÜN"], 205, 78, .0), "tur": (["7. TUR"], 205, 66, .0), "gece1": (["3 GECEDİR"], 150, 66, .0), "korna": (["DÜÜÜÜT!"], 170, 96, 1.0), "son1": (["SABAHA KARŞI"], 205, 62, .0), "son2": (["Sıradaki meslek ne olsun?", "Yorumlara yaz!"], 150, 50, .15)}
def isle(ad, sepya):
    if not (H / f"{ad}.mp4").exists() or (P / f"{ad}.mp4").stat().st_mtime > (H / f"{ad}.mp4").stat().st_mtime and "--yeni" in sys.argv: shutil.copy(P / f"{ad}.mp4", H / f"{ad}.mp4")
    g = "[0:v]" + ("colorchannelmixer=.62:.31:.10:0:.28:.63:.09:0:.24:.28:.38:0,eq=saturation=.85," if sepya else "") + "null[a]"; gir = ["-i", str(H / f"{ad}.mp4")]
    if ad in ROZ: s, y, px, t0 = ROZ[ad]; rozet(ad, s, y, px, SARI, KOYU); gir += ["-i", str(P / f"{ad}.png")]; g += f";[a][1:v]overlay=0:0:enable='gte(t,{t0})'[v]"
    else: g += ";[a]null[v]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *gir, "-filter_complex", g, "-map", "[v]", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30", "-video_track_timescale", "15360", str(P / f"{ad}.mp4")], check=True); print(ad)
for ad in sorted(set(ROZ)): isle(ad, ad.startswith("gecmis"))
