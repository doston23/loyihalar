# Tovush: har bir detal joyiga tushganda metall "chiq", oxirida olov guvillashi. python ovoz.py voqealar.json chiqish.wav
import json, sys, numpy as np, wave
d = json.load(open(sys.argv[1])); SR = 48000; N = int(d['T']*SR); L = np.zeros((N, 2)); g = np.random.default_rng(5)
P = {  # chastota, so'nish(s), kuch, shovqin
 'tik':(5200,.035,.10,.3),'bolt':(3600,.05,.14,.4),'kling':(1500,.22,.30,.25),'truba':(1900,.20,.24,.15),
 'gisht':(1700,.018,.22,.9),'yumshoq':(0,.05,.16,1),'gup':(620,.16,.34,.5),'klik':(1200,.08,.25,.4)}
def lp(x, fc): # bir qutbli past chastota filtri (FFT orqali)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(X/(1+(f/fc)**2), len(x))
last = {}
for t, k in d['tovush']:
    if t <= .05 or t-last.get(k, -9) < .028: continue   # bir paytdagi yuzlab tovush qo'shilib ketmasin
    last[k] = t; f, dec, v, nz = P[k]; n = int(min(dec*7, 1.5)*SR); x = np.arange(n)/SR; f *= g.uniform(.88, 1.14)
    if k == 'yumshoq':      # mato/paxta: faqat yumshoq shitirlash, zarbasiz
        s = g.normal(size=n); s = lp(s, 5000)-lp(s, 1200); s *= 2.2*np.sin(np.pi*np.minimum(x/.13, 1))**2
    elif k == 'gup':        # og'ir metall 'klank': noharmonik obertonlar + ilgak 'chiq'i, past zarba yo'q
        s = sum(w_*np.sin(2*np.pi*f*r_*x+g.uniform(0, 6))*np.exp(-x/(dec*d_)) for r_, w_, d_ in ((1,.55,1),(1.47,.6,.9),(2.09,.7,.75),(2.56,.55,.6),(3.93,.5,.45),(5.4,.4,.3),(7.8,.3,.2)))/1.7
        nq = g.normal(size=n); s += .9*(nq-lp(nq, 1500))*np.exp(-x/.007)
        j = int(.055*SR); c_ = np.zeros(n); xx = x[:n-j]; c_[j:] = .45*(np.sin(2*np.pi*3100*xx)+.7*np.sin(2*np.pi*4730*xx))*np.exp(-xx/.03); s += c_
    else:
        s = sum(np.sin(2*np.pi*f*r*x+g.uniform(0, 6))*np.exp(-x/(dec/(1+i*.6)))/(1+i*.7) for i, r in enumerate((1, 1.51, 2.76, 4.07) if f*4.07 < 22000 else (1, 1.51, 2.76)))/2.2
        s += nz*g.normal(size=n)*np.exp(-x/.006)
    s *= np.minimum(x/.0008, 1)*v*g.uniform(.7, 1.05); i = int(t*SR); s = s[:N-i]; p = g.uniform(.3, .7)
    L[i:i+len(s), 0] += s*np.sqrt(1-p)*1.3; L[i:i+len(s), 1] += s*np.sqrt(p)*1.3
t = np.arange(N)/SR
def bump(c, w): return np.exp(-((t-c)/w)**2)
wn = g.normal(size=N); wh = lp(wn, 700)-lp(wn, 120); wh /= wh.std()
for c in d['shuv']: L += (wh*bump(c, .3)*.07)[:, None]
fire = lp(g.normal(size=N), 160); fire /= fire.std(); env = np.interp(t, [*d['olov'], d['T']-.6, d['T']], [0, 1, 1, .55, .75, .3])
fire = fire*(1+.35*np.sin(2*np.pi*3.1*t)*np.sin(2*np.pi*1.3*t))*.17+.07*np.sin(2*np.pi*52*t)
cr = np.zeros(N)
for c in g.uniform(d['olov'][0], d['T']-.1, 160): i = int(c*SR); n = 700; cr[i:i+n] += (g.normal(size=n)*np.exp(-np.arange(n)/90)*g.uniform(.05, .28))[:max(0, N-i)]
L += ((fire+cr)*env)[:, None]
L = np.tanh(L*1.35); L *= .89/np.abs(L).max()
w = wave.open(sys.argv[2], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((L*32767).astype('<i2').tobytes()); w.close()
