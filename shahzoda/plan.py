import json,subprocess,numpy as np
SR=48000;W=[w for w in json.load(open('words.json')) if not w['text'].startswith('[')]
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','p.mp3','-af','highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=8:release=120:makeup=1.5','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).astype(float)
e=np.sqrt(np.convolve(x**2,np.ones(1440)/1440,'same'))
txt=[l.split() for l in open('vo.txt').read().strip().split('\n')];nw=[len(l) for l in txt];print(sum(nw),len(W));assert sum(nw)==len(W)
idx=np.cumsum([0]+nw);cut=[0]
for k in idx[1:-1]:
    a,b=W[k-1]['end']-.18,W[k]['start']+.10;i,j=int(a*SR),int(b*SR);cut.append((i+int(np.argmin(e[i:j])))/SR)
cut.append(len(x)/SR);t=.40;L=[];ws=[];G=.13;k0=.12/np.sqrt(np.mean(x[np.abs(x)>.01]**2))
for i in range(18):
    s=x[int(cut[i]*SR):int(cut[i+1]*SR)].copy()*k0;n=360;s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n)
    if i in(8,15):t+=.2
    np.save(f'l/{i+1}.npy',s);off=t-cut[i];w=W[idx[i]:idx[i+1]];ws.append([round(q['start']+off,3) for q in w]);L.append([round(w[0]['start']+off,3),round(min(w[-1]['end']+off,t+len(s)/SR),3)]);L[-1].append(round(t,4));t+=len(s)/SR+G+(.25 if i in(1,5,16) else 0)
s=[a[0] for a in L];en=[a[1] for a in L];END=round(en[-1]+1.7,2)
sg=dict(noise=s[2],normal=s[3],rough=s[4],ao=s[5],sky=s[6],shadow=s[7],refl=ws[8][2],sss=s[9],part=s[10],vol=s[11],mblur=s[13],grade=s[14])
yor=ws[5][5]   # "Lekin"
j=[[s[1]+1.0,.75,.8],[yor+.5,.8,.9],[s[12]+.75,1.1,1.45]];b=[s[0]+3.1,s[4]+1.4,s[7]+1.6,s[10]+1.6,s[16]+1.2]
sub={'berdi':ws[0][5],'mana':ws[1][5],'lekin':yor,'yol2':ws[15][2]}
json.dump(dict(end=END,stage={k:round(v+.05,3) for k,v in sg.items()},pool=[round(s[8]-.1,2),round(en[8]+.3,2)],jumps=j,blades=b,cutback=[round(s[15]-.05,3),round(ws[15][2]-.05,3)],lines=[a[:2] for a in L],put=[a[2] for a in L],soz=sub),open('w/sched.json','w'));print(END,L,sub)
