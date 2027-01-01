import sys;sys.path.insert(0,'/tmp/claude-0/s/154332433481/scratchpad/qor/pyl')
import OpenEXR,numpy as np,cv2
f,o,n=sys.argv[1],sys.argv[2],int(sys.argv[3]);C={}
for p in OpenEXR.File(f).parts:
    for k,c in p.channels.items():C[k]=np.array(c.pixels,dtype='f4')
g=lambda s:next(C[k] for k in C if s in k)
a=g('ombined')[...,:3];H,W=a.shape[:2];Y,X=np.mgrid[0:H,0:W];X=X/W;Y=Y/H
b=np.minimum(np.maximum(a-1.0,0),14);a=a+sum(cv2.GaussianBlur(b.astype('f4'),(0,0),W*s)*q for s,q in((.005,.22),(.02,.16),(.08,.14)))
x=np.maximum(a*.92,0);x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);x=np.clip(x,0,1)**(1/2.2)
l=x.mean(-1,keepdims=True);x=l+(x-l)*.80;x+=np.array([-.016,-.002,.026])*(1-l)**2;x=np.clip(x,0,1);x=x+.20*(x-.5)*x*(1-x)*4
x*=1-.55*(((X-.5)**2*.9+(Y-.5)**2*1.0)[...,None]);x*=1-.35*np.clip((Y-.62)/.38,0,1)[...,None]
s=cv2.GaussianBlur(x.astype('f4'),(0,0),1.0);x=x+(x-s)*.3
x+=cv2.GaussianBlur(np.random.default_rng(n).normal(0,1,(H,W,1)).astype('f4'),(0,0),.7)[...,None]*.014
cv2.imwrite(o,(np.clip(x,0,1)[...,::-1]*255+.5).astype('u1'),[1,95])
