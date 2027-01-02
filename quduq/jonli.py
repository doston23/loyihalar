"""Chizilgan kadrlarni bepul jonlantiradi: bo'g'inli harakat, kamera, chang, ovoz."""
import subprocess, sys, wave
import cv2, numpy as np
W, H, FPS = 1080, 1920, 30
S = W / 720  # koordinatalar 720 kenglikda yozilgan
sin, pi = np.sin, np.pi

def osc(amp, per, ph=0.0):
    return lambda t: amp * sin(2 * pi * t / per + ph)

# (markaz x,y, radius x,y, tayanch x,y, burchak(t) gradus, dx(t), dy(t))
Z = lambda t: 0.0
KADR = [
 dict(rasm="kadrlar/01.png", dur=3.5, zoom=(1.03, 1.13), fokus=(300, 740), yaltir=(203, 640), qism=[
  (95, 690, 75, 85, 110, 800, osc(3.0, 2.2), Z, Z),                 # tulki boshi
  (185, 690, 60, 75, 120, 780, osc(3.5, 1.7, 1), Z, osc(3, 1.7)),    # ko'za
  (60, 915, 60, 95, 120, 860, osc(5, 1.9), Z, Z),                    # tulki dumi
  (340, 655, 65, 75, 420, 730, osc(2.5, 2.6, 2), Z, Z),              # eshak boshi
  (348, 585, 22, 45, 360, 625, lambda t: 9 * np.exp(-((t - 1.3) / .18) ** 2), Z, Z),
  (432, 595, 45, 35, 385, 625, lambda t: -9 * np.exp(-((t - 1.6) / .18) ** 2), Z, Z),
  (380, 775, 22, 32, 380, 735, osc(9, 1.1), Z, Z),                   # qo'ng'iroq
  (505, 840, 18, 55, 490, 800, osc(7, 1.5), Z, Z),                   # dum
  (325, 465, 70, 70, 350, 580, osc(2, 3.1), Z, osc(3, 3.1)),
  (478, 520, 48, 52, 500, 600, osc(2.2, 2.7, 1), Z, osc(3, 2.7)),
  (562, 520, 45, 50, 585, 600, osc(2.2, 2.9, 2), Z, osc(3, 2.9)),
  (640, 545, 40, 45, 650, 610, osc(2, 2.4, 3), Z, osc(2, 2.4)),
  (650, 695, 42, 42, 660, 750, osc(3, 1.8), Z, osc(2, 1.8))]),
 dict(rasm="kadrlar/02.png", dur=3.0, zoom=(1.14, 1.04), fokus=(330, 620), yaltir=None, qism=[
  (275, 510, 120, 140, 430, 560, osc(3, 1.6), Z, osc(4, 1.6)),       # eshak boshi
  (200, 330, 55, 55, 245, 385, lambda t: -8 * np.exp(-((t - .6) / .2) ** 2), Z, Z),
  (392, 330, 55, 60, 350, 385, lambda t: 8 * np.exp(-((t - .8) / .2) ** 2), Z, Z),
  (357, 685, 34, 45, 362, 645, osc(13, .9), Z, Z),                   # qo'ng'iroq
  (625, 765, 28, 85, 605, 690, osc(6, 1.3), Z, Z),                   # dum
  (60, 400, 90, 110, 60, 540, osc(2, 2.3), Z, Z),                    # tulki boshi
  (165, 875, 70, 100, 155, 775, osc(4, 1.4), Z, Z),                  # ko'za
  (75, 985, 110, 90, 30, 850, osc(3.5, 1.7), Z, Z),                  # tulki dumi
  (490, 375, 75, 80, 490, 500, osc(2.5, 2.4, 1), Z, osc(4, 2.4)),
  (582, 412, 48, 50, 590, 480, osc(2.5, 2.1, 2), Z, osc(3, 2.1)),
  (672, 420, 50, 52, 690, 500, osc(2.5, 2.7), Z, osc(3, 2.7)),
  (648, 695, 50, 50, 660, 760, osc(3, 1.5), Z, Z)]),
]

rng = np.random.default_rng(7)
CHANG = rng.random((90, 5))

