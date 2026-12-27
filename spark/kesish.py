import onnxruntime as O,numpy as np,cv2,sys,time
k,n=int(sys.argv[1]),int(sys.argv[2])
o=O.SessionOptions();o.intra_op_num_threads=2;s=O.InferenceSession('isnet.onnx',o);nm=s.get_inputs()[0].name
t=time.time()
for i in range(1+k,122,n):
    im=cv2.imread(f'a/{i:03d}.jpg');y0,y1=560,1420   # crop around car
    c=im[y0:y1];x=cv2.resize(c,(1024,1024),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)
    x=(x/max(x.max(),1)-.5).transpose(2,0,1)[None]
    p=s.run(None,{nm:x})[0][0,0];p=(p-p.min())/(p.max()-p.min())
    m=np.zeros(im.shape[:2],np.uint8);m[y0:y1]=(cv2.resize(p,(1080,y1-y0))*255).astype(np.uint8);cv2.imwrite(f'm/{i:03d}.png',m)
print(time.time()-t)
