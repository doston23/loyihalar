import numpy as np,wave,json
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.ndimage import uniform_filter1d
S=json.load(open('sched.json'));K=S['st'];CU=S['cu'];T=S['end'];SR=48000;N=int(T*SR);t=np.arange(N)/SR;r=np.random.default_rng(7);WP=CU+48/24;RV=K[10]+1.55
bp=lambda x,a,b:sosfilt(butter(2,[a/(SR/2),b/(SR/2)],'band',output='sos'),x);lp=lambda x,a:sosfilt(butter(2,a/(SR/2),output='sos'),x);nz=lambda n=N:r.standard_normal(n)
ss=lambda a,b,x=t:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1));rms=lambda x:np.sqrt((x**2).mean())
def st(x,p=0):return np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*1.41
def add(b,x,a,g,p=0):
    i=int(a*SR)
    if 0<=i<N:x=x[:N-i];b[i:i+len(x)]+=st(x*g,p)
# muhit: qish shamoli + salt yurishdagi motor
wL,wR=[bp(nz(),140,900)*(.55+.45*np.sin(2*np.pi*t/7.3+p)*np.sin(2*np.pi*t/4.1+p)) for p in(0,1.7)];e=(ss(K[3]+.4,K[3]+2)*.35+ss(K[5]+.4,K[5]+2)*.65);fx=np.stack([wL,wR],1)*e[:,None]*.9
f0=27*(1+.01*lp(nz(),3)*60);ph=2*np.pi*np.cumsum(f0)/SR;eng=sum(np.sin(ph*k+k*k)*a for k,a in((1,.8),(2,1),(3,.5),(4,.4),(6,.2)));eng=lp(np.tanh(eng),420)+.12*bp(nz(),500,2200)*(.5+.5*np.sin(ph*2));fx+=st(eng*(ss(K[7]+.5,K[7]+1.1))*.32)
# musiqa: 84 bpm, iliq akkordlar, pianino, keyin baraban
bt=60/84;bar=4*bt;f=lambda m:440*2**((m-69)/12);mus=np.zeros((N,2));dr=np.zeros((N,2));ch=[(45,57,60,64,67),(41,53,57,60,64),(48,55,60,64,67),(43,55,59,62,67)];t0=RV-bar*np.floor(RV/bar);saw=lambda q,n,d=0:2*((q*np.arange(n)/SR+d)%1)-1;q_=lambda a:sum(a>=k-.3 for k in K[1:])
def pn(m,d=2.2):u=np.arange(int(d*SR))/SR;q=f(m);return sum(np.sin(2*np.pi*q*k*(1+.0004*k*k)*u)*np.exp(-u*(1.3+.9*k))*a for k,a in((1,1),(2,.5),(3,.25),(4,.12),(5,.06)))*np.minimum(1,u/.004)
u=np.arange(int(.6*SR))/SR;kick=np.sin(2*np.pi*(42*u+3.2*(1-np.exp(-u/.03))))*np.exp(-u/.2);sn=bp(nz(int(.5*SR)),700,6000)*np.exp(-np.arange(int(.5*SR))/SR/.11);hh=bp(nz(int(.1*SR)),7000,15000)*np.exp(-np.arange(int(.1*SR))/SR/.02)
for b in range(-1,int(T/bar)+1):
    a=t0+b*bar;c=ch[b%4];n=int((bar+.7)*SR);u=np.arange(n)/SR;w=np.minimum(1,u/.35)*np.minimum(1,(n/SR-u)/.7);lv=q_(max(a,0)+.4);big=a>=RV-.1
    for j,m in enumerate(c):
        for d in(-.003,.003):add(mus,lp(saw(f(m)*(1+d),n,j*.31),380+110*lv+(700 if big else 0))*w,a,.018+.0012*lv,d*220)
    for k in range(8):
        if a+k*bt/2>0:add(mus,pn(c[1+[0,2,1,3,2,3,1,2][k]]+12),a+k*bt/2,.035+(.012 if k%4==0 else 0),(-.35,.35)[k%2])
    for k in range(4):
        tt=a+k*bt;l=q_(tt+.05);g=1.35 if tt>=RV-.05 else 1
        if tt>RV-1.45 and tt<RV-.05:continue
        if l>=3 and k%2==0:add(dr,kick,tt,.24*g)
        if l>=5 and k%2:add(dr,sn,tt,.06*g)
        if l>=4:add(dr,hh,tt+bt/2,.03*g,.3)
        if l>=7:add(dr,hh,tt+bt/4,.014*g,-.3);add(dr,hh,tt+3*bt/4,.014*g,-.3)
