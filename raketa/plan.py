import json,subprocess,numpy as np,os
R='''0 Claudega .206 .64|"raketa .88 1.28|yasa" 1.36 1.653|dedingiz. 1.707 2.4|U 2.773 2.8|esa... 3.08 3.6|buni 3.84 4.08|berdi. 4.2 4.68
1 Chunki 5.147 5.28|unga 5.48 5.68|aniq 5.76 6|aytish 6.08 6.24|kerak! 6.32 6.96|Mana 7.08 7.2|shu 7.24 7.44|o'nta 7.48 7.76|so'zni 7.8 8.08|yozib 8.12 8.4|oling. 8.52 9.12
2 High-poly 9.24 9.68|aylanadi! 12.92 13.76
3 Metal 13.84 14.24|yaltiraydi. 15.68 16.8
4 Launch 16.88 17.2|quriladi! 19.32 20.24
5 Volumetric 20.32 20.96|ko'rinadi. 23.6 24.56
6 Fire 24.64 24.88|purkaydi! 27.36 28.32
7 Smoke 28.4 28.72|qoplaydi. 30.76 31.76
8 Camera 31.84 32.16|titraydi! 33.48 34.4
9 Tracking 34.48 34.88|ko'tariladi! 37.44 38.48
10 Atmosphere 38.56 39.12|nurlanadi. 41.4 42.4
11 Mission 42.48 42.8|chiqadi! 44.96 45.76
12 Mana 45.84 46.08|o'xshaydi! 48.04 48.96|O'nta 49 49.28|kerakmi? 50.24 51.04|Izohga 51.08 51.6|yozing! 52.453 53.04'''
WS=[[(q.rsplit(' ',2)) for q in l.split(' ',1)[1].split('|')] for l in R.split('\n')]
SR=48000;x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','p.mp3','-af','highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=8:release=120:makeup=1.5','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).astype(float)
e=np.sqrt(np.convolve(x**2,np.ones(1440)/1440,'same'));cut=[0]
for i in range(1,13):
    b=float(WS[i][0][1]);i0,j=int((b-.42)*SR),int((b+.07)*SR);cut.append((i0+int(np.argmin(e[i0:j])))/SR)
cut.append(len(x)/SR);print([round(c,2) for c in cut]);os.makedirs('l',exist_ok=True)
gap=[.1,.35,.18,.2,.2,.2,.28,.25,.3,.3,.28,.3,0];t=.3;L=[];put=[];ws=[];k0=.12/np.sqrt(np.mean(x[np.abs(x)>.01]**2))

for i in range(13):
    s=x[int(cut[i]*SR):int(cut[i+1]*SR)].copy()*k0;n=360;s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n);np.save(f'l/{i}.npy',s);off=t-cut[i]
    q=np.where(np.abs(s)>.02)[0];L.append([round(float(t+q[0]/SR),3),round(float(t+q[-1]/SR),3)]);ws.append([[w,round(float(a)+off,3)] for w,a,b in WS[i]]);put.append(round(t,4));t+=len(s)/SR+gap[i]
f=lambda i,s:next(t for x,t in ws[i] if x.startswith(s));K=[0]+[round(L[i][0]+.05,3) for i in range(2,12)];cu=round((L[12][1]+.45)*24)/24;end=cu+120/24
json.dump(dict(st=K,w1=f(0,'U')-.05,w2=f(1,'Mana')-.05,cta=L[12][0],cu=cu,end=end,lines=L,put=put,ws=ws),open('web/sched.json','w'));print(end,K,L,cu)
