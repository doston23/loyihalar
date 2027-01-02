# ovoz: yomg'ir shovqini -> bosish -> jimlik -> 84 BPM zarb (har kesimda) -> truba ichi -> oqlik
import numpy as np,wave
sr=48000;fps=30;TC=78;SH=[22,21,21,22,24,16,22,24,19,32,24];ST=np.cumsum([0]+SH);NF=TC+ST[-1];D=NF/fps;n=int(D*sr);t=np.arange(n)/sr;rg=np.random.default_rng(2)
def bp(x,lo,hi):X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X*np.exp(-(np.log(np.maximum(f,1)/np.sqrt(lo*hi))/np.log(hi/lo)*1.7)**2),len(x))
o=np.zeros((n,2))
def add(x,at,g,pan=0):
    i=int(at*sr)
    if i<0:x=x[-i:];i=0
    m=min(len(x),n-i)
    if m>0:o[i:i+m,0]+=x[:m]*g*(1-max(0,pan));o[i:i+m,1]+=x[:m]*g*(1+min(0,pan))
T=np.arange(int(.7*sr))/sr;ns=lambda:rg.normal(size=len(T))
kick=np.sin(2*np.pi*(46*T+110*.035*(1-np.exp(-T/.035))))*np.exp(-T/.16)+.5*bp(ns(),1500,6000)*np.exp(-T/.006)
sub=np.tanh(2.2*np.sin(2*np.pi*(43*T+14*.1*(1-np.exp(-T/.1)))))*np.exp(-T/.33)
sn=bp(ns(),900,7000)*np.exp(-T/.09)*2+.6*np.sin(2*np.pi*190*T)*np.exp(-T/.06);hh=bp(ns(),7000,15000)*np.exp(-T/.025)*2
tik=(np.sin(2*np.pi*2300*T)+.6*np.sin(2*np.pi*3700*T))*np.exp(-T/.012)+.6*np.sin(2*np.pi*180*T)*np.exp(-T/.03)
def whoosh(L,pk):
    m=int(L*sr);x=rg.normal(size=m);u=np.arange(m)/m;e=np.where(u<pk,(u/pk)**2.5,((1-u)/(1-pk))**2);return (bp(x,250,1400)*(1-u)+bp(x,900,5000)*u)*e*1.9
FZ=50/fps;S0=TC/fps
# yomg'ir
for c in(0,1):
    y=bp(rg.normal(size=n),500,9000)*.55+bp(rg.normal(size=n),120,500)*.35;im_=(rg.random(n)>.9994)*rg.normal(size=n)*6;y+=bp(im_,1500,8000)*2.2
    e=np.where(t<FZ,1,np.exp(-(t-FZ)/.05))*np.minimum(1,t/.05);o[:,c]+=y*e*.34+y*.025*(t>=FZ)*(t<S0)
add(whoosh(.4,.3),-.05,.35);add(tik*.6,29/fps,.25);add(tik,FZ,.55)
m=int(.6*sr);u=np.arange(m)/sr;add(np.sin(2*np.pi*(260*.12*(1-np.exp(-u/.12))+38*u))*np.exp(-u/.2),FZ,.55)      # vaqt to'xtashi
add(whoosh(.62,.93),S0-.58,.75)
C=S0+ST[:10]/fps
for k,c in enumerate(C):
    b=SH[k]/fps;b=min(b,.733);add(kick,c,.95);add(sub,c,.55);add(sn,c+b/2,.42);add(kick,c+b*.75,.5)
    for j in range(4):add(hh,c+j*b/4,.14 if j%2 else .22,(-.4,.4)[j%2])
    if k:add(whoosh(.5,.62),c-.31,.7,(-.5,.5)[k%2])
E_=S0+ST[10]/fps;add(whoosh(1.0,.8),E_-.85,.75);add(sub,E_-.03,.8)
u=np.arange(int((D-E_)*sr))/sr;L=D-E_;q=u/L;ru=bp(rg.normal(size=len(u)),60,240)*1.3*np.exp(-u/.5)+bp(rg.normal(size=len(u)),700,6000)*q**3*1.1+.22*np.sin(2*np.pi*(90*u+260*u**3/L**2/3))*q;add(ru,E_,.8)
pad=sum(np.sin(2*np.pi*f*t+p) for f,p in((86,0),(129,1),(172.5,2),(207,.5)))*.03*np.clip((t-S0)/.1,0,1)*np.clip((E_+.2-t)/.3,0,1);o+=pad[:,None]
o=np.tanh(o*1.1);o*=np.clip((D-t)/.06,0,1)[:,None];o*=.84/abs(o).max()
with wave.open('snd2.wav','w') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o*32767).astype('<i2').tobytes())
print(round(D,2),[round(20*np.log10(np.sqrt((o[int(a*sr):int(b_*sr)]**2).mean())+1e-9),1) for a,b_ in((0,FZ),(FZ+.35,S0-.4),(S0,E_),(E_,D))])
