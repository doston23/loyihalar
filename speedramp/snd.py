# 84 BPM (kesim har 0.717 s): zarb, bas, shovqinli uchish, oxirida kirish
import numpy as np,wave
sr=48000;D=97/30+.35;n=int(D*sr);t=np.arange(n)/sr;o=np.zeros(n);rg=np.random.default_rng(2)
C=[0,22/30,43/30,65/30]
def add(x,at,g):
    i=int(at*sr);m=min(len(x),n-i)
    if i<0:x=x[-i:];m=min(len(x),n);i=0
    o[i:i+m]+=x[:m]*g
def bp(x,lo,hi):X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X*np.exp(-(np.log(np.maximum(f,1)/np.sqrt(lo*hi))/np.log(hi/lo)*1.7)**2),len(x))
T=np.arange(int(.6*sr))/sr
kick=np.sin(2*np.pi*(46*T+ 110*.035*(1-np.exp(-T/.035))))*np.exp(-T/.16)+.5*bp(rg.normal(size=len(T)),1500,6000)*np.exp(-T/.006)
sub=np.tanh(2.2*np.sin(2*np.pi*(43*T+14*.1*(1-np.exp(-T/.1)))))*np.exp(-T/.33)
sn=bp(rg.normal(size=len(T)),900,7000)*np.exp(-T/.09)*2+.6*np.sin(2*np.pi*190*T)*np.exp(-T/.06)
hh=bp(rg.normal(size=len(T)),7000,15000)*np.exp(-T/.025)*2
b=21.5/30
for c in C:add(kick,c,.95);add(sub,c,.55);add(sn,c+b/2,.42);add(kick,c+b*.75,.5)
for k in range(16):add(hh,k*b/4,.14 if k%2 else .22)
def whoosh(L,pk):
    m=int(L*sr);x=rg.normal(size=m);u=np.arange(m)/m;e=np.where(u<pk,(u/pk)**2.5,((1-u)/(1-pk))**2);return (bp(x,250,1400)*(1-u)+bp(x,900,5000)*u)*e*1.9
for c in C[1:]:add(whoosh(.5,.62),c-.31,.75)
add(whoosh(1.0,.8),97/30-.85,.8);add(sub,97/30-.06,.7)
pad=sum(np.sin(2*np.pi*f*t+p) for f,p in((86,0),(129,1),(172.5,2),(207,.5)))*.03;o+=pad*np.minimum(1,t/.1)
o=np.tanh(o*1.15);o*=np.clip((D-t)/.3,0,1);o*=.89/abs(o).max()
with wave.open('snd.wav','w') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype('<i2').tobytes())
