import os
from PIL import Image,ImageDraw
os.makedirs('G13',exist_ok=True);W,H=1080,1920
for n in range(1187):
    p=f'G13/{n:05d}.jpg'
    if not os.path.lexists(p):os.symlink(f'../F12/{n:05d}.jpg',p)
for j in range(120):
    m=1030+j;k=min(1,max(0,(j-39.5)/18));k=k*k*(3-2*k);o=f'G13/{1187+j:05d}.jpg'
    if k<=0:im=Image.open(f'B13/{m:05d}.jpg')
    elif k>=1:im=Image.open(f'A13/{m:05d}.jpg')
    else:
        im=Image.open(f'B13/{m:05d}.jpg').convert('RGB');x=int(k*W);im.paste(Image.open(f'A13/{m:05d}.jpg').crop((0,0,x,H)),(0,0));ImageDraw.Draw(im).rectangle([x-3,0,x+3,H],fill=(255,250,240))
    im.save(o,quality=95)
