import json,subprocess,numpy as np
SR=48000
def rd(f):return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-af','highpass=f=75,atempo=1.13,acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=2','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).astype(float)
t=.45;L=[]
for i in range(1,19):
    x=rd(f'l/{i}.wav');e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same'));k=np.where(e>.02*1)[0];a,b=max(0,k[0]-1200),min(len(x),k[-1]+3600);x=x[a:b].copy();n=500;x[:n]*=np.linspace(0,1,n);x[-3*n:]*=np.linspace(1,0,3*n);x*=.13/np.sqrt(np.mean(x[np.abs(x)>.01]**2));np.save(f'l/{i}.npy',x)
    if i==9:t+=.25
    L.append([round(t,3),round(t+len(x)/SR,3)]);t+=len(x)/SR+(.50 if i in(2,6,15,16) else .32)
s=[a for a,_ in L];e=[b for _,b in L];END=round(e[-1]+1.6,2)
sg=dict(noise=s[2]+.1,normal=s[3]+.1,rough=s[4]+.1,ao=s[5]+.1,sky=s[6]+.1,shadow=s[7]+.1,refl=s[8]+1.0,sss=s[9]+.1,part=s[10]+.1,vol=s[11]+.1,mblur=s[13]+.1,grade=s[14]+.1)
j=[[s[1]+1.2,.75,.8],[e[5]-1.5,.8,.9],[s[12]+.75,1.1,1.45]]
b=[s[0]+3.0,s[4]+.9,s[7]+1.5,s[10]+1.9,s[16]+1.2]
json.dump(dict(end=END,stage={k:round(v,3) for k,v in sg.items()},pool=[round(s[8]-.1,2),round(e[8]+.35,2)],jumps=j,blades=b,cutback=[s[15]-.05,round(s[15]+1.45,3)],lines=L),open('w/sched.json','w'));print(END,L,j)
