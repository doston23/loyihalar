# EXR kalit kadrlardan yakuniy kadrlar: oraliq kadrlar (chuqurlik bo'yicha), osmon, tuman, rang.
# python yig.py REJIM(solid|raw|grade) EXR_PAPKA N CHIQISH ref.png [kadrlar]
import sys, os, glob, numpy as np, cv2, OpenEXR
from multiprocessing import Pool
W, H, F = 1280, 580, 1244.
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
sst = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
def load(p):
    d = {k: c.pixels for q in OpenEXR.File(p).parts for k, c in q.channels.items()}
    g = lambda e: next(v for k, v in d.items() if e in k)
    return np.dstack([g('Combined'), g('Mist'), np.minimum(g('Depth'), 2e4)]).astype(np.float32)
def cam(i): return np.array([0, 4.1*i/250, .16*i/250]), np.arctan((90-.124*i)/F)
def to(a, i, t):                       # i-kadrni t-kadr kamerasiga ko'chirish
    if i == t: return a
    (p, th), (q, ph) = cam(i), cam(t); z = a[..., 5]
    x = (xx+.5-W/2)/F*z; y = (H/2-yy-.5)/F*z
    Y = z*np.cos(th)-y*np.sin(th)+p[1]-q[1]; Z = z*np.sin(th)+y*np.cos(th)+p[2]-q[2]
    zc = np.maximum(Y*np.cos(ph)+Z*np.sin(ph), .1); yc = -Y*np.sin(ph)+Z*np.cos(ph)
    mx, my = (2*xx-(x/zc*F+W/2-.5)).astype(np.float32), (2*yy-(H/2-yc/zc*F-.5)).astype(np.float32)
    return np.dstack([cv2.remap(a[..., k:k+3], mx, my, m, borderMode=cv2.BORDER_REPLICATE) for k, m in ((0, cv2.INTER_CUBIC), (3, cv2.INTER_LINEAR))])
def frame(D, t):
    ks = sorted(int(os.path.basename(f)[:-4]) for f in glob.glob(D+'/*.exr'))
    a = max([k for k in ks if k <= t], default=ks[0]); b = min([k for k in ks if k >= t], default=ks[-1])
    A = to(load(f'{D}/{a:04d}.exr'), a, t)
    if a != b: w = (t-a)/(b-a); A = A*(1-w)+to(load(f'{D}/{b:04d}.exr'), b, t)*w
    return A
srgb = lambda x: np.where(x < .0031308, x*12.92, 1.055*np.clip(x, 1e-6, None)**(1/2.4)-.055)
def fbm2(h, w, sx, sy, oc, seed):
    g = np.random.default_rng(seed); o = np.zeros((h, w), np.float32); a = 1.
    for i in range(oc):
        n = g.normal(size=(int(h/sy*2**i)+5, int(w/sx*2**i)+5)).astype(np.float32)
        m = np.float32([[2**i/sx, 0, 1.5], [0, 2**i/sy, 1.5]])
        o += a*cv2.warpAffine(n, m, (w, h), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT); a *= .56
    return o
def clouds():
    h, w = H+60, W; Y, X = np.mgrid[0:h, 0:w].astype(np.float32)
    n = fbm2(h, w, 270, 125, 7, 21); wx, wy = fbm2(h, w, 260, 200, 4, 5)*14, fbm2(h, w, 260, 200, 4, 6)*12
    n = cv2.remap(n, X+wx+(Y-200)*.3, Y+wy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); n = (n-n.mean())/n.std()
    return sst(-.8, 1.4, n)-.5
def basis(u, v): u, v = u/W-.5, np.minimum(v, 250)/400-.5; return np.stack([1+0*u, u, v, u*v, u*u, v*v], -1)
def zones(A):
    m = cv2.erode(A[..., 4]/np.maximum(A[..., 3], 1e-3), np.ones((1, 1))); f = sst(.30, .40, m); n = 1-sst(.0015, .010, m); return [n, np.clip(1-f-n, 0, 1), f]
