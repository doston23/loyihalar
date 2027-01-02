# post2.py KADRLAR TUNNEL CHIQISH [W] [faqat,kadrlar] : "Vaqtni boshqarish" pauzasi + 10 kadr + tunnel
import cv2,numpy as np,sys,os,glob
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1);F=np.float32;I,TU,O=sys.argv[1:4];W=int(sys.argv[4]) if len(sys.argv)>4 else 720;H=W*16//9;q_=W/720;os.makedirs(O,exist_ok=True)
NL=[('yomgir',22,1),('orqa',21,1),('old34',22,0),('fara',22,1),('kapot',20,0),('spark',22,0),('qiya',22,0),('chiroq',43,0),('yon',22,0),('truba',24,0)]   # oxirgisi: o'rtaga oraliq kadr (10.5)
KN=[]
for n_,m_,e_ in NL:KN+=[f'{n_}_{j:02d}' for j in range(11)]+([f'{n_}_10.5'] if e_ else [])+[f'{n_}_{j:02d}' for j in range(11,m_)]
SH=[m_+e_ for _,m_,e_ in NL]+[18];TB=len(KN);ST=np.cumsum([0]+SH);N=int(ST[-1]);TC=80;FZ=60   # referens musiqasi: pauza 7.97 s, birinchi zarb 8.63 s
yy,xx=np.mgrid[0:H,0:W].astype(F)
def oqi(p,w=W,h=H,fl=1):
    a=cv2.imread(p,fl);return (a if a.shape[1]==w else cv2.resize(a,(w,h),interpolation=3)).astype(F)/255
def kadr(i):
    if i>=TB:return oqi(f'{TU}/{223+i-TB:03d}.jpg')
    p=f'{I}/{KN[i]}.jpg'
    if not os.path.exists(p):   # faqat sinov uchun: eng yaqin kadr
        n_,j_=KN[i].split('_');Z=glob.glob(f'{I}/{n_}_*.jpg');p=min(Z,key=lambda z:abs(float(z[:-4].split('_')[-1])-float(j_)))
    return oqi(p)
def prog(u):return .5+.5*np.sign(u-.5)*(.22*abs(2*u-1)+.78*abs(2*u-1)**4)
def chiz(im,P,ku=1.15,da=.8):   # P: x,y,x2,y2,radius -> sindiruvchi tomchi yoki iz
    src=cv2.GaussianBlur(im,(0,0),1.2);out=im.copy()
    for x,y,x2,y2,rr in P:
        L=np.hypot(x2-x,y2-y);rr=float(np.clip(rr,1.1*q_,W*.03));m=int(rr+min(L,W*.3)+4);cx,cy=(x+x2)/2,(y+y2)/2;x0,x1,y0,y1=int(cx)-m,int(cx)+m,int(cy)-m,int(cy)+m
        if x1<=0 or y1<=0 or x0>=W or y0>=H:continue
        x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
        gy,gx=np.mgrid[y0:y1,x0:x1].astype(F);dx,dy=x2-x,y2-y;L2=dx*dx+dy*dy;s=np.clip(((gx-x)*dx+(gy-y)*dy)/L2,0,1) if L2>.01 else 0*gx
        ux,uy=(gx-x-s*dx)/rr,(gy-y-s*dy)/rr;d=np.sqrt(ux*ux+uy*uy);al=np.clip((1-d)*rr+.5,0,1)*min(1,(2*rr/(2*rr+L))**da*ku)
        ref=cv2.remap(src,np.clip(gx-ux*rr*7,0,W-1).astype(F),np.clip(gy-uy*rr*9,0,H-1).astype(F),1)
        c=ref*(1.08-.62*np.clip(d,0,1)**4)[...,None]+(.10+.85*np.exp(-((ux+.32)**2+(uy+.38)**2)*14)+.28*np.exp(-((ux-.25)**2+(uy-.55)**2)*9))[...,None]
        o=out[y0:y1,x0:x1];out[y0:y1,x0:x1]=o+(c-o)*al[...,None]
    return out
