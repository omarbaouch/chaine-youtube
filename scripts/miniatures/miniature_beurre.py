"""Miniature de secours « beurre » (test T10) : vraie plaquette en gros plan + UN chiffre. python3 scripts/miniatures/miniature_beurre.py photo.jpg sortie.jpg"""
import sys
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
src,out=sys.argv[1:3]; W,H=1280,720
im=Image.open(src).convert("RGB"); print(im.size)
s=max(W/im.width,H/im.height)*1.0; im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
dx=430; bg=Image.new("RGB",(W,H),(10,16,34)); y=-(im.height-H)//2
bg.paste(im,(dx,y))
im2=ImageEnhance.Contrast(ImageEnhance.Color(bg).enhance(1.25)).enhance(1.12)
m=Image.new("L",(W,1)); m.putdata([max(0,min(255,int(255*(1-(x-dx-10)/330)))) if x>dx else 255 for x in range(W)]); m=m.resize((W,H))
im2=Image.composite(Image.new("RGB",(W,H),(10,16,34)),im2,m)
f=ImageFont.truetype(sys.argv[3],300)
def t(col,off=(0,0),st=0):
    ImageDraw.Draw(im2).text((36+off[0],H//2-10+off[1]),"63%",font=f,fill=col,anchor="lm",stroke_width=st,stroke_fill=(5,8,18))
t("white",(0,0),16)
im2.save(out,quality=92)
