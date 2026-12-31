import math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=2;W,H=1080,1920;D='/usr/share/fonts/opentype/inter/'
def F(s,b=1):return ImageFont.truetype(D+('Inter-ExtraBold.otf' if b else 'Inter-Medium.otf'),int(s*S))
def sp(n):return f'{int(n):,}'.replace(',',' ')
def hud(v=27540,a=412,tm='00:08:24',eng=7,pr=.8):
    L=Image.new('RGBA',(W*S,H*S),(0,0,0,0));d=ImageDraw.Draw(L);w=(255,255,255,255);dim=(255,255,255,150);cy=(70,225,255,255);p=lambda *q:[z*S for z in q]
    T=lambda x,y,t,s,f=w,an='ms',b=1:d.text((x*S,y*S),t,font=F(s,b),fill=f,anchor=an)
    def ga(cx,cyy,k,val,un,lab,c0,c1):
        R=150;a0,a1=140,400;d.ellipse(p(cx-R-24,cyy-R-24,cx+R+24,cyy+R+24),fill=(6,9,14,135));d.arc(p(cx-R,cyy-R,cx+R,cyy+R),a0,a1,fill=(255,255,255,60),width=16*S);k=min(1,max(0,k));e=a0+(a1-a0)*k;n=60
        for i in range(int(n*k)+1):
            q=i/n
            if a0+(a1-a0)*q<e:d.arc(p(cx-R,cyy-R,cx+R,cyy+R),a0+(a1-a0)*q,min(e,a0+(a1-a0)*(i+1.15)/n),fill=tuple(int(x+(y-x)*q) for x,y in zip(c0,c1))+(255,),width=16*S)
        for i in range(7):
            g=math.radians(a0+(a1-a0)*i/6);d.line(p(cx+(R-26)*math.cos(g),cyy+(R-26)*math.sin(g),cx+(R-40)*math.cos(g),cyy+(R-40)*math.sin(g)),fill=dim,width=4*S)
        T(cx,cyy+22,val,66);T(cx,cyy+60,un,28,dim,b=0);T(cx,cyy+132,lab,28,w)
    ga(245,1430,v/30000,sp(v),'km/soat','TEZLIK',(70,225,255),(255,55,75));ga(835,1430,a/500,sp(a),'km','BALANDLIK',(60,160,255),(120,255,190))
    d.rounded_rectangle(p(424,1346,656,1546),26,fill=(6,9,14,150));d.rounded_rectangle(p(80,1612,1000,1716),26,fill=(6,9,14,120))
    T(540,1395,'T+ '+tm,32);T(540,1432,'PARVOZ VAQTI',24,dim,b=0)
    for i in range(7):
        x=540+(i-3)*27;d.ellipse(p(x-9,1470,x+9,1488),fill=(255,150,50,255) if i<eng else (255,255,255,60))
    T(540,1522,'DVIGATEL',24,dim,b=0)
    x0,x1,y=110,970,1648;d.line(p(x0,y,x1,y),fill=(255,255,255,90),width=6*S);X=x0+(x1-x0)*pr;d.line(p(x0,y,X,y),fill=cy,width=6*S)
    for i,(q,t) in enumerate(((0,'Start'),(.33,'Bulut'),(.66,'Kosmos'),(1,'Orbita'))):
        x=x0+(x1-x0)*q;f=cy if pr>=q-.001 else (200,205,212,255);d.ellipse(p(x-10,y-10,x+10,y+10),fill=f);T(x,y+44,t,26,w if pr>=q-.001 else dim,('ls' if i==0 else 'rs' if i==3 else 'ms'),0) if 0<i<3 else T(x+(-10 if i==0 else 10),y+44,t,26,w if pr>=q-.001 else dim,'ls' if i==0 else 'rs',0)
    d.polygon(p(X-10,y-34,X+22,y-22,X-10,y-10),fill=w)
    L=L.resize((W,H),Image.LANCZOS);A=L.getchannel('A').filter(ImageFilter.GaussianBlur(10)).point(lambda v:min(200,int(v*.9)));o=Image.new('RGBA',(W,H),(4,7,12,0));o.putalpha(A);o.alpha_composite(L);return o
