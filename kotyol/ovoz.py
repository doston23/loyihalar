# Tovush: har bir detal joyiga tushganda metall "chiq", oxirida olov guvillashi. python ovoz.py voqealar.json chiqish.wav
import json, sys, numpy as np, wave
d = json.load(open(sys.argv[1])); SR = 48000; N = int(d['T']*SR); L = np.zeros((N, 2)); g = np.random.default_rng(5)
P = {  # chastota, so'nish(s), kuch, shovqin
 'tik':(5200,.035,.10,.3),'bolt':(3600,.05,.14,.4),'kling':(1500,.22,.30,.25),'truba':(1900,.20,.24,.15),
 'gisht':(420,.045,.42,1.0),'yumshoq':(230,.06,.30,1.2),'gup':(120,.20,.75,.5),'klik':(1200,.08,.25,.4)}
def lp(x, fc): # bir qutbli past chastota filtri (FFT orqali)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(X/(1+(f/fc)**2), len(x))
last = {}
for t, k in d['tovush']:
    if t <= .05 or t-last.get(k, -9) < .028: continue   # bir paytdagi yuzlab tovush qo'shilib ketmasin
    last[k] = t; f, dec, v, nz = P[k]; n = int(min(dec*7, 1.5)*SR); x = np.arange(n)/SR; f *= g.uniform(.88, 1.14)
    s = sum(np.sin(2*np.pi*f*r*x+g.uniform(0, 6))*np.exp(-x/(dec/(1+i*.6)))/(1+i*.7) for i, r in enumerate((1, 1.51, 2.76, 4.07) if f*4.07 < 22000 else (1, 1.51, 2.76)))/2.2
    s += nz*g.normal(size=n)*np.exp(-x/.006)
    if k == 'gup': s += 1.1*np.sin(2*np.pi*(55*x+3*(1-np.exp(-x*25))))*np.exp(-x/.16)+.25*np.sin(2*np.pi*900*x)*np.exp(-x/.09)
    s *= np.minimum(x/.0008, 1)*v*g.uniform(.7, 1.05); i = int(t*SR); s = s[:N-i]; p = g.uniform(.3, .7)
    L[i:i+len(s), 0] += s*np.sqrt(1-p)*1.3; L[i:i+len(s), 1] += s*np.sqrt(p)*1.3
t = np.arange(N)/SR
def bump(c, w): return np.exp(-((t-c)/w)**2)
wn = g.normal(size=N); wh = lp(wn, 700)-lp(wn, 120); wh /= wh.std()
for c, w, v in ((2.9,.25,.05),(6.7,.3,.06),(11.9,.25,.05),(14.4,.3,.07),(19.5,.3,.05),(22.9,.25,.07),(26.5,.3,.06),(28.7,.3,.06),(32.8,.3,.08),(33.4,.35,.14),(37.95,.3,.14)): L += (wh*bump(c, w)*v)[:, None]
fire = lp(g.normal(size=N), 160); fire /= fire.std(); env = np.interp(t, [33, 34.2, 37.7, 38.3, d['T']-.6, d['T']], [0, 1, 1, .55, .75, .3])
fire = fire*(1+.35*np.sin(2*np.pi*3.1*t)*np.sin(2*np.pi*1.3*t))*.17+.07*np.sin(2*np.pi*52*t)
cr = np.zeros(N)
for c in g.uniform(33.6, d['T']-.1, 260): i = int(c*SR); n = 700; cr[i:i+n] += (g.normal(size=n)*np.exp(-np.arange(n)/90)*g.uniform(.05, .28))[:max(0, N-i)]
L += ((fire+cr)*env)[:, None]
L = np.tanh(L*1.35); L *= .89/np.abs(L).max()
w = wave.open(sys.argv[2], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((L*32767).astype('<i2').tobytes()); w.close()
