# python logo.py birinchi_kadr.png CHIQISH : logo kichrayib so'nadi (o'lchangan egri chiziq)
import sys, os, numpy as np, cv2
a = cv2.imread(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
for i in range(97):
    k = np.interp(i+1, [1, 20, 40, 60, 70, 80, 88, 92, 97], [715, 702, 663, 622, 600, 582, 569, 565, 561])/715
    g = np.interp(i+1, [69, 80, 88, 92, 96, 97], [1, .631, .29, .067, .01, 0])
    M = np.float32([[k, 0, 635*(1-k)], [0, k, 288*(1-k)]])
    b = cv2.warpAffine(cv2.GaussianBlur(a, (0, 0), .4) if k < .9 else a, M, (1280, 580), flags=cv2.INTER_AREA if k < 1 else 1); cv2.imwrite(f'{out}/{i:04d}.png', (b*g).astype(np.uint8))
