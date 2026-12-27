# "Pechka hisobi" ovozi: musiqa, shovqinlar, diktor. python ovoz-pechka.py <diktor.wav 48k mono> <natija.wav>
import numpy as np,sys,wave
SR=48000;TT=41.5;N=int(SR*TT);L=np.zeros(N);Q=np.zeros(N);rs=np.random.RandomState(3)
def put(s,at,g=1,pan=0):
    i=int(at*SR);s=s[:max(0,N-i)];L[i:i+len(s)]+=s*g*np.sqrt(.5*(1-pan))*1.2;Q[i:i+len(s)]+=s*g*np.sqrt(.5*(1+pan))*1.2
T_=lambda d:np.arange(int(d*SR))/SR
def band(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F*np.sqrt(1/(1+(lo/np.maximum(f,1e-3))**4)/(1+(f/hi)**4)),len(x))
env=lambda d,a,r:np.clip(T_(d)/a,0,1)*np.clip((d-T_(d))/r,0,1)
nz=lambda d:rs.randn(int(d*SR));nt=lambda m:440*2**((m-69)/12)
def wind(d,g,at):q=T_(d);w=band(nz(d),180,900);w/=np.abs(w).max();put(w*(.6+.4*np.sin(q*1.7)*np.sin(q*.9))*env(d,.4,.4),at,g)
def hit(at,g,f=48):q=T_(1.4);put(np.sin(2*np.pi*(f*q+22*(1-np.exp(-q*18))/18))*np.exp(-q*3.8)+band(nz(1.4),60,700)*np.exp(-q*14)*.6,at,g)
def klang(at,g,f0=310,pan=0):q=T_(1.4);put(sum(np.sin(2*np.pi*f0*k*q+k)*np.exp(-q*(3.5+2.2*k))/k**.6 for k in(1,1.51,2.33,3.17,4.4,5.9))*.35+band(nz(1.4),300,3500)*np.exp(-q*55),at,g,pan)
def whoosh(at,g,d=.6):q=T_(d);put(band(nz(d),250,2600)*np.sin(np.pi*(q/d)**1.7)**2/.6,at-d*.62,g*.5)
def tanga(at,g,m=88):q=T_(.6);put(sum(np.sin(2*np.pi*nt(m)*k*q)*np.exp(-q*(7+3*k))/k for k in(1,2.76,5.4))+0*q,at,g,.25);put(np.sin(2*np.pi*nt(m+5)*q)*np.exp(-q*9),at+.07,g*.8,.25)
def belkurak(at,g):q=T_(.35);put(band(nz(.35),900,6000)*np.sin(np.pi*q/.35)**2*(rs.rand(len(q))>.4),at,g,.3)
def yotal(at,g,p,f):
    for k,o in enumerate((0,.24)):q=T_(.2);s=band(nz(.2),f*2,f*9)*np.exp(-q*22)+np.tanh(3*np.sin(2*np.pi*(f*q-90*q*q)))*np.exp(-q*24)*.5;put(s,at+o,g*(1-.25*k),p)
