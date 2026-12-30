# yurish/yugurish yozuvini 30 kadr/s da, sikl uzunligi va oyoq tegishi bilan qayta olish; Xbot va Soldier ni solishtirish
import re,json,sys
src=open('odam.py').read();a=src.index("# --- animatsiyalar (Xbot)");code=src[a:].split('json.dump(')[0]
import numpy as np,struct
S='/tmp/claude-0/s/154332433481/scratchpad/';H0=json.load(open('../eski/harakat.json')) if __import__('os').path.exists('../eski/harakat.json') else json.load(open('../web/harakat.json'))
N=[b[0] for b in H0['bones']];par=[b[1] for b in H0['bones']]
code=code.replace("*(20 if a['name']!='idle' else 8)","*(30 if a['name']!='idle' else 12)").replace("a['name'] not in('idle','walk','run')","a['name'].lower() not in('idle','walk','run')").replace("AN[a['name']]","AN[a['name'].lower()]").replace("a['name']!='idle'","a['name'].lower()!='idle'").replace("a['name']=='idle'","a['name'].lower()=='idle'")
def run(f):
    g=dict(np=np,struct=struct,json=json,S=S,N=N,par=par);exec(code.replace('pop/w/Xbot.glb','pop/w/'+f),g);return g['AN'],g['Bp'],g['Rb']
if __name__=='__main__':
    for f in['Xbot.glb','Soldier.glb']:
        try:
            AN,Bp,Rb=run(f);print(f,{k:(v['n'],v['d']) for k,v in AN.items()})
            json.dump(dict(bones=[[k,p] for k,p in zip(N,par)],an=AN),open('h_'+f[:4]+'.json','w'),separators=(',',':'))
        except Exception as e:print(f,'XATO',repr(e)[:300])
