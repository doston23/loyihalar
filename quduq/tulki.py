"""Tulki: ikki oyoqda yuradi, to'xtaydi, ko'zani yaltiratadi, ko'z qisadi."""
import subprocess, sys, wave
import cv2, numpy as np
import yurish as Y
from yurish import sm, W, H, S, FPS
DUR, T, L0, L1 = 6.0, 1.0, 3.3, 4.0          # L0-L1: sekinlab to'xtash
TEZ, SC, X0, YER = 160., .74, 215, 1095
P = 90

_i = np.arange(int(DUR*240)+2)/240.
_v = 1-sm((_i-L0)/(L1-L0)); _m = np.cumsum(_v)/240
yol = lambda t: float(np.interp(t, _i, _m))   # bosib o'tilgan "yurish vaqti"
tez = lambda t: float(np.interp(t, _i, _v))

def niqob(sh, p):
    m = np.zeros(sh[:2], np.uint8); cv2.fillPoly(m, [np.int32(p)+P], 1); return m

im = cv2.copyMakeBorder(cv2.imread("tulki.png", -1), P, P, P, P, cv2.BORDER_CONSTANT)
sh = im.shape; A0 = im[..., 3].copy()
# --- dum: oyoq ostidagi joyi bo'yab to'ldiriladi
chap = [(122, 425), (174, 425), (172, 498), (160, 520), (146, 552), (144, 585), (137, 612), (134, 652), (140, 662), (140, 690), (96, 690), (96, 664),
        (104, 655), (110, 648), (120, 610), (121, 570), (131, 548), (126, 510), (121, 480), (117, 455)]
ong = [(174, 425), (240, 425), (240, 520), (200, 560), (215, 630), (262, 655), (262, 690), (190, 690), (180, 610), (162, 572), (172, 498)]
mc, mo = niqob(sh, chap), niqob(sh, ong)
dum_soha = niqob(sh, [(148, 360), (0, 420), (0, 690), (172, 690), (172, 590), (150, 585), (150, 400)])
korin = ((A0 > 200) & (dum_soha > 0) & (mc == 0)).astype(np.uint8)
korin &= niqob(sh, [(141, 365), (122, 400), (121, 430), (115, 455), (119, 480), (125, 510), (131, 548), (121, 570), (120, 610), (112, 650), (136, 650), (139, 610),
                    (144, 584), (172, 584), (172, 690), (0, 690), (0, 420)])
och = niqob(sh, [(124, 505), (134, 540), (128, 572), (112, 560), (114, 540)]); och = cv2.dilate(och, np.ones((11, 11), np.uint8)); korin &= 1-och   # dum-oyoq orasidagi fon
toldir = (niqob(sh, [(122, 400), (150, 400), (150, 590), (140, 660), (100, 658), (112, 560)]) | och) & (1-korin)
rang = cv2.inpaint(im[..., :3], ((toldir | (A0 < 200)) & 1).astype(np.uint8), 7, cv2.INPAINT_TELEA)
_f = im[..., :3].astype(np.float32); _h = np.roll(_f-cv2.GaussianBlur(_f, (0, 0), 7), (-12, 48), (0, 1))  # mo'yna chiziqlari
_tk = cv2.GaussianBlur(toldir.astype(np.float32), (0, 0), 2)[..., None]
rang = np.clip(rang+_h*_tk*.9, 0, 255)
da = np.maximum(A0*korin, toldir*255).astype(np.float32); da = cv2.GaussianBlur(da, (0, 0), .7)
def qatlam(c, a): a = a.astype(np.float32)[..., None]; return np.dstack([c.astype(np.float32)*a/255, a])
yy0 = np.arange(sh[0])[:, None]-P
DUM = qatlam(rang, da)
CHAP, ONG = qatlam(im[..., :3], A0*mc), qatlam(im[..., :3], A0*mo)
TANA = qatlam(im[..., :3], A0*(1-mc)*(1-mo)*(1-korin)*(1-och*(yy0 > 480)))
_k = np.zeros(sh[:2], np.uint8); cv2.ellipse(_k, (172+P, 114+P), (25, 18), 32, 0, 360, 255, -1)
YUMUQ = cv2.inpaint(im[..., :3], _k, 5, cv2.INPAINT_TELEA).astype(np.float32)
YUMUQ = qatlam(np.clip(YUMUQ+np.roll(_f-cv2.GaussianBlur(_f, (0, 0), 3), (-150, 40), (0, 1))*.8*(_k[..., None] > 0), 0, 255), A0)
_e = np.zeros(sh[:2], np.uint8); cv2.ellipse(_e, (176+P, 430+P), (47, 58), 0, 0, 360, 1, -1)
CHANOQ = qatlam(im[..., :3], A0*np.maximum(_e*niqob(sh, [(0, 424), (300, 424), (300, 520), (0, 520)]), niqob(sh, [(126, 414), (240, 414), (240, 434), (126, 434)])))
yy, xx = np.mgrid[0:sh[0], 0:sh[1]].astype(np.float32); xx -= P; yy -= P
R = lambda a, x, y: cv2.remap(a, (x+P).astype(np.float32), (y+P).astype(np.float32), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))

