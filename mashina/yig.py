import json,sys,os,subprocess,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from hud import hud
S=json.load(open('sched.json'));FPS=24;W,H=1080,1920;L=S['lines'];K=S['st'];ws=S['ws'];CU=round(S['cu']*24);N=round(S['end']*24);os.makedirs('o',exist_ok=True)
fc={};F=lambda s,w=800:fc.setdefault((s,w),ImageFont.truetype({800:'i8.ttf',500:'../pop/i5.ttf'}[w],s))
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))));w=lambda i,s:next(t for x,t in ws[i] if x.startswith(s));C=[]
add=lambda a,b,T,s='':C.append((a,b,T,s))
u=w(0,'U');add(.0,u-.1,'“O‘yin yarat”','dedingiz Claudega');add(u-.06,L[0][1]+.12,'U esa buni berdi');m=w(1,'Mana');add(L[1][0]-.04,m-.1,'Unga aniq','aytish kerak');add(m-.06,L[1][1]+.12,'Mana shu 10 ta','so‘zni yozib oling')
for i,(T,s) in enumerate([('High-poly model','quti sport mashinaga aylanadi'),('Car paint','kuzov yaltiraydi'),('Procedural city','shahar ko‘tariladi'),('Neon emission','yozuvlar yonadi'),('Wet reflections','chiroqlar yo‘lda aks etadi'),('Rain particles','yomg‘ir yog‘adi'),('Volumetric light','faralar nuri tumanda ko‘rinadi'),('Chase camera','kamera orqasidan quvadi'),('Motion blur','tezlik seziladi'),('Game HUD','spidometr, xarita va nitro')]):add(L[i+2][0],min(L[i+2][1]+.2,L[i+3][0]-.03),T,s)
o=w(12,"O'nta");z=w(12,'Izohga');add(L[12][0],o-.08,'Mana endi','o‘yinga o‘xshaydi');add(o-.04,z-.08,'10 ta prompt\nkerakmi?');add(z-.04,CU/24,'Izohga MASHINA','deb yozing');add(CU/24+.05,CU/24+44/24,'1-natija','shunchaki “o‘yin yarat”');add(CU/24+50/24,99,'Oxirgi natija','10 ta so‘zdan keyin')
DK=Image.new('RGBA',(W,H));_l=Image.new('L',(1,H));_l.putdata([int(105*math.exp(-((y-370)/190)**4)) for y in range(H)]);DK=Image.new('RGBA',(W,H),(6,9,16,255));DK.putalpha(_l.resize((W,H)))
def fr(n):
    t=n/FPS;im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);y=250;sw=74;x0=(W-(10*sw+9*10))/2
    for i in range(10 if n<CU else 0):
        k=ss(K[i+1],K[i+1]+.45,t);p=max(0,1-abs(t-K[i+1]-.18)/.3);xx=x0+i*(sw+10);h=6+5*p;d.rounded_rectangle([xx,y-h,xx+sw,y+h],5,fill=(255,int(255-195*k),int(255-180*k),int(95+160*k)))
    for a,b,Tt,s in C:
        if a-.02<=t<b:
            q=ss(a-.02,a+.16,t)*(1-ss(b-.12,b,t));al=int(255*q);yy=300+int(22*(1-ss(a-.02,a+.22,t)));sz=90
            for ln in Tt.split('\n'):
                while d.textlength(ln,font=F(sz))>930:sz-=2
                f=F(sz);l=d.textlength(ln,font=f);d.text((W/2-l/2,yy),ln,font=f,fill=(255,255,255,al));yy+=int(sz*1.14)
            if s:f=F(48,500);l=d.textlength(s,font=f);d.text((W/2-l/2,yy+8),s,font=f,fill=(255,255,255,int(al*ss(a+.1,a+.35,t))))
    A=im.split()[3].filter(ImageFilter.GaussianBlur(9)).point(lambda v:min(215,int(v*1.25)));o=Image.new('RGBA',(W,H),(6,9,14,0));o.putalpha(A);o.alpha_composite(im);return o
def panel(n):
    t=n/FPS;k0=K[10]
    if t<k0:return None
    fl=(lambda q:q+.03*math.sin(q*40)*(1-q))(ss(k0,k0+.55,t));j=t-k0;sp=int(214*ss(0,.8,j)+7*math.sin(t*1.7)+3*math.sin(t*4.1)) if j<.85 else int(218+9*math.sin(t*1.7)+3*math.sin(t*4.1))
    ahead=sum(z0+rv*(t-K[8])<0 for x,z0,rv in S['riv']);ni=(.95-((j-1.2)*.11)%.8)*ss(.5,1.1,j);g='5' if (t*.31)%1<.55 else '6'
    if j<.8:g=str(1+int(j/.17))
    m=84.6+j;h=hud(max(0,sp),g,ni,str(1+ahead),'8','2/3',f'{int(m//60):02d}:{m%60:04.1f}',.5);al=ss(k0,k0+.3,t)
    if al<1 or j<.7:h.putalpha(h.getchannel('A').point(lambda v:int(v*al)));o=Image.new('RGBA',(W,H));o.alpha_composite(h,(0,int(60*(1-ss(k0,k0+.6,t)))));h=o
    return h
def kadr(n):
    p=lambda f:Image.open(f'{f}/{n:05d}.jpg').convert('RGBA');j=n-CU
    def full():
        a=p('F');h=panel(n)
        if h:a.alpha_composite(h)
        return a
    if j<0:im=full()
    else:
        k=min(1,max(0,(j-39.5)/18));k=k*k*(3-2*k);x=int(k*W)
        if k<=0:im=p('B')
        elif k>=1:im=full()
        else:im=p('B');im.paste(full().crop((0,0,x,H)),(0,0));ImageDraw.Draw(im).rectangle([x-4,0,x+4,H],fill=(255,240,240,255))
    g=1-ss(K[3]+.7,K[3]+2,n/FPS) if j<0 else (1 if j<40 else 0)
    if g<1:q=DK.copy();q.putalpha(DK.getchannel('A').point(lambda v:int(v*(1-g))));im.alpha_composite(q)
    im.alpha_composite(fr(n));return im.convert('RGB')
if __name__=='__main__':
    if sys.argv[1]=='k':
        for x in sys.argv[2:]:kadr(round(float(x)*FPS)).save(f'o/{x}.jpg',quality=93)
    else: # bo'lak: a b
        a,b=int(sys.argv[1]),min(N,int(sys.argv[2]));pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p','-g','48','-threads','1',f'o/p{a:05d}.mp4'],stdin=subprocess.PIPE)
        for n in range(a,b):pr.stdin.write(kadr(n).tobytes())
        pr.stdin.close();sys.exit(pr.wait())
