import numpy as np,wave
from scipy.signal import butter,sosfilt
sr=48000;D=15.5;N=int(sr*D);a=np.zeros((N,2));g=np.random.default_rng(3)
def put(t,x,v=1,p=0):
    i=int(t*sr);x=x[:max(0,N-i)];a[i:i+len(x),0]+=x*v*(1-max(p,0));a[i:i+len(x),1]+=x*v*(1+min(p,0))
tt=lambda d:np.arange(int(d*sr))/sr
bp=lambda x,l,h:sosfilt(butter(2,[l,h],'band',fs=sr,output='sos'),x)
lp=lambda x,h:sosfilt(butter(3,h,fs=sr,output='sos'),x)
no=lambda d:g.standard_normal(int(d*sr))
def kick(v=1):t=tt(.45);return np.tanh(2*np.sin(2*np.pi*(46*t+18*(1-np.exp(-t*28))))*np.exp(-t*7))*v
def boom(d=1.6):t=tt(d);return np.tanh(1.8*np.sin(2*np.pi*(36*t+16*(1-np.exp(-t*10)))))*np.exp(-t*2.6)
def whoosh(d,l=300,h=5000):t=tt(d);return bp(no(d),l,h)*np.sin(np.pi*(t/d)**1.6)**2
def snare():t=tt(.22);return bp(no(.22),900,9000)*np.exp(-t*19)+.4*np.sin(2*np.pi*190*t)*np.exp(-t*28)
def hat(d=.05):t=tt(d);return bp(no(d),7000,16000)*np.exp(-t*70)
def beep(f,d=.16):t=tt(d);return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*24)
def bass(f,d):t=tt(d);x=sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,9));return np.tanh(lp(x,420)*1.5)*np.minimum(1,(d-t)*30)*np.minimum(1,t*200)
# gologramma
t=tt(5);pad=sum(np.sin(2*np.pi*f*t+i)+.5*np.sin(2*np.pi*f*1.004*t) for i,f in enumerate((55,82.4,110,164.8)))*.05*np.minimum(1,t*2)*np.minimum(1,(5-t)*8);put(0,pad)
for i in range(18): put(.02+i*.045,beep(700+g.integers(0,5)*220,.05),.05,g.uniform(-.7,.7))
for h,f in((.3,880),(1.35,990),(2.35,1175),(3.25,1320),(4.1,1760)):
    put(h,beep(f),.2,-.3);put(h+.07,beep(f*1.5),.12,.3);put(h+.02,whoosh(.45),.5);put(h+.2,boom(.9),.5)
for i in range(1,10): put(i*.5,kick(),.42)
for i in range(4,19): put(i*.25,hat(),.16,(-.4,.4)[i%2])
for i in range(8): put(1.36+i*.045,lp(no(.06),1800)*np.exp(-tt(.06)*60),.6,g.uniform(-.6,.6))
t=tt(1.9);put(3.35,bp(no(1.9),1200,9000)*np.minimum(1,t*2.5)*np.minimum(1,(1.9-t)*3),.07)
t=tt(.95);put(4.05,bp(no(.95),400,8000)*(t/.95)**3,.45);put(4.05,np.sin(2*np.pi*(90*t+260*t**2))*(t/.95)**2,.16)
# yo'l
put(5,boom(2),.95);cuts=[6.5,7,7.5,8,9.5,10.5,11,13.5]
for c in cuts: put(c-.16,whoosh(.34,500,8000),.6,g.uniform(-.4,.4));put(c,boom(1.),.6)
for i in range(16):
    b=5+i*.5;put(b,kick(),.75)
    if i%2: put(b,snare(),.42)
    for k in range(4): put(b+k*.125,hat(),.2 if k%2==0 else .11,(-.4,.4)[k%2])
for i,f in enumerate((41.2,41.2,49,55,41.2,41.2,61.7,55)*2): put(5+i*.5+.02,bass(f,.46),.3)
for i in range(32): put(5+i*.25,beep((329.6,493.9,392,587.3)[i%4],.2),.07,(-.5,.5)[i%2])
# motor
def eng(d,f0,f1,pw=1.):
    t=tt(d);f=f0+(f1-f0)*(t/d)**pw;ph=2*np.pi*np.cumsum(f)/sr;x=sum(np.sin(ph*k+k*k)/k**.8 for k in(1,1.5,2,3,4,5,6));return lp(np.tanh(x*1.2)+.25*no(d)*np.maximum(0,np.sin(ph)),2400)*np.minimum(1,t*15)*np.minimum(1,(d-t)*10)
put(5,eng(1.5,150,70,.5),.13,-.3);put(8,eng(1.5,55,95),.10);put(9.45,eng(1.1,70,190,1.5),.16,.3);put(11,eng(2,190,60,.45),.12)
t=tt(10.5);put(5,bp(no(10.5),1500,7000)*np.minimum(1,(10.5-t)*.8),.018)
put(6.5,beep(2400,.05),.12);put(6.57,beep(2400,.05),.12);
for q in(13,13.5): put(q,beep(520,.08),.14)
put(13.5,boom(2),.8);t=tt(2);put(13.5,sum(np.sin(2*np.pi*f*t) for f in(82.4,123.5,164.8,247))*np.exp(-t*1.6),.09)
k=np.minimum(1,(D-np.arange(N)/sr)*2.2)[:,None];a=np.tanh(a*1.05)*k;a*=.89/abs(a).max()
w=wave.open('s.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((a*32767).astype('<i2').tobytes())
