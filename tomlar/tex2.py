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

from scipy.spatial import cKDTree
C=lambda *c:np.array(c)
def gray(x):return np.repeat(x[...,None],3,2)
# suvoq: ko'chgan joyidan g'isht ko'rinadi (3 m)
d,i,_,_=cells(26,11,gap=0);t=rng.random((400,3))[i%400];e=ss(.0012,.0042,d+n2*.0006)
peel=fbm(1.9,2,120,31)+.35*n2;pk=ss(1.18,1.27,peel);edge=np.exp(-((peel-1.18)/.10)**2)
r1=np.abs(fbm(1.55,2,160,33));r2=np.abs(fbm(1.5,3,200,34));zone=ss(.1,1.2,fbm(1.8,1,12,35));crack=np.maximum(ss(.030,.006,r1)*zone,ss(.022,.004,r2)*ss(.4,1.4,fbm(1.8,1,12,36)))*(1-pk)
pl=C(.83,.66,.46)*(1+.075*n1+.045*n2+.02*n3)[...,None];stn=ss(.3,2.0,fbm(1.9,1,16,37));pl=pl*(1-.34*stn[...,None]*C(.55,.8,1.05));pat=ss(.9,1.0,fbm(1.8,1,30,39));pl=pl*(1+.10*pat)[...,None]
br=(C(.60,.34,.21)*(.62+.6*t[...,:1])+C(.06,.05,.03)*t[...,1:2])*(1+.10*n2)[...,None];br=br*e[...,None]+C(.55,.45,.34)*(1-e)[...,None]*(.8+.06*n2)[...,None]
a=pl*(1-pk[...,None])+br*pk[...,None]*.92;a*=(1-.62*crack-.16*edge)[...,None]
h=(1-pk)*(1.0+n1*.05+n2*.045+n3*.02)+pk*(.35+.32*e*(.7+.3*t[...,2])+.05*n2)-crack*.45
sv(a**(1/1.15),'w_a.jpg');sv(nrm(nd.gaussian_filter(h,.7,mode='wrap'),5.5),'w_n.jpg');sv(gray(.86+.05*n2),'w_r.jpg')
# tosh yo'l (3 m), notekis plitalar
K=13;gx,gy=np.meshgrid(np.arange(K),np.arange(K));p=np.stack([(gx+.5+(gy%2)*.5+rng.uniform(-.3,.3,gx.shape))/K%1,(gy+.5+rng.uniform(-.27,.27,gx.shape))/K%1],-1).reshape(-1,2)
P=np.concatenate([p+C(a,b) for a in(-1,0,1) for b in(-1,0,1)]);dd,ii=cKDTree(P).query(np.dstack([wx+n1*.001,wy]).reshape(-1,2),k=2);A,B_=P[ii[:,0]],P[ii[:,1]];q=np.dstack([wx+n1*.001,wy]).reshape(-1,2)
bd=(((A+B_)/2-q)*(B_-A)).sum(1)/np.linalg.norm(B_-A,axis=1);bd=bd.reshape(N,N);id_=(ii[:,0]%len(p)).reshape(N,N);t=rng.random((len(p),3))[id_]
e=ss(.0015,.010,bd+n2*.0009);dome=ss(0,.035,bd);slope=(t[...,0]-.5)*(X*K%1-.5)*.12
al=(.62+.36*t[...,1]+.06*n1+.05*n2);a=C(.60,.50,.385)*al[...,None]*(1+C(.10,0,-.10)*(t[...,2:]-.5));dust=ss(-.2,1.6,n1+.3*n2);a=a*(1-.35*dust[...,None])+C(.60,.47,.32)*.35*dust[...,None];a=a*(.30+.70*e)[...,None]+C(.30,.23,.15)*(1-e)[...,None]*.5
sv(a**(1/1.1),'g_a.jpg');sv(nrm(nd.gaussian_filter(e*.55+dome*.35+n2*.035+slope,.9,mode='wrap'),7),'g_n.jpg');sv(gray(.42+.30*dust+.35*(1-e)+.05*n2+.12*(t[...,0]-.5)),'g_r.jpg')
# yog'och taxta (1 m, 5 taxta), tola Y bo'ylab
def grain(sd):
    r=np.random.default_rng(sd);RR=np.hypot(fx[None,:],fx[:,None]*9);x=np.fft.ifft2(np.fft.fft2(r.standard_normal((N,N)))*np.where(RR>2,1/np.maximum(RR,1)**1.15,0)).real;return x/x.std()
gr=grain(41);u=X*5;pi=np.floor(u).astype(int);fu=u-pi;t=rng.random((5,3))[pi];e=ss(0,.035,np.minimum(fu,1-fu)+n2*.004);g2=np.take_along_axis(gr,(np.arange(N)[:,None]+(t[...,0]*N).astype(int))%N,0)
a=C(.36,.215,.125)*(.72+.5*t[...,1]+.16*g2)[...,None]*(.25+.75*e)[...,None]*(1-.25*ss(.8,2,n1))[...,None]
sv(a**(1/1.1),'d_a.jpg');sv(nrm(e*.6+g2*.07,5),'d_n.jpg');sv(gray(.74+.07*g2),'d_r.jpg')
# gilam
u,v=X,Y;S=lambda k:(np.abs((u*k)%1-.5)+np.abs((v*k)%1-.5));a=np.ones((N,N,3))*C(.42,.05,.05);a=np.where((S(4)<.34)[...,None],C(.07,.11,.22),a);a=np.where((S(4)<.22)[...,None],C(.72,.50,.22),a);a=np.where((S(4)<.12)[...,None],C(.42,.05,.05),a);bx=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v));zz=np.abs(((u+v)*16)%1-.5)*2
a=np.where((bx<.11)[...,None],C(.07,.11,.22),a);a=np.where(((bx<.10)&(bx>.03)&(zz>.5))[...,None],C(.72,.50,.22),a);a=np.where((bx<.025)[...,None],C(.60,.50,.36),a);wv=.86+.10*np.sin(Y*N*np.pi/3)*np.sin(X*N*np.pi/3)+.06*n1
sv((a*wv[...,None])**(1/1.6),'r_a.jpg');sv(nrm(np.sin(Y*N*np.pi/4)*.05+n1*.05,3),'r_n.jpg');sv(gray(np.full((N,N),.95)),'r_r.jpg')