def bur(x, y, w, a, px, py):
    r = np.deg2rad(-a)*w; c, n = np.cos(r), np.sin(r)
    return px+c*(x-px)-n*(y-py), py+n*(x-px)+c*(y-py)
def soha(x, y, cx, cy, rx, ry): return sm((1.5-np.sqrt(((x-cx)/rx)**2+((y-cy)/ry)**2))/.8)

def qovoq(a, x, y, rx, ry, bu, sil, yop):
    """yop: 0 ochiq, 1 yumuq; bu - ko'z qiyaligi; sil - mo'yna namunasi siljishi."""
    if yop <= .02: return a
    X, Yy = xx-x, yy-y; c, n = np.cos(np.deg2rad(bu)), np.sin(np.deg2rad(bu))
    u, v = (c*X+n*Yy)/rx, (-n*X+c*Yy)/ry
    chek = -1+2*yop*(1-.35*u*u)
    m = np.clip((1-np.sqrt(u*u+v*v))*ry*.8+.5, 0, 1)*np.clip((chek-v)*ry+.5, 0, 1)
    q = np.clip(2.1-np.abs(v-chek)*ry, 0, 1)*np.clip((1.02-np.sqrt(u*u+np.minimum(v, chek)**2))*ry, 0, 1)
    a = a*(1-m[..., None])+(YUMUQ if sil is None else np.roll(a, (-sil[1], -sil[0]), (0, 1)))*m[..., None]
    return a*(1-q[..., None])+np.float32([22, 28, 40, 255])*q[..., None]

def oyoq(q, f, g, son, hok):
    A, K = 16*g, 42*g
    if f < .6: th, ph = -A+2*A*f/.6, 0.
    else: u = (f-.6)/.4; th, ph = A-2*A*float(sm(u)), K*np.sin(np.pi*u)**1.2
    x, y = bur(xx, yy, sm((yy-son[1])/85), th, *son)
    x, y = bur(x, y, sm((y-hok[1]+24)/48), ph, *hok)
    return R(q, x, y)

