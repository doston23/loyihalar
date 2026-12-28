import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;T=23.;N=int(T*SR);t=np.arange(N)/SR;r=np.random.default_rng(8);C=[0,4.6,8,11.3,14.5,17.9,23]
def bp(x,a,b,o=2):return sosfilt(butter(o,[a/(SR/2),b/(SR/2)],'band',output='sos'),x)
def lp(x,a):return sosfilt(butter(2,a/(SR/2),output='sos'),x)
nz=lambda:r.standard_normal(N)
def lvl(v,s=.10):
    x=np.zeros(N)
    for a,b,g in zip(C,C[1:],v):x[int(a*SR):int(b*SR)]=g
    k=int(s*SR);return np.convolve(np.pad(x,k,mode='edge'),np.ones(k)/k,'same')[k:-k]
def st(x,p=0):return np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*1.41
# motor: 2 silindrli, aylanish to'lqinda sal o'zgaradi
rpm=74*(1+.018*np.sin(t*5.1)+.012*np.sin(t*2.3)+.008*lp(nz(),3)*40);ph=2*np.pi*np.cumsum(rpm)/SR
e=sum(np.sin(ph*k*.5+k*k*.7)*a for k,a in((1,.35),(2,1),(3,.35),(4,.62),(5,.2),(6,.34),(8,.22),(10,.13),(12,.09)));e=np.tanh(e*1.1)+.25*bp(nz(),300,1800)*(.6+.4*np.sin(ph));eng=lp(e,1500)*lvl([.20,.62,.34,.60,.46,.24])
clap=np.clip(np.sin(t*5.1),0,1)**6                                          # to'lqinga urilish
wat=bp(nz(),350,5200)*.5+bp(nz(),1800,9000)*.28;wat*=(.7+.3*lp(nz(),2)*60)*(1+.9*clap);wat*=lvl([.16,.50,.52,.26,.34,.24])
sl=lp(nz(),220)*clap*lvl([.2,1.1,.8,.8,.8,.3])*1.4
wind=bp(nz(),150,700)*(.6+.4*np.sin(t*.9))*lvl([.34,.16,.12,.16,.24,.34])
fx=st(eng*.20)+st(wat*.16,-.25)+st(np.roll(wat,911)*.16,.25)+st(sl*.12)+st(wind*.22,.1)
# musiqa: D major, iliq pad + pianoga o'xshash notalar
f=lambda m:440*2**((m-69)/12);mus=np.zeros((N,2));ch=[(50,57,62,66,69),(47,54,59,62,66),(43,55,59,62,66),(45,52,57,61,64)];bar=2.875
def add(x,a,g,p):i=int(a*SR);x=x[:N-i];mus[i:i+len(x)]+=st(x*g,p)
for b in range(8):
    a=b*bar;c=ch[b%4] if b<7 else ch[0];L=bar+1.1;q=np.arange(int(L*SR))/SR;w=np.minimum(1,q/.9)*np.minimum(1,(L-q)/1.1)
    for j,m in enumerate(c):
        for d,p in((-.0016,-.5),(.0016,.5)):add(lp(sum(np.sin(2*np.pi*f(m)*(1+d)*k*q+j*k)/k**1.7 for k in(1,2,3,4,5)),1500+250*b)*w,a,.030+.002*b,p)
    add(np.sin(2*np.pi*f(c[0]-12)*q)*w,a,.085,0)
    arp=[c[2]+12,c[3]+12,c[4]+12,c[3]+12,c[2]+24,c[4]+12,c[3]+12,c[4]+12]
    for k,m in enumerate(arp):
        if b==0 and k<4:continue
        q=np.arange(int(2.2*SR))/SR;x=sum(np.sin(2*np.pi*f(m)*h*q)*np.exp(-q*(1.7+1.5*h))/h**1.3 for h in(1,2,3,4))*np.minimum(1,q/.004);add(x,a+k*bar/8+r.uniform(-.008,.008),(.075 if k%4==0 else .05)*r.uniform(.85,1.1),(-.45,.45)[k%2])
    if b>=2:
        for k in(0,1.5,2.5):q=np.arange(int(.5*SR))/SR;add(np.sin(2*np.pi*(50*q+2.4*(1-np.exp(-q/.03))))*np.exp(-q/.13),a+k*bar/4,.17,0)
        for k in range(8):q=np.arange(int(.08*SR))/SR;add(bp(r.standard_normal(len(q)),6000,14000)*np.exp(-q/.018),a+(k+.5)*bar/8,.022,.3)
ir=r.standard_normal((int(2.4*SR),2))*np.exp(-np.arange(int(2.4*SR))/SR/.6)[:,None];ir=np.stack([bp(ir[:,i],250,6000) for i in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));mus+=np.stack([fftconvolve(mus[:,i],ir[:,i])[:N] for i in(0,1)],1)*.45
fx+=np.stack([fftconvolve(fx[:,i],ir[:,i])[:N] for i in(0,1)],1)*.10
print('rms musiqa',np.sqrt((mus**2).mean()),'tovush',np.sqrt((fx**2).mean()))
m=mus/np.sqrt((mus**2).mean())*.11+fx/np.sqrt((fx**2).mean())*.075;m*=(np.minimum(1,t/.5)*np.minimum(1,(T-t)/1.6))[:,None];m=np.tanh(m*1.3)
w=wave.open('snd.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*31000).astype('<i2').tobytes());print(abs(m).max())
