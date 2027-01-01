# Tovush: har bir detal joyiga tushganda metall "chiq", oxirida olov guvillashi. python ovoz.py voqealar.json chiqish.wav
import json, sys, numpy as np, wave
d = json.load(open(sys.argv[1])); OX = float(sys.argv[3]) if len(sys.argv) > 3 else 0; T0 = d['T']   # OX: logo sahnasi uzunligi (s)
if OX:   # chizma chizilishi, logo zarbasi, yozuvlar
    d['T'] += OX; d['shuv'] += [T0+.5]; d['tovush'] += [[T0+.12+i*.045, 'tik', .3] for i in range(18)]+[[T0+1.42, 'boom', 0], [T0+1.80, 'klik', .3], [T0+2.25, 'bolt', .3], [T0+2.53, 'bolt', .3], [T0+2.85, 'tik', .3]]
SR = 48000; N = int(d['T']*SR); L = np.zeros((N, 2)); g = np.random.default_rng(5)
P = {  # chastota, so'nish(s), kuch, shovqin
 'tik':(5200,.035,.10,.3),'bolt':(3600,.05,.14,.4),'kling':(1500,.22,.30,.25),'truba':(1900,.20,.24,.15),
 'gisht':(1700,.018,.22,.9),'yumshoq':(0,.05,.16,1),'gup':(620,.16,.34,.5),'klik':(1200,.08,.25,.4)}
def lp(x, fc): # bir qutbli past chastota filtri (FFT orqali)
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(X/(1+(f/fc)**2), len(x))
# Katta detallar: plastina/obechayka modalari (zich, noharmonik), 2-4 ta mayda tegish, oldidan sirg'alish, oxirida qulf 'chiq'i.
# f0, tomonlar nisbati, modalar soni, so'nish(s, 500 Hz da), yorqinlik (kichik = jarangdor), kuch, tegishlar oralig'i, sirg'alish, qulf
KATTA = {
 'obechayka':(210, .55, 46, .42, .42, .62, .030, .10, .10),   # qalin prokat quvur: to'la, uzunroq jarang
 'plita':    (165, .90, 40, .24, .35, .72, .016, .07, .20),   # qalin plita/eshik: zich, qisqa, og'ir
 'boom':     (165, .90, 40, .24, .35, .72, .016, .07, .20),   # old/orqa qalin metall: plita zarbasi + chuqur 'boom' (pastda)
 'list':     ( 95, .70, 90, .30, .30, .62, .034, .16, .12),   # yupqa panel: keng, shildiragan 'tshaq'
 'profil':   (330, .25, 26, .16, .60, .42, .014, .05, .10),   # rama, burchaklik: quruq temir
 'quti':     (290, .80, 50, .13, .40, .40, .018, .08, .14)}   # kichik tunuka korpus
gk = np.random.default_rng(11)
def katta(k):
    f0, asp, nm, dec, br, v, gap, sl, lk = KATTA[k]; pre = int(.20*SR); n = pre+int(1.5*SR); s = np.zeros(n)
    fs = np.sort([f0*(a*a+(b*asp)**2) for a in range(1, 14) for b in range(1, 14)])*gk.uniform(.94, 1.07)
    fs = fs[(fs > 130) & (fs < 11000)]; fs = fs[np.unique(np.geomspace(1, len(fs), nm*2).astype(int)-1)][:nm*2]*1.0
    x = np.arange(n-pre)/SR; body = np.zeros(n-pre)
    for f in fs:
        a = (f/400)**-br*gk.uniform(.35, 1)*min(1, (f/340)**2); body += a*np.sin(2*np.pi*f*gk.uniform(.985, 1.015)*x+gk.uniform(0, 6.3))*np.exp(-x/(dec*(500/f)**.45*gk.uniform(.7, 1.2)))
    body /= np.sqrt((body[:int(.05*SR)]**2).mean())*3.2
    q = gk.normal(size=n-pre); body += .55*(q-lp(q, 900))*np.exp(-x/.008)+.5*(lp(q, 900)-lp(q, 180))*np.exp(-x/.022)   # tegish zarbasi
    for j, a in enumerate((1, .5, .32, .18) if k in ('list', 'obechayka') else (1, .4)):    # list bir vaqtda emas, burchakma-burchak tegadi
        i = pre+int(j*gap*gk.uniform(.8, 1.3)*SR); s[i:] += a*body[:n-i]
    y = np.arange(n)/SR; r = gk.normal(size=n); r = lp(r, 6500)-lp(r, 1400); r /= r.std()       # sirg'alib kelish
    s += sl*r*(1+.5*np.sin(2*np.pi*47*y+3*np.sin(2*np.pi*5*y)))*np.where(y < .2, (y/.2)**2, np.exp(-(y-.2)/.03))
    return s*np.minimum((n-np.arange(n))/(.2*SR), 1)*v, pre, lk
