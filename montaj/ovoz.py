import numpy as np,subprocess,sys,wave
S,o=sys.argv[1:3];sr=48000;B=8;N=int(sr*14.5);r=np.random.default_rng(4);a=np.zeros(N)
def put(t,x,g):
    i=int(t*sr);x=x[:max(0,N-i)];a[i:i+len(x)]+=x*g
def tt(d):return np.arange(int(d*sr))/sr
def low(x,n):return np.convolve(x,np.ones(n)/n,'same')
def whoosh(d):
    t=tt(d);n=r.standard_normal(len(t));e=np.sin(np.pi*t/d)**2;return (low(n,6)-low(n,60))*e*1.5
def boom(d=1.3):
    t=tt(d);return np.sin(2*np.pi*(45*t+22*(1-np.exp(-t*9))))*np.exp(-t*3.6)
t=tt(.05);put(0,(r.standard_normal(len(t))*np.exp(-t*170)),.6);put(0,boom(),.45);put(0,whoosh(.7),.5)
x=.3
while x<B-.15:
    t=tt(.018);put(x,low(r.standard_normal(len(t)),3)*np.exp(-t*260),.22*r.uniform(.5,1));x+=r.uniform(.025,.075)
for i in range(1,32):
    t=tt(.09);f=r.choice([660,880,990,1320]);put(i*.25,np.sin(2*np.pi*f*t)*np.exp(-t*55),.13)
for i in range(16):put(i*.5,boom(.35),.28)
for i in range(1,8):put(i-.18,whoosh(.4),.28)
t=tt(1.8);put(B-1.8,np.sin(2*np.pi*(120*t+130*t**2))*(t/1.8)**2,.12);put(B-.5,whoosh(.8),.6);put(B,boom(),.6)
v=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',S,'-ac','1','-ar',str(sr),'-f','s16le','-']),np.int16)/32768
v=v.copy();v[-9600:]*=np.linspace(1,0,9600);put(B,v,.85);a=np.tanh(a*1.1)*.9
w=wave.open(o,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((a*32767).astype('<i2').tobytes())
