# O'zbekiston raqami: python raqam.py "01|A|123|BC" -> raqam.png (rang) va raqam_b.png (bo'rtma)
import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
v,a,n,h=sys.argv[1].split('|');W,H=2080,448;f=lambda s:ImageFont.truetype('pl.ttf',s)
im=Image.new('RGB',(W,H),(232,233,230));b=Image.new('L',(W,H),0);K=(14,14,16)
for q,c in((ImageDraw.Draw(im),K),(ImageDraw.Draw(b),255)):
    q.rounded_rectangle((10,10,W-11,H-11),38,outline=c,width=13);q.line((400,10,400,H-10),fill=c,width=13)
    q.text((205,H/2+6),v,font=f(330),fill=c,anchor='mm')
    x=470
    for t,sp in((a,62),(n,62),(h,0)):q.text((x,H/2+6),t,font=f(410),fill=c,anchor='lm');x+=q.textlength(t,font=f(410))+sp
    print('oxiri',x)
    q.text((1960,330),'UZ',font=f(120),fill=(0,120,170) if q.mode=='RGB' else 255,anchor='mm')
d=ImageDraw.Draw(im);X,Y,w,hh=1882,110,156,104
for i,c in enumerate(((0,153,181),(255,255,255),(30,181,58))):d.rectangle((X,Y+i*hh/3,X+w,Y+(i+1)*hh/3),fill=c)
for i in(1,2):d.rectangle((X,Y+i*hh/3-2,X+w,Y+i*hh/3+2),fill=(206,17,38))
d.ellipse((X+10,Y+6,X+34,Y+30),fill=(255,255,255));d.ellipse((X+17,Y+6,X+41,Y+30),fill=(0,153,181))
for r,k in((0,3),(1,4),(2,5)):
    for i in range(k):d.ellipse((X+72-i*10-2,Y+8+(2-r)*9-2-0,X+72-i*10+2,Y+8+(2-r)*9+2),fill=(255,255,255))
d.rectangle((X,Y,X+w,Y+hh),outline=(120,120,120),width=2)
im.save('raqam.png');b.filter(ImageFilter.GaussianBlur(4)).save('raqam_b.png')
