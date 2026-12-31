# Yig'ilish videosi ovozi: musiqa + har qism joyiga tushganda metall tovushi. python ovoz-yigilish.py <natija.wav>
import numpy as np,sys,wave,json,os
SR=48000;TT=33.5;N=int(SR*TT);rs=np.random.RandomState(4)
class Bus:
    def __init__(s):s.a=np.zeros((2,N))
    def put(s,x,at,g=1,pan=0):
        i=int(at*SR)
        if i<0:x=x[-i:];i=0
        x=x[:max(0,N-i)];s.a[0,i:i+len(x)]+=x*g*np.sqrt(.5*(1-pan))*1.2;s.a[1,i:i+len(x)]+=x*g*np.sqrt(.5*(1+pan))*1.2
mus,fx,wet=Bus(),Bus(),Bus()
T_=lambda d:np.arange(int(d*SR))/SR
def band(x,lo,hi):F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F*np.sqrt(1/(1+(lo/np.maximum(f,1e-3))**4)/(1+(f/hi)**4)),len(x))
nz=lambda d:rs.randn(int(d*SR));nt=lambda m:440*2**((m-69)/12);env=lambda d,a,r:np.clip(T_(d)/a,0,1)*np.clip((d-T_(d))/r,0,1)
# --- musiqa: 120 zarba/daqiqa, d-moll; 2.0 s da kirib keladi, 24.5–25.5 jimlik, 25.5 da yonish
def kick(at,g=1):q=T_(.42);mus.put(np.sin(2*np.pi*(46*q+5.2*(1-np.exp(-q*30))))*np.exp(-q*8.5)+band(nz(.42),1500,6000)*np.exp(-q*260)*.25,at,g)
def tom(at,g,f,p=0):q=T_(.7);x=np.sin(2*np.pi*(f*q+f*.028*(1-np.exp(-q*22))))*np.exp(-q*6.5)+band(nz(.7),150,900)*np.exp(-q*30)*.4;mus.put(x,at,g,p);wet.put(x,at,g*.3,p)
def hat(at,g,p=.25):q=T_(.06);mus.put(band(nz(.06),6500,15000)*np.exp(-q*85),at,g,p)
def clap(at,g):q=T_(.24);x=band(nz(.24),900,5200)*np.exp(-q*24);mus.put(x,at,g);wet.put(x,at,g*.4)
def bass(m,at,d,g):q=T_(d);f=nt(m);x=sum(np.sin(2*np.pi*f*k*q)/k*(1/(1+(k*f/ (260+520*np.exp(-q*9)))**2)) for k in range(1,14));mus.put(np.tanh(x*1.1)*env(d,.005,.03),at,g)
def pluck(m,at,g,p):q=T_(.5);f=nt(m);x=sum(np.sin(2*np.pi*f*k*q*(1+.0007*k))*np.exp(-q*(6+2.6*k))/k for k in range(1,7));mus.put(x,at,g,p);wet.put(x,at,g*.5,-p)
def pad(ms,at,d,g,br=900):
    q=T_(d)
    for j,m in enumerate(ms):
        for dt,p in((-.09,-.6),(.09,.6)):f=nt(m+dt);x=sum(np.sin(2*np.pi*f*k*q+k*j)/k/(1+(k*f/br)**2) for k in range(1,9));x=x*env(d,min(.5,d*.3),min(.6,d*.3));mus.put(x,at,g,p);wet.put(x,at,g*.4,p)
