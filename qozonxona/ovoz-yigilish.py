# Yig'ilish videosi ovozi: musiqa va doimiy zarb YO'Q. Har detal o'z materiali va o'lchamiga mos tovush beradi. python ovoz-yigilish.py <natija.wav>
import numpy as np,sys,wave,json,os
SR=48000;TT=33.5;N=int(SR*TT);rs=np.random.RandomState(21);U=rs.uniform
T_=lambda d:np.arange(int(d*SR))/SR
def band(x,lo,hi,k=4):F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F*np.sqrt(1/(1+(lo/np.maximum(f,1e-3))**k)/(1+(f/hi)**k)),len(x))
nz=lambda d:rs.randn(int(d*SR));dry,wet=np.zeros((2,N)),np.zeros((2,N))
def put(x,at,g=1,p=0,r=.3):
    i=int(max(0,at)*SR);x=x[:max(0,N-i)]
    for b,k in((dry,1),(wet,r)):b[0,i:i+len(x)]+=x*g*k*np.sqrt(1-p);b[1,i:i+len(x)]+=x*g*k*np.sqrt(1+p)
# --- fizik model: zarba -> jismning tebranish chastotalari (modalari), har biri o'z tezligida so'nadi
def modal(fs,tau,d,br=1.,tilt=.25):
    tau*=.5;q=T_(d);x=np.zeros(len(q));f0=fs[0]
    for f in fs:
        if f<9000:x+=np.sin(2*np.pi*f*q+U(0,6.28))*np.exp(-q/(tau*(f0/f)**.55))*(f0/f)**tilt*U(.5,1.1)
    x+=band(nz(d),900,6500)*np.exp(-q*260)*1.1*np.sqrt(len(fs))*.45   # tegish lahzasi
    return x*np.clip(q/.0004,0,1)*np.clip((d-q)/.03,0,1)/np.sqrt(len(fs))*br
def hit(d,lo,hi,dec):q=T_(d);return band(nz(d),lo,hi)*np.exp(-q*dec)
beam=lambda f:[f*((2*n+1)/3.011)**2 for n in range(1,9)]              # truba/balka
ring_=lambda f:[f*k*U(.99,1.01) for k in(1,2.83,5.42,8.77,12.87)]+[f*1.013,f*2.87]  # halqa (juft modalar)
plate=lambda f,n=26:sorted(f*(1+U(0,1)**1.3*16) for _ in range(n))     # tunuka: zich modalar
tube=lambda f:[f,f*1.51,f*2.02,f*2.9,f*3.95,f*5.3]                    # ichi bo'sh idish/quvur
def thud(f,d=.3,dec=16):q=T_(d);return .72*np.sin(2*np.pi*(f*q+f*.018*(1-np.exp(-q*45))))*np.exp(-q*dec*1.35)+hit(d,60,420,34)*.55
def click(at,g,p,f=2100):put(modal([f,f*1.47,f*2.2,f*3.1],.012,.07)+hit(.07,900,5000,420)*.35,at,g,p,.15)
def ratchet(at,g,p,n=7,rate=30):   # gaykovyort: bolt qotirish
    for i in range(n):click(at+i/rate+U(-.002,.002),g*(.6+.4*i/n),p,1500*(1+.05*i))
    put(thud(150,.12,40),at+n/rate,g*.7,p,.2);click(at+n/rate,g*1.1,p,1250)
def motor(at,g,p,f0,f1,d):   # elektr motor aylanib ketadi
    q=T_(d);f=f0+(f1-f0)*(1-np.exp(-q*5/d));ph=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(ph*k)/k**1.1 for k in(1,2,3,4,6,9))*.35;put(x*np.clip(q/.08,0,1)*np.clip((d-q)/(d*.55),0,1),at,g,p,.2)
def drops(at,g,p,n,d):
    for _ in range(n):q=T_(.07);f=U(380,900);put(np.sin(2*np.pi*(f*q+f*2.2*q*q*2))*np.exp(-q*55)*np.clip(q/.004,0,1),at+U(0,d),g*U(.4,1),p,.4)
