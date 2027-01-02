"""Kesilgan qahramonlarni yurgizadi: bo'g'inli oyoqlar, bosh, quloq, dum, ko'z; fon parallaks."""
import subprocess, sys, wave
import cv2, numpy as np
W, H, FPS, DUR, S = 1080, 1920, 30, 6.0, 1.5
T = 1.0                        # bitta qadam davri, soniya
TEZ = 128.0                    # yer tezligi, 720 birlikda px/s
sm = lambda a: (lambda u: u*u*(3-2*u))(np.clip(a, 0, 1))
osc = lambda a, p, f=0.: (lambda t: a*np.sin(2*np.pi*(t/p)+f))

class Qahramon:
    def __init__(s, fayl, teskari, oyoq, qism, koz, soya):
        im = cv2.imread(fayl, -1).astype(np.float32)
        for x0, y0, x1, y1 in soya: im[y0:y1, x0:x1, 3] = 0
        s.w0 = im.shape[1]
        P = 90
        im = cv2.copyMakeBorder(im, P, P, P, P, cv2.BORDER_CONSTANT)
        im[..., :3] *= im[..., 3:]/255
        s.P, s.im, s.teskari, s.qism, s.koz = P, im, teskari, qism, koz
        s.h, s.w = im.shape[:2]
        s.Y, s.X = np.mgrid[0:s.h, 0:s.w].astype(np.float32); s.X -= P; s.Y -= P
        s.oyoq, tana = [], im.copy()
        for o in oyoq:
            m = np.zeros(im.shape[:2], np.uint8)
            cv2.fillPoly(m, [np.int32(o["poly"])+P], 1, cv2.LINE_8)
            q = im*m[..., None]; s.oyoq.append((o, q)); tana[m > 0] = 0
            # oyoq tepasi tana ostida davom etadi, chok ko'rinmasin
        s.tana = tana
    def chiz(s, t, faza):
        yon = 1 if not s.teskari else -1
        # umumiy qismlar (bosh, quloq, dum)
        mx, my = s.X.copy(), s.Y.copy()
        for cx, cy, rx, ry, px, py, a in s.qism:
            d = np.sqrt(((s.X-cx)/rx)**2+((s.Y-cy)/ry)**2); w = sm((1.5-d)/.8)
            r = np.deg2rad(-a(t)); c, n = np.cos(r), np.sin(r)
            mx += w*((c-1)*(s.X-px)-n*(s.Y-py)); my += w*(n*(s.X-px)+(c-1)*(s.Y-py))
        im = s.tana
        ko = s.pirpir(im, t)
        R = lambda a, x, y: cv2.remap(a, (x+s.P).astype(np.float32), (y+s.P).astype(np.float32), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        out = np.zeros_like(im); tana = R(ko, mx, my)
        def ust(a): nonlocal out; out = a+out*(1-a[..., 3:]/255)
        def oyoq(o, q):
            f = (faza+o["f"]) % 1; A = o["A"]
            if f < .6: th, ph = -A+2*A*f/.6, 0.
            else:
                u = (f-.6)/.4; th, ph = A-2*A*sm(u), o["K"]*np.sin(np.pi*u)**1.3
            th, ph = np.deg2rad(th)*yon, np.deg2rad(ph)*yon
            (hx, hy), (kx, ky) = o["son"], o["tizza"]
            a = -th*sm((s.Y-hy)/o["r"]); c, n = np.cos(a), np.sin(a)
            x, y = hx+c*(s.X-hx)-n*(s.Y-hy), hy+n*(s.X-hx)+c*(s.Y-hy)
            a = -ph*sm((y-ky+22)/44); c, n = np.cos(a), np.sin(a)
            return R(q, kx+c*(x-kx)-n*(y-ky), ky+n*(x-kx)+c*(y-ky))
        for o, q in s.oyoq:
            if o["orqa"]: ust(oyoq(o, q))
        ust(tana)
        for o, q in s.oyoq:
            if not o["orqa"]: ust(oyoq(o, q))
        return out[:, ::-1] if s.teskari else out
    def pirpir(s, im, t):
        v, davr, rang, kozlar = s.koz
        u = ((t+v) % davr)/.22
        if u >= 1: return im
        yop = np.sin(np.pi*u)**.5; im = im.copy()
        for x, y, rx, ry in kozlar:
            x, y = x+s.P, y+s.P
            m = np.zeros(im.shape[:2], np.float32)
            cv2.ellipse(m, (x, y), (rx, ry), 0, 0, 360, 1, -1, cv2.LINE_AA)
            m[int(y-ry+2*ry*yop):] = 0
            qx, qy = rang[(x-s.P, y-s.P)]
            teri = np.roll(im, (-qy, -qx), (0, 1))  # qovoq: yonidagi mo'yna
            im = im*(1-m[..., None])+teri*m[..., None]
            yy = int(y-ry+2*ry*yop); k = (yy-y)/ry; dx = int(rx*max(0, 1-k*k)**.5)
            cv2.ellipse(im, (x, yy-2), (max(dx, 3), 4), 0, 0, 180, (30, 32, 40, 255), 2, cv2.LINE_AA)
        return im

def O(poly, son, tizza, f, orqa, A=13, K=34, r=75): return dict(poly=poly, son=son, tizza=tizza, f=f, orqa=orqa, A=A, K=K, r=r)
ESHAK = Qahramon("eshak.png", False, [
    O([(98, 462), (122, 458), (205, 470), (205, 690), (110, 690), (110, 640), (101, 610)], (155, 455), (130, 535), .5, True),
    O([(300, 462), (385, 440), (385, 690), (296, 690)], (338, 440), (332, 545), .75, True),
    O([(48, 440), (120, 462), (98, 480), (100, 610), (109, 640), (109, 690), (40, 690)], (88, 430), (76, 525), 0., False),
    O([(212, 470), (275, 470), (275, 690), (205, 690)], (246, 440), (246, 545), .25, False)],
   [(405, 200, 110, 150, 320, 290, osc(3.2, T/2)), (395, 75, 40, 75, 370, 145, osc(5, T/2, .9)), (460, 90, 45, 42, 420, 130, osc(6, T/2, 1.4)),
    (333, 400, 26, 36, 333, 362, osc(13, T/2, .5)), (28, 470, 26, 85, 42, 360, osc(7, T, .4))],
   (1.1, 2.7, {(395, 208): (22, -48), (459, 201): (-22, -45)}, [(395, 208, 19, 14), (459, 201, 7, 12)]),
   [(271, 655, 314, 692), (373, 664, 515, 692)])
BOTALOQ = Qahramon("botaloq.png", True, [
    O([(85, 325), (150, 330), (150, 580), (40, 580)], (118, 310), (112, 430), .75, True),
    O([(235, 318), (300, 352), (326, 400), (322, 580), (235, 580)], (275, 325), (305, 415), .5, True, K=26),
    O([(151, 325), (215, 325), (215, 580), (140, 580)], (178, 305), (172, 430), .25, False),
    O([(290, 325), (360, 340), (395, 400), (395, 580), (323, 580), (327, 400)], (322, 310), (352, 410), 0., False, K=26)],
   [(95, 85, 95, 100, 110, 210, osc(4, T*.4)), (150, 88, 20, 20, 138, 90, osc(10, T*.8)), (355, 320, 14, 45, 350, 280, osc(8, T)), (45, 235, 12, 30, 45, 210, osc(14, T*.8))],
   (.2, 1.9, {(102, 80): (-28, -36), (38, 66): (30, -22)}, [(102, 80, 15, 15), (38, 66, 6, 8)]),
   [(112, 545, 142, 580), (297, 545, 325, 580)])

# ---------- fon ----------
k1 = cv2.imread("kadrlar/01.png")
def pan(y0, y1, x1, blur=0):
    a = cv2.resize(k1[y0:y1, :x1], None, fx=2.25, fy=2.25, interpolation=cv2.INTER_CUBIC)
    a = cv2.addWeighted(a, 1.35, cv2.GaussianBlur(a, (0, 0), 3), -.35, 0)
    return np.hstack([a, a[:, ::-1]]).astype(np.float32)
OSMON, ORTA = pan(0, 402, 720), pan(448, 632, 276)[:, :621]
ORTA = cv2.resize(ORTA, None, fx=1.35, fy=1.35, interpolation=cv2.INTER_CUBIC)
# yer: 2-kadrning butasiz toza qumi, rangi 1-kadrga moslangan
_y = cv2.resize(cv2.imread("kadrlar/02.png")[1640:2064, 470:900], None, fx=1.62, fy=1.62, interpolation=cv2.INTER_CUBIC).astype(np.float32)
_r = k1[880:1000, 200:330].reshape(-1, 3)
YER = (_y-_y.reshape(-1, 3).mean(0))*.85+_r.mean(0)*.75+_y.reshape(-1, 3).mean(0)*.25
def ulash(a, n):
    """Chap va o'ng chetini erib o'tadigan qilib, uzluksiz lentaga aylantiradi."""
    w = sm(np.arange(n)/n)[None, :, None].astype(np.float32); b = a[:, n:].copy()
    b[:, -n:] = a[:, -n:]*(1-w)+a[:, :n]*w
    return b
def qat(p, dx):
    i = int(np.floor(dx)); f = dx-i; n = p.shape[1]
    ix = np.arange(i, i+W+1) % n; a = p[:, ix]
    return a[:, :-1]*(1-f)+a[:, 1:]*f
ORTA, YER = ulash(ORTA, 160), ulash(YER, 160)
def fon(t):
    d = TEZ*S*t; f = np.zeros((H, W, 3), np.float32)
    o, m, g = qat(OSMON, d*.03+150), qat(ORTA, d*.3), qat(YER, d)
    y1 = 905; y2 = H-g.shape[0]
    f[y1-o.shape[0]:y1] = o; f[:y1-o.shape[0]+1] = o[0]
    def qosh(a, y, e):
        w = np.ones((a.shape[0], 1, 1), np.float32); w[:e, 0, 0] = sm(np.arange(e)/e)
        n = min(a.shape[0], H-y); f[y:y+n] = f[y:y+n]*(1-w[:n])+a[:n]*w[:n]
    qosh(m, y1-60, 30); qosh(g, y2, 130)
    return f
rng = np.random.default_rng(3); CH = rng.random((120, 5))

def qoy(f, sp, q, x, yer, sc, bob):
    """sp - sprayt; x - chap chet, yer - tuyoq chizig'i (720 birlik)."""
    oy = (q.h-2*q.P)-9
    M = np.float32([[sc*S, 0, (x-q.P*sc)*S], [0, sc*S, (yer-(oy+q.P)*sc+bob)*S]])
    a = cv2.warpAffine(sp, M, (W, H), flags=cv2.INTER_CUBIC); al = np.clip(a[..., 3:], 0, 255)/255
    return f*(1-al)+np.clip(a[..., :3], 0, 255)

ESH, BOT = (338, 1085, .70), (62, 1075, .56)
def kadr(t):
    f = fon(t); fe, fb = t/T, t/(T*.8)+.3
    s = np.zeros((H//4, W//4), np.float32)
    for (x, y, sc), q in ((ESH, ESHAK), (BOT, BOTALOQ)):
        cv2.ellipse(s, (int((x+q.w0*sc*.46)*S/4), int((y-3)*S/4)), (int(q.w0*sc*.46*S/4), int(13*S/4)), 0, 0, 360, 1, -1)
    s = cv2.resize(cv2.GaussianBlur(s, (0, 0), 4), (W, H))[..., None]
    f *= 1-s*np.float32([.55, .48, .42])
    b = lambda p: -2.2*abs(np.sin(2*np.pi*p))
    f = qoy(f, BOTALOQ.chiz(t, fb), BOTALOQ, *BOT, b(fb))
    f = qoy(f, ESHAK.chiz(t, fe), ESHAK, *ESH, b(fe))
    l = np.zeros((H//2, W//2), np.float32)
    for x, y, v, r, c in CH:
        X = ((x-t*(.25+.35*v)) % 1.1-.05)*W/2; Y = (.5+.5*y+.01*np.sin(3*t+9*c))*H/2
        cv2.line(l, (int(X), int(Y)), (int(X+5+12*v), int(Y-1)), float(.2+.5*c), 1+int(r > .8), cv2.LINE_AA)
    l = cv2.resize(cv2.GaussianBlur(l, (0, 0), 1), (W, H))[..., None]*.55
    return np.clip(f*(1-l)+np.float32([195, 228, 250])*l, 0, 255).astype(np.uint8)

def ovoz(yol):
    sr = 44100; n = int(sr*DUR); a = np.zeros(n); t = np.arange(n)/sr
    sp = np.fft.rfft(rng.standard_normal(n)); fr = np.fft.rfftfreq(n, 1/sr)
    sh = np.fft.irfft(sp*np.exp(-((fr-380)/330)**2), n); a += .13*sh/np.abs(sh).max()*(.6+.4*np.sin(2*np.pi*t/3.3))
    def nota(t0, f, d, v, h):
        i = int(t0*sr); m = min(n-i, int(5*d*sr))
        if i < 0 or m <= 0: return
        tt = np.arange(m)/sr; a[i:i+m] += v*sum(w*np.sin(2*np.pi*f*r*tt)*np.exp(-tt/d*r**.5) for r, w in h)*np.minimum(1, tt/.004)
    def tuyoq(t0, v):
        i = int(t0*sr); m = min(n-i, 3500)
        if i < 0 or m <= 0: return
        tt = np.arange(m)/sr; z = np.convolve(rng.standard_normal(m), np.ones(12)/12, "same")
        a[i:i+m] += v*(np.sin(2*np.pi*150*tt)*np.exp(-tt/.018)+z*np.exp(-tt/.03))
    for q, per, f0, v in ((ESHAK, T, 0, .30), (BOTALOQ, T*.8, .3, .14)):
        for o, _ in q.oyoq:                     # tuyoq yerga tekkan payt: faza = 0
            for k in range(-1, 12): tuyoq((k-o["f"]-f0)*per, v)
    for k in range(int(DUR/(T/2))+1): nota(k*T/2+.1, 930 if k % 2 else 870, .35, .09, [(1, 1), (2.76, .5), (5.4, .25)])
    tor = [(1, 1), (2, .5), (3, .3), (4, .15)]
    for i, x in enumerate([293.7, 349.2, 440, 392, 349.2, 329.6, 349.2, 440, 523.3, 440]): nota(i*T/2, x, .55, .13, tor)
    for i, x in enumerate([146.8, 116.5, 130.8, 146.8, 116.5, 130.8]): nota(i*T, x, .9, .13, tor)
    a *= np.minimum(1, (DUR-t)/.4); a *= .8/np.abs(a).max()
    with wave.open(yol, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes())

if __name__ == "__main__":
    if sys.argv[1] == "-k":                      # sinov: bir nechta kadr
        cv2.imwrite(sys.argv[2], np.hstack([cv2.resize(kadr(float(x)), (540, 960), interpolation=cv2.INTER_AREA) for x in sys.argv[3:]])); sys.exit()
    from multiprocessing import get_context
    ovoz(sys.argv[2])
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", sys.argv[2],
        "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", sys.argv[1]], stdin=subprocess.PIPE)
    with get_context("spawn").Pool(4, initializer=cv2.setNumThreads, initargs=(1,)) as P:
        for f in P.imap(kadr, [i/FPS for i in range(int(DUR*FPS))], chunksize=4): p.stdin.write(f.tobytes())
    p.stdin.close(); sys.exit(p.wait())
