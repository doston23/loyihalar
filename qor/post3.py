import sys;sys.path.insert(0,'/tmp/claude-0/s/154332433481/scratchpad/qor/pyl')
import OpenEXR,numpy as np,cv2
f,o=sys.argv[1:3];KH=int(sys.argv[4]);FOG=int(sys.argv[5]);GREY=KH<3;import re;FR=int(sys.argv[3]);C={}
for p in OpenEXR.File(f).parts:
    for n,c in p.channels.items():C[n]=np.array(c.pixels,dtype='f4')
def silliq(k,a,R=3,e=2e-3):  # shovqinli chuqurlikni rang chegaralariga tayanib tozalash
    G=np.clip(a.mean(-1),0,4);G=(G/(1+G)).astype('f4');k=cv2.medianBlur(k,5);B=lambda x:cv2.GaussianBlur(x,(0,0),R)
    m,q=B(G),B(k);A=(B(G*k)-m*q)/(B(G*G)-m*m+e);return np.clip(B(A)*G+B(q-A*m),0,1)
g=lambda s:next(C[n] for n in C if s in n)
a=g('ombined')[...,:3];z=7+133*g('ist');z=z[...,0] if z.ndim==3 else z;H,W=z.shape
if GREY:a=a*1.0
else:
    z=np.minimum(z,140);k=1-np.exp(-np.maximum(z-7,0)/62);Y,X=np.mgrid[0:H,0:W];X=X/W;Y=Y/H
    gl=np.exp(-(((X-.60)/.5)**2+((Y-.30)/.34)**2))[...,None];m=np.array([.52,.62,.76])*(1-gl)+np.array([1.4,1.2,.98])*gl
    k=silliq(k.astype('f4'),a)[...,None]*.66*FOG;a=a*(1-k)+m*k*.72
    a*=1.05
    b=np.maximum(a-1.1,0);b=np.minimum(b,12);bl=sum(cv2.GaussianBlur(b.astype('f4'),(0,0),W*s)*q for s,q in((.004,.25),(.015,.14),(.06,.10)));a=a+bl
# filmga o'xshash egri chiziq
x=np.maximum(a*(.95 if GREY else .74),0);x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);x=np.clip(x,0,1)**(1/2.2)
if not GREY:
    l=x.mean(-1,keepdims=True);x=l+(x-l)*1.12;x+=np.array([-.012,0,.018])*(1-l)**2+np.array([.02,.006,-.018])*l**2
    Y,X=np.mgrid[0:H,0:W];r=((X/W-.5)**2+(Y/H-.5)**2)[...,None];x*=1-.38*r
    s=cv2.GaussianBlur(x.astype('f4'),(0,0),1.1);x=x+(x-s)*.35
    n=np.random.default_rng(FR).normal(0,1,(H,W,1));x+=cv2.GaussianBlur(n.astype('f4'),(0,0),.7)[...,None]*.012
cv2.imwrite(o,(np.clip(x,0,1)[...,::-1]*255+.5).astype('u1'),[1,96])