LW = np.array([.3, .59, .11]); HAZE = {'raw': ((.52, .60, .76), .9), 'grade': ((.10, .24, .42), .55)}
def base(A, mode):
    c = A[..., :3]/np.maximum(A[..., 3:4], 1e-3); hc, k = HAZE[mode]; f = (1-np.exp(-np.clip(A[..., 4:5]/np.maximum(A[..., 3:4], 1e-3), 0, 1)*k))
    return srgb(np.clip(c*(1-f)+np.array(hc)*f, 0, 4))
DISC = {'cho\'qqi': (1900, [(412,130,15),(430,118,22),(438,100,17),(452,118,22),(475,115,20),(495,95,22),(520,82,26),(545,100,22),(515,108,24),(470,124,14)]),
        'tuman': (640, [(1248,226,33),(1290,235,35),(1130,252,19),(1068,262,17),(1090,272,20),(1105,300,30),(1060,305,26),(1020,325,24),(1160,320,34),(1220,325,36),(1275,300,36),(1190,300,22),
                  (975,335,24),(940,350,28),(900,365,26),(860,362,24),(825,362,25),(795,378,24),(765,390,22),(735,398,20),(715,410,14),(880,385,26),(830,395,24),(780,408,18)])}
SOFT = [(640, .95, [(1090,300,34),(1040,308,36),(985,325,38),(935,338,40),(890,362,36),(845,368,36),(800,378,34),(760,392,28),(725,402,20)], 9.),
        (640, .30, [(u, 395, 40) for u in range(430, 760, 40)], 26.), (1900, .85, [(480,100,26),(520,98,30),(550,110,24),(445,125,24),(410,175,26),(385,200,22)], 12.),
        (1900, .8, [(715,115,20),(745,130,24),(780,138,26),(815,140,20),(690,125,16)], 9.)]
def field(L, soft):
    o = np.zeros((H, W), np.float32)
    for u, v, r in L: o = np.maximum(o, 1.25-np.hypot(xx-u, yy-v)/r*.75)
    return cv2.GaussianBlur(o, (0, 0), soft) if soft else o
def move(img, y, t):                   # bulut kartasini kamera bilan surish
    k = y/(y-4.1*t/250); return cv2.warpAffine(img, np.float32([[k, 0, W/2*(1-k)], [0, k, 380*(1-k)-.124*t]]), (W, H), borderMode=cv2.BORDER_CONSTANT)
_c = {}
def cards(mode):
    if mode not in _c:
        n = fbm2(H, W, 46, 38, 6, 3); n /= n.std(); n2 = fbm2(H, W, 60, 42, 6, 4); n2 /= n2.std(); L = []
        if mode == 'solid':
            for y, d in DISC.values(): L.append((y, sst(.5, .56, field(d, 1.5)+n*.035), None))
        else:
            for y, a, d, s in SOFT:
                f = field(d, s); al = a*sst(.22, 1.05, f+n*.26*(f > .02)); hi = np.clip(.62+.22*n2+.5*(f-np.roll(np.roll(f, 9, 0), 9, 1)), 0, 1); L.append((y, al, hi))
        _c[mode] = L
    return _c[mode]
def fog(o, A, t, mode):
    m = A[..., 4]/np.maximum(A[..., 3], 1e-3); al = np.clip(A[..., 3], 0, 1)
    for y, a, hi in cards(mode):
        z = (y-40)/5000; a = move(a, y, t)*(1-al*(1-sst(z*.82, z*1.05, m)))
        if hi is None: c = np.full((H, W, 3), 122/255)
        else: h = move(hi, y, t)[..., None]; lo, hh = {'raw': ((.50, .53, .60), (.84, .85, .90)), 'grade': ((.36, .44, .53), (.90, .92, .94))}[mode]; c = np.array(lo)*(1-h)+np.array(hh)*h
        o = o*(1-a[..., None])+c*a[..., None]
    return o
