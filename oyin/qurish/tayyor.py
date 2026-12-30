# Haqiqiy yozuvlardan (CC0, freesound) motor qatlamlari: har biri doimiy chastotali, uzluksiz halqa
import subprocess,numpy as np,json,os
R=32000
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.bin','-f','f32le','-ac','1','-ar',str(R),'-'],capture_output=True).stdout,'f4').astype('f8')
def hp(x,f=22):
    S=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(S*np.clip((q-f*.6)/(f*.4),0,1),len(x))
def f0(w,lo,hi):
    w=w-w.mean();n=1<<17;s=np.abs(np.fft.rfft(w*np.hanning(len(w)),n));fr=np.fft.rfftfreq(n,1/R);c=np.arange(lo,hi,.1);S=np.log(s+1e-4);sc=sum(np.interp(k*c,fr,S)/k**.3 for k in(1,2,3,4))-sum(np.interp((k+.5)*c,fr,S)/k**.3 for k in(1,2,3))*.9;return c[sc.argmax()]
def loop(x,f,sec):# butun davrlar soni, ustma-ust o'tish
    n=int(round(round(sec*f/2)*2/f*R));xf=min(int(R*.12),len(x)-n)
    assert xf>400,(len(x)/R,sec);best=None
    # boshlanish nuqtasini moslash
    for d in range(-int(R/f),int(R/f),4):
        if n+d+xf>len(x) or n+d<100:continue
        c=np.corrcoef(x[:xf],x[n+d:n+d+xf])[0,1]
        if best is None or c>best[0]:best=(c,d)
    m=n+best[1];y=x[:m].copy();a=np.linspace(0,1,xf);k=best[0];g=np.sqrt(np.clip(a*a+(1-a)**2+2*a*(1-a)*max(0,k),.3,1));y[:xf]=(x[:xf]*a+x[m:m+xf]*(1-a))/g;return y,best[0]
def warp(x,ts,fs,F):# oshib boruvchi tovushni doimiy F ga keltirish
    t=np.arange(len(x))/R;f=np.interp(t,ts,fs);ph=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2/R)]);u=np.arange(0,ph[-1],F/R);return np.interp(np.interp(u,ph,t),t,x)
sw=hp(rd('f162501'),30);T=np.arange(.16,2.2,.06);g=[];p=68.
for t in T:
    v=f0(sw[int((t-.14)*R):int((t+.14)*R)],p*.93,min(215,p*1.14));g.append(v);p=v
c=np.polyfit(T,g,4);F=np.polyval(c,T);print('sweep',np.round(g,0))
out={}
def put(n,y,f,k=1.):
    y=y/np.sqrt((y**2).mean())*.13*k;y=np.tanh(y*1.1)/1.1;out[n]=(y,f)
def mid(F0,sec):
    i=np.argmin(abs(F-F0));t=T[i];a,b=max(0,t-.36),min(len(sw)/R,t+.36);x=sw[int(a*R):int(b*R)];e=np.convolve(x**2,np.ones(3200)/3200,'same')**.5;return warp(x/np.maximum(e,1e-3)*e.mean(),T-a,F,F0)
for F0 in(85,115,150):
    x=mid(F0,.4);y,k=loop(x,F0,min(.46,len(x)/R-.13));print(F0,len(y)/R,'moslik',round(k,2));put(f'l{F0}',y,F0)
for n,fl,lo,hi,sec in(('l43','f162506',38,48,1.6),('l207','f162512',195,220,1.35),('z81','f162519',76,86,3.2),('z209','f162521',198,220,1.6)):
    x=hp(rd(fl));f=f0(x[R//3:R//3*4],lo,hi);y,k=loop(x,f,sec);print(n,f,'moslik',round(k,2));put(n,y,float(f))
x=hp(rd('f362942'),24);seg=x[int(19*R):int(27*R)];f=f0(seg,27,33);y,k=loop(seg,f,6);print('idle',f,k);put('idle',y,float(f))
e=np.sqrt(np.convolve(x**2,np.ones(1600)/1600,'same'));print('start darajasi',[f'{i/2}:{e[int(i*R/2)]:.3f}' for i in range(0,56)])
json.dump({k:f for k,(y,f) in out.items()},open('q.json','w'))
import wave
for k,(y,f) in out.items():
    w=wave.open(k+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close()
# o't oldirish, shina, yo'l shovqini
st=hp(rd('f362942'),24);k=int(9.75*R);y=st[k:k+int(3.1*R)].copy();y*=np.minimum(1,np.arange(len(y))/800);y[-int(.5*R):]*=np.linspace(1,0,int(.5*R));y=np.tanh(y/np.abs(y).max()*1.6)*.7
sq=hp(rd('f481713'),300);a=sq[int(16.05*R):int(17.55*R)];e=np.sqrt(np.convolve(a**2,np.ones(1600)/1600,'same'));a=a/np.maximum(e,e.max()*.25);n=len(a)-int(.25*R);x_=a[:n].copy();q=np.linspace(0,1,len(a)-n);x_[:len(q)]=x_[:len(q)]*np.sqrt(q)+a[n:]*np.sqrt(1-q)
rn=hp(rd('f439311'),30);b=rn[int(8*R):int(13*R)];n=len(b)-R;z_=b[:n].copy();q=np.linspace(0,1,R);z_[:R]=z_[:R]*np.sqrt(q)+b[n:]*np.sqrt(1-q)
for nm,y,g in(('ot',y,None),('shina',x_,.13),('yol',z_,.13)):
    if g:y=np.tanh(y/np.sqrt((y**2).mean())*g*1.1)/1.1
    w=wave.open(nm+'.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes());w.close();out[nm]=(y,1)
# bitta faylga: uzluksiz halqa buzilmasligi uchun 16-bit PCM
off=0;J={};buf=[]
for nm,(y,f) in out.items():
    y=(np.clip(y,-1,1)*32767).astype('<i2');J[nm]=[off,len(y),round(float(f),2)];off+=len(y);buf.append(y)
np.concatenate(buf).tofile('../gt/web/motor.bin');json.dump(dict(sr=R,q=J),open('../gt/web/motor.json','w'));print(J,off*2/1e6,'MB')
