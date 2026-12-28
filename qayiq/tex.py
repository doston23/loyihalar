import numpy as np,sys
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
s=open('../asn/tex2.py').read();exec(s[:s.index('# suvoq: ko')])
which=sys.argv[1]
if which=='a':
    # archa shoxi (alfa bilan)
    def branch(seed,f):
        r=np.random.default_rng(seed);S=1024;im=Image.new('RGBA',(S,S),(24,34,20,0));d=ImageDraw.Draw(im)
        def needles(x0,y0,x1,y1,L,n,br):
            dx,dy=x1-x0,y1-y0;a=np.arctan2(dy,dx)
            for i in range(n):
                u=i/n;x,y=x0+dx*u,y0+dy*u;sd=1 if i%2 else -1;b=a+sd*r.uniform(.45,1.0);l=L*(1-.45*u)*r.uniform(.75,1.15);g=br*r.uniform(.65,1.25)*(1+.35*u);c=(int(np.clip(46*g+8*u,0,255)),int(np.clip(78*g,0,255)),int(np.clip(44*g,0,255)),255);d.line([x,y,x+np.cos(b)*l,y+np.sin(b)*l],fill=c,width=4)
        y0=S*.5;pts=[(20+960*u,y0+40*np.sin(u*2.2)) for u in np.linspace(0,1,40)]
        for i in range(34):
            u=.05+.93*i/34;x,y=20+960*u,y0+40*np.sin(u*2.2);sd=1 if i%2 else -1;l=(430*(1-u)**.8*min(1,u*5+.35)+50)*r.uniform(.8,1.1);a=sd*r.uniform(.72,.98);x1,y1=x+np.cos(a)*l,y+np.sin(a)*l
            d.line([x,y,x1,y1],fill=(58,42,28,255),width=5);needles(x,y,x1,y1,46,int(l/3.2),1.)
            for k in range(int(l/70)):
                v=(k+.6)/(l/70+.3);q=l*.32*(1-v*.6);b=a+(-1 if k%2 else 1)*.7;X_,Y_=x+np.cos(a)*l*v,y+np.sin(a)*l*v;d.line([X_,Y_,X_+np.cos(b)*q,Y_+np.sin(b)*q],fill=(58,42,28,255),width=4);needles(X_,Y_,X_+np.cos(b)*q,Y_+np.sin(b)*q,40,int(q/3.4),1.05)
        d.line(pts,fill=(66,46,30,255),width=11);needles(20,y0,980,y0+40*np.sin(2.2),44,240,1.05)
        a=np.asarray(im.resize((512,512),Image.LANCZOS)).astype(float);al=a[...,3:]/255;w=np.dstack([nd.gaussian_filter(a[...,i]*al[...,0],8) for i in range(3)])/np.maximum(nd.gaussian_filter(al[...,0],8),.02)[...,None];rgb=np.where(al>.5,a[...,:3],w).clip(0,255);Image.fromarray(np.dstack([rgb,a[...,3]]).astype('u1')).save(f)
    branch(1,'br.png')
    # o't
    r=np.random.default_rng(5);im=Image.new('RGBA',(1024,1024),(70,72,34,0));d=ImageDraw.Draw(im)
    for i in range(260):
        x=r.uniform(130,890);h=r.uniform(300,960)*(1-abs(x-512)/900);b=r.uniform(-.35,.35)+(x-512)/1400;w=r.uniform(6,13);g=r.uniform(.6,1.25);c=tuple(int(v*g) for v in ((104,98,44),(76,88,38),(128,108,56))[i%3])+(255,);p=[(x+b*h*u*u,1024-h*u) for u in np.linspace(0,1,8)]
        for k in range(7):d.line([p[k],p[k+1]],fill=c,width=max(1,int(w*(1-k/7.5))))
    im.resize((512,512),Image.LANCZOS).save('gr.png')
if which=='b':
    h=fbm(1.35,3,120,11)+.5*np.abs(fbm(1.5,4,90,12));Image.fromarray((nrm(h,1.6)*255).astype('u1')).save('wn.png')
    a=np.abs(fbm(1.35,5,200,13));b=np.abs(fbm(1.3,9,300,14));fo=ss(.55,.05,a)*.7+ss(.4,.02,b)*.6+.25*ss(.5,2,fbm(1.,30,500,15));sv(np.repeat(fo.clip(0,1)[...,None],3,2),'fo.jpg')
if which=='c':
    from scipy.spatial import cKDTree
    K=34;gx,gy=np.meshgrid(np.arange(K),np.arange(K));p=np.stack([(gx+.5+rng.uniform(-.42,.42,gx.shape))/K,(gy+.5+rng.uniform(-.42,.42,gx.shape))/K],-1).reshape(-1,2);P=np.concatenate([p+np.array([a,b]) for a in(-1,0,1) for b in(-1,0,1)])
    q=np.dstack([X,Y]).reshape(-1,2);dd,ii=cKDTree(P).query(q,k=2);A,B=P[ii[:,0]],P[ii[:,1]];bd=(((A+B)/2-q)*(B-A)).sum(1)/np.linalg.norm(B-A,axis=1);bd=bd.reshape(N,N);t=rng.random((len(p),3))[(ii[:,0]%len(p)).reshape(N,N)];dome=np.sqrt(ss(0,.013,bd));al=(.35+.55*t[...,0]+.05*n2)*(.25+.75*ss(0,.004,bd));a=np.dstack([al*(1+.10*(t[...,1]-.4)),al*(.97),al*(.92+.1*t[...,2])])*.62
    sv(a,'pb_a.jpg');sv(nrm(nd.gaussian_filter(dome,1,mode='wrap'),5),'pb_n.jpg')
    m1=ss(-.8,1.2,fbm(1.5,4,300,21));m=np.array([.115,.125,.055])*(1-m1[...,None])+np.array([.24,.20,.105])*m1[...,None];m*=(1+.22*n2+.12*n3)[...,None];sv(m.clip(0,1)**(1/1.4),'mo_a.jpg')
if which=='d':
    s=open('../asn/sky2.py').read();s=s[s.index('W,H=2048'):].replace('np.radians(24),np.radians(13)','np.radians(5),np.radians(5.2)').replace("'sky2.bin'","'sky.bin'").replace("'sky2.jpg'","'sky.jpg'").replace('[1.30,.66,.30],[.70,.42,.40]','[1.55,.66,.26],[.86,.44,.38]').replace("[.36,.24,.30],[1.75,.92,.50]","[.34,.22,.32],[2.0,.86,.46]").replace('.2+o,.55)','.62+o,.5)').replace('ss(.99955,.99975,mu)','1.4*ss(.99972,.99984,mu)');exec(s)
