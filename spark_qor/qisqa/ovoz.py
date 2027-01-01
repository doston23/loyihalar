# Fonk ohangidagi o'z bitimiz, 130 bpm
import numpy as np,wave
from scipy.signal import butter,sosfilt
SR=48000;T=12.95;N=int(T*SR);t=np.arange(N)/SR;r=np.random.default_rng(3);B=60/130;D=3.4167
bp=lambda x,a,b:sosfilt(butter(2,[a/(SR/2),b/(SR/2)],'band',output='sos'),x);lp=lambda x,a:sosfilt(butter(3,a/(SR/2),output='sos'),x);nz=lambda d:r.standard_normal(int(d*SR));U=lambda d:np.arange(int(d*SR))/SR;f=lambda m:440*2**((m-69)/12)
def add(b,x,a,g,p=0):
    i=int(a*SR)
    if 0<=i<N:x=x[:N-i]*g;b[i:i+len(x),0]+=x*(1-max(p,0));b[i:i+len(x),1]+=x*(1+min(p,0))
u=U(.35);kick=np.tanh(2.2*np.sin(2*np.pi*(48*u+4.2*(1-np.exp(-u/.022))))*np.exp(-u/.13))
u=U(.3);clap=bp(nz(.3),900,7000)*(np.exp(-u/.09)+.6*np.exp(-((u-.012)/.004)**2)+.6*np.exp(-((u-.024)/.004)**2));hat=bp(nz(.07),7500,16000)*np.exp(-U(.07)/.016);oh=bp(nz(.25),7000,15000)*np.exp(-U(.25)/.08)
def bas(m,d):u=U(d);q=f(m)*(1+.5*np.exp(-u/.03));return lp(np.tanh(3.2*np.sin(2*np.pi*np.cumsum(q)/SR)),1500)*np.minimum(1,u/.004)*np.minimum(1,(d-u)/.03)
def bell(m,d=.34):u=U(d);q=f(m);x=np.sign(np.sin(2*np.pi*q*u))+np.sign(np.sin(2*np.pi*q*1.504*u));return np.tanh(1.6*bp(x,500,6500))*np.exp(-u/.13)*np.minimum(1,u/.002)
MEL=[(0,69),(1.5,72),(2,69),(3,76),(3.5,74),(4,72),(5.5,69),(6,67),(7,69),(7.5,64)];BA=[(0,33,1.4),(1.5,33,.5),(2.5,36,.9),(3.5,33,.5),(4,29,1.4),(5.5,29,.5),(6.5,31,.9),(7.5,31,.5)]
def loop(b,a,bars8,end,g=1):
    for k in range(bars8):
        o=a+k*8*B
        for q,m in MEL:
            if o+q*B<end:add(b,bell(m),o+q*B,.17*g,.25);add(b,bell(m),o+(q+.75)*B,.05*g,-.5)
        for q,m,d in BA:
            if o+q*B<end:add(b,bas(m,d*B),o+q*B,.34*g)
        for q in range(8):
            if o+q*B<end:add(b,kick,o+q*B,.55*g)
            if o+q*B<end and q%2:add(b,clap,o+q*B,.34*g)
            for h in(0,.25,.5,.75):
                if o+(q+h)*B<end:add(b,oh if h==.5 else hat,o+(q+h)*B,(.16 if h==.5 else .09)*g,.3 if h in(0,.5) else -.3)
m=np.zeros((N,2));i=np.zeros((N,2));loop(i,0,1,1.55);i=np.stack([lp(i[:,0],420),lp(i[:,1],420)],1)*1.5
s0=int(1.55*SR);n=int(.5*SR);q=np.linspace(0,1,n);src=s0-n+np.cumsum((1-q))  # plastinka to'xtashi
src=np.clip(s0-n+np.cumsum(1-q),0,N-1).astype(int);i[s0:s0+n]=i[src]*(1-q)[:,None];i[s0+n:]=0;m+=i
w=np.stack([bp(nz(T),200,800) for _ in(0,1)],1)[:N];m+=w*.05*((t>1.5)&(t<D))[:,None]*np.minimum(1,np.maximum(0,(t-1.5)/.4))[:,None]
d=1.15;u=np.linspace(0,1,int(d*SR));add(m,bp(nz(d),800,9000)[:len(u)]*u**2.5,D-d-.05,.34);add(m,np.sin(2*np.pi*np.cumsum(160+900*u**2)/SR)*u**2,D-d-.05,.07)
loop(m,D,3,D+20*B)
u=U(1.6);hit=np.tanh(2*np.sin(2*np.pi*(36*u+4*(1-np.exp(-u/.05))))*np.exp(-u/.5));cr=bp(nz(1.6),3000,14000)*np.exp(-u/.45)
for a,g in((D,1),(D+20*B,.8)):add(m,hit,a,.6*g);add(m,cr,a,.16*g,.1)
for k in(5,8,11,13,14,16,17):x=np.linspace(0,1,int(.3*SR));add(m,bp(nz(.3),500,5000)*np.sin(np.pi*x)**2,D+k*B-.2,.17)
m=np.tanh(m*1.25)*.9;m*=np.minimum(1,(T-t)/.25)[:,None];print(abs(m).max())
v=wave.open('m.wav','wb');v.setnchannels(2);v.setsampwidth(2);v.setframerate(SR);v.writeframes((m*32000).astype('<i2').tobytes())
