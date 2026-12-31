from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920;a=Image.open('muq/k.jpg').convert('RGB');b=Image.open('muq/o.jpg').convert('RGB')
from PIL import ImageChops
a=ImageChops.offset(a,250,0);b=ImageChops.offset(b,-275,0)
import numpy as np
v=np.asarray(a).astype(float)/255;v=np.clip((v-.06)/.94,0,1);v=v*(1-.35*(1-v)*v*2.0)**1;L_=v.mean(2,keepdims=True);v=np.clip(v**.82*1.1,0,1);a=Image.fromarray((v*255).astype('uint8'))
x0,x1=610,470 # qiya chiziq: tepa, past
S=2;m=Image.new('L',(W*S,H*S),0);ImageDraw.Draw(m).polygon([(0,0),(x0*S,0),(x1*S,H*S),(0,H*S)],fill=255);m=m.resize((W,H),Image.LANCZOS)
im=Image.composite(b,a,m)
g=Image.new('L',(1,H));[g.putpixel((0,y),int(120*max(0,1-y/560)**1.1)) for y in range(H)]
im=Image.composite(Image.new('RGB',(W,H),(8,10,18)),im,g.resize((W,H)))
l=Image.new('L',(W*S,H*S),0);ImageDraw.Draw(l).line([(x0*S,0),(x1*S,H*S)],fill=255,width=7*S);im.paste((255,250,240),(0,0),l.resize((W,H),Image.LANCZOS))
F=lambda s,k=8:ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-'+('ExtraBold' if k==8 else 'Medium')+'.otf',s)
def tx(xy,t,s,f=(255,255,255),k=8,an='mm',sh=190):
    global im
    L=Image.new('L',(W,H),0);ImageDraw.Draw(L).text(xy,t,font=F(s,k),fill=255,anchor=an);B=L.filter(ImageFilter.GaussianBlur(16)).point(lambda v:min(sh,int(v*1.6)));im.paste((8,18,22),(0,0),B);im.paste(f,(0,0),L)
tx((W/2,345),'Raketa yasa',158)
tx((255,1530),'Oldin',66);tx((800,1530),'Keyin',66)
tx((W/2,1625),'@doston.visuals',50)
im.save('muq/muqova.jpg',quality=95);im.crop((0,240,W,1680)).resize((540,720)).save('muq/tor.jpg')
