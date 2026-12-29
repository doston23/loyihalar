import sys,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=2;W,H=1080,1920
def F(s,b=1):return ImageFont.truetype('i8.ttf' if b else '../pop/i5.ttf',int(s*S))
def hud(speed=214,gear='5',nitro=.72,pos='7',tot='8',lap='2/3',tm='01:24.6',dist=.55):
    L=Image.new('RGBA',(W*S,H*S),(0,0,0,0));d=ImageDraw.Draw(L);w=(255,255,255,255);dim=(255,255,255,120);ac=(255,52,72,255);cy=(70,225,255,255);p=lambda *a:[v*S for v in a]
    T=lambda x,y,t,s,f=w,an='ls',b=1:d.text((x*S,y*S),t,font=F(s,b),fill=f,anchor=an)
    # o'rin, davra, vaqt
    T(64,590,pos,128);x=64+d.textlength(pos,font=F(128))/S+8;T(x,590,'/'+tot,56,dim);T(66,632,'O‘RIN',26,dim,b=0)
    T(1016,560,tm,54,an='rs');T(1016,598,'VAQT',26,dim,'rs',0);T(1016,660,lap,44,an='rs');T(1016,696,'DAVRA',26,dim,'rs',0)
    # spidometr
    cx,cyy,R=850,1490,140;a0,a1=140,400;d.ellipse(p(cx-R-24,cyy-R-24,cx+R+24,cyy+R+24),fill=(6,9,14,120))
    d.arc(p(cx-R,cyy-R,cx+R,cyy+R),a0,a1,fill=(255,255,255,60),width=16*S);k=min(1,speed/300);e=a0+(a1-a0)*k;n=60
    for i in range(int(n*k)):
        q=i/n;c=(int(70+185*q),int(225-170*q),int(255-180*q),255);d.arc(p(cx-R,cyy-R,cx+R,cyy+R),a0+(a1-a0)*q,min(e,a0+(a1-a0)*(i+1.15)/n),fill=c,width=16*S)
    for i in range(7):
        a=math.radians(a0+(a1-a0)*i/6);d.line(p(cx+(R-26)*math.cos(a),cyy+(R-26)*math.sin(a),cx+(R-40)*math.cos(a),cyy+(R-40)*math.sin(a)),fill=dim,width=4*S)
    T(cx,cyy+22,str(speed),92,an='ms');T(cx,cyy+58,'km/soat',26,dim,'ms',0);T(cx,cyy+116,gear,50,ac,'ms')
    # nitro
    x,y=655,1680;T(x,y-14,'NITRO',26,dim,b=0)
    for i in range(12):
        f=cy if i/12<nitro else (255,255,255,55);xx=x+i*31;d.polygon(p(xx+8,y,xx+30,y,xx+22,y+22,xx,y+22),fill=f)
    # xarita
    mx,my,r=205,1500,122;d.ellipse(p(mx-r,my-r,mx+r,my+r),fill=(6,9,14,150),outline=(255,255,255,110),width=4*S)
    M=Image.new('L',L.size,0);ImageDraw.Draw(M).ellipse(p(mx-r+4,my-r+4,mx+r-4,my+r-4),fill=255);G=Image.new('RGBA',L.size,(0,0,0,0));g=ImageDraw.Draw(G)
    for o in range(-3,4):
        g.line(p(mx-r,my+o*52-60,mx+r,my+o*52-10),fill=(255,255,255,45),width=7*S);g.line(p(mx+o*62-20,my-r,mx+o*62+20,my+r),fill=(255,255,255,45),width=7*S)
    g.line(p(mx-15,my+r,mx,my+10,mx-8,my-48,mx+54,my-36,mx+66,my-r),fill=ac,width=12*S,joint='curve');G.putalpha(Image.composite(G.getchannel('A'),Image.new('L',L.size,0),M));L.alpha_composite(G);d=ImageDraw.Draw(L)
    d.polygon(p(mx,my-16,mx+15,my+20,mx,my+11,mx-15,my+20),fill=w)
    for x,y in((mx-2,my-60),(mx+60,my-72)):d.ellipse(p(x-8,y-8,x+8,y+8),fill=cy)
    L=L.resize((W,H),Image.LANCZOS);A=L.getchannel('A').filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*.55));o=Image.new('RGBA',(W,H),(4,7,12,0));o.putalpha(A);o.alpha_composite(L);return o
def cap(im,t,s=''):
    L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L);f=ImageFont.truetype('i8.ttf',86);y=300
    for l in t.split('\n'):d.text((W/2,y),l,font=f,fill='white',anchor='ma');y+=98
    if s:d.text((W/2,y+4),s,font=ImageFont.truetype('../pop/i5.ttf',46),fill='white',anchor='ma')
    A=L.getchannel('A').filter(ImageFilter.GaussianBlur(10)).point(lambda v:min(190,int(v*1.1)));o=Image.new('RGBA',(W,H),(6,9,14,0));o.putalpha(A);im.alpha_composite(o);im.alpha_composite(L);return im
if __name__=='__main__':
    a=Image.open('st/g0.jpg').convert('RGBA');a.alpha_composite(hud());a.convert('RGB').save('st/oyin.jpg',quality=95)
    b=Image.open('st/h0.jpg').convert('RGBA');cap(b,'U esa buni berdi').convert('RGB').save('st/kulrang.jpg',quality=95)