def beep(at,g,p):q=T_(.09);put(np.sin(2*np.pi*1760*q)*np.sin(np.pi*q/.09)**.5,at,g,p,.1)
def bounce(x,at,g,p):put(x,at,g,p);put(x[:len(x)//2]*np.linspace(1,0,len(x)//2),at+U(.045,.07),g*.3,p)
def snd(n,t,p,l,g):
    if n=='bar':f=max(150,900/max(.8,l))*U(.9,1.12);bounce(modal(beam(f),.13,.5)*1.1+np.pad(hit(.05,500,3500,150),(0,int(.45*SR)))*.5,t,g*.55,p)
    elif n=='list':put(modal(plate(170*U(.9,1.15)),.05,.25)*.9+hit(.25,150,1500,60)*.5,t,g*.5,p)
    elif n=='ustun':put(thud(80*U(.95,1.05),.3,18),t,g*.6,p);put(modal(beam(190*U(.92,1.1)),.17,.6),t,g*.6,p)
    elif n=='qozon-tag':put(thud(52,.5,9),t,g*1.3,p);put(modal(plate(120),.08,.4),t,g*.6,p)
    elif n=='ot-quvur':put(thud(70,.4,11),t,g*.9,p);put(modal(tube(175*U(.96,1.04)),.28,.9),t,g*.95,p,.45)
    elif n=='halqa':put(modal(ring_(520*U(.8,1.25)),.13,.6)+np.pad(hit(.04,700,4000,200),(0,int(.56*SR)))*.4,t,g*.85,p);put(thud(130*U(.9,1.1),.15,30),t,g*.4,p)
    elif n=='tutun-quvur':[put(modal(beam(620*U(.85,1.25)),.06,.25),t+k*.012+U(0,.006),g*.3,p) for k in range(6)];put(thud(140,.15,30),t+.07,g*.35,p)
    elif n in('qoplama','tutun-quti'):put(thud(74 if n=='qoplama' else 62,.4,12),t,g*.95,p);put(modal(plate(95*U(.9,1.15),32),.11,.55),t,g*.75,p);put(modal(plate(300,14),.03,.15),t+.05,g*.22,p)
    elif n=='qozon-eshik':put(thud(48,.6,7.5),t,g*1.5,p,.5);put(modal(plate(105,30),.14,.7),t,g*.8,p,.5);click(t+.085,g*.9,p,900);click(t+.12,g*.6,p,1300)
    elif n=='bolt':ratchet(t-.12,g*1.15,p,5+rs.randint(3),U(27,34))
    elif n=='belgi':click(t,g*.9,p,1700)
    elif n=='gorelka':put(thud(95,.3,17),t,g*.7,p);put(modal(tube(410*U(.95,1.05)),.07,.35),t,g*.6,p);click(t+.05,g*.5,p,1500)
    elif n=='gorelka-baraban':put(thud(82,.3,15),t,g*.8,p);put(modal(tube(240*U(.94,1.06)),.12,.5),t,g*.8,p);click(t+.06,g*.6,p,1150)
    elif n=='gorelka-motor':put(thud(120,.2,24),t,g*.6,p);click(t+.03,g*.8,p,1400);motor(t+.07,g*.34,p,45,185,1.0);beep(t+.16,g*.07,p)
    elif n in('gaz-koll','qizil','kulrang','kollektor'):f={'gaz-koll':105,'qizil':92,'kulrang':88,'kollektor':140}[n];put(thud(58,.5,10),t,g*1.1,p,.4);put(modal(beam(f)[:7]+tube(f*1.9),.36,1.3),t,g*1.05,p,.55);click(t+.07,g*.6,p,1000)
    elif n in('gaz-yoli','ulama'):put(modal(beam(300*U(.88,1.12)),.12,.45),t,g*.6,p);put(thud(120,.2,24),t,g*.45,p);ratchet(t+.06,g*.2,p,4,34)
    elif n=='saqlagich':put(modal(ring_(900*U(.9,1.1)),.05,.25),t,g*.35,p);click(t+.03,g*.4,p,2300)
    elif n=='filtr':put(thud(76,.35,14),t,g*.9,p);put(modal(tube(210),.11,.45),t,g*.7,p);ratchet(t+.05,g*.25,p,5,32)
    elif n=='nasos':put(thud(84*U(.95,1.05),.3,16),t,g*.85,p);put(modal(tube(290*U(.92,1.08)),.08,.4),t,g*.6,p);motor(t+.06,g*.26,p,40,U(140,165),.8)
    elif n=='bak':put(modal(tube(128*U(.85,1.3)),.34,1.2),t,g*.85,p,.55);put(thud(90,.25,18),t,g*.5,p)
    elif n in('suv','suv-nasos'):put(thud(105,.25,20),t,g*.7,p);put(modal(tube(230),.05,.25),t,g*.4,p);drops(t+.1,g*.22,p,9,.55)
    elif n=='shkaf':put(modal(plate(210,20),.05,.3),t,g*.7,p);put(thud(110,.2,24),t,g*.5,p);click(t+.07,g*.6,p,1600);beep(t+.2,g*.1,p);beep(t+.32,g*.1,p)
    elif n=='mori-asos':put(thud(46,.55,8),t,g*1.3,p,.45)
    elif n in('mori','mori-yol'):put(modal(tube(112*U(.9,1.25)),.2,.8),t,g*.8,p,.6);put(thud(88,.25,18),t,g*.55,p);click(t+.03,g*.35,p,1100)
    elif n=='mori-soyabon':put(modal(plate(380,18),.08,.4),t,g*.5,p,.5)
    elif n=='panel':put(thud(96*U(.88,1.14),.25,22),t,g*.8,p);put(band(modal(plate(140*U(.9,1.1),18),.04,.25),60,1400),t,g*.45,p);click(t+.03,g*.28,p,1200)
    elif n=='oyna':put(thud(150,.15,30),t,g*.5,p);put(modal([1150,1830,2700,3650],.05,.25),t,g*.22,p);click(t+.05,g*.4,p,1500)
    elif n=='eshik':put(thud(66,.45,11),t,g*1.2,p,.5);put(modal(plate(130,20),.07,.35),t,g*.5,p);click(t+.09,g*.9,p,1050);click(t+.13,g*.6,p,1600)
    elif n in('tom','konyok','burchak'):put(modal(plate(150*U(.88,1.15),28),.08,.4),t,g*.6,p);put(thud(100*U(.9,1.1),.25,22),t,g*.6 if n=='tom' else g,p)
G={}
for t,n,x,l in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/yigilish-vaqt.json')):G.setdefault(t,[]).append((n,x,l))
for t in sorted(G):   # birga tushganlar bir oz tarqoq: takt emas, haqiqiy yig'ish
    L=G[t];seen={};k=0
    for n,x,l in L:
        seen[n]=seen.get(n,0)+1
        if seen[n]>2 or k>5:continue
        snd(n,t+(U(-.012,.02) if k==0 else U(.0,.055)),float(np.clip((x-2.5)/4,-.6,.6)),l,U(.75,1.1)/(1+.18*k));k+=1
# chizma: plotter mayda chertadi
t=.12
while t<1.7:click(t,U(.05,.12),U(-.4,.4),U(1500,2600));t+=U(.05,.16)
# yonish: uchqunlar, "guv" va bir tekis alanga
for a in(24.92,25.02,25.14,25.2,25.33,25.4):click(a,.42,-.1,U(2300,3200))
I=25.5;q=T_(.9);put(np.sin(2*np.pi*(44*q+2.6*(1-np.exp(-q*14))))*np.exp(-q*4.5)+band(nz(.9),50,500)*np.exp(-q*5)*1.3,I,1.5,-.1,.5)
d=3.9;q=T_(d);sl=band(rs.randn(len(q)),.5,7,2);sl/=np.abs(sl).max();ev=np.clip(q/.12,0,1)*np.clip((d-q)/1.1,0,1)*(1+.45*sl)
for p in(-.7,.7):put(band(nz(d),50,420,3)*ev,I,.62,p,.2);put(band(nz(d),420,1500)*ev,I,.09,p,.2)
motor(I-.05,.2,0,60,170,3.6);put(thud(56,.5,9),30.45,.9,0,.5);click(30.72,.4,0,1300);click(30.88,.35,0,1500)
ir=np.stack([band(rs.randn(int(1.5*SR)),160,3800)*np.exp(-T_(1.5)*5) for _ in(0,1)]);ir/=np.sqrt((ir**2).sum(1,keepdims=True));M=1<<int(np.ceil(np.log2(N+ir.shape[1])));rev=np.fft.irfft(np.fft.rfft(wet,M)*np.fft.rfft(ir,M),M)[:,:N]
o=dry+rev*.32+np.stack([band(rs.randn(N),45,160) for _ in(0,1)])*.006;o=np.stack([band(c,38,11000) for c in o])
o=np.tanh(o/np.percentile(np.abs(o),99.6)*.75);q=np.arange(N)/SR;o*=.86/np.abs(o).max()*np.clip((TT-q)/.6,0,1)
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o.T*32767).astype('<i2').tobytes());w.close()