def sahna(k, t):
    im = k["im"]; yy, xx = k["grid"]
    mx, my = xx.copy(), yy.copy()
    for cx, cy, rx, ry, px, py, a, dx, dy in k["qism"]:
        x0, x1 = int(max(0, cx-1.5*rx)), int(min(720, cx+1.5*rx))
        y0, y1 = int(max(0, cy-1.5*ry)), int(min(1280, cy+1.5*ry))
        X, Y = xx[y0:y1, x0:x1], yy[y0:y1, x0:x1]
        d = np.sqrt(((X-cx)/rx)**2 + ((Y-cy)/ry)**2)
        w = np.clip((1.5-d)/.9, 0, 1); w = w*w*(3-2*w)
        r = np.deg2rad(-a(t)); c, s = np.cos(r), np.sin(r)
        mx[y0:y1, x0:x1] += w*((c-1)*(X-px) - s*(Y-py) - dx(t))
        my[y0:y1, x0:x1] += w*(s*(X-px) + (c-1)*(Y-py) - dy(t))
    u = t / k["dur"]; u = u*u*(3-2*u)
    z = k["zoom"][0] + (k["zoom"][1]-k["zoom"][0])*u
    fx, fy = k["fokus"]
    M = np.float32([[1/z, 0, fx-fx/z], [0, 1/z, fy-fy/z]])
    out = []
    for m in (mx, my):  # kamera: xaritaning o'zini kattalashtiramiz
        A = np.float32([[1/z/S, 0, M[0, 2]], [0, 1/z/S, M[1, 2]]])
        out.append(cv2.warpAffine(m.astype(np.float32), A, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE))
    q = im.shape[1] / 720
    f = cv2.remap(im, out[0]*q, out[1]*q, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    qat = np.zeros((H//2, W//2), np.float32)
    for x, y, v, r, b in CHANG:  # shamolda uchayotgan qum
        X = ((x + t*(.10+.25*v)) % 1.1 - .05) * W/2
        Y = (.35 + .65*y + .012*sin(3*t + 9*b)) * H/2
        cv2.line(qat, (int(X), int(Y)), (int(X-4-10*v), int(Y+1)), float(.25+.5*b), 1+int(r > .8), cv2.LINE_AA)
    qat = cv2.resize(cv2.GaussianBlur(qat, (0, 0), 1), (W, H))[..., None]
    f = f*(1-qat*.6) + np.float32([190, 225, 250])*qat*.6
    if k["yaltir"]:
        gx, gy = [((p-c)*z+c)*S for p, c in zip(k["yaltir"], k["fokus"])]
        R = 230; g = max(0, sin(2*pi*t/1.1))**3
        x0, y0 = int(gx-R), int(gy-R)
        a0, b0 = max(x0, 0), max(y0, 0)
        Y, X = np.mgrid[b0:min(y0+2*R, H), a0:min(x0+2*R, W)].astype(np.float32)
        X -= gx; Y -= gy
        n = np.exp(-(X*X+Y*Y)/2600)*.5 + np.exp(-np.abs(X)/45-np.abs(Y)/3.5) + np.exp(-np.abs(Y)/45-np.abs(X)/3.5)
        f[b0:min(y0+2*R, H), a0:min(x0+2*R, W)] += (g*n)[..., None]*np.float32([205, 240, 255])
    return np.clip(f, 0, 255).astype(np.uint8)

def ovoz(yol, jami):
    sr = 44100; n = int(sr*jami); t = np.arange(n)/sr; a = np.zeros(n)
    sh = rng.standard_normal(n); sp = np.fft.rfft(sh); fr = np.fft.rfftfreq(n, 1/sr)
    sp *= np.exp(-((fr-380)/330)**2); sh = np.fft.irfft(sp, n); sh /= np.abs(sh).max()
    a += .20*sh*(.6+.4*sin(2*pi*t/3.3))
    def nota(t0, f, d, v, h):
        i = int(t0*sr); m = min(n-i, int(5*d*sr))
        if m <= 0: return
        tt = np.arange(m)/sr
        a[i:i+m] += v*sum(w*sin(2*pi*f*r*tt)*np.exp(-tt/d*r**.5) for r, w in h)*np.minimum(1, tt/.004)
    tor = [(1, 1), (2, .5), (3, .3), (4, .15)]; mis = [(1, 1), (2.76, .5), (5.4, .25)]
    for i, f in enumerate([146.8, 220, 233.1, 220, 293.7, 277.2, 233.1, 220, 146.8, 220, 233.1, 196, 146.8]):
        nota(i*.5, f, .5, .15, tor)
    for x in (.28, 1.38, 2.48): nota(x, 1760, .35, .07, mis)   # ko'za jarangi
    for x in (3.5, 3.95, 4.4, 4.85, 5.3): nota(x, 930, .4, .13, mis)  # qo'ng'iroq
    a *= np.minimum(1, (jami-t)/.5); a *= .8/np.abs(a).max()
    with wave.open(yol, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767).astype(np.int16).tobytes())

def main(chiq, tmp):
    for k in KADR:
        k["im"] = cv2.imread(k["rasm"]); k["grid"] = np.mgrid[0:1280, 0:720].astype(np.float32)
        h, w = k["im"].shape[:2]
        k["im"] = cv2.resize(k["im"], (w, round(w*1280/720)), interpolation=cv2.INTER_CUBIC) if abs(h/w-1280/720) > 1e-3 else k["im"]
    ovoz(tmp, sum(k["dur"] for k in KADR))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", tmp,
        "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", chiq], stdin=subprocess.PIPE)
    for k in KADR:
        for i in range(round(k["dur"]*FPS)): p.stdin.write(sahna(k, i/FPS).tobytes())
    p.stdin.close(); sys.exit(p.wait())

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
