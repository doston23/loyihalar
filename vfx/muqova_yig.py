# Reel muqovasi yig'ish: python muqova_yig.py KIRISH_DIR chiqish.png
import sys; d,out=sys.argv[1:3]; sys.argv=['x',d,'-']
import yig as Y,numpy as np,cv2; from PIL import Image,ImageDraw,ImageFont,ImageFilter; import OpenEXR
W,H=1080,1920; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); Y.W,Y.H=W,H; Y.R2=((xx/W-.5)**2+(yy/H-.5)**2)*2
def r(n):
    a=list(OpenEXR.File(f'{d}/muq_a_{n}.exr').channels().values())[0].pixels.astype(np.float32); a=np.maximum(np.nan_to_num(a),0)
    return cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)[:,::-1].copy()          # ko'zgu: poyezd o'z o'ng yo'lida
x=r('rang')[...,:3]; hz=cv2.GaussianBlur(r('hajm')[...,:3],(0,0),3); f=Y.grade(x+hz*.45,.66); c=Y.gam(Y.aces(r('clay')[...,:3]*.34)).clip(0,1)
k=np.zeros((H,W),np.uint8); k[1060:1150,825:865]=(c[1060:1150,825:865].mean(-1)<.16)*255; k=cv2.dilate(k,np.ones((7,7),np.uint8))   # vagon yonidagi teshik (model nuqsoni)
c=cv2.inpaint((c*255).astype(np.uint8),k,5,cv2.INPAINT_TELEA).astype(np.float32)/255
L=lambda y:668-(y-960)*.16                                                             # qiya chegara
m=((xx-L(yy))/1.5+.5).clip(0,1)[...,None]; o=f*(1-m)+c*m*1.12
g=np.exp(-((xx-L(yy))/14)**2)[...,None]*.45+(abs(xx-L(yy))<2)[...,None]*.9; o=(o+g).clip(0,1)
t=(1-(yy-150)/750).clip(0,1)[...,None]**.8; o=o*(1-t*.72)+np.array([.01,.05,.09])*t*.72     # yozuv ostini qoraytirish
b=((yy-1480)/440).clip(0,1)[...,None]; o=o*(1-b*.6)
im=Image.fromarray((o*255).astype(np.uint8)).convert('RGBA'); F='/usr/share/fonts/opentype/inter/'
def yoz(y,s,f,sz,col,sh=True):
    global im; ft=ImageFont.truetype(F+f,sz); 
    if sh: l=Image.new('RGBA',(W,H)); ImageDraw.Draw(l).text((W/2,y+4),s,font=ft,fill=(0,0,0,170),anchor='mm'); im=Image.alpha_composite(im,l.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(im).text((W/2,y),s,font=ft,fill=col,anchor='mm')
yoz(330,'BU BEKAT','InterDisplay-Black.otf',150,(255,255,255,255)); yoz(478,'MAVJUD EMAS','InterDisplay-Black.otf',124,(255,205,84,255))
yoz(594,'Toshkent metrosi uslubida, to‘liq 3D','Inter-SemiBold.otf',42,(255,255,255,235))
im.convert('RGB').save(out)
