import json,subprocess,numpy as np,re,os,sys
if not os.path.exists('words.json'):
    for ln in reversed(open('/root/.claude/projects/-home-user-loyihalar/ece694d9-dbf3-5a9b-b0f7-77bbbd7e0ef0.jsonl').read().split('\n')):
        if 'PPofp0KILuWFu4TLpdmW' in ln and 'fallback_download_url' in ln and 'Heightmap' in ln:
            o=json.loads(ln)
            def walk(x):
                if isinstance(x,str) and x.lstrip().startswith('{"generation_links"'):yield json.loads(x)
                elif isinstance(x,dict):
                    for v in x.values():yield from walk(v)
                elif isinstance(x,list):
                    for v in x:yield from walk(v)
            g=next(walk(o),None)
            if g:json.dump(g['media'][0]['words'],open('words.json','w'));open('u.txt','w').write(g['generation_links'][0]['fallback_download_url']);break
    subprocess.check_call(['curl','-sfS','-o','p.mp3',open('u.txt').read()])
SR=48000;W=[w for w in json.load(open('words.json')) if not w['text'].startswith('[')]
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','p.mp3','-af','highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=8:release=120:makeup=1.5','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).astype(float)
e=np.sqrt(np.convolve(x**2,np.ones(1440)/1440,'same'));st=['Sun','"Real','Gerst','Height','Instan','HDRI','Planar','Wake','Particle','Motion','Volum','Color','O\'nta']
idx=[]
for s in st:idx.append(next(i for i,w in enumerate(W) if w['text'].startswith(s) and (not idx or i>idx[-1])))
idx.append(len(W));cut=[0]
for k in idx[1:-1]:
    a,b=W[k-1]['end']-.18,W[k]['start']+.10;i,j=int(a*SR),int(b*SR);cut.append((i+int(np.argmin(e[i:j])))/SR)
cut.append(len(x)/SR);t=.35;L=[];put=[];ws=[];k0=.12/np.sqrt(np.mean(x[np.abs(x)>.01]**2))
for i in range(13):
    s=x[int(cut[i]*SR):int(cut[i+1]*SR)].copy()*k0;n=360;s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n);np.save(f'l/{i}.npy',s);off=t-cut[i];w=W[idx[i]:idx[i+1]];ws.append([[q['text'],round(q['start']+off,3)] for q in w]);L.append([round(w[0]['start']+off,3),round(w[-1]['end']+off,3)]);put.append(round(t,4));t+=len(s)/SR+(.45 if i==11 else .16)
E=round(L[-1][1]+2.2,2);json.dump(dict(st=[0]+[round(L[i][0]+.05,3) for i in range(2,12)],cta=L[12][0],end=E,lines=L,put=put,ws=ws),open('sched.json','w'));print(E,L)
