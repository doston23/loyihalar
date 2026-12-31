# 0- va 12-gaplarni tuzatilgan talaffuz bilan almashtiradi; qolgan vaqtlar o'zgarmaydi
import json,glob,subprocess,numpy as np
SR=48000;g=None
def walk(x):
    if isinstance(x,str) and x.lstrip().startswith('{"') and 'fallback_download_url' in x:
        try:yield json.loads(x)
        except Exception:pass
    elif isinstance(x,dict):
        for v in x.values():yield from walk(v)
    elif isinstance(x,list):
        for v in x:yield from walk(v)
for ln in open(glob.glob('/root/.claude/projects/-home-user-loyihalar/ece694d9*.jsonl')[0]):
    if 'PhXwBakhswNLtbUvFT39' in ln and 'fallback_download_url' in ln:g=next((q for q in walk(json.loads(ln)) if q.get('media')),g)
subprocess.check_call(['curl','-sfS','-o','p2.mp3',g['generation_links'][0]['fallback_download_url']])
W=[w for w in g['media'][0]['words'] if not w['text'].startswith('[')]
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','p2.mp3','-af','highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=8:release=120:makeup=1.5','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32).astype(float)
S=json.load(open('sched_eski.json'));act=lambda s:np.sqrt(np.mean(s[np.abs(s)>.01]**2));ref=np.mean([act(np.load(f'l_eski/{i}.npy')) for i in(0,12)]);x*=ref/act(x)
e=np.sqrt(np.convolve(x**2,np.ones(1440)/1440,'same'));m=next(i for i,w in enumerate(W) if w['text']=='Mana');i,j=int((W[m-1]['end']-.05)*SR),int((W[m]['start']+.05)*SR);c=(i+int(np.argmin(e[i:j])))/SR
T={'Klodga':'Claudega','Спаркым!':'Sparkim!','"Спарк"':'"Spark"'}
for k,a,b,w in((0,0,c,W[:m]),(12,c,len(x)/SR,W[m:])):
    s=x[int(a*SR):int(b*SR)].copy();n=360;s[:n]*=np.linspace(0,1,n);s[-n:]*=np.linspace(1,0,n);np.save(f'l/{k}.npy',s);off=S['put'][k]-a
    S['ws'][k]=[[T.get(q['text'],q['text']),round(q['start']+off,3)] for q in w];S['lines'][k]=[round(w[0]['start']+off,3),round(w[-1]['end']+off,3)]
print('0 tugashi',S['put'][0]+len(np.load('l/0.npy'))/SR,'1 boshi',S['put'][1],S['lines'][1])
S['cta']=S['lines'][12][0];S['cu']=round((S['lines'][12][1]+.45)*24)/24;S['end']=S['cu']+5;json.dump(S,open('sched.json','w'));print(S['lines'][12],S['cu'],S['end'],'film oxirgi kadr',72+round(S['cu']*24)-round((S['st'][10]+1.55)*24)-1)