ir=nz(int(2.6*SR)*2).reshape(-1,2)*np.exp(-np.arange(int(2.6*SR))/SR/.7)[:,None];ir=np.stack([bp(ir[:,i],250,6000) for i in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));mus+=np.stack([fftconvolve(mus[:,i],ir[:,i])[:N] for i in(0,1)],1)*.5;mus+=dr
sfx=np.zeros((N,2))
def wh(d,a,b):n=int(d*SR);x=nz(n);u=np.linspace(0,1,n);return(bp(x,a,a*2.5)*(1-u)+bp(x,b,b*2)*u)*np.where(u<.5,(u/.5)**2,((1-u)/.5)**1.5)
bell=lambda q:(lambda u:sum(np.sin(2*np.pi*q*m*u)*np.exp(-u*(3+m))/m for m in(1,1.4983,2.01,2.67))*np.minimum(1,u/.003))(np.arange(int(1.4*SR))/SR);hit=(lambda u:np.sin(2*np.pi*(40*u+2.8*(1-np.exp(-u/.05))))*np.exp(-u/.45))(np.arange(int(1.8*SR))/SR);bl=lambda q,d:(lambda u:np.sign(np.sin(2*np.pi*q*u))*np.exp(-u/d*2))(np.arange(int(d*2*SR))/SR)
for i,k in enumerate(K[1:]):
    k=k+.62 if i<9 else RV;add(sfx,wh(1.2,300,2600),k-.55,.09);add(sfx,bell(440*2**([0,3,5,7,10,12,15,17,19,24][i]/12)),k,.03,(-.3,.3)[i%2]);add(sfx,hit,k,.16 if i<9 else .5)
u_=S['ws'][0];ue=next(x for w,x in u_ if w.startswith('U'));add(sfx,lp(bl(330,.16),1500),ue+.2,.05);add(sfx,lp(bl(247,.3),1200),ue+.45,.05)
for i in range(9):n=int(.09*SR);add(sfx,bp(nz(n),1200,6500)*np.exp(-np.arange(n)/SR/.02),K[4]+.6+i*.09+r.uniform(0,.03),.10,r.uniform(-.6,.6))  # qor g'ichirlashi
for a in(.62,.70):n=int(.03*SR);add(sfx,bp(nz(n),1800,7000)*np.exp(-np.arange(n)/SR/.004),K[7]+a,.35)  # chiroq tugmasi
n=int(1.4*SR);u=np.linspace(0,1,n);add(sfx,bp(nz(n),900,9000)*u**2*(1-ss(.97,1,u)),RV-1.4,.09)  # shovqin yig'iladi
for a in(RV+72/24,RV+120/24):add(sfx,wh(.7,250,1800),a-.35,.08)
add(sfx,wh(1.6,260,3000),WP-.75,.16);add(sfx,bell(880),WP,.05);add(sfx,hit,WP,.3);add(sfx,hit,CU,.10)
vo=np.zeros((N,2))
for i,a in enumerate(S['put']):add(vo,np.load(f'l/{i}.npy'),a,.707)
act=np.clip(uniform_filter1d((np.abs(vo[:,0])>.012).astype(float),int(.25*SR))*2,0,1)[:,None]
bg=mus/rms(mus)*.06*(1-.68*act)+fx/rms(fx)*.04*(1-.6*act)+sfx*(1-.5*act);m=bg+vo*1.15
d=1-.7*np.clip((t-CU)/.12,0,1)*(1-np.clip((t-WP+.12)/.2,0,1));m*=d[:,None];m*=(np.minimum(1,t/.1)*np.minimum(1,(T-t)/1.2))[:,None];m=np.tanh(m*1.1)*.9
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32000).astype('<i2').tobytes());print(T,abs(m).max(),'ovoz/fon dB',20*np.log10(rms(vo[act[:,0]>.5]*1.15)/rms(bg[act[:,0]>.5])))
