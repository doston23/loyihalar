import numpy as np,wave,json
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.ndimage import uniform_filter1d
S=json.load(open('sched.json'));K=S['st'];CU=S['cu'];T=S['end'];SR=48000;N=int(T*SR);t=np.arange(N)/SR;r=np.random.default_rng(5);WP=CU+48/24
bp=lambda x,a,b:sosfilt(butter(2,[a/(SR/2),b/(SR/2)],'band',output='sos'),x);lp=lambda x,a:sosfilt(butter(2,a/(SR/2),output='sos'),x);nz=lambda:r.standard_normal(N)
ss=lambda a,b,x=t:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def st(x,p=0):return np.stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)],1)*1.41
rms=lambda x:np.sqrt((x**2).mean())
# --- mashina: boshida o'yinchoq "tir-tir", keyin sport motor
toy=np.sign(np.sin(2*np.pi*np.cumsum(62*(1+.03*np.sin(t*9)))/SR))*(np.sin(2*np.pi*9*t)>-.2);toy=lp(toy,900)*(1-ss(K[1],K[1]+1))
v=5+ss(K[3],K[3]+1.5)*7+ss(K[5],K[5]+1.5)*5+ss(K[8],K[8]+1.4)*16+ss(K[9]-.1,K[9]+1.3)*29
G=[0,9,16,26,38,50,70];rpm=np.zeros(N)
for a,b in zip(G,G[1:]):m=(v>=a)&(v<b);rpm[m]=.42+.58*(v[m]-a)/(b-a)
rpm+=ss(K[9]+1.4,CU)*.12*(1+np.sin(2*np.pi*t/3.1));rpm=uniform_filter1d(rpm,int(.09*SR));f0=58+118*rpm;ph=2*np.pi*np.cumsum(f0*(1+.004*lp(nz(),9)*30))/SR
eng=sum(np.sin(ph*k+k*k*.9)*a for k,a in((.5,.35),(1,1),(1.5,.4),(2,.75),(3,.5),(4,.36),(5,.2),(6,.22),(8,.12)));eng=np.tanh(eng*1.2)+.2*bp(nz(),500,3000)*(.5+.5*np.sin(ph));eng=lp(eng,1100+1500*0)*.6+bp(eng,700,2600)*.5
eng*=ss(K[2]-.2,K[2]+.6)*.35+ss(K[8],K[8]+1)*.3+ss(K[9],K[9]+1)*.35
rain=(bp(nz(),900,9000)*.6+bp(nz(),3000,12000)*.4)*ss(K[6],K[6]+1.2);road=bp(nz(),200,2400)*ss(K[5],K[5]+1)*(v/62)**1.1;wind=bp(nz(),120,700)*(v/62)**1.5
hum=(np.sin(2*np.pi*100*t)+.5*np.sin(2*np.pi*200*t)+.3*np.sin(2*np.pi*400*t))*ss(K[4],K[4]+.5)*(1-ss(K[6],K[6]+1))*(.6+.4*(bp(nz(),2,20)>0))
fx=st(toy*.10)+st(eng*.17)+st(rain*.055,-.35)+st(np.roll(rain,1777)*.055,.35)+st(road*.10)+st(wind*.12)+st(hum*.012)
for a,p in((K[9]+2.2,-.7),(K[10]+1.5,.7),(48.,-.6),(50.6,.6)):  # yonidan o'tish
    q=t-a;b=np.exp(-(q/.28)**2);fx+=st(bp(nz(),250,2500)*b*.12+np.sin(2*np.pi*np.cumsum(150-45*np.tanh(q*4))/SR)*b*.06,p)
# --- musiqa: tungi synthwave, 112 bpm, qadam-baqadam kuchayadi
bt=60/112;bar=4*bt;f=lambda m:440*2**((m-69)/12);mus=np.zeros((N,2));dr=np.zeros((N,2));ch=[(45,57,60,64),(41,53,57,60),(48,55,60,64),(43,55,59,62)];t0=K[1]-bar*np.floor(K[1]/bar)
def add(b,x,a,g,p=0):
    i=int(a*SR)
    if 0<=i<N:x=x[:N-i];b[i:i+len(x)]+=st(x*g,p)
q_=lambda a:sum(a>=k-.3 for k in K[1:]);saw=lambda fr,n,d=0:2*((fr*np.arange(n)/SR+d)%1)-1
kick=(lambda u:np.sin(2*np.pi*(47*u+3.6*(1-np.exp(-u/.028))))*np.exp(-u/.16))(np.arange(int(.5*SR))/SR);sn=(lambda u:(bp(r.standard_normal(len(u)),900,8000)*np.exp(-u/.10)+.5*np.sin(2*np.pi*185*u)*np.exp(-u/.05)))(np.arange(int(.45*SR))/SR);hh=(lambda u:bp(r.standard_normal(len(u)),7000,15000)*np.exp(-u/.022))(np.arange(int(.1*SR))/SR)
for b in range(-1,int(T/bar)+1):
    a=t0+b*bar;c=ch[b%4];n=int((bar+.5)*SR);u=np.arange(n)/SR;w=np.minimum(1,u/.12)*np.minimum(1,(n/SR-u)/.5);lv=q_(max(a,0)+.4)
    for j,m in enumerate(c[1:]):
        for d in(-.0035,.0035):add(mus,lp(saw(f(m)*(1+d),n,j*.3),500+240*lv)*w,a,.020+.0022*lv,d*180)
    for k in range(8):
        n2=int(bt*.5*SR);u2=np.arange(n2)/SR
        if lv>=2:add(mus,lp(saw(f(c[0]-12),n2)+.6*np.sin(2*np.pi*f(c[0]-12)*u2),260+90*lv)*np.exp(-u2/.16),a+k*bt/2,.085)
    if lv>=4:
        for k in range(16):m=c[1+[0,1,2,1][k%4]]+12*(1+(k%8>5));n3=int(.32*SR);u3=np.arange(n3)/SR;add(mus,lp(saw(f(m),n3),1100+260*lv)*np.exp(-u3/.09),a+k*bt/4,.022,(-.6,.6)[k%2])
    for k in range(4):
        tt=a+k*bt;l=q_(tt+.05)
        if l>=3:add(dr,kick,tt,.24)
        if l>=5 and k%2:add(dr,sn,tt,.10)
        if l>=4:add(dr,hh,tt+bt/2,.05,.3)
        if l>=8:add(dr,hh,tt+bt/4,.022,-.3);add(dr,hh,tt+3*bt/4,.022,-.3)
