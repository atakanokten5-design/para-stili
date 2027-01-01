# Gerçekçi önizlemeleri tek sayfada toplar.
import pathlib; from PIL import Image, ImageDraw, ImageFont
H=pathlib.Path(__file__).resolve().parent; F=sorted((H/"gercek").glob("*.png")); n=7; w,h=300,329; r=-(-len(F)//n); S=Image.new("RGB",(n*w,r*(h+34)),"#1c1c20"); d=ImageDraw.Draw(S); f=ImageFont.load_default(20)
for i,p in enumerate(F): x,y=i%n*w,i//n*(h+34); S.paste(Image.open(p).convert("RGB").resize((w,h)),(x,y)); d.text((x+8,y+h+5),p.stem,fill="white",font=f)
S.save(H/"katalog_gercek.png"); print(len(F),S.size)
