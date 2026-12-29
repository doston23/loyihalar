import os,numpy as np
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2
from PIL import Image
S='/tmp/claude-0/s/154332433481/scratchpad/';a=cv2.imread(S+'ph/hd/kloofendal_48d_partly_cloudy_puresky.hdr',-1)[...,::-1];h,w=a.shape[:2];a=np.minimum(a,9)
AZ=276;H_,W_=1024,4096;az=(np.arange(W_)+.5)/W_*360;el=np.radians((1-(np.arange(H_)+.5)/H_)*90);u=((az-AZ)/360+214/360)%1;xs=np.repeat((u*w)[None],H_,0).astype('f4');ys=np.repeat(((.5-el/np.pi)*h)[:,None],W_,1).astype('f4');c=cv2.remap(a,xs,ys,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));mx,mn=c.max(-1),c.min(-1);cl=ss(.45,.9,mn/np.maximum(mx,1e-4));l=(c*[.3,.6,.1]).sum(-1);s=(.5+.5*np.cos(np.radians(az-AZ)))[None,:];lo=np.exp(-el*3.2)[:,None]
mix=lambda a,b,k:np.array(a)*(1-k[...,None])+np.array(b)*k[...,None]
cc=mix((1.02,.62,.60),(1.6,.80,.38),np.broadcast_to(s,l.shape))*l[...,None];sk=c*mix((.60,.80,1.08),(1.0,.8,.7),np.broadcast_to(s*.5,l.shape));g=mix(sk,cc,cl*.9);hz=mix((1.05,.66,.64),(2.9,1.35,.48),np.broadcast_to(s*s,l.shape))*.95;o=mix(g,hz,np.broadcast_to(lo*lo*.75,l.shape))+np.array([.10,.045,.03])*lo[...,None]
# quyosh atrofi nuri
d=np.radians(((az-AZ+180)%360)-180)[None,:];sa=np.sqrt((d*np.cos(el[:,None]))**2+(el[:,None]-np.radians(10))**2);o+=np.exp(-sa*5)[...,None]*np.array([2.4,1.1,.35])+np.exp(-(sa/.035)**2)[...,None]*np.array([14,9,4.5])
Image.fromarray((np.clip(o/(1+o),0,1)**(1/2.2)*255+.5).astype('u1')).save('../web/osmon.jpg',quality=88)
for n,z in(('asphalt_02','asfalt'),('leafy_grass','maysa'),('concrete_pavement','yolka'),('painted_plaster_wall','suvoq'),('brick_wall_10','gisht')):
    im=Image.open(S+f'ph/tx/{n}_diff.jpg').convert('RGB').resize((512,512),Image.LANCZOS);im.save(f'../web/{z}.jpg',quality=80);print(z,(np.array(im)/255.).mean((0,1)).round(3).tolist())
k=np.array(Image.open('o/island_tree_02_k.png')).astype(float);yy,xx=np.mgrid[0:512,0:512]/512-.5;r=np.hypot(xx,yy);rng=np.random.default_rng(4);nz=cv2.resize(rng.random((9,9)),(512,512),interpolation=cv2.INTER_CUBIC);
# yo'q joylarni aylantirilgan nusxa bilan to'ldirish
for rot in(1,2,3):
    q=np.rot90(k,rot);m=(k[...,3]<128)&(q[...,3]>128);k[m]=q[m]*[.86,.88,.86,1]
k[...,3]*=(r<.33+.17*nz);k[...,3]=np.where(k[...,3]>120,255,0);rgb=k[...,:3].copy();al=k[...,3]>0;bl=cv2.GaussianBlur(rgb*al[...,None],(0,0),9)/np.maximum(cv2.GaussianBlur(al.astype(float),(0,0),9),1e-3)[...,None];rgb[~al]=bl[~al];k[...,:3]=rgb
Image.fromarray(k.clip(0,255).astype('u1')).resize((256,256),Image.LANCZOS).save('../web/barg.webp',quality=86,exact=True)
for q in 'abcdem':Image.open(f'o/odam_{q}.png').resize((768,768),Image.LANCZOS).save(f'../web/odam_{q}.webp',quality=80,exact=True)