ir=r.standard_normal((int(1.8*SR),2))*np.exp(-np.arange(int(1.8*SR))/SR/.45)[:,None];ir=np.stack([bp(ir[:,i],300,6500) for i in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));mus+=np.stack([fftconvolve(mus[:,i],ir[:,i])[:N] for i in(0,1)],1)*.35
dk=np.ones(N)
for b in range(-4,int(T/bt)+1):
    a=t0+b*bt
    if a>0 and q_(a+.05)>=3:i=int(a*SR);m=min(N-i,int(.3*SR));dk[i:i+m]*=(.45+.55*np.linspace(0,1,m)**.7) if m>0 else 1
mus=mus*dk[:,None]+dr
# --- urg'u tovushlari
sfx=np.zeros((N,2))
def wh(d,a,b):n=int(d*SR);x=r.standard_normal(n);u=np.linspace(0,1,n);return(bp(x,a,a*2.5)*(1-u)+bp(x,b,b*2)*u)*np.where(u<.4,(u/.4)**2,((1-u)/.6)**1.5)
bell=lambda q:(lambda u:sum(np.sin(2*np.pi*q*m*u)*np.exp(-u*(3+m))/m for m in(1,1.4983,2.01,2.67))*np.minimum(1,u/.003))(np.arange(int(1.4*SR))/SR);hit=(lambda u:np.sin(2*np.pi*(44*u+2.6*(1-np.exp(-u/.05))))*np.exp(-u/.35))(np.arange(int(1.4*SR))/SR)
bl=lambda q,d=.07:(lambda u:np.sign(np.sin(2*np.pi*q*u))*np.exp(-u/d*2))(np.arange(int(d*2*SR))/SR)
for i,k in enumerate(K[1:]):add(sfx,wh(1.2,300,2800),k-.45,.09);add(sfx,bell(440*2**([0,3,5,7,10,12,15,17,19,24][i]/12)),k,.035,(-.3,.3)[i%2]);add(sfx,hit,k,.17)
add(sfx,lp(bl(330,.16)+0,1500),3.25,.05);add(sfx,lp(bl(247,.3),1200),3.5,.05)  # "u esa..." kulgili pasayish
n=int(1.25*SR);u=np.arange(n)/SR;add(sfx,np.sin(2*np.pi*np.cumsum(300+900*u)/SR)*np.sin(np.pi*u/1.25)**.5*(.6+.4*np.sin(2*np.pi*24*u)),K[1]+.05,.035)  # skaner
n=int(2*SR);u=np.arange(n)/SR;add(sfx,lp(r.standard_normal(n),130)*np.sin(np.pi*u/2)**.7,K[3],.9)  # shahar gumburlashi
for i in range(7):add(sfx,bp(r.standard_normal(int(.05*SR)),1500,7000)*np.exp(-np.arange(int(.05*SR))/SR/.012),K[4]+.05+i*.13+r.uniform(0,.05),.10,r.uniform(-.7,.7))
for i in range(5):add(sfx,bl(880*2**(i*3/12),.045),K[10]+.05+i*.11,.022,(-.4,.4)[i%2])
add(sfx,wh(1.6,260,3000),WP-.75,.16);add(sfx,bell(880),WP,.055);add(sfx,hit,WP,.28);add(sfx,hit,CU,.10)
vo=np.zeros((N,2))
for i,a in enumerate(S['put']):add(vo,np.load(f'l/{i}.npy'),a,.707)
act=np.clip(uniform_filter1d((np.abs(vo[:,0])>.012).astype(float),int(.25*SR))*2,0,1)[:,None]
bg=mus/rms(mus)*.072*(1-.62*act)+fx/rms(fx)*.05*(1-.62*act)+sfx*(1-.35*act);m=bg+vo*1.15
d=1-.7*np.clip((t-CU)/.12,0,1)*(1-np.clip((t-WP+.12)/.2,0,1));m*=d[:,None];m*=(np.minimum(1,t/.1)*np.minimum(1,(T-t)/1.2))[:,None];m=np.tanh(m*1.1)*.9
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32000).astype('<i2').tobytes());print(T,abs(m).max(),'ovoz/fon dB',20*np.log10(rms(vo[act[:,0]>.5]*1.15)/rms(bg[act[:,0]>.5])))