def tulki(t):
    f, g = yol(t)/T, tez(t); w2 = 2*np.pi*f; s = np.sin
    kor = float(sm((t-4.0)/.5))                     # ko'zani ko'rsatish
    nafas = (1-g)*s(2*np.pi*t/2.4)
    out = np.zeros(sh, np.float32)
    def ust(a): nonlocal out; out = a+out*(1-a[..., 3:]/255)
    a = 5*g*s(w2+.6)+(1-g)*7*s(2*np.pi*t/1.5)
    x, y = bur(xx, yy, sm((yy-395)/150), a, 140, 400); x, y = bur(x, y, sm((y-540)/120), a*.9, 90, 540)
    ust(R(DUM, x, y))
    ust(CHANOQ)
    ust(oyoq(ONG, (f+.5) % 1, g, (200, 425), (176, 566)))
    ust(oyoq(CHAP, f % 1, g, (148, 425), (134, 566)))
    b = TANA
    pirp = lambda c, d=.13: float(np.exp(-((t-c)/d)**4))
    b = qovoq(b, 172, 114, 22, 16, 32, None, max(pirp(1.3, .09), pirp(5.0, .33)))
    b = qovoq(b, 216, 133, 9, 10, -10, (-21, -8), pirp(1.3, .09))
    x, y = xx, yy
    bosh = 3*g*s(2*w2+.4)+1.5*nafas-5*kor+4*pirp(5.0, .5)
    x, y = bur(x, y, soha(x, y, 170, 100, 82, 110), bosh, 150, 195)
    x, y = bur(x, y, soha(x, y, 130, 48, 24, 46), 3*g*s(2*w2)-9*pirp(4.45, .12), 138, 92)
    x, y = bur(x, y, soha(x, y, 220, 76, 18, 28), 3*g*s(2*w2+1)+9*pirp(4.5, .12), 212, 102)
    ko = 1.6*g*s(2*w2)-6.5*kor+.6*nafas
    w = soha(x, y, 205, 300, 92, 95)
    x, y = bur(x, y, w, ko, 120, 320)
    ust(R(b, x, y))
    return out, ko

def nur(f, cx, cy, k, r=300):
    if k <= 0: return f
    x0, x1, y0, y1 = max(0, int(cx-r)), min(W, int(cx+r)), max(0, int(cy-r)), min(H, int(cy+r))
    Yy, X = np.mgrid[y0:y1, x0:x1].astype(np.float32); X -= cx; Yy -= cy
    n = .55*np.exp(-(X*X+Yy*Yy)/3600)+np.exp(-abs(X)/55-abs(Yy)/4)+np.exp(-abs(Yy)/55-abs(X)/4)+.5*np.exp(-abs(X+Yy)/26-abs(X-Yy)/5)+.5*np.exp(-abs(X-Yy)/26-abs(X+Yy)/5)
    f[y0:y1, x0:x1] += (k*n)[..., None]*np.float32([215, 245, 255]); return f

