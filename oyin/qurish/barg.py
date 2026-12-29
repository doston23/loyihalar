# barg shodasi: mayda barglar shoxchalar bo'ylab
import numpy as np,cv2
from PIL import Image
r=np.random.default_rng(5);N=1024;im=np.zeros((N,N,4),'u1');im[...,:3]=(52,66,26)
def leaf(x,y,a,l,c):
    t=np.linspace(0,1,9);w=np.sin(t**.8*np.pi)*l*.27;d=np.array([np.cos(a),np.sin(a)]);n=np.array([-d[1],d[0]]);p=np.array([x,y])+t[:,None]*l*d;P=np.concatenate([p+n*w[:,None],(p-n*w[:,None])[::-1]]).astype('i4');cv2.fillPoly(im,[P],(*map(int,c),255),cv2.LINE_AA);cv2.line(im,tuple(P[0]),tuple(p[-1].astype('i4')),tuple(int(v) for v in c*1.25)+(255,),2,cv2.LINE_AA)
T=[]
for i in range(26):
    a=i*2.4+r.normal()*.3;L=r.uniform(260,430);x=y=N/2;k=0
    while k<L:x+=np.cos(a)*22;y+=np.sin(a)*22;a+=r.normal()*.16;k+=22;T.append((k/L,x,y,a))
    
r.shuffle(T)
for _ in range(2):
  for q,x,y,a in T:
    for s in(-1,1):
        b=.62+.5*r.random();c=np.array([84+r.normal()*14,112+r.normal()*12,38+r.normal()*7])*b;leaf(x+r.normal()*12,y+r.normal()*12,a+s*r.uniform(.4,1.3),r.uniform(48,82),c.clip(0,200))
a=np.array(Image.fromarray(im).resize((256,256),Image.LANCZOS)).astype('f4');m=a[...,3:]/255;rgb=a[...,:3];w=cv2.GaussianBlur(m,(0,0),6);bl=cv2.GaussianBlur(rgb*m,(0,0),6)/np.maximum(w,.02)[...,None];rgb=np.where(m>.5,rgb,np.where(w[...,None]>.02,bl,[70,92,34]));print('qoplama',m.mean());Image.fromarray(np.concatenate([rgb,a[...,3:]],2).clip(0,255).astype('u1')).save('../web/barg.webp',quality=88,exact=True)
