# Ovoz: musiqa va shovqinlar to'liq shu yerda sintez qilinadi. python ovoz.py <natija.wav>
import numpy as np,sys,wave
SR=48000;TT=28.5;N=int(SR*TT);t=np.arange(N)/SR;L=np.zeros(N);Rr=np.zeros(N);rs=np.random.RandomState(2)
def put(s,at,g=1,pan=0):
    i=int(at*SR);
    if i>=N:return
    s=s[:N-i];L[i:i+len(s)]+=s*g*np.sqrt(.5*(1-pan))*1.2;Rr[i:i+len(s)]+=s*g*np.sqrt(.5*(1+pan))*1.2
T_=lambda d:np.arange(int(d*SR))/SR
def band(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);m=1/(1+(lo/np.maximum(f,1e-3))**4)/(1+(f/hi)**4);return np.fft.irfft(F*np.sqrt(m),len(x))
def env(d,a,r):q=T_(d);return np.clip(q/a,0,1)*np.clip((d-q)/r,0,1)
nz=lambda d:rs.randn(int(d*SR))
# sahnalar: 0 sovuq, 4 sex, 8 yo'l, 12 kran, 16 issiqlik, 20-24.5 yakun
def wind(d,g,at,lo=180,hi=900):
    q=T_(d);w=band(nz(d),lo,hi);w/=np.abs(w).max();a=.6+.4*np.sin(q*1.7+1)*np.sin(q*.9);wh=band(nz(d),520,640);wh/=np.abs(wh).max();put((w*a+wh*.35*np.clip(np.sin(q*1.3),0,1))*env(d,.5,.6),at,g,-.2);w2=band(nz(d),lo,hi);put(w2/np.abs(w2).max()*a*env(d,.5,.6),at,g*.8,.3)
wind(4.3,.5,0);wind(4.3,.16,12)
def klik(at,g):  # chiroq o'chishi
    q=T_(.5);put(np.sin(2*np.pi*62*q*(1-.25*q))*np.exp(-q*11)+band(nz(.5),900,5000)*np.exp(-q*90)*.7,at,g)
for a in(.35,.75,1.15):klik(a,.55)
def hit(at,g,f=48):q=T_(1.6);put(np.sin(2*np.pi*(f*q+22*(1-np.exp(-q*18))/18))*np.exp(-q*3.4)+band(nz(1.6),60,700)*np.exp(-q*14)*.6,at,g)
def klang(at,g,f0=310,pan=0):
    q=T_(1.4);s=sum(np.sin(2*np.pi*f0*k*q+k)*np.exp(-q*(3.5+2.2*k))/k**.6 for k in(1,1.51,2.33,3.17,4.4,5.9));put(s*.35+band(nz(1.4),300,3500)*np.exp(-q*55),at,g,pan)