def kadr(t):
    d = yol(t); f = Y.fon(d*TEZ/Y.TEZ)
    kir = -60*(1-float(sm(t/1.2)))                  # chapdan biroz kirib keladi
    x = X0+kir; oy = 680
    s = np.zeros((H//4, W//4), np.float32)
    cv2.ellipse(s, (int((x+150*SC)*S/4), int((YER-4)*S/4)), (int(125*SC*S/4), int(12*S/4)), 0, 0, 360, 1, -1)
    f *= 1-cv2.resize(cv2.GaussianBlur(s, (0, 0), 4), (W, H))[..., None]*np.float32([.55, .48, .42])
    bob = -7*tez(t)*abs(np.sin(2*np.pi*d/T+.9))
    sp, ko = tulki(t)
    M = np.float32([[SC*S, 0, (x-P*SC)*S], [0, SC*S, (YER-(oy+P)*SC+bob)*S]])
    a = cv2.warpAffine(sp, M, (W, H), flags=cv2.INTER_CUBIC); al = np.clip(a[..., 3:], 0, 255)/255
    f = f*(1-al)+np.clip(a[..., :3], 0, 255)
    r = np.deg2rad(ko); jx, jy = 226-120, 258-320   # ko'za yelkasidagi yaltirash
    jx, jy = 120+np.cos(r)*jx-np.sin(r)*jy, 320+np.sin(r)*jx+np.cos(r)*jy
    k = .45*max(0, np.sin(2*np.pi*t/1.3))**4+np.exp(-((t-4.55)/.22)**2)
    f = nur(f, (x+jx*SC)*S, (YER+(jy-oy)*SC+bob)*S, k)
    l = np.zeros((H//2, W//2), np.float32)
    for cx, cy, v, q, c in Y.CH:
        X = ((cx-d*(.2+.3*v)-t*.06) % 1.1-.05)*W/2; yc = (.5+.5*cy+.01*np.sin(3*t+9*c))*H/2
        cv2.line(l, (int(X), int(yc)), (int(X+5+12*v), int(yc-1)), float(.2+.5*c), 1+int(q > .8), cv2.LINE_AA)
    l = cv2.resize(cv2.GaussianBlur(l, (0, 0), 1), (W, H))[..., None]*.55
    f = np.clip(f*(1-l)+np.float32([195, 228, 250])*l, 0, 255).astype(np.uint8)
    z = 1+.42*float(sm((t-3.6)/1.5)); fx, fy = 545, 1010   # kamera yaqinlashadi
    return cv2.warpAffine(f, np.float32([[z, 0, fx-fx*z], [0, z, fy-fy*z]]), (W, H), flags=cv2.INTER_CUBIC)

def ovoz(yol_f):
    rng = np.random.default_rng(5); sr = 44100; n = int(sr*DUR); a = np.zeros(n); t = np.arange(n)/sr
    sp = np.fft.rfft(rng.standard_normal(n)); fr = np.fft.rfftfreq(n, 1/sr)
    shm = np.fft.irfft(sp*np.exp(-((fr-380)/330)**2), n); a += .11*shm/np.abs(shm).max()*(.6+.4*np.sin(2*np.pi*t/3.3))
    def nota(t0, f, d, v, h):
        i = int(t0*sr); m = min(n-i, int(5*d*sr))
        if i < 0 or m <= 0: return
        tt = np.arange(m)/sr; a[i:i+m] += v*sum(w*np.sin(2*np.pi*f*r*tt)*np.exp(-tt/d*r**.5) for r, w in h)*np.minimum(1, tt/.003)
    for k in range(8):                              # panja: har yarim qadamda
        if k*T/2 > _m[-1]: break
        i = int(np.interp(k*T/2, _m, _i)*sr); m = min(n-i, 4000); tt = np.arange(m)/sr
        z = np.convolve(rng.standard_normal(m), np.ones(20)/20, "same"); a[i:i+m] += .5*z*np.exp(-tt/.03)*np.minimum(1, tt/.004)
    piz = [(1, 1), (2, .45), (3, .2)]; sh_ = [(1, 1), (2.01, .4), (3.9, .2)]
    for i, x in enumerate([146.8, 220, 207.7, 220, 174.6, 164.8, 155.6]): nota(i*.5, x, .16, .30, piz)   # ayyor pitsikato
    for i, x in enumerate([587.3, 554.4, 587.3, 698.5, 659.3, 622.3]): nota(i*.5+.25, x, .11, .10, piz)
    for i, x in enumerate([1174.7, 1480, 1760, 2349.3]): nota(4.35+i*.07, x, .55, .09, sh_)               # yaltirash
    nota(5.0, 440, .12, .2, piz); nota(5.14, 415.3, .3, .2, piz); nota(5.0, 110, .5, .16, piz)            # ko'z qisish
    a *= np.minimum(1, (DUR-t)/.35); a *= .8/np.abs(a).max()
    with wave.open(yol_f, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes())

if __name__ == "__main__":
    if sys.argv[1] == "-k":
        cv2.imwrite(sys.argv[2], np.hstack([cv2.resize(kadr(float(x))[500:1800], (540, 650), interpolation=cv2.INTER_AREA) for x in sys.argv[3:]])); sys.exit()
    from multiprocessing import get_context
    ovoz(sys.argv[2])
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", sys.argv[2],
        "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sys.argv[1]], stdin=subprocess.PIPE)
    with get_context("spawn").Pool(4, initializer=cv2.setNumThreads, initargs=(1,)) as po:
        for f in po.imap(kadr, [i/FPS for i in range(int(DUR*FPS))], chunksize=4): p.stdin.write(f.tobytes())
    p.stdin.close(); sys.exit(p.wait())
