# EXR -> yakuniy kadr: osmon, hajmli bulutlar, havo tumani, rang.
# rasm:  python vodiy_yig.py kirish.exr chiqish.png ref.jpg
# video: python vodiy_yig.py --video solid|raw|grade EXR_PAPKA KADRLAR_SONI CHIQISH ref.jpg [kadrlar|-] [HARAKAT_PAPKA]   (harakat: shamol, suv, bulut)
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
    return np.dstack([cv2.remap(a[..., j:j+3], mx.astype(np.float32), my.astype(np.float32), f, borderMode=cv2.BORDER_REPLICATE) for j, f in ((0, cv2.INTER_CUBIC), (3, cv2.INTER_LINEAR), (6, cv2.INTER_LINEAR)) if j < a.shape[2]])
def frame(D_, t, M_=None):
    load_ = lambda i: np.dstack([load(f'{D_}/{i:04d}.exr')]+([load(f'{M_}/{i:04d}.exr')[..., :3]] if M_ else []))
    ks = sorted(int(os.path.basename(f)[:-4]) for f in glob.glob(D_+'/*.exr')); a = max([k for k in ks if k <= t]); b = min([k for k in ks if k >= t]); A = to(load_(a), a, t)
    if a != b: q = (t-a)/(b-a); A = A*(1-q)+to(load_(b), b, t)*q
    return A
# ---------- shamol va suv ----------
RIV = np.array([(880,1030),(845,1045),(805,1068),(775,1088),(735,1102),(690,1112),(640,1130),(590,1152),(540,1176),(505,1192),(460,1212),(425,1238),(350,1275),(270,1300),(200,1290)], float)
def flow(h, w, t):        # daryo oqimi: 4.5 m/s, ekranda px/kadr
    k = w/960; q = np.linspace(0, 14, 113); u, v = [np.interp(q, range(15), RIV[:, i]) for i in (0, 1)]; y = np.exp(np.interp(v, [1000, 1080, 1150, 1235, 1300, 1400], np.log([195, 125, 92, 62, 38, 20])))
    X, Z = (u-480)/1400*y, (820-v)/1400*y; ds = np.hypot(np.gradient(X), np.gradient(y)); y2 = y-.8*t/250; U, V = 480+X*1400/y2, 820-Z*1400/y2-40*t/250
    fu, fv = [cv2.GaussianBlur((np.gradient(a)/ds)[:, None], (1, 9), 2)[:, 0]*4.5/30 for a in (U, V)]
    gx, gy_ = np.meshgrid(np.arange(0, 960, 8), np.arange(960, 1340, 8)); W_ = np.exp(-((gx[..., None]-U)**2+(gy_[..., None]-V)**2)/(2*22.**2))+1e-12; o = [((W_*f).sum(-1)/W_.sum(-1)).astype(np.float32) for f in (fu, fv)]
    xx, yy = np.meshgrid((np.arange(w)/k).astype(np.float32), (np.arange(h)/k).astype(np.float32)); return [cv2.remap(a, xx/8, (yy-960)/8, 1, borderMode=cv2.BORDER_REPLICATE)*k for a in o]
