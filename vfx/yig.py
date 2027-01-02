# Kompozitsiya: qatlamlarni wipe o'tishlari, parallaks-naezd va rang bilan yig'adi.
#   python yig.py LAY CHIQISH [--kadr 10,200] [--qism i/n]      python yig.py LAY - --reja   (voqealar ro'yxati)
import sys,os,json,math,glob,functools; import numpy as np,cv2,OpenEXR
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
LAY,OUT=sys.argv[1:3]; W,H=1920,1080; FPS=25
def ch(p):
    c={}
    for q in OpenEXR.File(p).parts: c.update(q.channels)
    return c
def fit(a): # kattalashtirish log fazoda: yorqin chiroqlar atrofida qora halqa chiqmaydi
    if a.shape[1]==W: return a
    if a.shape[1]>W: return cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA)
    return np.maximum(np.expm1(cv2.resize(np.log1p(np.maximum(a,0)*8),(W,H),interpolation=cv2.INTER_CUBIC))/8,0)
@functools.lru_cache(None)
def L(n,part='c'):
    c=ch(f'{LAY}/{n}.exr'); ks=list(c)
    k=next((x for x in ks if ('Combined' in x if part!='alb' else 'Diffuse Color' in x or 'DiffCol' in x)),ks[0]); a=np.nan_to_num(c[k].pixels.astype(np.float32))
    return fit(np.maximum(a,0))[:,::-1].copy()   # ko'zgu: poyezd o'ng tomonlama harakatda yurishi uchun
def rgb(n,part='c'): return L(n,part)[...,:3]
def alpha(n): a=L(n); return a[...,3:4].clip(0,1) if a.shape[2]==4 else np.ones_like(a[...,:1])
sm=lambda t:(lambda u:u*u*(3-2*u))(max(0.,min(1.,t)))
eo=lambda t:1-(1-max(0.,min(1.,t)))**3
def gam(x): return np.where(x<=.0031308,12.92*x,1.055*np.maximum(x,1e-8)**(1/2.4)-.055)
def flat(x,e=1.): # kameradan chiqqan "log" ko'rinish: past kontrast, sutrang
    x=x*e; g=x.mean(-1,keepdims=True); x=g+(x-g)*.72; y=np.log2(1+x*9)/np.log2(1+9*7); return (.055+.80*y**.86).clip(0,1)
