import OpenEXR,numpy as np,sys,math
from PIL import Image
f,o,cam=sys.argv[1:4];cam=[float(x) for x in cam.split(',')];EX=float(sys.argv[4]) if len(sys.argv)>4 else 1;AZ=float(sys.argv[5]) if len(sys.argv)>5 else 283
F=OpenEXR.File(f);C={}
for part in F.parts:
    for n,c in part.channels.items():C[n]=np.array(c.pixels,dtype=np.float32)
g=lambda s:next(C[n] for n in C if s in n)
a=g('ombined');a=a[...,:3];z=g('epth');z=z[...,0] if z.ndim==3 else z
H,W=z.shape;p=np.array(cam[:3]);l=np.array(cam[3:6]);fw=l-p;fw/=np.linalg.norm(fw);r=np.cross(fw,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,fw);t=math.tan(math.radians(cam[6]/2));Y,X=np.mgrid[0:H,0:W];X=((X+.5)/W*2-1)*t*W/H;Y=(1-(Y+.5)/H*2)*t
d=fw+X[...,None]*r+Y[...,None]*u;ln=np.linalg.norm(d,axis=-1);d/=ln[...,None];dist=np.minimum(z*ln,2e5);sky=z>1e6 if (z>1e6).any() else z>2.9e5
# havo: Rayleigh + chang
y0=p[1];hy=np.where(sky,0,y0+d[...,1]*dist);Hs=900.;dy=hy-y0;k=np.where(abs(dy)>1,(np.exp(-np.maximum(y0,0)/Hs)-np.exp(-np.maximum(hy,0)/Hs))*Hs/np.where(abs(dy)>1,dy,1),np.exp(-y0/Hs))
b=np.array([1/60000.,1/42000.,1/25000.])[None,None]*1.0;m=1/52000.
sd=np.array([math.sin(math.radians(AZ)),.24,-math.cos(math.radians(AZ))]);mu=(d*(sd/np.linalg.norm(sd))).sum(-1)[...,None]
S=a[sky] if sky.any() else np.array([[.3,.35,.45]])
hy_=d[...,1][sky] if sky.any() else np.array([0.]);hor=S[hy_<np.percentile(hy_,12)].mean(0) if len(S)>50 else np.array([.42,.40,.42]);print('ufq',hor)
T=np.exp(-dist[...,None]*(b*.8+m*k[...,None]));air=hor*(.80+.25*np.clip(mu,0,1)**4);out=np.where(sky[...,None],a,a*T+air*(1-T))
hr=int(np.clip((1-(-fw[1]/max(u[1],1e-6))/t)/2*H,0,H-1)) # ufq: tog' va yer orasidagi tirqishni to'ldirish
if 20<hr<H-20:
    y1=hr-int(.012*H);y2=hr+int(.012*H);top=np.cumsum(~sky,0)>0;gap=sky&top;gap[:y1]=0;gap[y2:]=0;q=gap.copy()
    for k_ in range(1,4):q[k_:]|=gap[:-k_];q[:-k_]|=gap[k_:]
    for xx in np.where(q.any(0))[0]:
        r_=np.where(q[:,xx])[0];g_=np.where(~q[:,xx])[0];g_=g_[(g_>r_[0]-9)&(g_<r_[-1]+9)]
        for c_ in range(3):out[r_,xx,c_]=np.interp(r_,g_,out[g_,xx,c_])
    print('ufq qatori',hr,'tuzatildi',int(gap.sum()))
def blur(x,s):
    n=max(1,int(s*3));q=np.exp(-.5*(np.arange(-n,n+1)/s)**2);q/=q.sum()
    P=np.pad(x,((n,n),(0,0),(0,0)),'edge');x=sum(q[i]*P[i:i+x.shape[0]] for i in range(2*n+1));P=np.pad(x,((0,0),(n,n),(0,0)),'edge');return sum(q[i]*P[:,i:i+x.shape[1]] for i in range(2*n+1))
s=W/1080;out=out*EX*np.array([1.09,1.0,.90]);out=out*.955+blur(out,3*s)*.02+blur(out,24*s)*.025
# plyonka egri chizig'i (AgX ga yaqin)
M=np.array([[.842479,.0784336,.0792237],[.0423282,.878469,.0791661],[.0423757,.0784336,.879143]]);Mi=np.linalg.inv(M);x=np.clip(out,1e-10,None)@M.T;x=np.clip((np.log2(np.maximum(x,1e-10))+12.47393)/16.5,0,1);x=15.5*x**6-40.14*x**5+31.96*x**4-6.868*x**3+.4298*x**2+.1191*x-.00232;lu=(x*[.2126,.7152,.0722]).sum(-1,keepdims=True);x=np.clip(x,0,1)**1.24;lu=(x*[.2126,.7152,.0722]).sum(-1,keepdims=True);x=lu+(x-lu)*1.38;x=x@Mi.T
rr=((np.mgrid[0:H,0:W][1]/W-.5)**2+(np.mgrid[0:H,0:W][0]/H-.5)**2)[...,None];x=x*(1-.28*rr);sh=x-blur(np.clip(x,0,1),1.1*s);x=x+.45*sh;x+=np.random.default_rng(1).normal(0,.009,(H,W,1))
Image.fromarray((np.clip(x,0,1)*255+.5).astype('u1')).save(o,quality=95);print(a.shape,np.percentile(a,[5,50,95]).round(3))
