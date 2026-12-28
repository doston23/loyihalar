import json,numpy as np,wave
from scipy import signal as sg
SR=48000;S=json.load(open('w/sched.json'));E=S['end'];N=int(E*SR);r=np.random.default_rng(4);t=np.arange(N)/SR;ST=S['stage'];L=S['lines']
mus=np.zeros((N,2));fx=np.zeros((N,2))
def put(b,x,at,g=1,p=0):
    i=int(at*SR)
    if i<0:x=x[-i:];i=0
    if i>=N:return
    x=x[:N-i];b[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2)*1.41;b[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)*1.41
bp=lambda x,a,b:sg.sosfilt(sg.butter(2,[a,b],'band',fs=SR,output='sos'),x);lp=lambda x,a:sg.sosfilt(sg.butter(2,a,fs=SR,output='sos'),x);hp=lambda x,a:sg.sosfilt(sg.butter(2,a,'high',fs=SR,output='sos'),x)
def oud(f,d=1.1,br=.5):
    n=int(d*SR);P=SR/f;k=int(P);b=lp(r.uniform(-1,1,k),1500+4500*br);b-=b.mean();x=np.zeros(n+k);x[:k]=b;a=.4965
    y=sg.lfilter([1],np.r_[1,np.zeros(k-1),-a,-a],np.r_[b,np.zeros(n-k)]);y*=np.minimum(1,np.arange(n)/60);return (y+.35*bp(y,180,420))*np.linspace(1,0,n)**.5/ (np.abs(y).max()+1e-9)
def dum():n=int(.5*SR);u=np.arange(n)/SR;return np.sin(2*np.pi*(62*u+26*(1-np.exp(-u*30))/30*2))*np.exp(-u*8)+.25*bp(r.standard_normal(n),200,900)*np.exp(-u*60)
def tek():n=int(.18*SR);u=np.arange(n)/SR;return (bp(r.standard_normal(n),1800,6500)*np.exp(-u*55)+.5*np.sin(2*np.pi*430*u)*np.exp(-u*45))*.8
def zil():n=int(.25*SR);u=np.arange(n)/SR;return hp(r.standard_normal(n),7000)*np.exp(-u*30)*.35
DU,TK,ZL=dum(),tek(),zil();bt=60/112;sc=[0,1,4,5,7,8,10,12,13,16,17,19];hz=lambda k,o=0:146.83*2**((sc[k%12]+12*o)/12)
mel=[[4,3,2,1,2,3,4,None],[5,4,3,2,3,4,5,4],[7,6,5,4,5,None,4,3],[2,3,2,1,0,None,1,0],[7,8,9,8,7,6,5,4],[5,6,7,6,5,4,3,2],[4,5,4,3,2,3,2,1],[0,None,4,3,2,1,0,None]]
t0=ST['noise']-round(ST['noise']/(bt*4))*bt*4;nb=int(E/(bt*4))+2
cut=S['cutback'];drop=(L[12][0],ST['mblur'])
for b in range(nb):
    a=t0+b*bt*4;lv=sum(a>=v-.6 for v in ST.values())
    if cut[0]-.6<a<cut[0]+.6:continue
    q=drop[0]-.2<a<drop[1]-.5
    if not q:
        for p,x,g in[(0,DU,1),(1,TK,.6),(1.5,TK,.4),(2,DU,.85),(3,TK,.65)]+([(.5,TK,.25),(2.5,TK,.3),(3.25,TK,.2),(3.5,TK,.35),(3.75,TK,.22)] if lv>=3 else []):
            if lv>=1 or x is DU:put(mus,x,a+p*bt,g*(.30+.018*lv),0 if x is DU else .25)
        if lv>=6:
            for p in range(8):put(mus,ZL,a+p*bt/2,.16+.1*(p%2),-.35)
        if lv>=11:
            for p in(0,2):put(mus,DU,a+p*bt,.35)
    if lv>=1:
        for i,k in enumerate(mel[b%8]):
            if k is not None and not(q and i%2):put(mus,oud(hz(k,0 if lv<7 or b%2 else 1),1.0,.35+.05*lv),a+i*bt/2+r.uniform(0,.008),.17+.008*lv,-.3)
            if lv>=8 and k is not None and i%2==0:put(mus,oud(hz(k,-1),1.4,.3),a+i*bt/2,.2,.2)
    dr=[0,0,3,0,5,3,1,0][b%8];f=hz(dr,-1);n=int(bt*4.3*SR);u=np.arange(n)/SR;env=np.minimum(1,np.minimum(u/.25,(bt*4.3-u)/.3))
    pad=sum(sg.sawtooth(2*np.pi*f*m*u*(1+d)+d*900) for m in(1,1.5,2) for d in(-.002,.0025));put(mus,lp(pad,350+110*lv)*env,a,.016+.0028*lv,0)
    if lv>=5:st=sum(np.sin(2*np.pi*f*4*m*u*(1+.004*np.sin(2*np.pi*5.2*u)/5.2)) for m in(1,1.2599,1.4983));put(mus,st*env,a,.006+.0015*lv,.3)
