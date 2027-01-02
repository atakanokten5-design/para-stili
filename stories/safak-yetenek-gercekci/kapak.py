# kapak.py <kare.png> <cikti.jpg> : kapağın büyük yazısını ekler (1080x1920)
import glob, os, sys
from PIL import Image, ImageDraw, ImageFont
F = glob.glob(os.path.expanduser("~/.claude/skills/cartoon-shorts/engine/assets/fonts/Anton-Regular.ttf"))[0]
im = Image.open(sys.argv[1]).convert("RGB").resize((1080, 1920), Image.LANCZOS); d = ImageDraw.Draw(im)
def yaz(s, y, en, renk):
    b = 400
    while ImageFont.truetype(F, b).getlength(s) > en: b -= 2
    f = ImageFont.truetype(F, b); x = 540 - f.getlength(s) / 2; d.text((x + 7, y + 11), s, font=f, fill="#1a1216", stroke_width=20, stroke_fill="#1a1216"); d.text((x, y), s, font=f, fill=renk, stroke_width=15, stroke_fill="#1a1216"); return f.getbbox(s)[3]
h = yaz("SAKIN", 215, 560, "#ffffff"); yaz("ÖNE ÇIKMA!", 215 + h + 20, 930, "#ffd21f")
im.save(sys.argv[2], quality=92)
