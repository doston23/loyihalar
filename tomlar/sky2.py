import numpy as np
from scipy import ndimage as nd
from PIL import Image
s=open('tex2.py').read();exec(s[:s.index('from scipy.spatial')])
W,H=2048,1024;v,u=np.mgrid[0:H,0:W];phi=(u+.5)/W*2*np.pi-np.pi;th=(.5-(v+.5)/H)*np.pi
D=np.dstack([np.cos(th)*np.cos(phi),np.sin(th),np.cos(th)*np.sin(phi)])
az,el=np.radians(24),np.radians(13);S=np.array([np.sin(az)*np.cos(el),np.sin(el),-np.cos(az)*np.cos(el)])
mu=np.clip(D@S,-1,1);e0=np.clip(D[...,1],0,1)
mix=lambda a,b,k:np.array(a)*(1-k[...,None])+np.array(b)*k[...,None]
sky=mix([1.30,.66,.30],[.70,.42,.40],ss(0,.17,e0));k=ss(.08,.55,e0)[...,None];sky=sky*(1-k)+np.array([.12,.22,.40])*k
sky*=(.5+.65*(mu*.5+.5)**2)[...,None];sky+=np.array([1.6,.80,.30])*(mu.clip(0)**9)[...,None]*.9+np.array([5,2.8,1.2])*(mu.clip(0)**160)[...,None]
# bulut qatlami: tekislikka proyeksiya (cho'zilmaydi)
q=1/(e0+.16);cx,cz=D[...,0]*q,D[...,2]*q
A=fbm(1.75,3,300,61);B=fbm(1.55,6,400,62)
def smp(T,sc,ox,ax=1.):return nd.map_coordinates(T,[((cz*sc+ox)*N)%N,((cx*sc*ax+ox*.7)*N)%N],order=1,mode='grid-wrap')
def dn(o):return smp(A,.085,.2+o,.55)+.45*smp(B,.21,.5+o,.6)
c=dn(0);sh=dn(.012)-c;den=ss(.15,1.5,c)*ss(.015,.10,e0)*(1-.35*ss(.6,1,e0))
lit=ss(-.45,.55,-sh*1.4+.15);col=mix([.36,.24,.30],[1.75,.92,.50],lit*(.4+.6*(mu*.5+.5)))*(1+2.*mu.clip(0)**12)[...,None]
sky=sky*(1-den[...,None]*.88)+col*den[...,None]*.88
sky+=np.array([60,38,20])*ss(.99955,.99975,mu)[...,None]
g=ss(0,-.05,D[...,1])[...,None];sky=sky*(1-g)+np.array([.45,.29,.20])*g
np.dstack([sky,np.ones((H,W))])[::-1].astype('<f2').tofile('sky2.bin');Image.fromarray(((sky/(1+sky)).clip(0,1)**(1/2.2)*255).astype('u1')).resize((1024,512)).save('sky2.jpg')