def comp(A, t, mode, R, CL):
    al = np.clip(A[..., 3:4], 0, 1)
    if mode == 'solid': return fog(srgb(np.clip(A[..., :3], 0, 1))+(1-al)*58/255, A, t, mode)
    c = base(A, mode); out = 0
    lum = c@LW; sat = {'raw': (.80, .85, 1), 'grade': (.72, .8, 1)}[mode]
    for j, (z, (q, g, ql, gl)) in enumerate(zip(zones(A), R['lut'])):
        L = np.interp(lum, ql, gl)[..., None]; a = np.clip(L+(c-lum[..., None])*np.minimum(L/np.maximum(lum[..., None], .02), 3)*sat[j], 0, 1)
        b = np.stack([np.interp(c[..., k], q[k], g[k]) for k in range(3)], -1); w = (.12, .5, .9)[j]; out = out+z[..., None]*(a*(1-w)+b*w)
    s = .124*t; n = cv2.warpAffine(CL, np.float32([[1, 0, 0], [0, 1, -s+0]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    sky = basis(xx, np.minimum(yy+s, 330))@R['sky']+n[..., None]*R['amp']*(.6 if mode == 'raw' else .9); wl = .65*sst(480, 60, xx)[..., None]; sky = sky*(1-wl)+wl*np.array((.79, .84, .91) if mode == 'raw' else (.90, .95, .98))*(1+.10*n[..., None]); sky = sky*((.985, 1, 1.03) if mode == 'raw' else 1); sky[..., 0] = np.minimum(sky[..., 0], .97*sky[..., 2]); sky[..., 1] = np.maximum(sky[..., 1], (sky[..., 0]+sky[..., 2])/2.02); sky = np.where(sky > .8, .8+.17*np.tanh((sky-.8)/.17), sky)
    if mode == 'grade': out = out*(1+zones(A)[0][..., None]*sst(.12, .5, out@LW)[..., None]*np.array([.10, -.02, -.20]))
    o = np.clip(sky, 0, 1)*(1-al)+out*al; o = fog(o, A, t, mode)
    if mode == 'grade':
        b = cv2.GaussianBlur(np.clip(o-.62, 0, 1), (0, 0), 14); o = o+b*.35                    # yorug'lik taralishi
        d = np.hypot((xx-W/2)/W, (yy-H/2)/H); o = o*(1-.22*sst(.42, .75, d))[..., None]
    e = 1-sst(26, 33, np.hypot(xx-737, yy-250)); return o+(.018*e)[..., None]                  # linza dog'i
def fit(A, ref, mode, CL):
    ref = ref[..., ::-1].astype(np.float32)/255; c = base(A, mode); lut = []; qs = np.array([0, .01, .04, .1, .2, .35, .5, .65, .8, .9, .96, .99, 1])
    ok = A[..., 3] > .98
    for z in zones(A):
        m = ok & (z > .9); a, b = c[m], ref[m]
        q = [np.maximum.accumulate(np.quantile(a[:, k], qs)+np.arange(13)*1e-4) for k in range(3)]; g = [np.quantile(b[:, k], qs) for k in range(3)]; ql = np.maximum.accumulate(np.quantile(a@LW, qs)+np.arange(13)*1e-4); gl = np.quantile(b@LW, qs)
        if len(lut) == 2: gl[:3] = gl[3]; [x.__setitem__(slice(0, 3), x[3]) for x in g]
        lut.append((q, g, ql, gl))
    m = cv2.erode((A[..., 3] < .02).astype(np.uint8), np.ones((9, 9))) > 0; m &= yy < 235; m |= (xx < 330) & (yy < 215) & (ref.min(-1) > .55)
    B = basis(xx[m], yy[m]); sky = np.linalg.lstsq(B, ref[m], rcond=None)[0]; res = ref[m]-B@sky
    res = np.clip(res, -.3, .3); amp = res.std(0)/CL[:H][m].std()*1.3; return dict(lut=lut, sky=sky, amp=amp)
if __name__ == '__main__':
    mode, D, N, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]; os.makedirs(out, exist_ok=True); CL = clouds(); R = None
    if mode != 'solid': R = fit(frame(D, 0), cv2.imread(sys.argv[5]), mode, CL)
    def job(t): cv2.imwrite(f'{out}/{t:04d}.png', (np.clip(comp(frame(D, t), t, mode, R, CL), 0, 1)*255+.5).astype(np.uint8)[..., ::-1]); return t
    cv2.setNumThreads(1)
    with Pool(4) as p: p.map(job, [int(x) for x in sys.argv[6].split(',')] if len(sys.argv) > 6 else range(N), chunksize=2)
