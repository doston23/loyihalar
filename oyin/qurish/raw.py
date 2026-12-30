import numpy as np,json,glob,os
os.makedirs('r',exist_ok=True);J={}
for f in[k+x for k in('damas','nexia','malibu','gentra','cobalt','spark','matiz','jiguli') for x in('','_o','_f','_g')]+['sport','sport_g']+['odam_'+c for c in 'abcdem']:
    z=np.load(f'o/{f}.npz');J[f]={}
    for k in z.files:a=z[k];a.tofile(f'r/{f}.{k}');J[f][k]=[a.dtype.str,list(a.shape)]
json.dump(J,open('r/i.json','w'))
import cv2
