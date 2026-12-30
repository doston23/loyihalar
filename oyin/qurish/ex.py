# tanlangan freesound yozuvlarini (id) parquet'dan ajratish
import json,sys,pyarrow.parquet as pq
from huggingface_hub import HfFileSystem
from concurrent.futures import ThreadPoolExecutor as T
W=set(sys.argv[1:]);fs=HfFileSystem();R=[json.loads(l) for l in open('m.jl')];R=[r for r in R if r[3]['freesound_id'] in W]
def f(r):
    p,g,i,m=r
    try:
        a=pq.ParquetFile(fs.open(p,block_size=1<<20)).read_row_group(g,columns=['audio'])['audio'][i].as_py();b=a.get('bytes') if isinstance(a,dict) else a;n='f'+m['freesound_id'];open(n+'.bin','wb').write(b);return n,len(b),m['license'],m['title'],m['username'],m['description'][:200]
    except Exception as e:return m['freesound_id'],str(e)[:150]
with T(4) as e:
    for x in e.map(f,R):print(x)
