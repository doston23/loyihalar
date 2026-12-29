import numpy as np,json,glob,os
os.makedirs('r',exist_ok=True);J={}
for f in['spark','spark_g','matiz','matiz_g','sport','sport_g']+['odam_'+c for c in 'abcdem']:
    z=np.load(f'o/{f}.npz');J[f]={}
    for k in z.files:a=z[k];a.tofile(f'r/{f}.{k}');J[f][k]=[a.dtype.str,list(a.shape)]
json.dump(J,open('r/i.json','w'))
import cv2
a=cv2.imread('../../xar/cy2/q1.jpg');m=np.zeros(a.shape[:2],'u1');m[:300,554:562]=1;a=cv2.inpaint(a,m,4,cv2.INPAINT_TELEA);cv2.imwrite('../web/muqova.jpg',a,[1,86])
