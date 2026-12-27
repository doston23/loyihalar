import cv2,numpy as np,sys,os
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1);W,H=1080,1920;F=np.float32
AN='anton.ttf';IN='inter.ttf'
os.makedirs('R',exist_ok=True)
def src(k,i):
    n=int(np.clip(round(i),1,361));p=f'B3/{n:03d}.jpg'
    if k=='B' and os.path.exists(p): return cv2.imread(p).astype(F)/255
    return cv2.imread(f'{k}2/{int(np.clip(round(i),1,355 if k=="A" else 361)):03d}.jpg').astype(F)/255
def ease(x,p=3): return 1-(1-x)**p
def ss(x): x=np.clip(x,0,1);return x*x*(3-2*x)
def cam(im,cx,cy,w,rot=0,dx=0,dy=0):
    s=W/w;M=cv2.getRotationMatrix2D((cx,cy),rot,s);M[0,2]+=W/2-cx+dx;M[1,2]+=H/2-cy+dy
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
def blur(im,L,ax):
    L=int(L)
    if L<3: return im
    return cv2.blur(im,(L,1) if ax==0 else (1,L))
def txt(l,size,font,sp=0):
    f=ImageFont.truetype(font,size);w=int(sum(f.getlength(c)+sp for c in l))+20;im=Image.new('L',(w,int(size*1.6)));d=ImageDraw.Draw(im);x=6
    for c in l: d.text((x,0),c,font=f,fill=255);x+=f.getlength(c)+sp
    return np.asarray(im).astype(F)/255
def put(im,a,x,y,op=1,col=(1,1,1),mask=None):
    x,y=int(x),int(y);h,w=a.shape;x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0 or op<=0: return
    m=a[y0-y:y1-y,x0-x:x1-x]*op
    if mask is not None: m=m*(1-mask[y0:y1,x0:x1])
    im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-m[...,None])+np.array(col,F)*m[...,None]