def whoosh(d,a,b,c=.6):
    n=int(d*SR);x=r.standard_normal(n);u=np.linspace(0,1,n);o=np.zeros(n);Z=np.fft.rfftfreq(2048,1/SR);w=np.hanning(2048)
    for i in range(0,n-2048,512):k=(i+1024)/n;f=a*(b/a)**k;o[i:i+2048]+=np.fft.irfft(np.fft.rfft(x[i:i+2048]*w)*np.exp(-((np.log2(np.maximum(Z,20)/f))/.7)**2))*w
    e=np.where(u<c,(u/c)**2,((1-u)/(1-c))**1.5);o*=e;return o/np.abs(o).max()
def shim(f=1174):n=int(1.6*SR);u=np.arange(n)/SR;return sum(np.sin(2*np.pi*f*m*u)*np.exp(-u*(3+m))/(m) for m in(1,1.4983,2.01,2.67,3.99))*.4
for i,(k,a) in enumerate(ST.items()):put(fx,whoosh(1.5,250,2600,.35),a-.35,.20);put(fx,shim(587.3*2**(sc[i%12]/12)),a+.02,.11,.3*(-1)**i);put(fx,DU,a+.02,.5)
Dt=1/240;T=np.arange(0,E+1,Dt);k=np.ones_like(T);ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1));sp=6.6+2.9*ss(ST['mblur']-.1,ST['mblur']+.8,T)
for j in S['jumps']:k*=1-.8*ss(j[0]-.02,j[0]+.1,T)*(1-ss(j[0]+j[1]-.12,j[0]+j[1],T))
ph=np.cumsum(Dt*k*(sp/6.6)**.6/.64);
for m in range(1,int(ph[-1]*2)):
    a=T[np.searchsorted(ph,m/2+.12)];air=any(j[0]<a<j[0]+j[1] for j in S['jumps']);
    if air or a>E-.2:continue
    n=int(.16*SR);u=np.arange(n)/SR;pool=S['pool'][0]<a<S['pool'][1];x=bp(r.standard_normal(n),90,700)*np.exp(-u*45)*1.6+bp(r.standard_normal(n),1500,5000)*np.exp(-u*70)*.35
    if pool:n=int(.4*SR);u=np.arange(n)/SR;x=bp(r.standard_normal(n),500,6000)*np.exp(-u*13)*np.minimum(1,u/.01)*1.1
    put(fx,x,a,.22,.12*(-1)**m)
for a in S['blades']:put(fx,whoosh(.8,500,1500,.5),a-.45,.35,.4);n=int(.7*SR);u=np.arange(n)/SR;put(fx,sum(np.sin(2*np.pi*f*u) for f in(2130,3270,4790))*np.exp(-u*7),a-.05,.022,-.3)
for a,d,h in S['jumps']:put(fx,whoosh(d,300,1100,.4),a,.30);n=int(.4*SR);u=np.arange(n)/SR;put(fx,np.sin(2*np.pi*70*u)*np.exp(-u*14)+bp(r.standard_normal(n),150,1500)*np.exp(-u*18)*.6,a+d,.5)
w=bp(r.standard_normal(N),120,700)*(.5+.5*np.sin(t*.7)**2);put(fx,w*(.35+.65*ss(ST['mblur'],ST['mblur']+1,t)),0,.05)
put(fx,whoosh(.5,2500,300,.2),cut[0]-.1,.4);put(fx,whoosh(.7,300,3500,.8),cut[1]-.55,.45)
g=1-.75*(ss(cut[0]-.05,cut[0]+.05,t)-ss(cut[1]-.1,cut[1]+.05,t));mus*=g[:,None]
Lr=int(1.5*SR);u=np.arange(Lr)/SR
def rev(x,g):
    o=x.copy()
    for c in(0,1):ir=lp(r.standard_normal(Lr),5000)*np.exp(-u*4.2);ir/=np.sqrt((ir**2).sum());o[:,c]+=g*sg.fftconvolve(x[:,c],ir)[:N]
    return o
v=np.zeros((N,2))
for i,a in enumerate(S['put']):put(v,np.load(f'l/{i+1}.npy'),a)
from scipy.ndimage import uniform_filter1d;act=uniform_filter1d((np.abs(v[:,0])>.012).astype(float),int(.22*SR));act=np.clip(act*2,0,1)
rm=lambda x:np.sqrt((x**2).mean());mus=rev(mus,.22);mus*=.10/rm(mus);fx=rev(fx,.12);fx*=.060/rm(fx)
y=mus*(1-.60*act)[:,None]+fx*(1-.42*act)[:,None]+rev(v,.07)*1.25
fd=np.clip(t/.15,0,1)*np.clip((E-t)/1.0,0,1);y*=fd[:,None];y=np.tanh(y*1.1)*.9
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32000).astype('<i2').tobytes());print(E,np.abs(y).max())
