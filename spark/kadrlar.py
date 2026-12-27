import cv2,numpy as np
for i in range(1,122):
    a=cv2.imread(f'a/{i:03d}.jpg');m=cv2.imread(f'm/{i:03d}.png',0).astype(np.float32)/255
    m=np.clip((m-.12)/.76,0,1);m[1330:]=0
    cv2.imwrite(f'h/c/{i:03d}.webp',cv2.resize(np.dstack([a,(m*255).astype(np.uint8)]),(720,1280),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,92])
cv2.imwrite('h/full.jpg',cv2.imread('a/001.jpg'))
