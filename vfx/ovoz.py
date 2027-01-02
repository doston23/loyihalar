# Ovoz: musiqa o'rnida past drone + zarbalar, wipe shamoli, yig'ilish taqillashi, poyezd guvillashi, zal shovqini.
import sys,json,subprocess,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000; R=json.loads(subprocess.check_output([sys.executable,__file__.rsplit('/',1)[0]+'/yig.py',sys.argv[1],'-','--reja']))
T=R['kadr']/25; N=int(T*SR); m=np.zeros((N,2)); rs=np.random.RandomState(4); t=np.arange(N)/SR
def bp(x,a,b): return sosfilt(butter(2,[a/(SR/2),min(b,SR*.49)/(SR/2)],'band',output='sos'),x)
def put(x,at,v=1,pan=0):
    i=int(at*SR); x=x[:max(0,N-i)]
    if i<0 or not len(x): return
    m[i:i+len(x),0]+=x*v*(1-pan)**.5; m[i:i+len(x),1]+=x*v*(1+pan)**.5
def env(n,a,d): u=np.arange(n)/SR; return np.minimum(u/a,1)*np.exp(-np.maximum(u-a,0)/d)
def whoosh(d=.5,lo=300,hi=5000):
    n=int(d*SR); x=rs.randn(n); u=np.linspace(0,1,n); return (bp(x,lo,hi*.4)*(1-u)+bp(x,lo*3,hi)*u)*np.sin(np.pi*u)**2
def hit(f=46,d=.9): n=int(2*SR); u=np.arange(n)/SR; return np.sin(2*np.pi*(f*u+26*(1-np.exp(-u*16))/16))*env(n,.003,d)+bp(rs.randn(n),60,900)*env(n,.001,.05)*.5
def tok(f): n=int(.25*SR); u=np.arange(n)/SR; return (np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*2.76*u))*env(n,.001,.035)+bp(rs.randn(n),800,6000)*env(n,.001,.012)
# akkordlar: har shotda ko'tariladi
chords=[(36.71,55,73.42,110,146.8,174.6),(34.65,51.9,69.3,103.8,138.6,164.8),(29.14,58.27,87.3,116.5,146.8,174.6),(36.71,55,110,146.8,185,220)]
for (s,a,b),c in zip(R['shot'],chords):
    a,b=a/25,b/25; e=np.clip((t-a+.6)/1.6,0,1)*np.clip((b+.9-t)/1.8,0,1); g=.25+.75*np.clip((t-a)/(b-a),0,1)**1.3
    for k,f in enumerate(c):
        for dt in(-.25,.3):
            x=np.zeros(N)
            for h in range(1,7): x+=np.sin(2*np.pi*(f+dt*(.3+k*.2))*h*t+rs.rand()*6)/h**1.7*(1 if h<3 else g)
            x*=e*g*.026*(1+.25*np.sin(2*np.pi*.13*t+k)); m[:,0 if dt<0 else 1]+=x; m[:,1 if dt<0 else 0]+=x*.4
    put(hit(),a,.55)
# puls
for (s,a,b) in R['shot']:
    q=a/25+2.0
    while q<b/25-.5: put(hit(52,.13),q,.13+.1*(q-a/25)/((b-a)/25)); q+=.5
for f,s,k in R['voqea']:
    if k in('keldi',): continue
    put(whoosh(.45),f/25-.10,.20,rs.uniform(-.4,.4))
    if k in('final','sum!','live_clay','sumns'): put(hit(50,.5),f/25+.12,.34)
# yig'ilish: bo'laklar taqillashi
B=R['shot'][1][1]/25
for a,b,n,lo,hi,v in ((.2,1.5,26,90,180,.16),(1.2,2.0,26,120,240,.17),(1.8,2.7,40,500,1100,.06),(2.0,3.1,26,110,210,.15),(2.5,4.3,54,700,2400,.055),(3.3,5.0,46,260,620,.05)):
    for x in np.sort(rs.uniform(a,b,n)): put(tok(rs.uniform(lo,hi)),B+x,v*rs.uniform(.5,1),rs.uniform(-.8,.8))
# poyezd: B yig'ilishida va oxirgi shotda
def train(at,d,v,stop):
    n=int(d*SR); u=np.arange(n)/SR; x=rs.randn(n); k=np.clip(u/stop,0,1); r=bp(x,35,220)*1.5+bp(x,300,1400)*.35; r*=np.sin(np.pi*np.clip(k*.92+.04,0,1))**.8*(1-k)**.25
    br=bp(x,2300,2700)*np.exp(-((u-stop*.85)/.35)**2)*.5+np.sin(2*np.pi*2450*u+3*np.sin(2*np.pi*6*u))*np.exp(-((u-stop*.9)/.25)**2)*.03; put(r*1.1+br,at,v,-.35)
    for q in np.cumsum(.20/np.maximum(.12,1-np.linspace(0,.95,14))): 
        if q<stop: put(tok(95),at+q,.22*v,-.3); put(tok(120),at+q+.07,.16*v,-.3)
    h=int(.9*SR); uu=np.arange(h)/SR; put(bp(rs.randn(h),3000,9000)*env(h,.01,.28),at+stop+.15,.16*v,-.3)
train(B+2.7,3.2,.35,1.9); C=R['shot'][3][1]/25; train(C-.15,4.2,.8,2.1)
amb=bp(rs.randn(N),150,900)*.012*(1+.5*np.sin(2*np.pi*.21*t)); gate=np.clip((t-C)/.3,0,1)+.35*(t<2); m+= (amb*gate)[:,None]
ir=rs.randn(int(2.4*SR),2)*np.exp(-np.arange(int(2.4*SR))/SR/.55)[:,None]; w=np.stack([fftconvolve(m[:,c],ir[:,c])[:N] for c in(0,1)],1); w/=np.abs(w).max(); m=m/np.abs(m).max()+w*.32
m*=np.clip((T-t)/1.0,0,1)[:,None]*np.clip(t/.15,0,1)[:,None]; m=np.tanh(m*1.5); m*=.82/np.abs(m).max(); wavfile.write(sys.argv[2],SR,(m*32767).astype(np.int16)); print('ovoz',T)
