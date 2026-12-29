# EXR -> yakuniy kadr: osmon, hajmli bulutlar, havo tumani, rang.
# rasm:  python vodiy_yig.py kirish.exr chiqish.png ref.jpg
# video: python vodiy_yig.py --video solid|raw|grade EXR_PAPKA KADRLAR_SONI CHIQISH ref.jpg
import sys, os, glob, cv2, numpy as np, OpenEXR; from umumiy import fbm, sst
LW = np.array([.3, .59, .11]); srgb = lambda x: np.where(x < .0031308, x*12.92, 1.055*np.clip(x, 1e-6, None)**(1/2.4)-.055)
QS = np.array([0, .01, .04, .1, .2, .35, .5, .65, .8, .9, .96, .99, 1])
D = [(40,120,70),(15,220,110),(110,170,90),(190,110,70),(230,62,52),(272,52,42),(225,12,20),(312,100,20),(150,260,110),(60,330,120),(250,285,85),(330,275,80),(398,190,46),(440,172,42),(410,250,62),(455,222,34),(200,365,110),(320,370,100),(420,350,85),(482,335,52),(528,292,36),(556,268,22),(560,332,38),(600,332,18),(655,306,11),(450,430,100),(350,450,90),(540,452,68),(520,520,70),(605,515,52),(590,560,50),(80,410,70),(20,400,60),(570,212,22),(540,212,14),(646,215,9),(75,40,22),
     (888,302,30),(870,350,42),(840,392,58),(900,392,46),(800,432,54),(880,452,62),(742,482,54),(800,500,66),(700,522,50),(660,552,46),(760,552,56),(930,468,40),(942,350,9)]
def load(p):      # RGBA + mist + depth
    d = {k: c.pixels.astype(np.float32) for q in OpenEXR.File(p).parts for k, c in q.channels.items()}; g = lambda e: next((v for k, v in d.items() if e in k), None)
    z = g('Depth'); return np.dstack([g('Combined'), g('Mist'), np.minimum(z, 3e4) if z is not None else 0*g('Mist')])
def uv(h, w, pad=0): k = w/960; return np.meshgrid((np.arange(-pad, w+pad)+.5)/k, (np.arange(h)+.5)/k)
def heaven(H0, W0, pad=0):      # osmon rangi, bulut rangi, bulut alfasi, cho'qqi bulutining maydoni
    k = W0/960; U, V = uv(H0, W0, pad); h, w = U.shape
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
    v = np.clip(V/600, 0, 1)[..., None]; sky = np.array([0, .30, .52])*(1-v)+np.array([.33, .56, .75])*v**1.2; sky = sky*(1-.18*sst(300, 960, U)[..., None]*(1-v))
    return dict(sky=sky.astype(np.float32), cl=cl.astype(np.float32), a=alpha.astype(np.float32), cap=(sst(.0, .3, f+.35*(bil-.6))*sst(500, 440, V)*sst(330, 200, U)*.8).astype(np.float32))
def prep(A, s=0):
    h, w = A.shape[:2]; U, V = uv(h, w); al = np.clip(A[..., 3:4], 0, 1); y = 6000*A[..., 4]/np.maximum(al[..., 0], 1e-3)
    hz = 1-np.exp(-np.maximum(y-150, 0)/3300)[..., None]; c = A[..., :3]/np.maximum(al, 1e-3); c = srgb(np.clip(c*(1-hz)+np.array([.17, .30, .42])*hz, 0, 3))
    sC = np.interp(U[0], [430,470,500,530,570,600,640,680,740,800,830,870,900,930,960], [944,896,874,856,815,790,760,724,680,612,575,535,514,498,490]); inC = (V+s > sC-14) & (U > 425) & (y > 400) & (y < 1000)
    zc = cv2.GaussianBlur(inC.astype(np.float32), (0, 0), .8); zb = sst(400, 520, y)*(1-zc); m0 = (1-sst(48, 80, y))*(1-zc); return c, al, y, (m0, np.clip(1-m0-zb-zc, 0, 1), zc, zb)
ZW = ((0, 1.12), (.2, 1.0), (.35, .9), (.75, 1))
def fit(A, ref):
    c, al, _, Z = prep(A); ref = cv2.resize(ref, (A.shape[1], A.shape[0]), interpolation=cv2.INTER_AREA)[..., ::-1]/255.; R = []; Q = lambda x: np.maximum.accumulate(np.quantile(x, QS)+np.arange(13)*1e-4)
    for z in Z: m = (z > .9) & (al[..., 0] > .98); a, b = c[m], ref[m]; R.append((Q(a@LW), np.quantile(b@LW, QS), [Q(a[:, i]) for i in range(3)], [np.quantile(b[:, i], QS) for i in range(3)]))
    return R
