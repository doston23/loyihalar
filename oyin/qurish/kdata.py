# ko'cha ma'lumotlari: haqiqiy bekatlar (nomi bilan) va piyodalar o'tish joylari -> shahar.json; relyefli yuzalar
import json,numpy as np,pyarrow.parquet as pq,shapely,re
from shapely import from_wkb
from PIL import Image
LO,LA=69.2797,41.3113;kx=111320*np.cos(np.radians(LA));ky=111132
t=pq.read_table('../../sh/infrastructure.parquet',columns=['class','names','geometry']);c=t['class'].to_pylist();n=t['names'].to_pylist()
G=from_wkb(np.array(t['geometry'].to_pylist(),dtype=object))
s=open('../eski2_shahar.json').read();M=json.loads(s);X0,X1,Z0,Z1=M['bx']
SV=[int(round(v)) for g,k in zip(G,c) if k=='traffic_signals' for v in [(shapely.get_coordinates(g)[0][0]-LO)*kx,-(shapely.get_coordinates(g)[0][1]-LA)*ky]]
print('SV mos',SV[:6],M['SV'][:6])
BT=[];CR=[];NM={};L=[]
for g,k,q in zip(G,c,n):
    if k not in('bus_stop','crossing'):continue
    p=shapely.get_coordinates(g)[0];x=(p[0]-LO)*kx;z=-(p[1]-LA)*ky
    if not(X0<x<X1 and Z0<z<Z1):continue
    if k=='crossing':CR+= [round(x),round(z)];continue
    m=(q or {}).get('primary') or '';m=m.replace('`','‘').replace("'",'‘').replace('ʻ','‘').strip()
    if re.search('[а-яА-Я]',m) or len(m)>30:m=''
    if m and m not in NM:NM[m]=len(L);L.append(m)
    BT+=[round(x*10),round(z*10),NM.get(m,-1)]
s=s.rstrip();assert s[-1]=='}'
s=s[:-1]+',\n"BN":'+json.dumps(L,ensure_ascii=False,separators=(',',':'))+',\n"BT":'+json.dumps(BT,separators=(',',':'))+',\n"CR":'+json.dumps(CR,separators=(',',':'))+'}'
json.loads(s);open('../web/shahar.json','w').write(s);print('bekat',len(BT)//3,'nom',len(L),'otish',len(CR)//2,len(s))
T='../t2/'
def pk(a,o,sz,q):
    d=np.asarray(Image.open(T+a+'.jpg').convert('RGB').resize((sz,sz),3),float)/255;N=np.asarray(Image.open(T+a+'_n.jpg').convert('RGB').resize((sz,sz),3),float)
    l=d@[.3,.59,.11];l=np.clip(l/l.mean()*.5,0,1)*255;Image.fromarray(np.dstack([N[...,0],N[...,1],l]).round().astype('u1')).save('../web/'+o,quality=q,subsampling=0)
pk('worn_asphalt','asfalt_n.jpg',768,82);pk('concrete_pavers','yolka_n.jpg',768,84);Image.open(T+'concrete_pavers.jpg').resize((768,768),3).save('../web/yolka2.jpg',quality=80)