def whoosh(at,g,d=.6):q=T_(d);put(band(nz(d),250,2600)*np.sin(np.pi*(q/d)**1.7)**2/.6,at-d*.62,g*.5)
def motor(d,at,g,f=95):q=T_(d);s=np.tanh(2*np.sin(2*np.pi*f*q)+1.2*np.sin(2*np.pi*f*2.01*q)+.7*np.sin(2*np.pi*f*5.02*q));put(band(s,80,1400)*env(d,.12,.25),at,g)
# sex: payvand, kran, panellar
e=np.repeat(rs.rand(200),int(SR*1.75/200)+1);d_=len(e)/SR;put(band(nz(d_)[:len(e)],1800,9000)*(e>.38)*e*env(d_,.05,.2)[:len(e)],4.0,.14,-.6);q_=T_(.8);put(band(nz(.8),1800,9000)*env(.8,.02,.3)*(rs.rand(len(q_))>.3),7.2,.09,-.6)
motor(1.75,4,.1);hit(5.75,.5,60);klang(5.75,.22,210)
for i in range(6):klang(6.35+i*.13,.2,330+i*26,-.3+i*.12)
klang(6.72,.2,260,.4);hit(7.22,.55,55);klang(7.22,.24,180)
# yo'l: dvigatel va shamol
q=T_(4.2);f=58+5*np.sin(q*.9);ph=2*np.pi*np.cumsum(f)/SR;s=np.tanh(1.8*np.sin(ph)+1.1*np.sin(ph*.5)+.8*np.sin(ph*1.5+1)+.35*rs.randn(len(q)));put(band(s,40,520)*env(4.2,.25,.4),7.95,.26);wind(4.2,.26,7.95,300,2400)
# kran
motor(2.6,12,.1,78);hit(14.62,.85,46);klang(14.65,.26,150)
# issiqlik: yonish va yorishish
def fire(at,g):q=T_(1.5);put(band(nz(1.5),70,900)*(np.clip(q/.25,0,1)*np.exp(-q*2.2)),at,g)
fire(16.1,.9);whoosh(17.0,.5);whoosh(17.6,.5)
def bell(f,at,g,pan=0):q=T_(2.6);put(sum(np.sin(2*np.pi*f*k*q)*np.exp(-q*(1.6+k*1.1))/k**1.3 for k in(1,2,3,4.02)),at,g,pan)
for a,f,p in((17.1,440,-.4),(17.75,554.4,.4),(18.4,659.3,0)):bell(f,a,.2,p);hit(a,.3,70)
bell(880,20.15,.16);bell(1108.7,21.05,.1,.3);hit(20.15,.6,50)
for a in(4,8,12,16):whoosh(a,.55)
whoosh(20.05,.5)
# musiqa: sovuqda past ohang, keyin 120 bpm, issiqlikda major
nt=lambda m:440*2**((m-69)/12)
def pad(ms,at,d,g,br):
    q=T_(d);s=np.zeros(len(q));s2=np.zeros(len(q))
    for m in ms:
        for k,dt in enumerate((-.06,.05)):
            f=nt(m+dt)
            for h in range(1,br+1):w=np.sin(2*np.pi*f*h*q+h*k+m)/h**1.35;s+=w*(.6 if k else 1);s2+=w*(1 if k else .6)
    e=env(d,.35,.7);i=int(at*SR);n=min(len(q),N-i);L[i:i+n]+=(s*e*g)[:n];Rr[i:i+n]+=(s2*e*g)[:n]
CH=[(0,4.3,(45,52,57,60),3),(4,2.3,(45,52,57,60,64),5),(6,2.3,(41,53,57,60,65),5),(8,2.3,(48,52,55,60,64),5),(10,2.3,(43,55,59,62,67),5),(12,2.3,(45,52,57,60,64),5),(14,2.3,(41,53,57,60,65),5),(16,2.3,(42,54,57,62,66),6),(18,2.3,(40,52,56,59,64),6),(20,8.2,(45,52,57,61,64,69),7)]
for a,d,m,b in CH:pad(m,a,d,.028 if a else .035,b)
def kick(a,g):q=T_(.35);put(np.sin(2*np.pi*(47*q+75*(1-np.exp(-q*34))/34))*np.exp(-q*10),a,g)
def pluck(m,a,g,p):q=T_(.7);put(sum(np.sin(2*np.pi*nt(m)*h*q)/h**1.2*np.exp(-q*(5+h*2)) for h in range(1,7)),a,g,p)
hat=lambda a,g:put(band(nz(.08),6500,16000)*np.exp(-T_(.08)*70),a,g,.2)
for b in range(8,48):  # yarim soniyalik zarblar, 4-24 s
    a=b*.5;c=[k for k in CH if k[0]<=a][-1][2]
    if a<16 or a>=17:kick(a,.5 if a<20 else .42)
    hat(a+.25,.16);put(np.sin(2*np.pi*nt(c[0]-12 if c[0]>42 else c[0])*T_(.42))*env(.42,.01,.2),a,.2)
    for k in range(2):pluck(c[1+(b*2+k)%(len(c)-1)]+12,a+k*.25,.085,(-.45,.45)[k])
kick(24,.5);bell(440,24,.16);bell(554.4,24,.12,.3);bell(659.3,24,.12,-.3)
# makon, balandlik
y=np.stack([L,Rr]);
for d,g in((.043,.18),(.071,.14),(.113,.1),(.173,.07)):k=int(d*SR);y[:,k:]+=g*y[::-1,:-k]
dur=24.5;y=y[:,:int(dur*SR)];y=y/np.percentile(np.abs(y),99.7)*.62;y=np.tanh(y*1.25)/np.tanh(1.25*1.0)*.86;f=np.clip((dur-np.arange(y.shape[1])/SR)/.7,0,1)*np.clip(np.arange(y.shape[1])/SR/.05,0,1);y=np.clip(y*f,-.95,.95)
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y.T*32767).astype('<i2').tobytes());w.close()