CH=[(38,(50,57,62,65)),(34,(46,53,58,62)),(41,(53,57,60,65)),(36,(48,55,60,64))]  # Dm B♭ F C, har biri 2 s
pad((38,50,57),0,2.3,.1,500)
for i in range(4):pluck((74,77,81,86)[i],.25+i*.42,.1,(-.4,.4,-.2,.3)[i])
q=T_(1.9);mus.put(band(nz(1.9),500,7000)*(q/1.9)**3,.1,.22)
for b in range(46):  # yarim soniyalik zarbalar 2.0 … 25.0
    t=2+b*.5;c,ch=CH[int((t-2)//2)%4];lv=0 if t<8 else 1 if t<13 else 2 if t<20 else 3
    if t>=24.5:break
    kick(t,.62 if b%4 in(0,2) or lv>1 else .0) if (b%4 in(0,2) or lv>1) else None
    for k in range(4):
        if lv or k in(0,2):bass(c-0+(12 if k==3 and b%2 else 0),t+k*.125,.115,.2 if k else .25)
    for k in range(4):
        if lv or k%2==0:pluck(ch[(b*4+k)%4]+12*(1+((b+k)%3==2)),t+k*.125,.055+.012*lv,(-.5,.2,.5,-.2)[k])
    if lv and b%2:clap(t,.16+.03*lv)
    for k in range(4):
        if lv>0 or k==2:hat(t+k*.125,.05 if k%2 else .08,.3 if k%2 else -.2)
    if b%4==0:pad(ch,t,2.05 if t<21.5 else 24.55-t,.026+.009*lv,700+350*lv)
    if b%8==7:
        for k,f in enumerate((130,110,92,74)):tom(t+k*.125,.3,f,(-.5,-.2,.2,.5)[k])
q=T_(2.4);mus.put(band(nz(2.4),400,9000)*(q/2.4)**2.6,22.1,.3);tom(24.5,.6,58);kick(24.5,.8)
# jimlikdagi yurak urishi va uchqunlar
for a in(25.0,25.2,25.38):q=T_(.03);fx.put(band(nz(.03),2500,11000)*np.exp(-q*130),a,.5,.1)
# yonish
q=T_(3.6);fx.put(band(nz(3.6),45,700)*np.clip(q/.05,0,1)*(np.exp(-q*1.6)+.16)*env(3.6,.01,.9)*(1+.25*np.sin(2*np.pi*9*q+np.sin(q*13))),25.55,1.0);q=T_(1.6);mus.put(np.sin(2*np.pi*(36*q+3.4*(1-np.exp(-q*11))))*np.exp(-q*2.4),25.55,1.0)
for i,(c,ch) in enumerate(((38,(50,57,62,66)),(43,(50,55,59,67)))):  # major yorug'lik
    t=25.55+i*2;pad(ch,t,2.3,.062,1900);bass(c,t,1.9,.24)
    for k in range(16):pluck(ch[k%4]+12*(1+(k%8>3)),t+k*.125,.075,(-.5,.2,.5,-.2)[k%4])
    for k in range(4):kick(t+k*.5,.6) if i or k else None;hat(t+k*.5+.25,.09)
    for k in(1,3):clap(t+k*.5,.2)
for i,(c,ch) in enumerate(((34,(50,53,58,65)),(38,(50,57,62,66)))):
    t=29.55+i*1.0;pad(ch,t,1.2 if i==0 else 2.9,.06,1700);bass(c,t,.95 if i==0 else 2.4,.24);kick(t,.75)
    for k in range(8):pluck(ch[k%4]+12*(1+(k>3)),t+k*.125,.07,(-.5,.2,.5,-.2)[k%4])
for i,m in enumerate((74,78,81,86)):pluck(m,31.55+i*.25,.1,(-.4,.4,-.2,.2)[i])
# --- qismlar tovushi
def metal(at,g,f0,p,dec=1.):q=T_(.8);x=sum(np.sin(2*np.pi*f0*k*q+k*k)*np.exp(-q*(7+4*k)*dec)/k**.7 for k in(1,1.58,2.41,3.32,4.7,6.1))*.3+band(nz(.8),900,7000)*np.exp(-q*120)*.8;fx.put(x,at,g,p);wet.put(x,at,g*.25,p)
def thud(at,g,f=62,p=0):q=T_(.7);x=np.sin(2*np.pi*(f*q+f*.035*(1-np.exp(-q*24))))*np.exp(-q*8)+band(nz(.7),120,900)*np.exp(-q*26)*.6;fx.put(x,at,g,p);wet.put(x,at,g*.3,p)
def whoosh(at,g,d=.55,p=0):q=T_(d);fx.put(band(nz(d),300,3200)*np.sin(np.pi*(q/d)**1.6)**2,at-d*.8,g,p)
def clunk(at,g,p):q=T_(.25);fx.put(band(nz(.25),250,2200)*np.exp(-q*42)+np.sin(2*np.pi*190*q)*np.exp(-q*34)*.5,at,g,p)
K={'bar':(.13,620,1.3),'ustun':(.24,330,1.),'gaz-yoli':(.3,820,1.),'ulama':(.2,700,1.2),'saqlagich':(.14,1300,1.5),'filtr':(.34,420,1.),'gaz-koll':(.42,240,.7),'kollektor':(.4,260,.8),'qizil':(.5,205,.65),'kulrang':(.5,190,.65),'suv-nasos':(.24,540,1.),'mori':(.24,280,.9),'mori-yol':(.25,230,.9),'mori-soyabon':(.25,900,1.)}
last=-1
for t,n,x,l in sorted(json.load(open(os.path.dirname(os.path.abspath(__file__))+'/yigilish-vaqt.json'))):
    p=float(np.clip((x-2.5)/4,-.7,.7));j=rs.uniform(.92,1.09)
    if n in K:g,f,d=K[n];metal(t,g*rs.uniform(.8,1.1),f*j,p,d)
    if n in('qizil','kulrang','gaz-koll','kollektor'):whoosh(t,.3,.7,p);thud(t,.35,75,p)
    if n=='list':clunk(t,.24,p);metal(t,.07,900*j,p,2)
    if n=='qozon':whoosh(t,.45,.9,p);thud(t,1.0,50,p);metal(t,.3,150*j,p,.6)
    if n=='gorelka':whoosh(t,.4,.6,p);thud(t,.45,85,p);metal(t,.4,460*j,p)
    if n in('nasos','bak','suv','shkaf','mori-asos'):whoosh(t,.16,.5,p);thud(t,.38,96*j,p);metal(t,.14,520*j,p,1.4)
    if n in('panel','tom'):clunk(t,.34,p);thud(t,.14,120*j,p)
    if n in('oyna','eshik','burchak','konyok'):clunk(t,.4,p);thud(t,.22,110,p)
    if n=='bar' and t-last>.4:whoosh(t,.08,.4,p);last=t
for a in(20.3,23.3,28.8):whoosh(a+.3,.32,.9)
# --- xona aks-sadosi va yig'ish
ir=np.stack([band(rs.randn(int(1.7*SR)),250,5200)*np.exp(-T_(1.7)*4.2) for _ in(0,1)]);ir/=np.sqrt((ir**2).sum(1,keepdims=True));M=2**int(np.ceil(np.log2(N+ir.shape[1])))
rev=np.fft.irfft(np.fft.rfft(wet.a,M)*np.fft.rfft(ir,M),M)[:,:N];o=mus.a*.78+fx.a*.8+rev*.55
q=np.arange(N)/SR;o*=np.clip((TT-q)/.5,0,1);o=np.stack([band(c,28,17000) for c in o]);o=np.tanh(o/np.percentile(np.abs(o),99.7)*.8);o*=.9/np.abs(o).max()
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o.T*32767).astype('<i2').tobytes());w.close()
r=lambda b:round(20*np.log10(b.std()+1e-9),1);print('musiqa',r(mus.a*.78),'shovqin',r(fx.a*.8),'jimlik 24.9-25.5',r(o[:,int(24.9*SR):int(25.5*SR)]),'umumiy',r(o))