def boom():   # kinodagidek chuqur zarba: 125 -> 46 Hz pasayadi, uzun dum; obertonlari telefon karnayida ham eshitilsin uchun
    n = int(2.2*SR); x = np.arange(n)/SR; f = 46+79*np.exp(-x/.07); ph = 2*np.pi*np.cumsum(f)/SR
    b = np.tanh(2.6*np.sin(ph)*np.exp(-x/.40))*.8+.35*np.sin(2*ph+.4)*np.exp(-x/.30)+.25*np.sin(3*ph)*np.exp(-x/.18)
    r = gk.normal(size=n); r = lp(r, 260)-lp(r, 50); r /= r.std(); b += .22*r*np.exp(-x/.42)*np.minimum(x/.03, 1)   # bo'shliqdagi gumburlash
    return .52*b*np.minimum(x/.003, 1)*np.minimum((n-np.arange(n))/(.3*SR), 1)
def qoy(s, i, p):
    a = max(0, -i); s = s[a:max(a, N-i)]; i = max(i, 0); L[i:i+len(s), 0] += s*np.sqrt(1-p)*1.3; L[i:i+len(s), 1] += s*np.sqrt(p)*1.3
last = {}
for t, k, dur in d['tovush']:
    if k in KATTA:
        if t-last.get(k, -9) < .07: continue
        last[k] = t; s, pre, lk = katta(k); p = gk.uniform(.4, .6); hit = t-.30*dur      # ko'zga joyiga o'tirgan payt (sekinlashib kelgani uchun t dan oldin)
        qoy(s, int(hit*SR)-pre, p)
        if k == 'boom': qoy(boom(), int(hit*SR), .5)
        x = np.arange(int(.12*SR))/SR
        qoy(lk*sum(np.sin(2*np.pi*f*x)*np.exp(-x/z) for f, z in ((2350, .020), (3910, .014), (6120, .009))), int((t-.04)*SR), p); continue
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
fire = lp(g.normal(size=N), 160); fire /= fire.std(); env = np.interp(t, [*d['olov'], T0-.6, T0, T0+(1.3 if OX else .01)], [0, 1, 1, .55, .75, .3, 0 if OX else .3])
fire = fire*(1+.35*np.sin(2*np.pi*3.1*t)*np.sin(2*np.pi*1.3*t))*.17+.07*np.sin(2*np.pi*52*t)
cr = np.zeros(N)
for c in g.uniform(d['olov'][0], T0-.1, 160): i = int(c*SR); n = 700; cr[i:i+n] += (g.normal(size=n)*np.exp(-np.arange(n)/90)*g.uniform(.05, .28))[:max(0, N-i)]
L += ((fire+cr)*env)[:, None]
L = np.tanh(L*1.35); L *= .89/np.abs(L).max()
w = wave.open(sys.argv[2], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((L*32767).astype('<i2').tobytes()); w.close()
