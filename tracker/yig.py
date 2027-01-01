import numpy as np,cv2,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920;FP=24;B=60/130;D=82/24;Sp='S/';V='../qor/v/';cu=lambda k:round((D+k*B)*FP)
# (boshi, manba, zoom a, zoom b, markaz x,y a, markaz b)
L=[(0,Sp+'C0.jpg',1.34,1.03,(.47,.64),(.47,.6)),(cu(0),Sp+'C8.jpg',1.03,1.17,(.47,.6),(.47,.64)),(cu(5),Sp+'C8.jpg',1.42,1.56,(.465,.69),(.465,.68)),
(cu(8),Sp+'B8.jpg',1.16,1.28,(.48,.60),(.46,.61)),(cu(11),Sp+'Y8.jpg',1.16,1.1,(.40,.62),(.60,.62)),(cu(13),Sp+'H8.jpg',1.12,1.22,(.52,.56),(.56,.57)),
(cu(14),Sp+'Z8.jpg',1.06,1.18,(.5,.55),(.5,.60)),(cu(16),Sp+'G8.jpg',1.12,1.2,(.48,.6),(.52,.6)),(cu(17),Sp+'O8.jpg',1.36,1.2,(.5,.64),(.5,.6))]
TOT=round(12.3*FP);C={}
def img(p):
    if p not in C:
        if len(C)>3:C.clear()
        a=cv2.imread(p);assert a is not None,p
        if a.shape[1]<W:a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4);a=cv2.addWeighted(a,1.5,cv2.GaussianBlur(a,(0,0),1.8),-.5,0)
        C[p]=a
    return C[p]
r=np.random.default_rng(5);Q=150;qx,qy,qz,qf=r.uniform(0,W,Q),r.uniform(0,H,Q),r.uniform(.25,1,Q)**2,r.uniform(0,6,Q)
def qor(f,n):
    o=np.zeros((H,W),np.float32)
    for x,y,z,p in zip(qx,qy,qz,qf):
        X=(x+n*3*z+14*np.sin(n/16+p))%W;Y=(y+n*(5+20*z))%H;s=1+5*z;cv2.ellipse(o,(int(X*8),int(Y*8)),(int(s*8),int(s*(1+1.1*z)*8)),0,0,360,float(.75-.3*z),-1,cv2.LINE_AA,3)
    o=cv2.GaussianBlur(o,(0,0),1.5)[...,None];return f*(1-o)+np.array([255,250,246],np.float32)*o
def yozuv():
    im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);F=ImageFont.truetype('i8.ttf',80);d.text((W/2,372),'“Blender’da haqiqiy',font=F,anchor='mm',fill='white');a='chiqmaydi”';w=d.textlength(a,font=F);x=(W-w-106)/2;d.text((x,472),a,font=F,anchor='lm',fill='white')
    e=Image.new('RGBA',(136,128));ImageDraw.Draw(e).text((0,0),'😩',font=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109),embedded_color=True);e=e.resize((92,87),Image.LANCZOS);im.alpha_composite(e,(int(x+w+18),428))
    s=Image.new('RGBA',(W,H),(0,0,0,0));s.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.55)));s.alpha_composite(im);a=np.asarray(s).astype(np.float32);return a[...,2::-1],a[...,3:]/255
def belgi():
    im=Image.new('L',(W,H));ImageDraw.Draw(im).text((W/2,1428),'@doston.visuals',font=ImageFont.truetype('i5.ttf',60),anchor='mm',fill=255);return np.asarray(im).astype(np.float32)[...,None]/255*.36
BG=belgi()
def kadr(n):
    i=max(k for k in range(len(L)) if L[k][0]<=n);a,s,z0,z1,c0,c1=L[i];b=L[i+1][0] if i+1<len(L) else TOT;u=(n-a)/max(1,b-a);v=u*u*(3-2*u) if i==0 else 1-(1-u)**1.7
    p=s if isinstance(s,str) else V+f'{s[0]}_{s[1]+n-a:04d}.jpg';g=img(p);z=z0*(z1/z0)**v;k=n-a;h=min(W,1080)
    if i:z*=1+.07*np.exp(-k/2.2)            # kesimdagi turtki
    sh=(16 if i==1 else 8)*np.exp(-k/3.) if i else 0;cx=(c0[0]+(c1[0]-c0[0])*v)*W+1.5*np.sin(n/9)+sh*np.sin(k*2.6);cy=(c0[1]+(c1[1]-c0[1])*v)*H+1.5*np.sin(n/13)+sh*np.cos(k*3.1)
    z=max(z,1.004);hw,hh=W/2/z,H/2/z;cx=np.clip(cx,hw,W-hw);cy=np.clip(cy,hh,H-hh)
    f=cv2.warpAffine(g,np.float32([[z,0,W/2-cx*z],[0,z,H/2-cy*z]]),(W,H),flags=cv2.INTER_CUBIC if z<1.6 else cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    if i:f=qor(f,n);x=f/255;f=255*np.clip(x+.16*(x-.45)*x*(1-x)*4,0,1)*np.array([1.02,1,.985],np.float32);e={1:.85}.get(i,.22)*np.exp(-k/(3 if i==1 else 1.3));f=f+(255-f)*e
    else:
        f=f*.62
        if n>=78:f*=max(0,1-(n-77)/4)

    if n>TOT-7:f*=(TOT-n)/7
    return np.clip(f,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='k':
        cv2.imwrite('kk.jpg',cv2.resize(np.hstack([kadr(int(x)) for x in sys.argv[2].split(',')]),None,fx=.3,fy=.3,interpolation=3))
    else:
        a,b=int(sys.argv[1]),min(int(sys.argv[2]),TOT);q=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FP} -i - -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -threads 2 p{a:04d}.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(a,b):q.stdin.write(kadr(n).tobytes())
        q.stdin.close();q.wait()
