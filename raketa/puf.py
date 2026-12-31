# 6 tomonlama yoritilgan tutun sprite'lari
import numpy as np,sys
from scipy.ndimage import gaussian_filter,zoom
from PIL import Image
from multiprocessing import Pool
n=160;S=256
def fbm(r):
    o=np.zeros((n,)*3,np.float32)
    for k,a in((4,1),(8,.62),(16,.42),(32,.26),(64,.15)):
        g=r.random((k+3,)*3).astype(np.float32);z=zoom(g,(n/k),order=3 if k<33 else 1)[:n,:n,:n] if True else 0
        s=np.abs(z-.5)*2 if k>4 else z;o+=a*(1-s if k>4 else z)
    return (o-o.mean())/o.std()
def one(i):
    r=np.random.default_rng(100+i);u=np.linspace(-1,1,n,dtype=np.float32);z,y,x=np.meshgrid(u,u,u,indexing='ij');w=np.stack([gaussian_filter(r.standard_normal((n,)*3).astype(np.float32),14) for _ in range(1)])[0]
    f=fbm(r);d=np.full((n,)*3,9.,np.float32)
    for _ in range(9):
        c=r.normal(0,.24,3);R=r.uniform(.24,.42);d=np.minimum(d,np.sqrt((x-c[0])**2+(y-c[1])**2+(z-c[2])**2)-R)
    d=d-.085*f;rr=np.sqrt(x*x+y*y+z*z);de=np.clip(-d*9,0,1)*np.clip((1-rr)*5,0,1);k=13/n*2
    tv=np.exp(-k*1.25*(np.cumsum(de,0)-de)) # z=0 kameraga yaqin
    a=1-np.exp(-k*1.25*de.sum(0));W=tv*(1-np.exp(-k*1.25*de))
    L=[]
    for ax,fl in((2,1),(2,0),(1,0),(1,1),(0,0),(0,1)): # o'ng, chap, tepa(y=0), past, old, orqa
        q=np.flip(de,ax) if fl else de;c=np.cumsum(q,ax)-q;c=np.flip(c,ax) if fl else c
        tl=.80*np.exp(-k*.55*c)+.20*np.exp(-k*.13*c);L.append((W*tl).sum(0)/np.maximum(a,1e-3))
    f=lambda m:np.asarray(Image.fromarray(m.astype(np.float32)).resize((S,S),Image.BICUBIC))
    return [f(m) for m in L]+[f(a)]
if __name__=='__main__':
    with Pool(4) as p:R=p.map(one,range(16))
    A=np.zeros((S*4,S*4,4));B=A.copy()
    for i,m in enumerate(R):
        s=(slice(i//4*S,i//4*S+S),slice(i%4*S,i%4*S+S))
        for c in range(3):A[s][...,c]=m[c];B[s][...,c]=m[c+3]
        A[s][...,3]=B[s][...,3]=m[6]
    for q,nm in((A,'a'),(B,'b')):np.clip(q*255,0,255).astype('u1').tofile(f'web/puf_{nm}.bin')
    Image.fromarray(np.concatenate([np.clip(A[:512,:,0:3]*A[:512,:,3:]*255,0,255),np.clip(B[:512,:,0:3]*B[:512,:,3:]*255,0,255)]).astype('u1')).save('puf.jpg')