def fire(at,d,g):s=band(nz(d),60,600)*.5;k=(rs.rand(int(d*SR))>.99985).astype(float)*rs.rand(int(d*SR));k=np.convolve(k,np.exp(-T_(.012)*500)*rs.randn(int(.012*SR)),'same')*6;put((s+k)*env(d,.4,.4),at,g,-.05)
def bell(f,at,g,pan=0):q=T_(2.6);put(sum(np.sin(2*np.pi*f*k*q)*np.exp(-q*(1.6+k*1.1))/k**1.3 for k in(1,2,3,4.02)),at,g,pan)
wind(3.4,.5,0);wind(6,.2,18.9)
whoosh(3.1,.6);hit(3.25,.95,52);klang(3.25,.4,170);tanga(3.3,.12);fire(3.7,4.2,.42)
for i in range(4):hit(4.72+i*.17,.16,80)
tanga(6.1,.12,90)
for i in range(3):belkurak(5.45+i,.24)
whoosh(7.9,.7,.9)
for a,p,f in((8.0,-.5,170),(8.35,.5,240),(8.7,-.1,140),(9.1,.7,260),(9.35,-.7,210)):yotal(a,.17,p,f)
whoosh(9.95,.7);klang(10.3,.42,230);hit(10.3,.5,70);tanga(9.95,.1);whoosh(12.7,.5,1.2)
for i in range(5):belkurak(10.1+i*1.1,.16) if i>1 else None
for i,a in enumerate((14.4,16.4,17.1,17.6,18.1,18.5,18.9,19.36,20.76,22.1)):tanga(a,.12,86+min(i,7))
for i in range(8):belkurak(14.9+i*.52,.22)
# to'xtang: plastinka tirnalishi va jimlik
q=T_(.42);put(band(nz(.42),500,5000)*np.abs(np.sin(2*np.pi*(5*q+9*q*q)))*np.exp(-q*4),24.02,.55);put(np.sin(2*np.pi*(700*q-760*q*q))*np.exp(-q*5),24.02,.16)
hit(24.46,.6,44)
# kran va o'rnatish
q=T_(1.6);s=np.tanh(2*np.sin(2*np.pi*78*q)+1.2*np.sin(2*np.pi*157*q)+.7*np.sin(2*np.pi*392*q));put(band(s,80,1400)*env(1.6,.12,.2),25.2,.1);hit(26.7,.9,46);klang(26.73,.26,150)
q=T_(1.5);put(band(nz(1.5),70,900)*np.clip(q/.25,0,1)*np.exp(-q*2.2),28.15,.8)
for a,f,p in((29.2,440,-.4),(29.9,554.4,.4),(30.6,659.3,0)):bell(f,a,.16,p);hit(a,.22,70)
bell(587.3,33.84,.14,.3);whoosh(32.2,.4);whoosh(35.5,.4);whoosh(28,.4)
q=T_(2.4);put(band(nz(2.4),700,5000)*(np.sin(2*np.pi*13*q)>.55)*env(2.4,.1,.5)*np.clip(.5+np.sin(q*4),0,1),35.6,.07,-.4)  # tikuv mashinasi
bell(880,38.15,.16);bell(1108.7,38.7,.1,.3);hit(38.12,.55,50)
def pizz(m,a,g,p=0):q=T_(.5);put(sum(np.sin(2*np.pi*nt(m)*h*q)/h**1.4*np.exp(-q*(8+h*3)) for h in range(1,7)),a,g,p)
def tuba(m,a,g):q=T_(.32);put(np.tanh(1.6*(np.sin(2*np.pi*nt(m)*q)+.5*np.sin(4*np.pi*nt(m)*q)))*env(.32,.02,.14),a,g)
# hajviy qism: 110 zarb, la minor; ko'mir ketayotganda tezlashadi
AK=[(45,(57,60,64)),(40,(56,59,64)),(45,(57,60,64)),(41,(57,60,65)),(38,(57,62,65)),(45,(57,60,64)),(40,(56,59,62)),(45,(57,60,64))];MEL=[76,75,76,0,72,0,69,71,72,0,71,72,71,0,68,0]
a=.55;i=0
while a<24.0:
    s=.273 if a<16.3 else max(.17,.273-.036*(a-16.3)) if a<19.3 else .33
    b,ch=AK[(i//4)%8]
    if i%4==0:tuba(b-(0 if i%8 else 0),a,.17)
    elif i%4==2:[pizz(m,a,.075,(-.3,0,.3)[k]) for k,m in enumerate(ch)];tuba(b+(-5 if b>41 else 7),a,.09)
    m=MEL[i%16];m and pizz(m+(12 if 16.3<a<19.3 else 0),a,.13,.15);a+=s;i+=1
# yechim: iliq major, 120
def pad(ms,at,d,g):
    q=T_(d);s=np.zeros(len(q));z=np.zeros(len(q))
    for m in ms:
        for k,dt in enumerate((-.06,.05)):
            for h in range(1,7):w=np.sin(2*np.pi*nt(m+dt)*h*q+h*k+m)/h**1.35;s+=w*(.6 if k else 1);z+=w*(1 if k else .6)
    e=env(d,.3,.6);i=int(at*SR);n=min(len(q),N-i);L[i:i+n]+=(s*e*g)[:n];Q[i:i+n]+=(z*e*g)[:n]
CH=[(25.2,1.8,(40,52,56,59,62)),(26.7,2.3,(45,52,57,61,64)),(28.7,2.3,(42,54,57,61,66)),(30.7,2.0,(38,50,57,62,66)),(32.2,1.9,(43,55,59,62,67)),(33.8,2.0,(40,52,56,59,64)),(35.5,1.6,(38,50,57,62,66)),(36.8,1.6,(40,52,56,59,64)),(38.1,3.4,(45,52,57,61,64,69))]
for a,d,m in CH:pad(m,a,d,.026)
b=0
while 26.7+b*.5<39.9:
    a=26.7+b*.5;c=[k for k in CH if k[0]<=a+.01][-1][2];q=T_(.35)
    put(np.sin(2*np.pi*(47*q+75*(1-np.exp(-q*34))/34))*np.exp(-q*10),a,.42);put(band(nz(.08),6500,16000)*np.exp(-T_(.08)*70),a+.25,.14,.2);q=T_(.42);put(np.sin(2*np.pi*nt(c[0])*q)*env(.42,.01,.2),a,.18)
    for k in range(2):pizz(c[1+(b*2+k)%(len(c)-1)]+12,a+k*.25,.1,(-.45,.45)[k])
    b+=1
f=np.ones(N);f[-int(1.1*SR):]=np.linspace(1,0,int(1.1*SR))**1.5;i,j=int(24.44*SR),int(24.46*SR);f[int(24.4*SR):j]=np.linspace(1,0,j-int(24.4*SR))
b=np.stack([L,Q],1)*f[:,None];b=np.tanh(b*.9/np.percentile(np.abs(b),99.9)*.8)*.85
w=wave.open(sys.argv[1]);assert w.getframerate()==SR and w.getnchannels()==1;v=np.frombuffer(w.readframes(10**9),'<i2')/32768;o=np.zeros(N);n=min(N,len(v));o[:n]=v[:n]
F=np.fft.rfft(o);g=np.fft.rfftfreq(N,1/SR);o=np.fft.irfft(F/np.sqrt(1+(80/np.maximum(g,1))**6),N)
m=int(.012*SR);e=np.sqrt(np.convolve(o**2,np.ones(m)/m,'same'))+1e-9;act=e>.012;gn=np.minimum(1,(e/.09)**(1/2.4-1));o*=np.convolve(gn,np.ones(m*3)/(m*3),'same');o*=.19/np.sqrt(np.mean(o[act]**2))
K=int(.34*SR);h=np.hanning(K);h/=h.sum();cs=np.concatenate([[0],np.cumsum(act)]);k=int(.15*SR);ix=np.arange(N);d=(cs[np.minimum(N,ix+k)]-cs[np.maximum(0,ix-k)])>0;d=np.fft.irfft(np.fft.rfft(d.astype(float),N+K)*np.fft.rfft(h,N+K),N+K)[K//2:K//2+N]
dk=10**(-10.5*d/20);y=b*1.05*dk[:,None]+o[:,None];y=np.where(np.abs(y)>.7,np.sign(y)*(.7+.25*np.tanh((np.abs(y)-.7)/.25)),y)
r=lambda x:20*np.log10(np.sqrt(np.mean(x[act]**2)));print('diktor/musiqa: %.1f dB'%(r(o)-r((b*1.05*dk[:,None])[:,0])),'cho`qqi %.2f'%np.abs(y).max())
w=wave.open(sys.argv[2],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
