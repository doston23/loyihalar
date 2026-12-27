# python3 ovoz.py <sfx.json> <chiqish.wav>  — faqat SFX, musiqasiz
import json,sys,wave,numpy as np
from scipy.signal import butter,sosfilt
sr=48000;N=sr*10;R=np.random.default_rng(7);a=np.zeros((N,2))
T=lambda d:np.arange(int(d*sr))/sr
nz=lambda d:R.standard_normal(int(d*sr))
bp=lambda x,l,h:sosfilt(butter(2,[l,h],'band',fs=sr,output='sos'),x)
lp=lambda x,f:sosfilt(butter(2,f,fs=sr,output='sos'),x)
sin=lambda f,t:np.sin(2*np.pi*f*t)
def sweep(d,f0,f1,pk=.5,sh=2.2):
    x=nz(d);t=np.linspace(0,1,len(x));o=np.zeros_like(x);K=10
    for i in range(K):
        c=f0*(f1/f0)**((i+.5)/K);o+=bp(x,c*.7,min(c*1.4,20000))*np.exp(-((t-(i+.5)/K)*K/1.3)**2)
    e=np.where(t<pk,(t/pk)**sh,((1-t)/(1-pk))**sh);return o*e*1.8
def ping(f,d,k):t=T(d);return sin(f,t)*np.exp(-t*k)
def thud(f,d,k,b=40):t=T(d);return np.sin(2*np.pi*(f*t+b/12*(1-np.exp(-t*30))))*np.exp(-t*k)*np.minimum(1,t*600)
def heart():
    x=np.zeros(int(.6*sr));p=thud(48,.3,13);q=thud(60,.25,17)*.7;x[:len(p)]+=p;i=int(.24*sr);x[i:i+len(q)]+=q
    c=lp(nz(.6),260)*.6;t=T(.6);return (x*1.25+c*(np.exp(-t*50)+np.where(t>.24,np.exp(-(t-.24)*60),0)))
def chime():
    x=np.zeros(int(1.4*sr))
    for i,f in enumerate([1046.5,1318.5,1568,2093]):
        p=(ping(f,1.1,4.5)+.3*ping(f*2.01,1.1,8))*.24;j=int(i*.065*sr);x[j:j+len(p)]+=p
    return x
def shine():
    x=sweep(.8,900,9000,.6)*.6
    for i in range(14):p=ping(R.uniform(2200,6200),.4,11)*.07;j=int((.15+i*.025)*sr);x[j:j+len(p)]+=p[:len(x)-j]
    return x
def grains(d,r,f):
    x=np.zeros(int(d*sr))
    for s in R.uniform(0,d-.05,int(d*r)):
        g=f();j=int(s*sr);g=g[:len(x)-j];x[j:j+len(g)]+=g
    t=np.linspace(0,1,len(x));return x*np.minimum(1,t*8)*np.minimum(1,(1-t)*4)
def make(n):
    if n=='whoosh':return sweep(.55,250,4200,.45)*.95
    if n=='swish':return sweep(.3,700,7500,.4)*.9
    if n=='air':return sweep(1.1,300,2600,.4,1.6)*.8
    if n=='tick':return bp(nz(.04),1800,6500)*np.exp(-T(.04)*140)*.5+ping(1500,.04,120)*.16
    if n=='pop':t=T(.13);return np.sin(2*np.pi*(320*t+2300*t*t))*np.exp(-t*30)*np.minimum(1,t*900)*.75
    if n=='bub':t=T(.09);return np.sin(2*np.pi*(520*t+2600*t*t))*np.exp(-t*42)*np.minimum(1,t*900)*.55
    if n=='key':return bp(nz(.035),1200,5200)*np.exp(-T(.035)*150)*.7+ping(R.uniform(190,260),.035,90)*.3
    if n=='click':x=np.zeros(int(.14*sr));p=bp(nz(.02),1500,8000)*np.exp(-T(.02)*320)*1.5;x[:len(p)]+=p;j=int(.08*sr);x[j:j+len(p)]+=p*.6;return x
    if n=='heart':return heart()
    if n=='boom':return thud(46,.9,5,60)*.95+lp(nz(.9),400)*np.exp(-T(.9)*20)*.7
    if n=='chime':return chime()
    if n=='shine':return shine()
    if n=='paper':x=bp(nz(.45),1400,9000);t=T(.45);return x*(np.exp(-((t-.09)/.05)**2)+.8*np.exp(-((t-.26)/.07)**2))*.6
    if n=='pen':t=T(.42);return bp(nz(.42),1800,5200)*np.sin(np.pi*t/.42)*(.6+.4*sin(17,t))*.55
    if n=='hang':return (ping(2350,.35,16)+ping(3710,.35,20)*.6+ping(5230,.35,28)*.4)*.24+bp(nz(.35),2000,8000)*np.exp(-T(.35)*70)*.4
    if n=='clock':return bp(nz(.05),1500,5000)*np.exp(-T(.05)*130)*1.0+ping(900,.05,80)*.3
    if n=='fire':return grains(1.0,70,lambda:bp(nz(.02),900,7000)*np.exp(-T(.02)*260)*R.uniform(.2,1.1))+lp(nz(1.0),350)*np.sin(np.pi*T(1.0))**.6*.7
    if n=='boil':return grains(1.7,34,lambda:(lambda t,f:np.sin(2*np.pi*(f*t+2200*t*t))*np.exp(-t*38)*np.minimum(1,t*500)*R.uniform(.08,.35))(T(.08),R.uniform(180,520)))+bp(nz(1.7),2500,7000)*np.sin(np.pi*T(1.7)/1.7)*.07
    if n.startswith('step'):f=[262,294,330,392,440,523][int(n[4:])];return (ping(f,.5,9)+.4*ping(f*2,.5,14))*.38+thud(80,.5,24)*.4
    raise KeyError(n)
for c in json.load(open(sys.argv[1])):
    x=make(c['n'])*c['g'];i=max(0,int(c['t']*sr));x=x[:max(0,N-i)];p=np.clip(c['p'],-1,1)*.7
    a[i:i+len(x),0]+=x*min(1,1-p);a[i:i+len(x),1]+=x*min(1,1+p)
# yengil xona aks-sadosi
w=np.zeros_like(a)
for d,g in((.031,.16),(.047,.13),(.071,.1),(.103,.07)):k=int(d*sr);w[k:,0]+=a[:-k,1]*g;w[k:,1]+=a[:-k,0]*g
a+=w;a=np.tanh(a*1.15);a*=.89/np.abs(a).max();a[-int(.25*sr):]*=np.linspace(1,0,int(.25*sr))[:,None]
f=wave.open(sys.argv[2],'wb');f.setnchannels(2);f.setsampwidth(2);f.setframerate(sr);f.writeframes((a*32767).astype('<i2').tobytes())
