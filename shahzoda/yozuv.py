import json,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
S=json.load(open('w/sched.json'));FPS=30;W,H=1080,1920;L=S['lines'];ST=S['stage'];os.makedirs('o',exist_ok=True)
F=lambda s,w=800:(lambda f:(f.set_variation_by_axes([w]) if hasattr(f,'set_variation_by_axes') and VAR else None,f)[1])(ImageFont.truetype(FP[w],s))
VAR=False;FP={800:'i8.ttf',500:'i5.ttf'}
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))))
C=[];l=lambda i:L[i-1]
def add(a,b,T,s='',strike=0):C.append((a,b,T,s,strike))
Q=S['soz'];a,b=l(1);add(.0,S['soz']['berdi']-.1,'Sun’iy intellekt','shu o‘yinni qurdi');add(Q['berdi']-.06,b+.15,'U manavini berdi.')
a,b=l(2);add(a,Q['mana']-.1,'“Realistik qil”','',1);add(Q['mana']-.06,b+.25,'Mana shu 12 ta','so‘zni ayting')
for i,T,s in[(3,'Procedural noise','silliq devor toshga aylanadi'),(4,'Normal maps','har bir g‘isht bo‘rtib chiqadi'),(5,'Roughness map','marmar yaltiraydi, tosh esa yo‘q')]:add(l(i)[0],min(l(i)[1]+.2,L[i][0]-.03),T,s)
a,b=l(6);add(a,Q['lekin']-.1,'Ambient occlusion','burchaklarga soya tushadi');add(Q['lekin']-.06,b+.3,'Lekin yorug‘lik\nhali noto‘g‘ri.')
for i,T,s in[(7,'HDRI sky','osmonga shom kiradi'),(8,'Soft shadows','ustunlar soyasi yo‘lga yotadi')]:add(l(i)[0],min(l(i)[1]+.2,L[i][0]-.03),T,s)
a,b=l(9);add(a,ST['refl']-.12,'Endi hovuz.');add(ST['refl']-.08,b+.2,'Planar reflection','suv oynaga aylanadi')
for i,T,s in[(10,'Subsurface scattering','parda ichidan nur o‘tadi'),(11,'Particles','oyoq ostidan chang ko‘tariladi'),(12,'Volumetric light','ravoqlardan nur tushadi'),(13,'Oxirgi sakrash qoldi.','Lekin tezlik sezilmayapti.'),(14,'Motion blur','mana, endi sezildi'),(15,'Color grade','o‘yin kinoga aylanadi')]:add(l(i)[0],min(l(i)[1]+.2,L[i][0]-.03),T,s)
a,b=l(16);add(a,S['cutback'][1]-.05,'O‘sha yo‘l.');add(S['cutback'][1],b+.3,'12 ta so‘zdan keyin.')
a,b=l(17);add(a,b+.2,'O‘yin o‘ynaydigan\ndo‘stingizga yuboring.');a,b=l(18);add(a,S['end']+1,'Izohga SHAHZODA','deb yozing: 12 ta prompt')
sv=list(ST.values());HR=[(0,-.35),(-.5,-.95),(-1.05,-.4),(-1.0,.1),(0,1.05),(1.0,.1),(1.05,-.4),(.5,-.95)]
def D(t):
    T=np.arange(0,t,1/240);return float(np.sum(6.6+2.9*np.array([0 if len(T)==0 else 0])) ) if 0 else float(((6.6+2.9*(lambda q:q*q*(3-2*q))(np.clip((T-ST['mblur']+.1)/.9,0,1)))/240).sum())
def fr(n):
    t=n/FPS;im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);y=252
    back=S['cutback'][0]<t<S['cutback'][1]
    for i in range(3):
        cx=122+i*46;hp=[((cx+16*p[0]),(y+17*p[1]+0)) for p in HR];d.polygon(hp,fill=(226,48,52,255))
        d.ellipse([cx-17,y-17,cx+1,y+1],fill=(226,48,52,255));d.ellipse([cx-1,y-17,cx+17,y+1],fill=(226,48,52,255))
    x0=278;sw=40
    for i in range(12):
        k=0 if back else ss(sv[i],sv[i]+.45,t);pop=0 if back else max(0,1-abs(t-sv[i]-.18)/.3);xx=x0+i*(sw+6);h=6+5*pop
        col=tuple(int(255*(1-k)*1+k*c) for c in((255,214,120) if i<8 else (255,150,50)));d.rounded_rectangle([xx,y-h,xx+sw,y+h],5,fill=(*col,int(95+160*k)))
    s=f'{int(D(t))} m';f=F(38);w=d.textlength(s,font=f);d.text((982-w,y-24),s,font=f,fill=(255,255,255,255))
    for a,b,Tt,s,st in C:
        if a-.02<=t<b:
            q=ss(a-.02,a+.16,t)*(1-ss(b-.12,b,t));al=int(255*q);dy=int(22*(1-ss(a-.02,a+.22,t)));yy=308+dy;sz=88
            for ln in Tt.split('\n'):
                f=F(sz)
                while d.textlength(ln,font=f)>930:sz-=2;f=F(sz)
                w=d.textlength(ln,font=f);d.text((W/2-w/2,yy),ln,font=f,fill=(255,255,255,al))
                if st:k=ss(a+.75,a+1.15,t);d.rounded_rectangle([W/2-w/2-14,yy+sz*.62-5,W/2-w/2-14+(w+28)*k,yy+sz*.62+5],5,fill=(232,40,40,al if k>.02 else 0))
                yy+=int(sz*1.14)
            if s:f=F(46,500);w=d.textlength(s,font=f);d.text((W/2-w/2,yy+8),s,font=f,fill=(255,255,255,int(al*ss(a+.1,a+.35,t))))
    A=im.split()[3].filter(ImageFilter.GaussianBlur(9)).point(lambda v:min(150,int(v*.75)));sh=Image.new('RGBA',(W,H),(20,10,5,0));sh.putalpha(A);o=Image.new('RGBA',(W,H));o.alpha_composite(sh,(0,3));o.alpha_composite(im);return o
if __name__=='__main__':
    import subprocess
    if len(sys.argv)>1:
        for n in sys.argv[1:]:fr(int(float(n)*FPS)).save(f'o/{n}.png')
    else:
        N=int(S['end']*FPS);p=subprocess.Popen(['ffmpeg','-v','error','-y','-framerate','30','-i','F/%05d.jpg','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-filter_complex','[0]scale=1080:1920:flags=lanczos,unsharp=5:5:.45[a];[a][1]overlay=format=auto:shortest=1,format=yuv420p[v]','-map','[v]','-map','2:a','-c:v','libx264','-crf','20','-maxrate','8M','-bufsize','16M','-preset','veryfast','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','out.mp4'],stdin=subprocess.PIPE)
        for n in range(N):p.stdin.write(fr(n).tobytes())
        p.stdin.close();p.wait()
