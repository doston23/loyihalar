import json,subprocess,numpy as np,os,glob
if not os.path.exists('words.json'):
    for ln in reversed(open(glob.glob('/root/.claude/projects/-home-user-loyihalar/ece694d9*.jsonl')[0]).read().split('\n')):
        if 'S88tgGAYE2bTrXyh0Iho' in ln and 'fallback_download_url' in ln:
            def walk(x):
                if isinstance(x,str) and x.lstrip().startswith('{"') and 'fallback_download_url' in x:
                    try:yield json.loads(x)
                    except Exception:pass
                elif isinstance(x,dict):
                    for v in x.values():yield from walk(v)
                elif isinstance(x,list):
                    for v in x:yield from walk(v)
            g=next((q for q in walk(json.loads(ln)) if q.get('media')),None)
            if g:json.dump(g['media'][0]['words'],open('words.json','w'));open('u.txt','w').write(g['generation_links'][0]['fallback_download_url']);break
    subprocess.check_call(['curl','-sfS','-o','p.mp3',open('u.txt').read()])
os.makedirs('l',exist_ok=True)
SR=48000;W=[w for w in json.load(open('words.json')) if not w['text'].startswith('[')]
print(' '.join(f"{w['text']}@{w['start']:.2f}" for w in W))
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','p.mp3','-af','highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=8:release=120:makeup=1.5','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).astype(float)
e=np.sqrt(np.convolve(x**2,np.ones(1440)/1440,'same'));st=['Claude','Chunki','High','Car','Proced','Neon','Wet','Rain','Volum','Chase','Motion','Game','Mana']
idx=[]
for s in st:
    # 'Mana' ikkinchisi
    idx.append(next(i for i,w in enumerate(W) if w['text'].startswith(s) and (not idx or i>idx[-1])))
idx.append(len(W));cut=[0]
for k in idx[1:-1]:
    a,b=W[k-1]['end']-.18,W[k]['start']+.10;i,j=int(a*SR),int(b*SR);cut.append((i+int(np.argmin(e[i:j])))/SR)
cut.append(len(x)/SR);t=.35;L=[];put=[];ws=[];k0=.12/np.sqrt(np.mean(x[np.abs(x)>.01]**2))
for i in range(13):
    s=x[int(cut[i]*SR):int(cut[i+1]*SR)].copy()*k0;n=360;s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n);np.save(f'l/{i}.npy',s);off=t-cut[i];w=W[idx[i]:idx[i+1]];ws.append([[q['text'],round(q['start']+off,3)] for q in w]);L.append([round(w[0]['start']+off,3),round(w[-1]['end']+off,3)]);put.append(round(t,4));t+=len(s)/SR+(.5 if i==11 else .14)
f=lambda i,s:next(t for x,t in ws[i] if x.startswith(s))
K=[0]+[round(L[i][0]+.05,3) for i in range(2,12)];cu=round((L[12][1]+.45)*24)/24;end=cu+120/24
riv=[[-3.9,-13,2.3],[3.8,-24,2.6],[-.2,-40,.7],[-4,-46,2.2],[3.9,-60,2.4],[.2,-74,.9]]
json.dump(dict(st=K,w1=f(0,'U')-.05,w2=f(1,'Mana')-.05,cta=L[12][0],cu=cu,end=end,lines=L,put=put,ws=ws,riv=riv),open('sched.json','w'));print(end,K,L[12],cu)