DD=[(.5,0,1.3),(-.45,.1,.9),(-.5,0,.9),(.35,.1,.8),(-.3,-.1,.9),(.1,0,.8),(.4,.1,.9),(.6,0,1.1),(-.6,0,.5),(.1,.1,1.5)]
def tomchi(im,k,t,n):
    r=np.random.default_rng(70+k);M=560;X=r.uniform(-1.9,1.9,M);Y=r.uniform(-3,3,M);Z=r.uniform(.7,5.5,M);R=r.uniform(.0072,.0150,M);D=DD[k];P=[]
    for j in np.argsort(-Z):
        v=[]
        for q in(prog(t),prog(min(1,t+.5/n))):
            z=Z[j]-D[2]*q
            if z<.3:break
            v+=[W*(.5+(X[j]-D[0]*q)/z*1.1),H*.5+W*(Y[j]+.3*q-D[1]*q)/z*1.1,W*R[j]/z*1.1]
        if len(v)==6:P.append((v[0],v[1],v[3],v[4],v[2]))
    return chiz(im,P)
def xira(im,L,ang):
    n=max(3,int(L*W))|1;K=np.zeros((n,n),F);cv2.line(K,(0,n//2),(n-1,n//2),1);K=cv2.warpAffine(K,cv2.getRotationMatrix2D((n//2,n//2),ang,1),(n,n));return cv2.filter2D(im,-1,K/K.sum(),borderType=cv2.BORDER_REFLECT_101)
def rang(im,s=1.):
    im=np.clip(im,0,1);l=im.mean(2,keepdims=True);im=l+(im-l)*1.22
    im=im+(.035*(1-l)**3)*np.array([1.3,.45,-.5],F)+(.03*l)*np.array([1.,.3,-.4],F);im=im*(1+s*np.array([.075,.005,-.10],F)*np.clip(l*1.5,0,1))
    q=np.clip((im[...,2:]-im[...,:2].max(2,keepdims=True))*3-.25,0,1);im=im*(1-q*np.array([.55,.60,.10],F))
    im=np.clip(im,0,1);return im+.11*s*np.sin((im-.5)*2*np.pi)*np.clip(im*(1-im)*4,0,1)
def oxir(im,i,vg=.34):
    hi=np.clip(im-.78,0,1);im=im+.5*cv2.GaussianBlur(hi,(0,0),W*.02);im=im*(1-vg*np.clip((((xx/W-.5)**2)*1.2+(yy/H-.5)**2)*1.9,0,1))[...,None]
    return im+np.random.default_rng(i).normal(0,.011,(H,W,1)).astype(F)
NIQ=None
def niqob():
    global NIQ
    if NIQ is None:
        p=I+'/niqob_00.png';a=oqi(p,fl=-1);al=a[...,3:];NIQ=(np.clip(rang(a[...,:3]/np.maximum(al,1e-3))*1.12,0,1),al[...,0])
    return NIQ
def es(u):u=np.clip(u,0,1);return 1-(1-u)**3
def sil(u):u=np.clip(u,0,1);return u*u*(3-2*u)
ANG=[20,90,0,-15,60,0,15,0,0,-10,0]
def mashina(i):
    k=int(np.searchsorted(ST,i,'right')-1);a=i-ST[k];b=ST[k+1]-1-i;im=kadr(i);r=np.random.default_rng(i)
    if k==10:   # tunnel
        im=rang(im*1.15,.6);im=oxir(im,i,.2);im=im+np.array([1.,.98,.95],F)*max(0,(a-13)/4)**1.5;return im
    im=tomchi(im,k,a/(SH[k]-1),SH[k]-1)
    if k in(2,3,7) and a<6:
        A=[.05,.042,.026,.014,.007,.003][a]*W;im=cv2.remap(im,(xx+A*.5*np.sin(yy/H*13+a)).astype(F),(yy+A*np.sin(xx/W*15+a*1.3)).astype(F),1,borderMode=cv2.BORDER_REFLECT_101)
    L=0;an=ANG[k]
    if b<2 and k not in(4,9):L=[.13,.05][b];an=ANG[k+1]
    if 0<k!=5 and a<3:L=max(L,[.12,.05,.02][a]);an=ANG[k]
    if L:im=xira(im,L,an)
    im=rang(im);l=np.clip(im,0,1).mean(2,keepdims=True)
    if k==0 and a==0:im=1-im
    if k in(3,4) and a<4:im=im*(1+1.3*np.exp(-a*.9))+.10*np.exp(-a*.9)
    if k==3 and 9<=a<=15:   # zarbga mos teskari kvadratlar
        s=int(.37*W)
        for cx,cy,fr in((.52,.44,9),(.20,.60,12)):
            if a>=fr:
                s1=int(s*(1 if fr==9 else .62));x0=int(cx*W-s1/2);y0=int(cy*H-s1/2);x0=max(0,x0);z=im[y0:y0+s1,x0:x0+s1];im[y0:y0+s1,x0:x0+s1]=(1-np.clip(z,0,1))*np.array([.90,.96,1.0],F)
    if k==4 and a>=5:       # keyingi mashina qirqimi pastdan ko'tariladi
        im=im*(1-.50*sil((a-5)/5));c,al=niqob();e=es((a-5)/9);sc=1+.55*(1-e);M=np.array([[sc,0,(1-sc)*W/2-.10*W*(1-e)],[0,sc,(1-sc)*H/2+.62*H*(1-e)]],F)
        c=cv2.warpAffine(c,M,(W,H),flags=1);al=cv2.warpAffine(al,M,(W,H),flags=1);g=max(1,int(3*q_));ch=cv2.dilate(al,np.ones((2*g+1,2*g+1)));w=max(0,(a-16)/3)*.85;im=im*(1-w)+w*np.array([.93,.91,.89],F)
        im=im*(1-ch[...,None])+ch[...,None]*.95;im=im*(1-al[...,None])+c*al[...,None]
    if k==5 and a<4:
        c,al=niqob();al=cv2.GaussianBlur(al,(0,0),2*q_)[...,None];w=[.72,.42,.2,.07][a];im=im*(al+(1-al)*(1-w))+(1-al)*w*np.array([.93,.91,.89],F)
    if k==6 and a<4:im=im*[.45,.6,.78,.92][a]+np.array([.10,.03,.09],F)*[1,.8,.5,.2][a]
    if k==7 and a<4:w=[.85,.7,.4,.15][a];im=im*(1-w)+w*(l*np.array([.08,.05,.72],F)+np.array([.01,.01,.10],F))
    im=oxir(im,i)
    if k==9 and b<4:im=im*[.03,.25,.6,.85][b]
    return im
def panel(im,f):
    s=es((f-36)/7)
    if s<=0:return im
    w,h=int(128*q_),int(590*q_);cx,cy=W//2,int(H*.50);S=3;h2=int(h*(.35+.65*s));x0,y0=cx-w//2,cy-h//2;x1,y1=x0+w,y0+h2
    m=Image.new('L',(W*S,H*S));ImageDraw.Draw(m).rounded_rectangle((x0*S,y0*S,x1*S,y1*S),w*S//2,fill=255);m=np.asarray(m.resize((W,H),Image.LANCZOS),F)/255*min(1,s*1.3)
    m=m.astype(F);e=cv2.GaussianBlur(m,(0,0),5*q_);gx=cv2.Sobel(e,5,1,0)*.25;gy=cv2.Sobel(e,5,0,1)*.25
    bl=cv2.GaussianBlur(im,(0,0),9*q_);bl=cv2.remap(bl,(xx-gx*260*q_).astype(F),(yy-gy*260*q_).astype(F),1,borderMode=2);im=im*(1-m[...,None])+(bl*.80+.13)*m[...,None]
    ed=np.clip(m-cv2.erode(m,np.ones((3,3)),iterations=max(1,round(1.6*q_))),0,1);im=im+(ed*(.28+.35*np.clip(-(gx+gy)*40,0,1)))[...,None]
    t=sil((f-52)/(FZ-52));ky=y0+w//2+(h-w)*t;st=1+.45*np.sin(np.pi*t);rk=.41*w
    ov=Image.new('RGBA',(W*S,H*S));d=ImageDraw.Draw(ov);A=int(255*sil((f-40)/5))
    fo=ImageFont.truetype('raq/pl.ttf',int(40*q_*S));d.text((cx*S,(y0-38*q_)*S),'Vaqtni boshqarish',font=fo,anchor='mm',fill=(255,255,255,A))
    def play(y,c,z):d.polygon([((cx-z*.42)*S,(y-z*.55)*S),((cx-z*.42)*S,(y+z*.55)*S),((cx+z*.58)*S,y*S)],fill=c)
    def pauza(y,c,z):
        for g in(-1,1):d.rounded_rectangle(((cx+g*z*.33-z*.15)*S,(y-z*.52)*S,(cx+g*z*.33+z*.15)*S,(y+z*.52)*S),2*S,fill=c)
    yt,yb=y0+w//2,y0+h-w//2;z=34*q_;play(yt,(255,255,255,A),z);pauza(yb,(255,255,255,A),z)
    d.rounded_rectangle(((cx-rk)*S,(ky-rk*st)*S,(cx+rk)*S,(ky+rk*st)*S),rk*S,fill=(255,255,255,A))
    if t<.3:play(ky,(250,190,0,A),z)
    if t>.7:pauza(ky,(20,120,255,A),z)
    o=np.asarray(ov.resize((W,H),Image.LANCZOS),F)/255;al=o[...,3:];im=im*(1-al)+o[...,2::-1]*al
    if f>=FZ:   # bosilganda tarqaladigan halqa
        u=(f-FZ)/9
        if u<1:dd=np.hypot(xx-cx,yy-ky);im=im+(np.exp(-((dd-(rk+230*q_*es(u)))/(7*q_))**2)*.5*(1-u))[...,None]
    return im
def vaqt(f):
    p=I+'/vaqt_00.jpg';b=oqi(p,W*5//4,H*5//4);r=np.random.default_rng(4);ox=oy=an=0
    for A,fr,ph in((5,.021,1),(3,.053,2),(1.6,.11,4)):ox+=A*np.sin(6.283*fr*f+ph);oy+=A*.9*np.sin(6.283*fr*1.13*f+ph*2);an+=.09*A*np.sin(6.283*fr*.8*f+ph*3)
    en=(1-es(f/9));ox+=-150*en;oy+=90*en;an+=-5*en;z=1+.02*f/TC+.55*max(0,(f-69)/10)**2.4
    M=cv2.getRotationMatrix2D((W*.625,H*.625),an,z);M[:,2]+=(-W*.125+ox*q_,-H*.125+oy*q_);im=cv2.warpAffine(b,M.astype(F),(W,H),flags=1,borderMode=cv2.BORDER_REFLECT_101)
    if f<8:im=xira(im,.09*(1-f/8)**1.5+.002,-30)
    im=rang(im,.75)
    # yomg'ir: yog'adi, FZ da tez sekinlashib tomchiga aylanadi
    M_=760;X=r.uniform(-1.7,1.7,M_);Y=r.uniform(0,1,M_);Z=r.uniform(.8,5,M_);R=r.uniform(.0095,.0185,M_);V=lambda g:np.where(g<FZ,1.,np.exp(-(g-FZ)*1.15));T=sum(V(g) for g in range(f)) if f else 0;v=float(V(f));P=[]
    for j in np.argsort(-Z):
        sp=.62;span=3.8;yv=((Y[j]*span+sp*T)%span)-span/2;x=W*(.5+X[j]/Z[j]*1.1)+ox*q_*.5;y=H*.5+W*yv/Z[j]*1.1+oy*q_*.5;L=W*sp*v*.42/Z[j]*1.1;zz=1+.9*max(0,(f-69)/10)**2;x=W/2+(x-W/2)*zz;y=H/2+(y-H/2)*zz
        P.append((x,y-L,x+L*.04,y,W*R[j]/Z[j]*1.1*zz*(.26+.74*(1-v))))
    im=chiz(im,P,1.15+.9*v,.8-.35*v);im=panel(im,f)
    if f>68:im=im*(1-.62*sil((f-68)/9))
    im=oxir(im,1000+f,.28)
    return xira(im,.10,70) if f==TC-1 else im
def one(n):
    im=vaqt(n) if n<TC else mashina(n-TC);cv2.imwrite(f'{O}/{n:03d}.png',(np.clip(im,0,1)*255).astype('u1'))
if __name__=='__main__':
    L=range(TC+N) if len(sys.argv)<6 else [int(v) for v in sys.argv[5].split(',')]
    with Pool(int(os.environ.get('NP','4'))) as p:p.map(one,L,chunksize=2)
