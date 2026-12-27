# python3 kes.py <isnet.onnx> <raw papka> <img papka>: fonni kesadi, chetini qirqadi, webp emas png saqlaydi
import sys,json,os,numpy as np,onnxruntime as ort
from PIL import Image,ImageFilter
from scipy import ndimage
M,R,O=sys.argv[1:4];s=ort.InferenceSession(M)
# nom: (fayl, rangli?, pastdan qirqish ulushi)
J={'heart':('heart_1',0,1),'steth':('steth_1',0,1),'suit':('suit_1',0,1),'hoodie':('hoodie_1',0,1),'dress':('dress_1',0,1),'coat_c':('coat_5',1,1),'book':('book_1',0,1),'grad':('grad_1',0,1),'fire':('fire_1',0,1),'qozon':(sys.argv[4] if len(sys.argv)>4 else 'qozon_1',0,1),'osh':(sys.argv[5] if len(sys.argv)>5 else 'osh_7',1,1),'teapot':('teapot_1',0,1),'somsa_c':('somsa_5',1,1)}
rat={}
for n,(f,col,_) in J.items():
    p=f'{R}/{f}.png'
    if not os.path.exists(p):print('yoq',p);continue
    im=Image.open(p).convert('RGB');a=np.asarray(im.resize((1024,1024),1),'f4');a=a/a.max()-.5
    m=s.run(None,{s.get_inputs()[0].name:a.transpose(2,0,1)[None]})[0][0,0];m=(m-m.min())/(m.max()-m.min())
    m=np.asarray(Image.fromarray((m*255).astype('u1')).resize(im.size,1),'f4')/255
    if n=='suit':m[int(1030/1216*im.height):]=0;m[940:,396:428]=0
    Y,X=np.mgrid[:im.height,:im.width]
    if n=='osh':m=np.clip((1-np.hypot((X-438)/378,(Y-497)/375))*378/2+.5,0,1)
    if n=='qozon':m[(Y<456)&(np.hypot((X-520)/352,(Y-440)/66)>1)]=0;m[(Y>700)&(np.hypot((X-515)/372,(Y-600)/234)>1)]=0
    l,k=ndimage.label(m>.5);sz=ndimage.sum(m>.5,l,range(1,k+1));keep=np.isin(l,[i+1 for i in range(k) if sz[i]>.06*max(sz)]);m*=ndimage.binary_dilation(keep,iterations=4)
    m=np.clip((m-.35)/.5,0,1)
    x=np.asarray(im,'f4')
    if not col:
        g=x@[.3,.59,.11];v=g[m>.9];lo,hi=np.percentile(v,[1,99.3]);g=np.clip((g-lo)/(hi-lo),0,1)
        g=g*(232 if n not in('qozon','grad','hoodie') else 190)+14;x=np.repeat(g[...,None],3,2)
    q=np.dstack([x,m*255]).clip(0,255).astype('u1');q=Image.fromarray(q,'RGBA');q=q.crop(q.getchannel('A').point(lambda v:255*(v>20)).getbbox())
    def save(n,q):q.save(f'{O}/{n}.png',optimize=True);rat[n]=q.height/q.width
    save(n,q)
    if n=='heart':
        z=np.asarray(q,'f4').copy();g=z[...,0]/255;z[...,:3]=np.dstack([np.clip(60+g*215,0,255),np.clip(g**1.7*150,0,255),np.clip(8+g**1.7*145,0,255)]);save('heart_red',Image.fromarray(z.astype('u1'),'RGBA'))
    if col and n!='osh':
        z=np.asarray(q,'f4').copy();z[...,:3]=(z[...,:3]@[.3,.59,.11])[...,None]*.85+30;save(n[:-2],Image.fromarray(z.clip(0,255).astype('u1'),'RGBA'))
json.dump(rat,open(f'{O}/ratio.json','w'));print(rat)
