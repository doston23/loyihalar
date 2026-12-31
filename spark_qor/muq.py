from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920;a=Image.open('S/C8.jpg').convert('RGB');b=Image.open('S/C0.jpg').convert('RGB')
import numpy as np
a=a.filter(ImageFilter.UnsharpMask(1.4,55,2))
x0,x1=606,462 # qiya chiziq: tepa, past
S=2;m=Image.new('L',(W*S,H*S),0);ImageDraw.Draw(m).polygon([(0,0),(x0*S,0),(x1*S,H*S),(0,H*S)],fill=255);m=m.resize((W,H),Image.LANCZOS)
im=Image.composite(b,a,m)
g=Image.new('L',(1,H));[g.putpixel((0,y),int(120*max(0,1-y/560)**1.1)) for y in range(H)]
im=Image.composite(Image.new('RGB',(W,H),(8,10,18)),im,g.resize((W,H)))
l=Image.new('L',(W*S,H*S),0);ImageDraw.Draw(l).line([(x0*S,0),(x1*S,H*S)],fill=255,width=7*S);im.paste((255,250,240),(0,0),l.resize((W,H),Image.LANCZOS))
F=lambda s,k=8:ImageFont.truetype(f'i{k}.ttf',s)
def tx(xy,t,s,f=(255,255,255),k=8,an='mm',sh=190):
    global im
    L=Image.new('L',(W,H),0);ImageDraw.Draw(L).text(xy,t,font=F(s,k),fill=255,anchor=an);B=L.filter(ImageFilter.GaussianBlur(16)).point(lambda v:min(sh,int(v*1.6)));im.paste((8,18,22),(0,0),B);im.paste(f,(0,0),L)
tx((W/2,372),'Spark',236)
tx((215,882),'Oldin',66);tx((865,882),'Keyin',66)
tx((W/2,1765),'@doston.visuals',50)
im.save('muq/muqova.jpg',quality=95);im.crop((0,240,W,1680)).resize((540,720)).save('muq/tor.jpg')
