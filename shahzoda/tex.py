import numpy as np
from PIL import Image
from scipy import ndimage as nd
N=1024;rng=np.random.default_rng(3)
Y,X=np.mgrid[0:N,0:N]/N
fx=np.fft.fftfreq(N)*N;R=np.hypot(*np.meshgrid(fx,fx));
def fbm(p=1.6,lo=2,hi=400,s=0):
    r=np.random.default_rng(s);F=np.fft.fft2(r.standard_normal((N,N)));A=np.where((R>=lo)&(R<=hi),1/np.maximum(R,1)**p,0);x=np.fft.ifft2(F*A).real;return x/x.std()
def nrm(h,k):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;n=np.dstack([-dx,dy,np.ones_like(h)]);n/=np.linalg.norm(n,axis=2,keepdims=True);return n*.5+.5
def sv(a,f):Image.fromarray((np.clip(a,0,1)*255).astype('u1')).save(f,quality=93)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
n1,n2,n3=fbm(1.7,2,60,1),fbm(1.2,8,500,2),fbm(1.0,30,500,4)
wx,wy=X+n1*.0016,Y+fbm(1.7,2,60,9)*.0016
def cells(rows,cols,off=.5,gap=.012):
    r=np.floor(wy*rows);u=(wx*cols+off*(r%2));c=np.floor(u);fu=u-c;fv=wy*rows-r
    d=np.minimum(np.minimum(fu,1-fu)/cols,np.minimum(fv,1-fv)/rows);idx=((r%rows)*cols+(c%cols)).astype(int);return d,idx,fu,fv