def grade(A, R, sky, cap, s=0, raw=False):
    c, al, y, Z = prep(A, s); l = c@LW; out = 0; k = A.shape[1]/960
    for j, (z, (wt, sat)) in enumerate(zip(Z, ZW)):
        q, g, qc, gc = R[j]; T = np.interp(l, q, g)
        if j == 0: T = np.clip(1.22*l**1.22, 0, 1)
        if j == 1: T = .45*T+.55*np.clip(l*1.05, 0, 1)
        T = T[..., None]; p = T+(c-l[..., None])*np.minimum(T/np.maximum(l[..., None], .02), 2.5)*sat
        out = out+z[..., None]*(np.clip(p, 0, 1)*(1-wt)+np.stack([np.interp(c[..., i], qc[i], gc[i]) for i in range(3)], -1)*wt)
    if raw:       # rang berilmagan "xom" render: past kontrast, oqargan
        r = c*.55+out*.45; r = (r@LW)[..., None]*.38+r*.62; h2 = sst(200, 3500, y)[..., None]*.22; out = np.clip(r, 0, 1)**.88*.84+.05; out = out*(1-h2)+np.array([.66, .72, .80])*h2; sky = sky*.42+np.array([.70, .76, .84])*.58
    o = np.clip(sky, 0, 1)*(1-al)+out*al; cap = (cap*(y > 1000))[..., None]; o = o*(1-cap)+(np.array([.62, .68, .75]) if raw else np.array([.44, .52, .62]))*cap
    return o+(.12 if raw else .25)*(o-cv2.GaussianBlur(o, (0, 0), 1.2*k))
# ---------- video ----------
def to(a, i, t):        # i-kalit kadrni t-kadr kamerasiga ko'chirish (chuqurlik bo'yicha)
    if i == t: return a
    h, w = a.shape[:2]; k = w/960; xx, yy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); cx, cy = w/2-.5, 820*k-.5; m = a[..., 5]/np.maximum(a[..., 5]-.8*(t-i)/250, .3)
    si, st = 40*i/250*k, 40*t/250*k; mx = 2*xx-(cx+(xx-cx)*m); my = 2*yy-(cy-st+(yy-cy+si)*m)
    return np.dstack([cv2.remap(a[..., j:j+3], mx.astype(np.float32), my.astype(np.float32), f, borderMode=cv2.BORDER_REPLICATE) for j, f in ((0, cv2.INTER_CUBIC), (3, cv2.INTER_LINEAR))])
def frame(D_, t):
    ks = sorted(int(os.path.basename(f)[:-4]) for f in glob.glob(D_+'/*.exr')); a = max([k for k in ks if k <= t]); b = min([k for k in ks if k >= t]); A = to(load(f'{D_}/{a:04d}.exr'), a, t)
    if a != b: q = (t-a)/(b-a); A = A*(1-q)+to(load(f'{D_}/{b:04d}.exr'), b, t)*q
    return A
def video(mode, D_, n, out, refp, only=None):
    from multiprocessing import Pool
    global job; os.makedirs(out, exist_ok=True); A0 = frame(D_, 0); h, w = A0.shape[:2]; k = w/960; pad = 40; E = heaven(h, w, pad); R = fit(A0, cv2.imread(refp)) if mode != 'solid' else None
    def job(t):
        A = frame(D_, t); s = 40*t/250; dr = 14*t/250*k                                   # bulutlar sekin suriladi
        W_ = lambda x, d: cv2.warpAffine(x, np.float32([[1, 0, -pad+d], [0, 1, -s*k]]), (w, h), borderMode=cv2.BORDER_REPLICATE); a = W_(E['a'], dr)[..., None]
        if mode == 'solid': al = np.clip(A[..., 3:4], 0, 1); bg = np.full((h, w, 3), 58/255); m = sst(.5, .6, a); bg = bg*(1-m)+122/255*m; o = srgb(np.clip(A[..., :3], 0, 1))+(1-al)*bg
        else: o = grade(A, R, W_(E['sky'], 0)*(1-a)+W_(E['cl'], dr)*a, W_(E['cap'], dr), s, mode == 'raw')
        o = cv2.resize(np.clip(o, 0, 1).astype(np.float32), (1080, 2160), interpolation=cv2.INTER_CUBIC); cv2.imwrite(f'{out}/{t:04d}.png', (np.clip(o, 0, 1)*255+.5).astype(np.uint8)[..., ::-1])
    cv2.setNumThreads(1)
    with Pool(4) as p: p.map(job, only or range(n), chunksize=3)
if __name__ == '__main__':
    if sys.argv[1] == '--video': video(sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5], sys.argv[6], [int(x) for x in sys.argv[7].split(',')] if len(sys.argv) > 7 else None)
    else:
        A = load(sys.argv[1]); h, w = A.shape[:2]; E = heaven(h, w); a = E['a'][..., None]; o = grade(A, fit(A, cv2.imread(sys.argv[3])), E['sky']*(1-a)+E['cl']*a, E['cap']); cv2.imwrite(sys.argv[2], (np.clip(o, 0, 1)*255+.5).astype(np.uint8)[..., ::-1])
