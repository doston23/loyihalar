# Yig'ilish videosi ovozi: musiqasiz, faqat zarb + quruq metall chertki (120 zarba/daq). python ovoz-yigilish.py <natija.wav>
# Zarb: 280 -> 52 Hz; katta zarb har 2 s; chertki: 0.6–4.8 kHz qisqa jaranglar; shovqinli "vush" va ishqalanish yo'q
import numpy as np,sys,wave,json,os
SR=48000;TT=33.5;N=int(SR*TT);rs=np.random.RandomState(7)
T_=lambda d:np.arange(int(d*SR))/SR
def band(x,lo,hi,k=4):F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F*np.sqrt(1/(1+(lo/np.maximum(f,1e-3))**k)/(1+(f/hi)**k)),len(x))
nz=lambda d:rs.randn(int(d*SR));low,fx,wet=[np.zeros((2,N)) for _ in range(3)]
def put(b,x,at,g=1,p=0):
    i=int(at*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)];b[0,i:i+len(x)]+=x*g*np.sqrt(.5*(1-p))*1.414;b[1,i:i+len(x)]+=x*g*np.sqrt(.5*(1+p))*1.414
def thump(d=.42,r=10.5,dr=2.6):q=T_(d);ph=2*np.pi*(52*q+230/38*(1-np.exp(-q*38)));return np.tanh(np.sin(ph)*np.exp(-q*r)*dr)*np.clip(q/.0015,0,1)*np.clip((d-q)/.05,0,1)
def swell(at,g,d=.34):q=T_(d);put(low,band(nz(d),70,420)*(q/d)**3.2,at-d,g)   # zarbdan oldingi teskari to'lqin
def kick(at,g=1):put(low,thump(),at,.62*g);swell(at,.35*g,.12)
def boom(at,g=1,s=1):
    put(low,thump(.95,6,3.2),at,.85*g);q=T_(1.6);x=band(nz(1.6),60,650)*np.exp(-q*4.4);put(low,x,at,.85*g,-.5);put(low,band(nz(1.6),60,650)*np.exp(-q*4.4),at,.85*g,.5);q=T_(.12);x=band(nz(.12),500,2600)*np.exp(-q*42);put(low,x,at,.35*g);put(wet,thump(.4),at,.4*g)
    if s:swell(at,.6*g)
P1=[(650,1),(960,.8),(1310,.6),(1960,1.),(2750,.75),(2910,.8),(3230,.6),(4640,.45)];P2=[(540,1),(800,.9),(1250,.7),(1680,.8),(2175,.9),(3130,.7),(3270,.5)];P3=[(300,1),(440,.9),(650,.9),(1010,.7),(1590,.8),(2110,.5)]
def tick(at,g,P,p,dec=1.):   # metall qulf chertkisi
    d=.22;q=T_(d);k=rs.uniform(.96,1.04);x=sum(a*np.sin(2*np.pi*f*k*q+rs.uniform(0,6.3))*np.exp(-q*(48+f*.016)*dec) for f,a in P)*.2;x+=band(nz(d),700,3800)*np.exp(-q*330)*.55;x*=np.clip(q/.0006,0,1);put(fx,x,at,g,p);put(wet,x,at,g*.22,-p)
    q=T_(.05);put(fx,x[:len(q)]*np.exp(-q*90),at+.021,g*.35,p)                        # ikkinchi, mayda "chiq"
def clank(at,g,p):   # og'ir qism: qulf + past taqillash
    tick(at,g,P3,p,.55);q=T_(.3);put(fx,np.sin(2*np.pi*(118*q+60/40*(1-np.exp(-q*40))))*np.exp(-q*22),at,g*.55,p)
HV={'gorelka-baraban','gaz-koll','qizil','kulrang','kollektor','nasos','filtr','bak','suv','mori-yol','mori-asos','konyok','eshik','qoplama','qozon-eshik','tutun-quti','ot-quvur','qozon-tag'}
G={}
for t,n,x,l in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/yigilish-vaqt.json')):G.setdefault(round(t*8)/8,[]).append((n,x))
E_=24.0;hv=[t for t in G if any(n in HV for n,_ in G[t])]
# chizma: mayda chertkilar tezlashadi
for a in(.25,.5,.75,1.,1.125,1.25,1.375):tick(a,.16,P1,rs.uniform(-.5,.5),1.5)
boom(.02,.6,0)
bm=[1.5+2*i for i in range(12) if 1.5+2*i<E_]+[E_]
for b in bm:boom(b,1.15 if b==E_ else 1)
for i in range(3,int(E_*2)):
    t=i/2
    if t not in bm and (i%8!=7 or t in hv):kick(t,1 if i%2==0 else .85)
last=None
for i in range(int(1.5*8),int(E_*8)+1):   # 1/8 to'r: qism tushgan joyda chertki
    t=i/8;L=G.get(t)
    if L:
        p=float(np.clip((np.mean([x for _,x in L])-2.5)/3.5,-.65,.65));h=t in hv;g=.62+.07*min(4,len(L))
        clank(t,g*.95,p) if h else tick(t,g*(1 if i%2 else .85),P1 if i%4<2 else P2,p)
for a in(25.0,25.19):tick(a,.4,P1,.1,1.4)   # jimlikda ikki uchqun
# yonish: zarb + gurillash
I=25.5;boom(I,1.3,0);d=3.9;q=T_(d);ev=np.clip(q/.05,0,1)*np.clip((d-q)/.8,0,1)*(.55+.45*np.exp(-q*2)+.18*np.clip(q/d,0,1))
for p in(-.7,.7):put(low,band(nz(d),45,360,3)*ev*(1+.18*np.sin(2*np.pi*11*q+p)),I,1.25,p);put(low,band(nz(d),300,1500)*ev,I,.2,p)
# chizmaga qaytish va yakuniy lavha
boom(29.5,.9);boom(30.5,1.1)
for a in(30.75,30.875,31.0):tick(a,.34,P1,rs.uniform(-.3,.3))
ir=np.stack([band(rs.randn(int(1.3*SR)),180,2600)*np.exp(-T_(1.3)*5.5) for _ in(0,1)]);ir/=np.sqrt((ir**2).sum(1,keepdims=True));M=1<<int(np.ceil(np.log2(N+ir.shape[1])));rev=np.fft.irfft(np.fft.rfft(wet,M)*np.fft.rfft(ir,M),M)[:,:N]
o=low*.8+fx*1.25+rev*.45;q=np.arange(N)/SR;o*=1-np.clip((q-24.55)/.3,0,1)*(q<24.98);o=np.stack([band(c,30,7500,6) for c in o]);o=np.tanh(o*1.05);o*=.89/np.abs(o).max()*np.clip((TT-q)/.6,0,1)
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o.T*32767).astype('<i2').tobytes());w.close()