# g'isht devor (4 m x 4 m)
d,i,_,_=cells(8,4);t=rng.random((99,3))[i];e=ss(.002,.011,d+n2*.0012)
h=e*(.75+.25*t[...,0])+n2*.05+n1*.05-ss(1.1,2.2,n3+n1*.5)*.12
al=(.80+.20*t[...,1]+n1*.045+n2*.035)*(.52+.48*e);a=np.dstack([al*(1.0+.03*t[...,2]),al*(.97),al*(.90+.05*t[...,2])]);st=ss(.5,2.2,fbm(1.9,1,20,12));a*=1-.28*st[...,None]*np.array([.6,.85,1.1])
sv(a,'b_a.jpg');sv(nrm(nd.gaussian_filter(h,.8,mode='wrap'),9),'b_n.jpg');sv(np.repeat((.86+.08*n2*.3-.1*e*.4)[...,None],3,2),'b_r.jpg')
# marmar pol (4 m): katta plita + sakkiz qirrali yulduz
d,i,fu,fv=cells(2,2,0);t=rng.random((9,3))[i];x,y=np.abs(fu-.5),np.abs(fv-.5);e=ss(.0015,.006,d)
sq=np.maximum(x,y);di=(x+y)/np.sqrt(2);star=np.minimum(sq,di);oc=np.maximum(sq,di)
v=np.abs(fbm(1.9,2,90,21)+.4*n1);vein=np.exp(-v*9)
base=np.dstack([.90*np.ones_like(x),.86*np.ones_like(x),.79*np.ones_like(x)])*(1+.05*n1+.02*n2)[...,None]*(1-.25*vein[...,None])*(.88+.12*t[...,:1])
teal=np.array([.10,.36,.40]);gold=np.array([.72,.50,.20]);red=np.array([.48,.13,.10])
m=lambda b,c,k:b*(1-k[...,None])+c*(1+.08*n2[...,None])*k[...,None]
k=ss(.262,.257,star);base=m(base,gold,k);base=m(base,teal,ss(.243,.238,star));base=m(base,gold,ss(.142,.137,oc));base=m(base,red,ss(.128,.123,oc))
bd=ss(.405,.41,sq)*ss(.447,.442,sq);base=m(base,teal,bd)
a=base*(.45+.55*e)[...,None];line=np.exp(-((star-.25)/.006)**2)+bd*.0
h=e*(.9+.1*t[...,0])-.25*line+n2*.012-.15*ss(1.6,2.6,n3)
wear=ss(.2,1.6,n1);sv(a*(1-.12*wear[...,None]),'f_a.jpg');sv(nrm(nd.gaussian_filter(h,.8,mode='wrap'),5),'f_n.jpg');sv(np.repeat((.13+.32*wear+.5*(1-e)+.04*n2*.5)[...,None],3,2),'f_r.jpg')
# koshin (2 m)
c=6;fu,fv=(wx*0+X)*c%1-.5,Y*c%1-.5;x,y=np.abs(fu),np.abs(fv);sq=np.maximum(x,y);di=(x+y)/np.sqrt(2);star=np.minimum(sq,di);oc=np.maximum(sq,di)
xx,yy=.5-x,.5-y;sq2=np.maximum(xx,yy);di2=(xx+yy)/np.sqrt(2);st2=np.minimum(sq2,di2)
B=np.ones((N,N,3))*np.array([.05,.22,.42]);B=m(B,np.array([.88,.83,.70]),ss(.35,.34,star));B=m(B,np.array([.06,.45,.47]),ss(.318,.308,star));B=m(B,np.array([.80,.55,.18]),ss(.20,.19,oc));B=m(B,np.array([.05,.17,.38]),ss(.165,.155,oc));B=m(B,np.array([.88,.83,.70]),ss(.075,.065,star))
B=m(B,np.array([.80,.55,.18]),ss(.13,.12,st2));B=m(B,np.array([.06,.45,.47]),ss(.095,.085,st2))
g=np.minimum.reduce([np.abs(star-.345),np.abs(star-.312),np.abs(oc-.195),np.abs(oc-.16),np.abs(st2-.125)]);e=ss(.002,.010,g)
t=(.9+.1*np.sin(np.floor(X*c)*7+np.floor(Y*c)*13));chip=ss(1.9,2.3,n3+.6*n1)
B=B*(.55+.45*e)[...,None]*t[...,None]*(1+.05*n1)[...,None];B=B*(1-chip[...,None])+np.array([.62,.52,.40])*chip[...,None]
sv(B,'k_a.jpg');sv(nrm(nd.gaussian_filter(e*.6-chip*.5+n1*.03,.8,mode='wrap'),5),'k_n.jpg');sv(np.repeat((.16+.25*(1-e)+.6*chip+.05*np.abs(n1))[...,None],3,2),'k_r.jpg')
# suvoq/umumiy tosh
al=.86+.06*n1+.05*n2-.10*ss(1.2,2.4,n3);sv(np.dstack([al,al*.985,al*.95]),'s_a.jpg');sv(nrm(n2*.06+n1*.05-ss(1.2,2.4,n3)*.12,6),'s_n.jpg');sv(np.repeat((.8+.05*n2)[...,None],3,2),'s_r.jpg')
# osmon: 2048x1024 HDR (half float)
W,H=2048,1024;v,u=np.mgrid[0:H,0:W];phi=(u+.5)/W*2*np.pi-np.pi;th=(.5-(v+.5)/H)*np.pi
D=np.dstack([np.cos(th)*np.cos(phi),np.sin(th),np.cos(th)*np.sin(phi)]) # three equirect: u=atan(z,x)/2pi+.5
az,el=np.radians(24),np.radians(15);S=np.array([np.sin(az)*np.cos(el),np.sin(el),-np.cos(az)*np.cos(el)]);S/=np.linalg.norm(S)
mu=np.clip(D@S,-1,1);el=np.clip(D[...,1],-1,1);e0=np.clip(el,0,1)
mix=lambda a,b,k:np.array(a)*(1-k[...,None])+np.array(b)*k[...,None]
sky=mix([1.25,.62,.30],[.60,.36,.46],ss(0,.20,e0));k=ss(.10,.62,e0)[...,None];sky=sky*(1-k)+np.array([.10,.19,.42])*k
sky*=(.55+.6*(mu*.5+.5)**2)[...,None];sky+=np.array([1.5,.75,.30])*(np.clip(mu,0,1)**10)[...,None]*.9+np.array([4,2.4,1.1])*(np.clip(mu,0,1)**140)[...,None]
from numpy.fft import fft2,ifft2
def cf(sx,sy,p,s):
    r=np.random.default_rng(s);fy=np.fft.fftfreq(H)*H*sy;fxx=np.fft.fftfreq(W)*W*sx;RR=np.hypot(fy[:,None],fxx[None]);A=np.where((RR>2.5),1/np.maximum(RR,1)**p,0)*np.exp(-(RR/330)**2);x=ifft2(fft2(r.standard_normal((H,W)))*A).real;return x/x.std()
c1=cf(1,2.6,1.75,5);c2=cf(1,3.6,1.5,8);den=ss(.05,1.5,c1+.35*c2)*ss(.02,.14,e0)*(1-.55*ss(.5,.95,e0))
sh=np.roll(c1,-14,0)-c1;lit=ss(-.5,.7,sh+.2)
col=mix([.34,.20,.30],[1.55,.74,.42],lit*(.45+.55*(mu*.5+.5)))*(1+1.6*np.clip(mu,0,1)**14)[...,None]
sky=sky*(1-den[...,None]*.9)+col*den[...,None]*.9
sky+=np.array([60,38,20])*ss(.99955,.99975,mu)[...,None]
g=ss(0,-.05,el)[...,None];sky=sky*(1-g)+np.array([.42,.27,.20])*g
np.dstack([sky,np.ones((H,W))])[::-1].astype('<f2').tofile('sky.bin');sv((sky/(1+sky))**(1/2.2),'sky_p.jpg');print(S.tolist())
