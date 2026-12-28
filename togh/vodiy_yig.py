# EXR -> yakuniy rasm: osmon, hajmli bulutlar, havo tumani, rang. python vodiy_yig.py kirish.exr chiqish.png ref.jpg
import sys, cv2, numpy as np, OpenEXR; from umumiy import fbm, sst
d = {k: c.pixels.astype(np.float32) for q in OpenEXR.File(sys.argv[1]).parts for k, c in q.channels.items()}; g = lambda e: next(v for k, v in d.items() if e in k)
C, M = g('Combined'), g('Mist'); h, w = M.shape; k = w/960; U, V = np.meshgrid((np.arange(w)+.5)/k, (np.arange(h)+.5)/k); ref = cv2.resize(cv2.imread(sys.argv[3]), (w, h), interpolation=cv2.INTER_AREA)[..., ::-1]/255.
srgb = lambda x: np.where(x < .0031308, x*12.92, 1.055*np.clip(x, 1e-6, None)**(1/2.4)-.055); LW = np.array([.3, .59, .11]); al = np.clip(C[..., 3:], 0, 1); y = 6000*M/np.maximum(al[..., 0], 1e-3)
# bulutlar
D = [(40,120,70),(15,220,110),(110,170,90),(190,110,70),(230,62,52),(272,52,42),(225,12,20),(312,100,20),(150,260,110),(60,330,120),(250,285,85),(330,275,80),(398,190,46),(440,172,42),(410,250,62),(455,222,34),(200,365,110),(320,370,100),(420,350,85),(482,335,52),(528,292,36),(556,268,22),(560,332,38),(600,332,18),(655,306,11),(450,430,100),(350,450,90),(540,452,68),(520,520,70),(605,515,52),(590,560,50),(80,410,70),(20,400,60),(570,212,22),(540,212,14),(646,215,9),(75,40,22),
     (888,302,30),(870,350,42),(840,392,58),(900,392,46),(800,432,54),(880,452,62),(742,482,54),(800,500,66),(700,522,50),(660,552,46),(760,552,56),(930,468,40),(942,350,9)]
sw = [fbm(U, V, 0, .011, 6, s)*46 for s in (1, 2)]; x_, y_ = U+sw[0], V+sw[1]; f = np.full((h, w), -1.)
for a, b, r in D: f = np.maximum(f, 1-np.hypot(x_-a, y_-b)/(r*1.12))
bil = fbm(x_, y_, 0, .014, 8, 5, True, .58); fine = fbm(U+sw[1]*.6, V+sw[0]*.6, 0, .045, 7, 6, False, .62); f2 = np.minimum(f, .75)*.9+.40*(bil-.62)+.34*fine
alpha = sst(-.14, .24, f2); den = np.clip(f2+.1, 0, 1.1)
B = lambda a, r: cv2.GaussianBlur(a.astype(np.float32), (0, 0), r*k); L = np.array([.35, -.94]); tau = 0*den; base = B(den, 2.5)
for i, t in enumerate(np.geomspace(6, 200, 14)): tau += cv2.warpAffine(B(den, t*.18), np.float32([[1, 0, -L[0]*t*k], [0, 1, -L[1]*t*k]]), (w, h), borderMode=cv2.BORDER_REPLICATE)/14
lit = np.exp(-1.5*np.maximum(tau-.10, 0)); rel = 0*den
for rr, a in ((2, .7), (6, 1.8), (16, 4.0)): hm = B(den, rr); rel += (-cv2.Sobel(hm, -1, 1, 0)*L[0]-cv2.Sobel(hm, -1, 0, 1)*L[1])*k*a
dark = np.exp(-((U-60)/260)**2-((V-400)/85)**2)+.45*np.exp(-((U-860)/80)**2-((V-480)/50)**2)+.25*np.exp(-((U-480)/90)**2-((V-560)/40)**2)
s = np.clip(.42+.62*lit+.42*np.tanh(rel*1.1)+.10*fine-.42*dark+.45*(B(bil, 3)-.62), 0, 1)[..., None]
cl = np.array([.40, .47, .58])*(1-s)+np.array([.985, .985, .995])*s
v = np.clip(V/600, 0, 1)[..., None]; sky = np.array([0, .30, .52])*(1-v)+np.array([.33, .56, .75])*v**1.2; sky = sky*(1-.18*sst(300, 960, U)[..., None]*(1-v)); sky = sky*(1-alpha[..., None])+cl*alpha[..., None]
# havo tumani va zonalar bo'yicha rang
hz = 1-np.exp(-np.maximum(y-150, 0)/3300)[..., None]; c = C[..., :3]/np.maximum(al, 1e-3); c = srgb(np.clip(c*(1-hz)+np.array([.17, .30, .42])*hz, 0, 3))
sC = np.interp(U[0], [430,470,500,530,570,600,640,680,740,800,830,870,900,930,960], [944,896,874,856,815,790,760,724,680,612,575,535,514,498,490]); inC = (V > sC-14) & (U > 425) & (y > 400) & (y < 1000)
m0, m1 = 1-sst(48, 80, y), 0; zc = cv2.GaussianBlur(inC.astype(np.float32), (0, 0), .8); zb = sst(400, 520, y)*(1-zc); m0 = m0*(1-zc); m1 = np.clip(1-m0-zb-zc, 0, 1)
qs = np.array([0, .01, .04, .1, .2, .35, .5, .65, .8, .9, .96, .99, 1]); out = 0
for z, wt, sat in ((m0, 0, 1.12), (m1, .2, 1.0), (zc, .35, .9), (zb, .75, 1)):
    m = (z > .9) & (al[..., 0] > .98); a, b = c[m], ref[m]; Q = lambda x: np.maximum.accumulate(np.quantile(x, qs)+np.arange(13)*1e-4); l = c@LW; T = np.interp(l, Q(a@LW), np.quantile(b@LW, qs))[..., None]
    if sat == 1.12: T = np.clip(1.22*l**1.22, 0, 1)[..., None]
    if sat == 1.0 and wt == .2: T = .45*T+.55*np.clip(l*1.05, 0, 1)[..., None]
    p = T+(c-l[..., None])*np.minimum(T/np.maximum(l[..., None], .02), 2.5)*sat; q = np.stack([np.interp(c[..., i], Q(a[:, i]), np.quantile(b[:, i], qs)) for i in range(3)], -1); out = out+z[..., None]*(np.clip(p, 0, 1)*(1-wt)+q*wt)
o = np.clip(sky, 0, 1)*(1-al)+out*al
cap = (sst(.0, .3, f+.35*(bil-.6))*sst(500, 440, V)*sst(330, 200, U)*.8*(y > 1000))[..., None]; o = o*(1-cap)+np.array([.44, .52, .62])*cap                # cho'qqini yopgan bulut
o = o+.25*(o-cv2.GaussianBlur(o, (0, 0), 1.2*k)); cv2.imwrite(sys.argv[2], (np.clip(o, 0, 1)*255+.5).astype(np.uint8)[..., ::-1])
