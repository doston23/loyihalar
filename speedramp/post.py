# post.py KIRISH CHIQISH : referensga o'xshash o'tishlar, rang, donadorlik
import cv2,numpy as np,sys,os
from multiprocessing import Pool
cv2.setNumThreads(1);F=np.float32;I,O=sys.argv[1:3];os.makedirs(O,exist_ok=True)
SH=[22,21,22,32];ST=np.cumsum([0]+SH);N=ST[-1]
def prog(u):  # tez-sekin-tez
    return .5+.5*np.sign(u-.5)*(.22*abs(2*u-1)+.78*abs(2*u-1)**4)
def tomchi(im,k,t,n):
    # havoda muallaq tomchilar: fonni teskari sindiradi, kamera bilan birga siljiydi; t0..t1 orasidagi iz = harakat xiraligi
    h,w=im.shape[:2];r=np.random.default_rng(70+k);M=300
    X=r.uniform(-1.6,1.6,M);Y=r.uniform(-2.6,2.6,M);Z=r.uniform(.7,5.5,M);R=r.uniform(.0065,.0125,M)
    D=[(.5,0,1.3),(-.45,0,.9),(.35,.1,.8),(.1,.1,1.5)][k];src=cv2.GaussianBlur(im,(0,0),1.2);out=im.copy()
    def pr(j,q):
        z=Z[j]-D[2]*q
        return None if z<.3 else (w*(.5+(X[j]-D[0]*q)/z*1.1),h*.5+w*(Y[j]+.35*q-D[1]*q)/z*1.1,w*R[j]/z*1.1)
    q0,q1=prog(t),prog(min(1,t+.5/n))
    for j in np.argsort(-Z):
        a,b=pr(j,q0),pr(j,q1)
        if a is None or b is None:continue
        x,y,rr=a;L=np.hypot(b[0]-x,b[1]-y);rr=float(np.clip(rr,1.2,w*.03));m=int(rr+min(L,w*.3)+4)
        cx,cy=(x+b[0])/2,(y+b[1])/2;x0,x1,y0,y1=int(cx)-m,int(cx)+m,int(cy)-m,int(cy)+m
        if x0<0 or y0<0 or x1>=w or y1>=h:continue
        gy,gx=np.mgrid[y0:y1,x0:x1].astype(F);dx,dy=b[0]-x,b[1]-y;L2=dx*dx+dy*dy
        s=np.clip(((gx-x)*dx+(gy-y)*dy)/max(L2,1e-6),0,1) if L2>.01 else 0*gx
        ux,uy=(gx-x-s*dx)/rr,(gy-y-s*dy)/rr;d=np.sqrt(ux*ux+uy*uy);al=np.clip((1-d)*rr+.5,0,1)*min(1,(2*rr/(2*rr+L))**.8*1.15)
        ref=cv2.remap(src,np.clip(gx-ux*rr*7,0,w-1).astype(F),np.clip(gy-uy*rr*9,0,h-1).astype(F),1)
        c=ref*(1.08-.62*np.clip(d,0,1)**4)[...,None]+(.10+.85*np.exp(-((ux+.32)**2+(uy+.38)**2)*14)+.28*np.exp(-((ux-.25)**2+(uy-.55)**2)*9))[...,None]
        o=out[y0:y1,x0:x1];out[y0:y1,x0:x1]=o+(c-o)*al[...,None]
    return out
def one(i):
    im=cv2.imread(f'{I}/{i:03d}.jpg').astype(F)/255;h,w=im.shape[:2];k=int(np.searchsorted(ST,i,'right')-1);a=i-ST[k];b=ST[k+1]-1-i
    yy,xx=np.mgrid[0:h,0:w].astype(F)
    im=tomchi(im,k,a/(SH[k]-1),SH[k]-1)
    # kesimdan keyingi prujinali to'lqin (referensdagi 9.4 s va 10.1 s)
    if k in(1,2) and a<6:
        A=[.05,.042,.026,.014,.007,.003][a]*w;im=cv2.remap(im,(xx+A*.5*np.sin(yy/h*13+a)).astype(F),(yy+A*np.sin(xx/w*15+a*1.3)).astype(F),1,borderMode=cv2.BORDER_REFLECT_101)
    # kesim atrofida yo'nalishli xiralik
    L=0
    if k<3 and b<2:L=[.13,.05][b]
    if k>0 and a<3:L=max(L,[.12,.05,.02][a])
    if L:
        n=max(3,int(L*w))|1;ang=[20,-15,65,0][k if b<2 else k-1];K=np.zeros((n,n),F);cv2.line(K,(0,n//2),(n-1,n//2),1);K=cv2.warpAffine(K,cv2.getRotationMatrix2D((n//2,n//2),ang,1),(n,n));im=cv2.filter2D(im,-1,K/K.sum(),borderType=cv2.BORDER_REFLECT_101)
    # rang: sovuq soya, toza yorug'lik, chuqur kontrast
    im=np.clip(im,0,1);l=im.mean(2,keepdims=True);im=l+(im-l)*1.22
    im=im+(.035*(1-l)**3)*np.array([1.3,.45,-.5],F)+(.03*l)*np.array([1.,.3,-.4],F)
    im=im*(1+np.array([.075,.005,-.10],F)*np.clip(l*1.5,0,1))   # osmon ko'kroq
    q=np.clip((im[...,2:]-im[...,:2].max(2,keepdims=True))*3-.25,0,1);im=im*(1-q*np.array([.62,.66,.20],F))   # qizillar to'q
    im=np.clip(im,0,1);im=im+.11*np.sin((im-.5)*2*np.pi)*np.clip(im*(1-im)*4,0,1)
    if k==0 and a==0:im=1-im
    if k==3 and a<2:im=im*(.55,.8)[a]+np.array([.05,.05,.45],F)*(.45,.2)[a]*l*2
    if k==2 and a<4:im=im*(1+1.3*np.exp(-a*.9))+.10*np.exp(-a*.9)
    hi=np.clip(im-.78,0,1);im=im+.5*cv2.GaussianBlur(hi,(0,0),w*.02)
    v=1-.34*np.clip((((xx/w-.5)**2)*1.2+(yy/h-.5)**2)*1.9,0,1);im=im*v[...,None]
    r=np.random.default_rng(i);im+=r.normal(0,.011,(h,w,1)).astype(F)
    if k==3 and b<4:im*=[0,.25,.6,.85][b]
    cv2.imwrite(f'{O}/{i:03d}.png',(np.clip(im,0,1)*255).astype('u1'))
if __name__=='__main__':
    n=sorted(int(f[:3]) for f in os.listdir(I) if f.endswith('.jpg'))
    with Pool(4) as p:p.map(one,n)
