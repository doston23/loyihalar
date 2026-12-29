# python yozuv.py shrift.ttf "matn" CHIQISH : qora fonda oq yozuv sekin kichrayib so'nadi (97 kadr)
import sys, os, numpy as np, cv2; from PIL import Image, ImageDraw, ImageFont
font, txt, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True); K = 3; W, H = 1080, 2160
im = Image.new('L', (W*K, 400*K)); d = ImageDraw.Draw(im); f = ImageFont.truetype(font, 100*K); b = d.textbbox((0, 0), txt, font=f); f = ImageFont.truetype(font, int(100*K*880*K/(b[2]-b[0]))); d.text((W*K/2, 200*K), txt, 255, f, anchor='mm'); a = np.array(im)
for i in range(97):
    k = np.interp(i+1, [1, 20, 40, 60, 70, 80, 88, 92, 97], [715, 702, 663, 622, 600, 582, 569, 565, 561])/715; g = np.interp(i+1, [69, 80, 88, 92, 96, 97], [1, .631, .29, .067, .01, 0])
    s = k/K; b = cv2.warpAffine(cv2.GaussianBlur(a, (0, 0), K*.42), np.float32([[s, 0, W/2-W*K/2*s], [0, s, H/2-200*K*s]]), (W, H), flags=cv2.INTER_LINEAR); cv2.imwrite(f'{out}/{i:04d}.png', cv2.merge([(b*g).astype(np.uint8)]*3))
