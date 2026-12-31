# yig.py N|. chiq.mp4   (N = namuna papkasi)   yoki: yig.py N k 12.3 ...
import json,sys,os,subprocess,math,glob,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
B=sys.argv[1]+'/';NAM=sys.argv[1]=='N';VD=B+'v/' if NAM else '../qor/v/'
S=json.load(open('sched.json'));FPS=24;W,H=1080,1920;L=S['lines'];K=S['st'];ws=S['ws'];CU=round(S['cu']*24);N=round(S['end']*24)
OCH=[K[i]+.62 for i in range(1,10)];RV=K[10]+1.55;RN=round(RV*24)
fc={};F=lambda s,w=800:fc.setdefault((s,w),ImageFont.truetype({800:'i8.ttf',500:'i5.ttf'}[w],s))
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))));w=lambda i,s:next(t for x,t in ws[i] if x.startswith(s));C=[];add=lambda a,b,T,s='':C.append((a,b,T,s))
u=w(0,'U');add(.0,u-.1,'“Mashinamni yasab ber”','dedim Claudega');add(u-.06,L[0][1]+.12,'U esa buni berdi');m=w(1,'Mana');add(L[1][0]-.04,m-.1,'Unga aniq','aytish kerak');add(m-.06,L[1][1]+.12,'Mana shu 10 ta','so‘zni yozib oling')
for i,(T,s) in enumerate([('Metallic flakes','kuzov mokriy asfalt rangida'),('Clear coat','ustiga yaltiroq lak tushadi'),('HDRI lighting','qish yorug‘ligi yonadi'),('Displacement','yerda qalin qor'),('Object scattering','archazor o‘sadi'),('Snow mask','hamma joyga qor qo‘nadi'),('Emission','faralar yonadi'),('Depth fog','tuman cho‘kadi'),('Depth of field','orqa fon xiralashadi'),('Path tracing','hammasi haqiqiydek bo‘ladi')]):add(L[i+2][0],min(L[i+2][1]+.2,L[i+3][0]-.03),T,s)
p=w(12,'Promptlar');z=w(12,'Izohga');add(L[12][0],p-.08,'Mana endi','bu mening Spark’im');add(p-.04,z-.08,'10 ta prompt\nkerakmi?');add(z-.04,CU/24,'Izohga SPARK','deb yozing');add(CU/24+.05,CU/24+44/24,'1-natija','shunchaki “yasab ber”');add(CU/24+50/24,99,'Oxirgi natija','10 ta so‘zdan keyin')
_l=np.array([88*math.exp(-((y-350)/230)**2) for y in range(H)],'f4')[:,None,None]/255;DC=np.array([14,9,6],'f4')
def fr(n):
    t=n/FPS;im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);y=250;sw=74;x0=(W-(10*sw+9*10))/2
    for i in range(10 if n<CU else 0):
        k=ss(K[i+1],K[i+1]+.45,t);p=max(0,1-abs(t-K[i+1]-.18)/.3);xx=x0+i*(sw+10);h=6+5*p;d.rounded_rectangle([xx,y-h,xx+sw,y+h],5,fill=(255,int(255-75*k),int(255-195*k),int(95+160*k)))
    for a,b,Tt,s in C:
        if a-.02<=t<b:
            q=ss(a-.02,a+.16,t)*(1-ss(b-.12,b,t));al=int(255*q);yy=300+int(22*(1-ss(a-.02,a+.22,t)));sz=90
            for ln in Tt.split('\n'):
                while d.textlength(ln,font=F(sz))>930:sz-=2
                f=F(sz);l=d.textlength(ln,font=f);d.text((W/2-l/2,yy),ln,font=f,fill=(255,255,255,al));yy+=int(sz*1.14)
            if s:f=F(48,500);l=d.textlength(s,font=f);d.text((W/2-l/2,yy+8),s,font=f,fill=(255,255,255,int(al*ss(a+.1,a+.35,t))))
    A=im.split()[3].filter(ImageFilter.GaussianBlur(9)).point(lambda v:min(215,int(v*1.25)));o=Image.new('RGBA',(W,H),(6,9,14,0));o.putalpha(A);o.alpha_composite(im);return np.asarray(o)[...,[2,1,0,3]].astype('f4')
ca={}
def rd(f):
    if f not in ca:
        if len(ca)>8:ca.pop(next(iter(ca)))
        a=cv2.imread(f);assert a is not None,f
        if a.shape[1]!=W:a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4 if a.shape[1]>500 else cv2.INTER_CUBIC)
        ca[f]=a.astype('f4')
    return ca[f]
