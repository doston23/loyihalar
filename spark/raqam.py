import cv2,numpy as np,os,json
from PIL import Image,ImageDraw,ImageFont
F=np.float32;rd=lambda i:cv2.imread(f'B2/{i:03d}.jpg')
Q0=np.array([[483,940],[878,939],[877,1026],[485,1030]],F);LO,HI=100,325
def track(rng):
    q=Q0.copy();res={};prev=None
    for i in rng:
        g=cv2.cvtColor(rd(i),cv2.COLOR_BGR2GRAY)
        if prev is not None:
            c=q.mean(0);m=np.zeros_like(g);cv2.fillConvexPoly(m,(c+(q-c)*[1.45,2.3]).astype(np.int32),255);cv2.fillConvexPoly(m,(c+(q-c)*[.94,.8]).astype(np.int32),0)
            p=cv2.goodFeaturesToTrack(prev,300,.004,6,mask=m)
            n,s,_=cv2.calcOpticalFlowPyrLK(prev,g,p,None,winSize=(31,31),maxLevel=4);b,s2,_=cv2.calcOpticalFlowPyrLK(g,prev,n,None,winSize=(31,31),maxLevel=4)
            k=(s[:,0]>0)&(s2[:,0]>0)&(np.abs(b-p).max(2)[:,0]<.5);H,inl=cv2.findHomography(p[k],n[k],cv2.RANSAC,1.0)
            # qirralarga yopishish: raqam ramkasining o'zi
            q=cv2.perspectiveTransform(q[None],H)[0].astype(F)
        res[i]=q.copy();prev=g
    return res
R=track(range(200,HI+1));R.update(track(range(200,LO-1,-1)))
PW,PH=1600,350
f=ImageFont.truetype('inter.ttf',168);im=Image.new('L',(PW,PH));d=ImageDraw.Draw(im);t='@miradillayevich';w=d.textlength(t,font=f);s=(PW-w)/2;d.text((s,PH/2),t,font=f,fill=255,anchor='lm');T=np.asarray(im).astype(F)/255
M=np.zeros((PH,PW),F);cv2.rectangle(M,(46,44),(PW-46,PH-44),1,-1);M=cv2.GaussianBlur(M,(0,0),7)
S=np.array([[0,0],[PW,0],[PW,PH],[0,PH]],F);print('matn eni',w)
os.makedirs('B3',exist_ok=True)
for i,q in R.items():
    a=rd(i).astype(F);H=cv2.getPerspectiveTransform(S,q);sc=PW/np.linalg.norm(q[1]-q[0]);sg=sc*.75
    un=cv2.warpPerspective(a,np.linalg.inv(H),(PW//4,PH//4),flags=cv2.INTER_LINEAR|0) if 0 else cv2.warpPerspective(a,np.linalg.inv(H),(PW,PH),borderMode=cv2.BORDER_REPLICATE)
    # fon: yozuv ustidagi va ostidagi toza yo'lakdan
    inn=un[60:-60,80:-80];lum=inn.mean(2);dk=inn[lum<np.percentile(lum,35)];up=dn=np.median(dk,axis=0);v=np.linspace(0,1,PH)[:,None,None];up=up*1.04;dn=dn*.96
    bg=np.broadcast_to(up*(1-v)+dn*v,(PH,PW,3)).astype(F);inn=un[90:260,100:-100].reshape(-1,3);col=np.percentile(inn,93,axis=0)
    tx=cv2.GaussianBlur(T,(0,0),sg)[...,None];pl=bg*(1-tx)+col*tx
    W=cv2.warpPerspective(pl.astype(F),H,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m=cv2.warpPerspective(M,H,(1080,1920))[...,None]
    k=min(1,(i-LO)/8);m=m*k
    cv2.imwrite(f'B3/{i:03d}.jpg',np.clip(a*(1-m)+W*m,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,97])
json.dump({i:q.tolist() for i,q in R.items()},open('q.json','w'))