def harakat(A, t):
    h, w = A.shape[:2]; k = w/960; T = t/30; G = lambda a, r: cv2.GaussianBlur(a.astype(np.float32), (0, 0), r*k); A, M = A[..., :6], A[..., 6:]; dep = np.maximum(A[..., 5], 1.); xx, yy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    # suv: ikki fazali oqim, qirg'oq va shoxlar joyida qoladi
    m = np.clip(M[..., 2], 0, 1); y0, y1 = int(940*k), int(1340*k); sl = slice(y0, y1); mw = m[sl]; fx, fy = [a[sl] for a in flow(h, w, t)]; per = 22.; src = A[sl, :, :3]; bl = lambda a, r: np.dstack([G(a[..., i], r) for i in range(a.shape[2])])
    hard = (mw > .97).astype(np.float32); near = bl(src*hard[..., None], 2.5)/(G(hard, 2.5)[..., None]+1e-4); wide = bl(src*hard[..., None], 9)/(G(hard, 9)[..., None]+1e-5); ok = sst(.02, .25, G(hard, 2.5))[..., None]; base = (near*ok+wide*(1-ok)); fill = src*hard[..., None]+base*(1-hard[..., None])
    off = fbm(xx[sl], yy[sl], 0, .02/k, 2, 7)*.9; acc = 0; nn = 0
    for ph in (0., .5):
        p = (t/per+ph+off) % 1.; wt = (1-np.abs(2*p-1))[..., None]; d = (p-.5)*per; mx, my = (xx[sl]-fx*d).astype(np.float32), (yy[sl]-y0-fy*d).astype(np.float32)
        acc = acc+wt*(cv2.remap(fill, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)-cv2.remap(base, mx, my, 1, borderMode=cv2.BORDER_REPLICATE)); nn = nn+wt**2
    wat = base+acc/np.sqrt(nn); A = A.copy(); A[sl, :, :3] = src*(1-mw[..., None])+np.clip(wat, 0, None)*mw[..., None]
    # shamol: past chastotali shabada to'lqini (chapdan o'ngga) + barglarning mayda titrashi
    q = 4; sm = lambda a: cv2.resize(a.astype(np.float32), (w//q, h//q), interpolation=cv2.INTER_AREA); up = lambda a: cv2.resize(a.astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    y = sm(np.minimum(cv2.medianBlur(dep.astype(np.float32), 5), 3000)); x = (sm(xx)/k-480)/1400*y; z = -(sm(yy)/k-820+40*t/250)/1400*y; Y = y+.8*t/250; r = np.maximum(y/12, 1)**.6      # uzoqda to'lqin yirikroq
    gust = sst(-.45, .55, fbm(x-2.6*T, Y*.7, 0*x, .16, 3, 201)); osc = np.sin(2*np.pi*.42*T-(1.1*x+.5*Y)/r+3.5*fbm(x, Y, z, .35, 2, 202)); osc2 = np.sin(2*np.pi*.93*T-(2.3*x-.8*Y)/r+5*fbm(x, Y, z, .8, 2, 203))
    B_ = up(.45*gust+.40*(.35+.65*gust)*osc+.15*(.3+.7*gust)*osc2); xs, ys = sm(xx)/k, sm(yy)/k+40*t/250; f1, f2 = [up(fbm(xs, ys, np.full(xs.shape, T*2.3/.055), .055, 2, s_)*(.45+.75*gust)) for s_ in (204, 205)]
    px = 1400*k/dep; bend, fl = G(M[..., 0]*px, 2.), G(M[..., 1]*px, 2.); bend = bend*(1+.6*sst(0, .8*k, fl)); fl = fl*1.35; dx = bend*B_*.95+fl*f1*1.5; dy = fl*f2*1.2+np.abs(bend*B_)*.10
    mx, my = xx-dx, yy-dy; R_ = lambda a, f: cv2.remap(a, mx.astype(np.float32), my.astype(np.float32), f, borderMode=cv2.BORDER_REFLECT_101)
    dx, dy = R_(dx, 1), R_(dy, 1); mx, my = xx-dx, yy-dy; A = np.dstack([R_(A[..., :3], cv2.INTER_CUBIC), R_(A[..., 3:], cv2.INTER_LINEAR)])
    A[..., :3] = np.clip(A[..., :3], 0, None)*(1+.16*sst(.5, 4, bend/k)*(B_-.25))[..., None]; return A      # egilgan maysa biroz yaltiraydi
def video(mode, D_, n, out, refp, only=None, M_=None):
    from multiprocessing import Pool
    global job; os.makedirs(out, exist_ok=True); A0 = frame(D_, 0); h, w = A0.shape[:2]; k = w/960; pad = 80; E = heaven(h, w, pad); R = fit(A0, cv2.imread(refp)) if mode != 'solid' else None
    def job(t):
        A = frame(D_, t, M_); s = 40*t/250; dr = (34 if M_ else 14)*t/250*k                                   # bulutlar sekin suriladi
        if M_: A = harakat(A, t); X_, Y_ = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); us, vs = X_[::8, ::8]/k-dr/k, Y_[::8, ::8]/k+s; mo = [cv2.resize((fbm(us, vs, np.full(us.shape, t/30*.09/.012), .012, 3, z_)-fbm(us, vs, 0*us, .012, 3, z_)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)*16*k for z_ in (301, 302)]
        W_ = lambda x, d: cv2.warpAffine(x, np.float32([[1, 0, -pad+d], [0, 1, -s*k]]), (w, h), borderMode=cv2.BORDER_REPLICATE) if not M_ or d == 0 else cv2.remap(x, X_+pad-d+mo[0], Y_+s*k+mo[1], 1, borderMode=cv2.BORDER_REPLICATE); a = W_(E['a'], dr)[..., None]
        if mode == 'solid': al = np.clip(A[..., 3:4], 0, 1); bg = np.full((h, w, 3), 58/255); m = sst(.5, .6, a); bg = bg*(1-m)+122/255*m; o = srgb(np.clip(A[..., :3], 0, 1))+(1-al)*bg
        else: o = grade(A, R, W_(E['sky'], 0)*(1-a)+W_(E['cl'], dr)*a, W_(E['cap'], dr), s, mode == 'raw')
        if M_: c_ = round(8*k); o = o[2*c_:h-2*c_, c_:w-c_]      # shamolda chetlar ko'rinmasin
        o = cv2.resize(np.clip(o, 0, 1).astype(np.float32), (1080, 2160), interpolation=cv2.INTER_CUBIC); cv2.imwrite(f'{out}/{t:04d}.png', (np.clip(o, 0, 1)*255+.5).astype(np.uint8)[..., ::-1])
    cv2.setNumThreads(1)
    with Pool(4) as p: p.map(job, only or range(n), chunksize=3)
if __name__ == '__main__':
    if sys.argv[1] == '--video': video(sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5], sys.argv[6], [int(x) for x in sys.argv[7].split(',')] if len(sys.argv) > 7 and sys.argv[7] != '-' else None, sys.argv[8] if len(sys.argv) > 8 else None)
    else:
        A = load(sys.argv[1]); h, w = A.shape[:2]; E = heaven(h, w); a = E['a'][..., None]; o = grade(A, fit(A, cv2.imread(sys.argv[3])), E['sky']*(1-a)+E['cl']*a, E['cap']); cv2.imwrite(sys.argv[2], (np.clip(o, 0, 1)*255+.5).astype(np.uint8)[..., ::-1])
