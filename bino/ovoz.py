import numpy as np,sys,wave
sr=48000;N=sr*15;r=np.random.default_rng(3);a=np.zeros((N,2))
T=lambda d:np.arange(int(d*sr))/sr
def low(x,n):return np.convolve(x,np.ones(n)/n,'same')
def put(t,x,g,p=0):
    i=int(max(0,t)*sr);x=x[:max(0,N-i)];a[i:i+len(x),0]+=x*g*(1-max(0,p));a[i:i+len(x),1]+=x*g*(1+min(0,p))
def whoosh(d):
    t=T(d);n=r.standard_normal(len(t));return (low(n,8)-low(n,80))*np.sin(np.pi*t/d)**2*2
def boom(d=1.4,f=42):
    t=T(d);n=low(r.standard_normal(len(t)),30)*np.exp(-t*7)*2.2;return np.sin(2*np.pi*(f*t+5*(1-np.exp(-t*14))))*np.exp(-t*3.2)+n
def brick():
    d=r.uniform(.03,.09);t=T(d);f=r.uniform(500,1700);return (low(r.standard_normal(len(t)),4)*.9+np.sin(2*np.pi*f*t)*.5)*np.exp(-t*r.uniform(50,110))
t=T(15);w=low(r.standard_normal(N),90);a+=(w*(.7+.3*np.sin(t*1.3)))[:,None]*.5
SL=[2.3,4,4.8,5.6,6.4,7.2,8.05]
put(.05,whoosh(1),.5,-.6);put(.6,whoosh(1.4),.55,.5)
for k in range(130):put(r.uniform(.5,2.7),brick(),r.uniform(.05,.2),r.uniform(-.8,.8))
for i,s in enumerate(SL):
    put(s-.42,whoosh(.45),.45);put(s,boom(1.6 if i==0 else 1.0,40+i*2),.85 if i==0 else .55)
    e=SL[i+1] if i<6 else 9.2
    for k in range(int((e-s)*85)):put(r.uniform(s+.1,e),brick(),r.uniform(.05,.2),r.uniform(-.8,.8))
for i in range(8):put(9.15+i*.09+.4,boom(.3,90),.22)
for k in range(1,6):
    b=10+(k-1)*.36
    for j in range(9):
        q=T(.12);put(b+.3+j*.05,np.sin(2*np.pi*r.uniform(150,260)*q)*np.exp(-q*40)+brick()[:1].sum()*0,.26,r.uniform(-.7,.7));put(b+.3+j*.05,brick(),.16,r.uniform(-.7,.7))
    put(b-.05,whoosh(.4),.32,.5*(-1)**k)
put(11.4,whoosh(1.4),.5)
for i in range(6):q=T(.05);put(13.0+i*.2,(np.sin(2*np.pi*2100*q)+low(r.standard_normal(len(q)),3))*np.exp(-q*140),.2);q=T(1.3);put(13.0+i*.2,np.sin(2*np.pi*[220,277,330,440,554,660][i]*q)*np.exp(-q*2.4)*np.minimum(1,q*40),.075)
q=T(2.2);put(10.9,np.sin(2*np.pi*(55*q+22*q**2))*(q/2.2)**2,.16);put(13.1,boom(1.9,38),.6)
a=np.tanh(a*1.15)*.88;a[-int(.6*sr):]*=np.linspace(1,0,int(.6*sr))[:,None]
f=wave.open(sys.argv[1],'wb');f.setnchannels(2);f.setsampwidth(2);f.setframerate(sr);f.writeframes((a*32767).astype('<i2').tobytes())