def aces(x): return (x*(2.51*x+.03)/(x*(2.43*x+.59)+.14)).clip(0,1)
def bloom(x,k=.10,th=1.1):
    b=np.maximum(x-th,0); b=np.minimum(b,14); o=0
    s=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA)
    for sg,w in ((2,.5),(7,.3),(22,.2)): o=o+w*cv2.GaussianBlur(s,(0,0),sg)
    st=cv2.GaussianBlur(s,(0,0),sigmaX=40,sigmaY=1.1)*np.array([.5,.8,1.2],np.float32) # anamorf chiziq
    return x+k*cv2.resize(o,(W,H))*3+k*.55*cv2.resize(st,(W,H))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); R2=((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2
def grade(x,e=1.,warm=1.):
    x=bloom(x*e); x=x*np.array([1.0*warm,.99,.99/warm],np.float32); y=gam(aces(x*.62)).astype(np.float32); l=y.mean(-1,keepdims=True)
    y=y+(1-l)**2*np.array([-.018,.006,.026],np.float32)+l**2*np.array([.022,.004,-.03],np.float32); y=l+(y-l)*1.02
    y=y*y*(3-2*y)*.38+y*.62; return (y*(1-.20*R2[...,None]**1.3*.5)).clip(0,1).astype(np.float32)
def osmon():
    rs=np.random.RandomState(5); n=0
    for o in range(6): k=2**o; n=n+cv2.resize(rs.rand(3*k+2,6*k+2).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)/k**.9
    n=(n-n.min())/(n.max()-n.min()); v=yy/H; c=np.array([.20,.34,.62],np.float32)*(1-v)[...,None]+np.array([1.5,.86,.46],np.float32)*v[...,None]
    m=((n-.42)*3.2).clip(0,1)[...,None]; return (c*(1-m*.75)+m*.75*np.array([1.7,1.15,.85],np.float32)).astype(np.float32)
SKY=osmon()
RED=np.array([.78,.10,.10],np.float32)
# --- naezd (parallaks) ---
CFG={'A':(.34,4.9),'B':(1.25,18.),'C':(.36,9.)}
# kamera: balandlik, fokus(px), ufq qatori, fon chuqurligi. Chuqurlik faqat qatorga bog'liq (pol tekisligi) - yuzlar hech qachon buzilmaydi
KAM={'A':(1.56,1600,570,16.),'B':(3.7,1120,499,20.),'C':(2.35,1280,453,11.)}
def zmap(s,d):
    h,f,hor,far=KAM[s]; zf=h*f/np.maximum(np.arange(H,dtype=np.float32)-hor,1e-3); z=(zf**-4+far**-4)**-.25   # yumshoq min
    y=np.arange(H,dtype=np.float32); my=y.copy()
    for _ in range(12): q=np.interp(my,y,z); my=H/2+(y-H/2)*(q-d)/q
    q=np.interp(my,y,z); k=((q-d)/q)[:,None]; return (W/2+(xx-W/2)*k).astype(np.float32),np.repeat(my[:,None],W,1).astype(np.float32)
def zoomc(im,f):
    M=np.float32([[f,0,W/2*(1-f)],[0,f,H/2*(1-f)]]); return cv2.warpAffine(im,M,(W,H),flags=1,borderMode=cv2.BORDER_REPLICATE)
# --- holatlar: nom -> (kadrga bog'liq bo'lmagan rasm, geometriya turi) ---
GW={'A':(1,.85,.9),'B':(.95,.8,1.3),'C':(1,1,1)}; HZ={'A':.38,'B':.52,'C':.62}; EX={'A':.80,'B':.74,'C':.74}
def skyin(x,al,k=1.): return x+(1-al)*SKY*1.5*k
def lit(s,parts=(1,1,1),sky=True,haze=0):
    o=0
    for n,w,p in zip(('gumbaz','yolak','poyezd'),GW[s],parts):
        if p: o=o+rgb(f'{s}_{n}')*w*p
    if sky: o=skyin(o,alpha(f'{s}_gumbaz'))
    if haze: o=o+cv2.GaussianBlur(rgb(f'{s}_hajm'),(0,0),3)*HZ[s]*haze
    return o
FS=1.5
def dof(x,s,foc,k,mx=9,z=None):
    z=L(f'{s}_z')[...,0].copy() if z is None else z; z[z<.3]=150; c=(np.abs(z-foc)/z*k).clip(0,mx); c=cv2.GaussianBlur(c,(0,0),1.5); o=x; 
    for r in (1.5,3,6,9):
        if r>mx: break
        b=cv2.GaussianBlur(x,(0,0),r); a=((c-r*.5)/(r*.5)).clip(0,1)[...,None]; o=o*(1-a)+b*a
    return o
@functools.lru_cache(None)
def P(s,k):
    """tayyor (display) rasm"""
    e=EX[s]; A=lambda x:x.astype(np.float32).clip(0,1)
    if k=='plate': return A(flat(rgb(f'{s}_plate'),2.6))
    if k=='roto': p=P(s,'plate'); m=live(s); return A(p*(1-.72*m)+RED*.72*m+m*(p-.3)*.25)
    if k=='clay': return A(gam(aces(rgb(f'{s}_clay')*(.34 if s=='B' else .40))))
    if k=='bgclay': return A(gam(aces(rgb(f'{s}_bgclay')*.40)))
    if k=='bgalb': return A(gam(rgb(f'{s}_bghamma','alb'))*.92)
    if k=='alb': return A(gam(rgb(f'{s}_hamma','alb') if s=='A' else rgb(f'{s}_yolak','alb'))*.92)
    if k=='bglit': return A(flat(skyin(rgb(f'{s}_bghamma'),alpha(f'{s}_bghamma')),FS))
    if k in('ao','id','normal','bgid'): return A(gam(rgb(f'{s}_{k}'))*(.95 if k=='ao' else .9))
    if k=='g1': return A(gam(aces(lit(s,(1,0,0),0)*e*.62)))
    if k=='g2': return A(gam(aces(lit(s,(0,1,0),0)*e*.62)))
    if k=='g3': return A(gam(aces(lit(s,(0,0,1),0)*e*.95)))
    if k=='sumns': return A(flat(lit(s,sky=False),FS))
    if k=='sum': return A(flat(lit(s),FS))
    if k=='haze': return A(flat(lit(s,haze=1),FS))
    if k=='final':
        x=lit(s,haze=1)
        if s=='A': m=live(s); x=x*(1+m*np.array([.12,.34,.52],np.float32))   # qahramonlar: yumshoq to'ldiruvchi nur, teri rangi neytral
        x=dof(x,s,*{'A':(5.0,3.4),'B':(17,1.6),'C':(9.5,2.6)}[s]); return A(grade(x,e))
    raise KeyError(k)
def live(s): return cv2.GaussianBlur((L(f'{s}_live')[...,:1]*1.0).clip(0,1),(0,0),.8)[...,None]
BGK={'clay':'bgclay','alb':'bgalb','lit':'bglit','id':'id'}
def frame_state(s,k,d):
    """holat rasmi, d metr oldinga yurilgan"""
    zf=CFG[s][1]; f=zf/(zf-d)
    if k in('plate','roto'): return zoomc(P(s,k),f)
    if k=='black' or k.startswith('live_'):
        m=zoomc(live(s),f)[...,None]; p=zoomc(P(s,'plate'),f)
        b=0 if k=='black' else cv2.remap(P(s,BGK[k[5:]]),*zmap(s,d),1,borderMode=cv2.BORDER_REPLICATE)
        g=p.copy(); g[...,1]=np.minimum(g[...,1],np.maximum(g[...,0],g[...,2])*1.02); return (g*m+b*(1-m)).astype(np.float32)
    if k in('tiles','tilesk'): return tiles(k)
    if s=='A' and k in('sum','haze','final') and d>0:
        m=zoomc(live(s),f)[...,None]; return zoomc(P(s,k),f)*m+cv2.remap(toza(k),*zmap(s,d),1,borderMode=cv2.BORDER_REPLICATE)*(1-m)
    return cv2.remap(P(s,k),*zmap(s,d),1,borderMode=cv2.BORDER_REPLICATE)
@functools.lru_cache(None)
def toza(k):
    """A kadri qahramonlarsiz: ularning o'rni toza fon renderi bilan yopiladi"""
    m=cv2.dilate((live('A')[...,0]>.02).astype(np.float32),np.ones((9,9))); m=cv2.GaussianBlur(m,(0,0),2.5)[...,None].clip(0,1)
    hz=0 if k=='sum' else cv2.GaussianBlur(rgb('A_hajm'),(0,0),3)*HZ['A']
    b=skyin(rgb('A_bghamma')*np.array([1,.96,.93],np.float32),alpha('A_bghamma'))+hz
    t=grade(dof(b,'A',5.0,3.4,z=toza_z()),EX['A']) if k=='final' else flat(b,FS)
    return (P('A',k)*(1-m)+t.astype(np.float32).clip(0,1)*m).astype(np.float32)
def toza_z():
    z=L('A_z')[...,0].copy(); z[z<.3]=150; m=(cv2.dilate((live('A')[...,0]>.02).astype(np.uint8),np.ones((9,9)))>0); z[m]=15; return z
@functools.lru_cache(None)
def tiles(k):
    o=np.zeros((H,W,3),np.float32)
    for i in range(8):
        a=OpenEXR.File(f'{LAY}/tile{i}.exr').channels(); a=np.maximum(list(a.values())[0].pixels.astype(np.float32)[...,:3],0); a=flat(a,1.15); a=cv2.resize(a[:, :],(W//4,W//4*9//16))
        a=cv2.resize(a,(int(W/4*2),int(H/4*2))); x0=(a.shape[1]-W//4)//2; a=a[:,x0:x0+W//4]
        if k=='tilesk':
            g=(a[...,1]-np.maximum(a[...,0],a[...,2])); m=(1-(g-.015)*40).clip(0,1); fl=np.arange(a.shape[0])/a.shape[0]; m=m*(((.955-fl)*60).clip(0,1))[:,None]; m=m*(abs(a-np.array([.33,.33,.31])).sum(-1)>-1); a=a*m[...,None]
        y,x=divmod(i,4); o[y*H//2:(y+1)*H//2,x*W//4:(x+1)*W//4]=a
    return o.clip(0,1)
def seq(s,f):
    n=sorted(glob.glob(f'{LAY}/{s}anim/*.exr')); a=OpenEXR.File(n[min(f,len(n)-1)]).channels(); return fit(np.maximum(np.nan_to_num(list(a.values())[0].pixels.astype(np.float32)),0))[:,::-1].copy()
# --- montaj rejasi: (holat, davomiylik[kadr], yozuv) ; '<' '>' wipe yo'nalishi navbatma-navbat ---
PLAN=[
 ('A','anim',[('plate',62,'Syomka: yashil fon'),('roto',20,'Rotoskopiya'),('black',16,'Keying: fon olib tashlandi'),('live_clay',22,'3D model'),('live_id',14,'Obyekt ID'),('live_alb',16,'Teksturalar'),('live_lit',24,'Yorug\u2018lik va render'),('sum',20,'Yorug\u2018likni moslash'),('haze',16,'Havo va tuman'),('final',58,'Yakuniy rang')]),
 ('B','anim',[('clay',138,'Sahnani yig\u2018ish'),('ao',12,'Ambient occlusion'),('normal',12,'Normal'),('id',12,'Obyekt ID'),('alb',16,'Teksturalar'),('g1',15,'Yorug\u2018lik: qandillar'),('g2',15,'Yorug\u2018lik: yo\u2018laklar'),('g3',17,'Yorug\u2018lik: poyezd'),('sumns',18,'Yorug\u2018liklar yig\u2018indisi'),('roto2',26,'Syomka: aktyorlar'),('sumns',14,'Kompoziting'),('sum!',34,'Osmon'),('haze',20,'Havo va tuman'),('final',62,'Yakuniy rang')]),
 ('C',None,[('plate',26,'Syomka: yashil fon'),('roto',16,'Rotoskopiya'),('black',13,'Keying'),('live_clay',18,'3D model'),('normal',12,'Normal'),('id',12,'Obyekt ID'),('tiles',24,'Olomon: alohida syomka'),('tilesk',14,'Keying'),('alb',16,'Teksturalar'),('g1',12,'Yorug\u2018lik: qandillar'),('g2',12,'Yorug\u2018lik: yo\u2018laklar'),('g3',14,'Yorug\u2018lik: poyezd'),('haze',18,'Kompoziting'),('final',40,'Yakuniy rang')]),
 ('C','anim',[('keldi',125,'')]),
]
WD=9
EV=[];t=0;SH=[]
for s,an,st in PLAN:
    a=t; lst=[]
    for k,n,lab in st: lst.append((k,t,t+n,lab)); EV.append((t,s,k)); t+=n
    SH.append((s,an,a,t,lst))
NF=t
FN=next((p for p in ('/usr/share/fonts/opentype/inter/Inter-Medium.otf',) if os.path.exists(p)),None) or os.popen("fc-match -f '%{file}' 'Inter,Montserrat,DejaVu Sans'").read()
@functools.lru_cache(None)
def label(txt):
    im=Image.new('L',(W,60),0); ImageDraw.Draw(im).text((48,10),txt,font=ImageFont.truetype(FN,25),fill=255); return np.asarray(im,np.float32)[...,None]/255
def state(s,an,k,f,a,b):
    """f - shot ichidagi kadr"""
    A0={'A':46,'B':128}.get(s,0) if an else 0
    if k=='keldi':
        x=seq('C',f); al=x[...,3:4].clip(0,1); h=sm((f-44)/14); x=skyin(x[...,:3],al)
        d=CFG['C'][0]*1.0*sm((f-58)/90) if f>58 else 0
        if f<60: hz=cv2.GaussianBlur(rgb('C_hajm'),(0,0),3)*HZ['C']*(.25+.75*h); return grade(x+hz,EX['C'])
        m=sm((f-60)/14); z=cv2.remap(P('C','final'),*zmap('C',d),1,borderMode=cv2.BORDER_REPLICATE)
        if m<1: z=z*m+(1-m)*cv2.remap(grade(x+cv2.GaussianBlur(rgb('C_hajm'),(0,0),3)*HZ['C'],EX['C']),*zmap('C',d),1,borderMode=cv2.BORDER_REPLICATE)
        return z
    if an and f<A0 and k in('plate','clay'):
        x=seq(s,f)[...,:3]; return flat(x,2.6).astype(np.float32) if s=='A' else gam(aces(x*.34)).clip(0,1).astype(np.float32)
    N=b-a; d=CFG[s][0]*sm((f-A0)/(N-A0)*.92) if f>A0 else 0
    if k=='roto2': return frame_state(s,'roto',d)
    if k!='sum!': return frame_state(s,k,d)
    return None
CARDS=[(.0,.02,.62,.60,0),(.52,.10,.50,.52,3),(.16,.34,.34,.40,6),(.38,.24,.26,.30,9)]
def kadr(F):
    s,an,a,b,st=next(x for x in SH if x[2]<=F<x[3]); i=next(i for i,x in enumerate(st) if x[1]<=F<x[2]); k,t0,t1,lab=st[i]; f=F-a
    if k=='sum!':
        u=F-t0; base=state(s,an,'sumns',f,a,b); tgt=state(s,an,'sum',f,a,b); o=base.copy(); sk=flat(SKY,1.3)
        if u>=20: o=tgt*sm((u-20)/6)+base*(1-sm((u-20)/6))
        # osmon kartalari o'ngdan uchib kelib, portalga kichrayib kiradi
        pz=np.array([.567,.445,.048,.05])
        for q,(x,y,w,h,dl) in enumerate(CARDS):
            e=eo((u-dl*.6)/9); g=sm((u-13-q)/8); r=np.array([x+(1-e)*1.1,y,w,h])*(1-g)+pz*g
            if e<=0 or g>=1: continue
            X0,Y0,X1,Y1=[int(v) for v in (r[0]*W,r[1]*H,(r[0]+r[2])*W,(r[1]+r[3])*H)]; X0c,Y0c,X1c,Y1c=max(X0,0),max(Y0,0),min(X1,W),min(Y1,H)
            if X1c-X0c<2 or Y1c-Y0c<2: continue
            c=cv2.resize(sk[:, q*120:W-360+q*120],(max(2,X1-X0),max(2,Y1-Y0)),interpolation=cv2.INTER_AREA)[Y0c-Y0:Y1c-Y0,X0c-X0:X1c-X0]; o[Y0c:Y1c,X0c:X1c]=c*.97+o[Y0c:Y1c,X0c:X1c]*.03
    else: o=state(s,an,k,f,a,b)
    if i and F-t0<WD and k!='sum!':
        pk=st[i-1][0]; pk='sum' if pk=='sum!' else pk; p=state(s,an,pk,f,a,b); e=sm((F-t0+1)/(WD+1)); x=int(e*W); lr=i%2
        o=o.copy(); 
        if lr: o[:,x:]=p[:,x:]; ex=x
        else: o[:,:W-x]=p[:,:W-x]; ex=W-x
        o[:,max(0,ex-1):ex+1]=np.minimum(1,o[:,max(0,ex-1):ex+1]*.4+.55)
    rs=np.random.RandomState(F); gr=cv2.GaussianBlur(rs.randn(H,W).astype(np.float32),(0,0),.7); o=o+gr[...,None]*.014*(1-np.abs(o.mean(-1,keepdims=True)*2-1)*.6)
    # kino kashetka (2.39:1): yakuniy rang bilan birga yopiladi
    if k in('final','keldi'):
        h=int((H-W/2.39)/2*(1 if k=='keldi' else sm((F-t0-4)/16))); o=o.copy()
        if h: o[:h]=0; o[H-h:]=0
    if lab: la=min(1,(F-t0+1)/5); m=label(lab)*.88*la; y=H-76; o[y:y+60]=o[y:y+60]*(1-cv2.GaussianBlur(label(lab),(0,0),5)[...,None]*.5)*(1-m)+m
    fade=min(1,(F+1)/8) if F<8 else 1
    if F>NF-16: fade=max(0,(NF-F)/16)
    return ((o*fade).clip(0,1)*255+.5).astype(np.uint8)[...,::-1]
if __name__=='__main__':
    if '--reja' in sys.argv: print(json.dumps({'fps':FPS,'kadr':NF,'voqea':EV,'shot':[(s,a,b) for s,_,a,b,_ in SH]})); sys.exit()
    os.makedirs(OUT,exist_ok=True)
    if '--kadr' in sys.argv: fr=[int(v) for v in sys.argv[sys.argv.index('--kadr')+1].split(',')]
    else: i,n=map(int,sys.argv[sys.argv.index('--qism')+1].split('/')); fr=range(NF*i//n,NF*(i+1)//n)
    for F in fr:
        p=f'{OUT}/{F:05d}.jpg'
        if os.path.exists(p) and '--qism' in sys.argv: continue
        cv2.imwrite(p,kadr(F),[1,96])
