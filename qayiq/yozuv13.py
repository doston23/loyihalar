import json,sys,os,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=json.load(open('sched.json'));FPS=24;W,H=1080,1920;L=S['lines'];ST=S['st'];ws=S['ws'];os.makedirs('o',exist_ok=True)
fc={};F=lambda s,w=800:fc.setdefault((s,w),ImageFont.truetype('../pop/'+{800:'i8.ttf',500:'i5.ttf'}[w],s))
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))))
w=lambda i,s:next(t for x,t in ws[i] if x.startswith(s));C=[]
add=lambda a,b,T,s='',k=0:C.append((a,b,T,s,k))
b=w(0,'U');add(.0,b-.1,'Sun’iy intellekt','shu qayiqni qildi');add(b-.06,L[0][1]+.35,'U manavini berdi.')
b=w(1,'Mana');add(L[1][0],b-.1,'“Realistik qil”','',1);add(b-.06,L[1][1]+.3,'Mana shu 10 ta','so‘zni ayting')
for i,(T,s) in enumerate([('Gerstner waves','suv to‘lqinlanadi'),('Heightmap terrain','tog‘lar ko‘tariladi'),('Instanced forest','qirg‘oqda archazor o‘sadi'),('HDRI sky','quyosh botmoqda'),('Planar reflection','o‘rmon suvda aks etadi'),('Wake foam','qayiq ortidan oq iz qoladi'),('Particle spray','suv sachraydi'),('Motion blur','endi tezlik seziladi'),('Volumetric light','tog‘lar orasidan nur tushadi'),('Color grade','va bu kinoga aylanadi')]):add(L[i+2][0],min(L[i+2][1]+.2,L[i+3][0]-.03),T,s)
b=w(12,'Izohga');add(L[12][0],b-.08,'10 ta prompt\nkerakmi?');add(b-.05,1187/24,'Izohga QAYIQ','deb yozing, yuboraman');add(1187/24+.05,1187/24+44/24,'1-natija','oddiy, bo‘sh ko‘rinish');add(1187/24+50/24,99,'Oxirgi natija','10 ta so‘zdan keyin')
def fr(n):
    t=n/FPS;im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);y=250;sw=74;x0=(W-(10*sw+9*10))/2
    for i in range(10 if n<1187 else 0):
        k=ss(ST[i+1],ST[i+1]+.45,t);p=max(0,1-abs(t-ST[i+1]-.18)/.3);xx=x0+i*(sw+10);h=6+5*p;d.rounded_rectangle([xx,y-h,xx+sw,y+h],5,fill=(255,int(255-75*k),int(255-175*k),int(95+160*k)))
    for a,b,Tt,s,st in C:
        if a-.02<=t<b:
            q=ss(a-.02,a+.16,t)*(1-ss(b-.12,b,t));al=int(255*q);yy=300+int(22*(1-ss(a-.02,a+.22,t)));sz=90
            for ln in Tt.split('\n'):
                while d.textlength(ln,font=F(sz))>930:sz-=2
                f=F(sz);l=d.textlength(ln,font=f);d.text((W/2-l/2,yy),ln,font=f,fill=(255,255,255,al))
                if st:k=ss(a+.75,a+1.15,t);d.rounded_rectangle([W/2-l/2-14,yy+sz*.62-5,W/2-l/2-14+(l+28)*k,yy+sz*.62+5],5,fill=(232,40,40,al if k>.02 else 0))
                yy+=int(sz*1.14)
            if s:f=F(48,500);l=d.textlength(s,font=f);d.text((W/2-l/2,yy+8),s,font=f,fill=(255,255,255,int(al*ss(a+.1,a+.35,t))))
    A=im.split()[3].filter(ImageFilter.GaussianBlur(9)).point(lambda v:min(235 if t>44 else 165,int(v*(1.5 if t>44 else .8))));o=Image.new('RGBA',(W,H),(10,14,20,0));o.putalpha(A);o.alpha_composite(im);return o
if len(sys.argv)>1:
    for x in sys.argv[1:]:
        t,bg=x.split(':');b=Image.open(bg).convert('RGBA').resize((W,H));b.alpha_composite(fr(int(float(t)*FPS)));b.convert('RGB').save(f'o/{t}.jpg')
else:
    N=1307;p=subprocess.Popen(['ffmpeg','-v','error','-y','-framerate','24','-i','G13/%05d.jpg','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r','24','-i','-','-i','mix13.wav','-filter_complex','[0][1]overlay=format=auto:shortest=1,format=yuv420p[v]','-map','[v]','-map','2:a','-c:v','libx264','-crf','20','-maxrate','12M','-bufsize','24M','-preset','veryfast','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','qayiq3.mp4'],stdin=subprocess.PIPE)
    for n in range(N):p.stdin.write(fr(n).tobytes())
    p.stdin.close();sys.exit(p.wait())
