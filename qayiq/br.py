import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
r=np.random.default_rng(3);S=2048;im=Image.new('RGBA',(S,S),(24,34,20,0));d=ImageDraw.Draw(im)
def needle(x,y,a,l,w,g):
    c,s=np.cos(a),np.sin(a);b=r.uniform(-.12,.12);m=(x+c*l*.55-s*l*b,y+s*l*.55+c*l*b);e=(x+c*l,y+s*l);k=r.uniform(.9,1.1)
    c1=(int(30*g*k),int(62*g*k),int(36*g),255);c2=(int(min(255,112*g*k)),int(min(255,150*g*k)),int(74*g),255)
    d.polygon([(x-s*w,y+c*w),(m[0]-s*w,m[1]+c*w),(m[0]+s*w,m[1]-c*w),(x+s*w,y-c*w)],fill=c1);d.polygon([(m[0]-s*w,m[1]+c*w),e,(m[0]+s*w,m[1]-c*w)],fill=c2)
def twig(x0,y0,a,l,bend,g,L=58,wd=5):
    n=int(l/6.5);pts=[]
    for i in range(n+1):
        u=i/n;aa=a+bend*u;pts.append((x0,y0,aa));x0+=np.cos(aa)*l/n;y0+=np.sin(aa)*l/n
    for i,(x,y,aa) in enumerate(pts):
        u=i/n;q=L*(1-.35*u)*r.uniform(.8,1.15)
        for s in(-1,1):needle(x,y,aa+s*r.uniform(.55,.95)*(1-.4*u),q,2.5,g*r.uniform(.62,1.22)*(1+.3*u))
        if i%3==0:needle(x,y,aa+r.uniform(-.4,.4),q*.8,2.5,g*1.25)
    for k in range(3):needle(pts[-1][0],pts[-1][1],pts[-1][2]+(k-1)*.3,L*.7,2.5,g*1.45)
    d.line([(p[0],p[1]) for p in pts],fill=(74,52,34,255),width=wd);return pts
Y=lambda u:S*.5+70*np.sin(u*2.1)
for p in(0,1):   # orqa qatlam to'q, old qatlam yorug'
    g=.62 if p==0 else 1.05
    for i in range(21):
        u=.05+.90*(i+.5*p)/21;x,y=30+1960*u,Y(u);s=1 if (i+p)%2 else -1;l=(900*(1-u)**.85*min(1,u*4+.35)+90)*r.uniform(.78,1.08);a=s*r.uniform(.70,.98);b=-s*r.uniform(.1,.35);P=twig(x,y,a,l,b,g)
        for k in range(1,int(l/150)+1):
            q=P[min(len(P)-1,int(len(P)*k/(l/150+1)))];twig(q[0],q[1],q[2]+(1 if k%2 else -1)*r.uniform(.6,.85),(l*.34)*(1-.6*k*150/l)+70,0,g*1.05,44,4)
M=[(30+1960*u,Y(u)) for u in np.linspace(0,1,60)];d.line(M,fill=(70,48,32,255),width=15)
for i in range(330):u=i/330;[needle(30+1960*u,Y(u),s*r.uniform(.5,.95),50,2.5,r.uniform(.8,1.3)) for s in(-1,1)]
a=np.asarray(im).astype(float);al=a[...,3]/255;f=lambda s:np.dstack([nd.gaussian_filter(a[...,i]*al,s) for i in range(3)])/np.maximum(nd.gaussian_filter(al,s),1e-3)[...,None]
rgb=np.where(al[...,None]>.5,a[...,:3],f(10)).clip(0,255);print('qoplama',(al>.5).mean());Image.fromarray(np.dstack([rgb,a[...,3]]).astype('u1')).save('br2.png')
q=Image.new('RGB',(S,S),(150,160,180));q.paste(im,(0,0),im);o=Image.new('RGB',(1640,820));o.paste(q.resize((820,820),Image.LANCZOS),(0,0));o.paste(q.crop((800,700,1620,1520)),(820,0));o.save('t.jpg')
