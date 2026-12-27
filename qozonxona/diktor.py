# Diktor ovozini sahnalarga joylash. python diktor.py <diktor.wav> <musiqa.wav> <natija.wav>
import numpy as np,sys,wave
def rd(f):
    w=wave.open(f);x=np.frombuffer(w.readframes(10**9),'<i2').astype('f8')/32768;return x.reshape(-1,w.getnchannels()),w.getframerate()
v,sv=rd(sys.argv[1]);b,SR=rd(sys.argv[2]);v=v[:,0]
n=int(len(v)*SR/sv);F=np.fft.rfft(v);G=np.zeros(n//2+1,complex);G[:len(F)]=F;f=np.fft.rfftfreq(n,1/SR)
G*=1/np.sqrt(1+(85/np.maximum(f,1))**6)*(1+.35*np.exp(-((f-3600)/1800)**2)-.12*np.exp(-((f-280)/160)**2));v=np.fft.irfft(G,n)*SR/sv
# (audiodagi boshlanish, tugash, videodagi vaqt)
SEG=[(0,.70,.45),(.80,2.32,1.25),(2.50,4.85,4.75),(4.98,7.02,8.65),(7.08,7.90,12.55),(7.91,9.27,14.35),(9.28,9.90,17.02),(10.02,13.05,17.72),(13.16,14.62,20.95),(14.76,16.90,22.55)]
rms=lambda x:np.sqrt(np.mean(np.sort(x**2)[-int(len(x)*.5):]));ref=np.median([rms(v[int(a*SR):int(z*SR)]) for a,z,_ in SEG])
o=np.zeros(len(b));act=np.zeros(len(b));end=0
for a,z,t in SEG:
    s=v[int(a*SR):int(z*SR)].copy();g=np.clip(ref/rms(s),.7,6);k=int(.018*SR);s[:k]*=np.linspace(0,1,k);s[-k*2:]*=np.linspace(1,0,k*2);i=int(t*SR);o[i:i+len(s)]+=s*g;act[i:i+len(s)]=1
    print(f'{t:5.2f}-{t+z-a:5.2f}  {20*np.log10(g):+.1f} dB',"USTMA-UST" if t<end-.02 else "");end=t+z-a
# yengil kompressor
w=int(.012*SR);e=np.sqrt(np.convolve(o**2,np.ones(w)/w,'same'))+1e-9;th=.09;gn=np.minimum(1,(e/th)**(1/2.6-1));gn=np.convolve(gn,np.ones(w*3)/(w*3),'same');o=o*gn;o*=.30/np.sqrt(np.mean(o[act>0]**2))*.62
K=int(.38*SR);h=np.hanning(K);h/=h.sum();d=np.convolve(np.pad(act,(0,0)),np.ones(int(.3*SR)),'same')>0;d=np.convolve(d.astype('f8'),h,'same');duck=10**(-10.5*d/20)
y=b*.8*duck[:,None]+o[:,None];y=np.where(np.abs(y)>.7,np.sign(y)*(.7+.25*np.tanh((np.abs(y)-.7)/.25)),y)
r=lambda x:20*np.log10(np.sqrt(np.mean(x[act>0]**2)));print('diktor/musiqa farqi: %.1f dB'%(r(o)-r((b*.8*duck[:,None])[:,0])),'cho`qqi %.2f'%np.abs(y).max())
w=wave.open(sys.argv[3],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
