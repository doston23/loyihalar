import numpy as np,json,wave
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;E=json.load(open('ev.json'));T=E['END'];N=int((T+.05)*SR);mix=np.zeros((N,2));wet=np.zeros((N,2));r=np.random.default_rng(4);t_=np.arange(N)/SR
def bp(x,a,b,o=2):return sosfilt(butter(o,[a/(SR/2),b/(SR/2)],'band',output='sos'),x)
def lp(x,a):return sosfilt(butter(2,a/(SR/2),output='sos'),x)
def put(x,t,g=1,p=0,w=.3):
    i=int(t*SR);
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)];s=np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*g*1.41;mix[i:i+len(x)]+=s;wet[i:i+len(x)]+=s*w
def e(n,d,a=.004):q=np.arange(int(n*SR))/SR;return np.exp(-q/d)*np.minimum(1,q/a)
def nz(n):return r.standard_normal(int(n*SR))
def boom(f=48,d=.7,n=2.4):q=np.arange(int(n*SR))/SR;return np.sin(2*np.pi*(f*q+f*1.6*.06*(1-np.exp(-q/.06))))*np.exp(-q/d)+lp(nz(n),260)*e(n,.09)*1.1
def taiko(f=78):q=np.arange(int(1.1*SR))/SR;return np.sin(2*np.pi*(f*q+f*.03*(1-np.exp(-q/.03))))*np.exp(-q/.22)+bp(nz(1.1),200,1400)*e(1.1,.03)*.6
def step(k):
    a=bp(nz(.2),120,700)*e(.2,.028)*1.1+bp(nz(.2),1500,6000)*e(.2,.02)*.35;return a+(np.sin(2*np.pi*170*np.arange(len(a))/SR)*e(.2,.03)*.9 if k==0 else 0)
def whoosh(n,c,peak=.5,b=1.):
    q=np.linspace(0,1,int(n*SR));x=nz(n);o=np.zeros_like(x);f=c*(.5+1.4*np.exp(-((q-peak)/.22)**2))
    for k,(lo,hi)in enumerate([(.35,.7),(.7,1.3),(1.3,2.4)]):o+=bp(x,c*lo,c*hi)*np.exp(-((f/c-(lo+hi)/2)/.55)**2)
    return o*np.exp(-((q-peak)/(.20*b))**2)
wall=lambda:bp(nz(.35),180,2600)*e(.35,.05)+np.sin(2*np.pi*230*np.arange(int(.35*SR))/SR)*e(.35,.05)
J,L,Wl,G,Rf=E['jump'],E['land'],E['wall'],E['grab'],E['roof']
# past ton va cholg'u
def pad(fs,a,b,g):
    q=np.arange(int((b-a)*SR))/SR;x=sum(np.sin(2*np.pi*f*q*(1+d)+p)*.5+np.sin(4*np.pi*f*q*(1-d)+p)*.18+np.sin(6*np.pi*f*q+p)*.08 for f in fs for d,p in((.0015,0),(-.002,1.3)));w=np.minimum(1,q/.5)*np.minimum(1,(b-a-q)/.5);put(lp(x*w,900),a,g,0,.6)
slow0=J+.12
pad([55,82.4],0,J+.2,.055);pad([55,110],J,L,.045);pad([58.27,87.3],L,Wl+.4,.06);pad([49,73.4,98],Wl+.2,G[4],.06);pad([55,82.4,110,130.8,164.8],G[4]-.2,T,.052)
# zarb: yugurishda ritm
B=.38;tt=.02;k=0
while tt<J-.15:put(taiko(78 if k%4==0 else 104),tt,.34 if k%4==0 else .17,(-.3,.3)[k%2]);tt+=B/ (2 if k%4==3 else 1);k+=1
tt=L+.55;k=0
while tt<Wl-.05:put(taiko((70,98,98,84)[k%4]),tt,.36 if k%2==0 else .2,(-.3,.3)[k%2]);tt+=.19;k+=1
tt=G[0]+.95;k=0
while tt<G[4]:put(taiko((66,92)[k%2]),tt,.26+.012*k,(-.25,.25)[k%2]);tt+=.25;k+=1
put(boom(44,.9),0,.42);put(boom(40,.8),J+.06,.35);put(boom(36,1.1,3),L,.78);put(boom(42,.7),G[0],.55);put(boom(38,1.3,3),Rf+.05,.55);put(boom(46,.6),E['cuts'][2][0],.3)
for a,k in E['steps']:put(step(k),a,(.42,.34,.24)[k],r.uniform(-.2,.2),.25)
put(whoosh(J and 1.0,900,.6),J-.35,.5,-.2);put(whoosh(L-J,480,.45,1.7),J+.05,.42);put(whoosh(.8,1100,.7),L-.6,.55,.2)
q=np.arange(int(.9*SR))/SR;put(nz(.9)[:len(q)]*0+bp(nz(.9),300,5000)[:len(q)]*(q/.9)**3,L-.9,.14,0,.5)   # ko'tarilish
put(bp(nz(1.),500,3500)*e(1.,.16,.03),L+.02,.16);put(step(1),L,.8)
put(wall(),Wl,.45,.2)
for i,g in enumerate(G):put(wall()*.8+np.concatenate([bp(nz(.35),700,3000)*e(.35,.02)]),g,.42 if i else .6,(-.2,.25)[i%2]);put(whoosh(.5,1300,.6),g-.3,.2)
for a in(3,):
    for i in range(16):put(step(1)*.6,E['guards']-1.3+i*.13+r.uniform(-.02,.02),.18,r.uniform(-.6,.6))
c=L-.15
for a in np.arange(.2,T-.4,.55):put(bp(nz(.35),900,4200)*np.hanning(int(.35*SR)),a+r.uniform(-.1,.1),.035,r.uniform(-.4,.4))  # mato
wind=bp(nz(T+.05),180,900)[:N]*(.5+.3*np.sin(t_*1.3)+.2*np.sin(t_*2.9+1))*(.35+.65*np.clip((t_-Rf+1)/1.5,0,1)+.35*((t_>J)&(t_<L)));put(wind,0,.055,0,.1)
# sekin payt: atrof bo'g'iq
ir=np.stack([r.standard_normal(int(1.9*SR))*np.exp(-np.arange(int(1.9*SR))/SR/.5) for _ in 'ab'],1);ir=np.stack([bp(ir[:,i],200,5000) for i in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
for i in(0,1):mix[:,i]+=fftconvolve(wet[:,i],ir[:,i])[:N]*.6
mix*=np.minimum(1,(T-t_)/.6).clip(0)[:,None];mix=np.tanh(mix*1.5/np.percentile(np.abs(mix),99.7)*.7)
w=wave.open('snd.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32000).astype('<i2').tobytes());print(T,np.abs(mix).max())