def glow(im,m,g,col):
    s=cv2.resize(m,(W//4,H//4),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(s,(0,0),9)+.9*cv2.GaussianBlur(s,(0,0),38);b=cv2.resize(b,(W,H))
    return im+(b*g)[...,None]*np.array(col,F)+(m*g*.55)[...,None]*np.array(col,F)
yy,xx=np.mgrid[0:H,0:W].astype(F);vig=1-.42*np.clip(((xx/W-.5)**2*1.1+(yy/H-.5)**2)*2.0,0,1)
# (nom, uzunlik kadr) ; t=5.0 dan
SEG=[('open',45),('led',15),('wheel',15),('grill',15),('side',45),('whip',30),('pipe',15),('tail',75),('end',60)]
T=[]
for n,l in SEG: T+= [(n,i,l) for i in range(l)]
def shot(n,i,l):
    p=i/(l-1);r=np.random.default_rng(i)
    if n=='open':
        idx=1+150*ease(p,2.6);im=np.mean([src('A',idx+k) for k in ((0,2,4,6) if p<.35 else (0,))],0);im=cam(im,540,960+20*p,1080-120*ss(p),1.5*ss(p))
    elif n=='led':
        im=src('A',10+i*1.6);im=cam(im,600-60*p,1010,560-70*p,-6+4*p)
        g=im.min(2);m=np.clip((g-.72)/.2,0,1);k=[1,.1,1.2,.2,1.3][i] if i<5 else 1.2*np.exp(-(i-5)*.12)+.3
        im=im*(.62+.38*min(1,k));im=glow(im,m,.75*k,(1,.96,.9))
    elif n=='wheel':
        im=cam(src('A',300+i*3),460+14*p,1075,500-50*p,5-5*p)
    elif n=='grill':
        im=cam(src('A',40+i*2.),250-20*p,1060,540-60*p,-4*p)
    elif n=='side':
        idx=165+190*ease(p,1.6);im=src('A',idx);ka=(idx-1)/3+1;k0=int(np.clip(ka,1,120));f=ka-k0
        m=sum(cv2.imread(f'm/{min(121,k0+j):03d}.png',0).astype(F)/255*w for j,w in((0,1-f),(1,f)));m=np.clip((m-.12)/.76,0,1)
        c=(540,960,1080-60*p,0);im=cam(im,*c);m=np.clip(cam(m,*c),0,1)
        a=txt('SPARK',435,AN,6);e=ease(min(1,i/9));x=(W-a.shape[1])/2+(1-e)*500-30*p
        lay=im*.86;put(lay,blur(a,(1-e)*220,0),x,365,.97*e,(1,1,1),m);mm=m[...,None];im=lay*(1-mm)+im*mm
        s=txt('CHEVROLET',44,IN,22);put(im,s,(W-s.shape[1])/2,1440,ss((i-10)/8));s=txt('YANGI KO\u2018RINISH',30,IN,12);put(im,s,(W-s.shape[1])/2,1510,.8*ss((i-15)/8))
    elif n=='whip':
        idx=1+130*ease(p,1.8);im=np.mean([src('B',idx+k) for k in ((0,2,4) if p<.3 else (0,))],0);im=cam(im,540+20*p,960,1080-90*p,-1.5*p)
    elif n=='pipe':
        im=cam(src('B',196+i*.9),410+10*p,1440,450-50*p,4-4*p)
    elif n in('tail','end'):
        idx=205+156*(ss(p)*.2+ease(p,2.4)*.8) if n=='tail' else 361
        im=src('B',idx);tt=(i if n=='tail' else i+75)/30
        z=0 if n=='tail' else p;im=cam(im,540-40*z,960-20*z,1080-90*z)
        b,g,rr=im[...,0],im[...,1],im[...,2];gl=[k for k in(2.0,2.5,3.0,3.5) if tt>=k];k=max([np.exp(-(tt-q)*3.2) for q in gl],default=0)
        if gl:
            m=np.clip((rr-1.9*np.maximum(g,b)-.03)/.18,0,1)*np.clip((rr-.1)/.2,0,1);m=cv2.GaussianBlur(m,(0,0),2);im=glow(im,m,.25+.75*k,(.12,.16,1.))
        if n=='end':
            d=ss(p/.3);im=im*(1-.5*d);e=ease(min(1,max(0,i-4)/10))
            if i>4:
                a=txt('SPARK',390,AN,4);put(im,blur(a,(1-e)*220,0),(W-a.shape[1])/2-(1-e)*400,480,e)
                s=txt('@miradillayevich',52,IN,4);put(im,s,(W-s.shape[1])/2,1180,ss((i-14)/8))
    return im
def one(j):
    n,i,l=T[j];im=shot(n,i,l)
    # qirqimdagi siltash
    if not(j<4):
        a=0 if n in('led','whip','grill','tail') else 1
        if i<4 and n!='end': q=[190,95,40,14][i];im=blur(cam(im,540,960,1080,0,*((q*.8,0) if a==0 else (0,q*.8))),q,a)
    if n!='end' and i>=l-2 and n!='tail': im=blur(im,[60,150][i-l+2],0)
    fl=np.exp(-i*.75) if n!='end' else 0
    im=im*(1+.75*fl)+.05*fl
    r=np.random.default_rng(j);k=9*np.exp(-i*.45) if n!='end' else 0
    if k>.6: im=cam(im,540,960,1058,0,*(r.uniform(-k,k,2)))
    im=np.clip(im,0,None);im=im*vig[...,None]
    im=1-np.exp(-im*1.0/(1-.0)) if False else np.where(im>.8,.8+.2*np.tanh((im-.8)/.2),im)
    im=np.clip(im+.05*np.sin((im-.5)*2*np.pi)*.55*1,0,1)
    im+=cv2.resize(r.normal(0,.012,(H//2,W//2)).astype(F),(W,H))[...,None]
    cv2.imwrite(f'{OUT}/{j:03d}.jpg',(np.clip(im,0,1)*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
OUT=sys.argv[1]
if __name__=='__main__':
    js=range(len(T)) if sys.argv[2]=='all' else map(int,sys.argv[2:])
    with Pool(4) as p: p.map(one,js,chunksize=4)