def zoom(a,z,cx=.5,cy=.62):return cv2.warpAffine(a,np.float32([[z,0,W*cx*(1-z)],[0,z,H*cy*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
yy,xx=np.mgrid[0:H,0:W].astype('f4')
def ochil(a,b,q):  # pastdan yuqoriga yumshoq ochilish + yorug' chet
    if q<=0:return a
    if q>=1:return b
    v=(1-yy/H)*.8+.2*np.abs(xx/W-.5)*2;e=.10;c=-e+q*(1+2*e);m=np.clip((c-v)/e+.5,0,1)[...,None];g=np.exp(-((c-v)/(e*.35))**2)[...,None];return a*(1-m)+b*m+g*np.array([70,75,80],'f4')*(1-abs(2*q-1))
rg=np.random.default_rng(3);FL=rg.uniform(0,1,(170,5))
def qor(a,t,k):
    if k<=0:return a
    o=np.zeros((H//2,W//2),'f4')
    for x,y,s,v,ph in FL:
        X=((x+.03*math.sin(t*.9+ph*6)+t*.03)%1.05)*W/2;Y=((y+t*(.05+.09*s))%1.05)*H/2;cv2.circle(o,(int(X*16),int(Y*16)),int((.7+2.6*s**3)*16),float(.35+.4*v),-1,cv2.LINE_AA,4)
    o=cv2.resize(cv2.GaussianBlur(o,(0,0),.9),(W,H))[...,None]*k;return a+(250-a)*o
def near(d,n,suf='',st=1):
    if not NAM:return rd(f'{d}{n:04d}{suf}.jpg')
    n=next((m for q in range(9) for m in(n-q,n+q) if os.path.exists(f'{d}{m:04d}{suf}.jpg')),None)
    if n is None:raise SystemExit('yoq '+d+suf)
    return rd(f'{d}{n:04d}{suf}.jpg')
A5=max(int(os.path.basename(f)[:4]) for f in glob.glob(B+'A/*_4.jpg'))
def Af(n):
    t=n/24;k=sum(t>=o for o in OCH[:4]);j=k-1
    b=near(B+'A/',min(n,A5),f'_{k}')
    if j>=0 and t-OCH[j]<.5:
        q=(t-OCH[j])/.5
        try:a=near(B+'A/',min(n,A5),f'_{j}')
        except SystemExit:return b
        return ochil(a,b,q)
    return b
X=lambda s:rd(B+f'S/{s}.jpg')
CUT=[K[i]-.06 for i in range(6,11)]
def film(f):  # yakuniy harakatli kadrlar 72..277
    f=min(f,277);q='bir' if f<144 else 'faraa' if f<192 else 'orqa';lo={'bir':72,'faraa':144,'orqa':192}[q]
    if NAM:f=lo+(f-lo)//4*4
    return rd(VD+f'{q}_{f:04d}.jpg')
def asos(n):
    t=n/24
    if t<OCH[4]:return Af(n)
    if t<CUT[0]:
        z=1+.012*(t-OCH[4]);return zoom(ochil(Af(n),X('W5'),(t-OCH[4])/.7),z)
    if t<CUT[4]:
        i=next(j for j in range(4) if t<CUT[j+1]);a,b=(('D5','D6'),('F6','F7'),('T7','T8'),('M8','M9'))[i];q=(t-OCH[5+i])/(.7,.22,1.1,.8)[i]
        im=ochil(X(a),X(b),q) if i==0 else X(a)*(1-ss(0,1,q))+X(b)*ss(0,1,q)
        if i==1 and 0<q<4:im=im+(255-im)*.16*math.exp(-q*1.2)
        im=zoom(im,1.0+.016*(t-CUT[i]),(.45,.62,.5,.5)[i]);return qor(im,t,ss(.2,1,q) if i==0 else 1)
    if n<RN:
        a=X('R1');q=ss(CUT[4]+.5,RV,t)
        if q>0:a=a*(1-q)+film(72)*q
        return a
    return film(72+n-RN)
def kadr(n):
    if n<CU:a=asos(n)
    else:
        j=n-CU;k=min(1,max(0,(j-39.5)/18));k=k*k*(3-2*k);x=int(k*W);g=lambda:near(B+'G/',min(93,max(30,32+j)));f=lambda:film(min(143,72+max(0,j-40)))
        a=g() if k<=0 else f()
        if 0<k<1:a=a.copy();a[:,x:]=g()[:,x:];a[:,max(0,x-4):x+4]=250
    a=a*(1-_l)+DC*_l;o=fr(n);al=o[...,3:]/255;return np.clip(a*(1-al)+o[...,:3]*al,0,255).astype('u1')
if __name__=='__main__':
    if sys.argv[2]=='k':
        for x in sys.argv[3:]:cv2.imwrite(f'k_{x}.jpg',kadr(round(float(x)*FPS)))
    else:
        a,b=int(sys.argv[3]),min(N,int(sys.argv[4]));pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','19','-maxrate','14M','-bufsize','28M','-preset','fast','-pix_fmt','yuv420p','-g','48','-threads','1',f'o/p{a:05d}.mp4'],stdin=subprocess.PIPE)
        for n in range(a,b):pr.stdin.write(kadr(n).tobytes())
        pr.stdin.close();sys.exit(pr.wait())
