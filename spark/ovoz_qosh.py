import subprocess,numpy as np,wave
sr=48000
def rd(f,a,b,t=1.):
    x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',str(a),'-to',str(b),'-i',f,'-af',f'highpass=f=70,atempo={t},acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=2','-ac','1','-ar',str(sr),'-f','f32le','-']),np.float32).astype(float).copy()
    n=int(.012*sr);x[:n]*=np.linspace(0,1,n);x[-3*n:]*=np.linspace(1,0,3*n);return x/np.sqrt(np.mean(x**2))*.16
N=int(15.5*sr);v=np.zeros(N)
for at,x in[(1.52,rd('l/1.wav',.43,1.0)),(2.47,rd('l/1.wav',1.33,1.86)),(3.40,rd('l/1.wav',1.86,2.36)),(5.25,rd('o/erkak.wav',1.655,2.85,.9)),(8.25,rd('o/erkak.wav',2.86,4.53,.9)),(13.62,rd('l/4.wav',0,1.02))]:
    i=int(at*sr);v[i:i+len(x)]+=x;print(at,round(at+len(x)/sr,2))
rng=np.random.default_rng(1);L=int(.9*sr);t=np.arange(L)/sr;W=[]
for c in range(2):
    ir=rng.standard_normal(L)*np.exp(-t*6);ir/=np.sqrt((ir**2).sum());n=N+L;W.append(v+.13*np.fft.irfft(np.fft.rfft(v,n)*np.fft.rfft(ir,n),n)[:N])
V=np.array(W).T
m=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','../v/spark.mp4','-ac','2','-ar',str(sr),'-f','f32le','-']),np.float32).reshape(-1,2)[:N].astype(float);m=np.pad(m,((0,N-len(m)),(0,0)))
e=np.convolve((np.abs(v)>.01).astype(float),np.ones(int(.16*sr))/int(.16*sr),'same');g=1-.62*np.clip(e*1.6,0,1)
y=m*g[:,None]*.85+V*1.45;y=np.tanh(y*1.0);w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(y,-1,1)*32000).astype('<i2').tobytes())
