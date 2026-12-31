import json,subprocess,os,concurrent.futures as cf
J=[]
def g(u,o):
  os.makedirs(os.path.dirname(o) or '.',exist_ok=True)
  if not os.path.exists(o):subprocess.run(['curl','-sf','-m','85','--retry','2','-A','texture-fetch/1.0','-o',o,u])
  return o,os.path.exists(o) and os.path.getsize(o)
for n,r in(('fir_tree_01','1k'),('dry_branches_medium_01','1k')):
  b=json.load(open(n+'.json'))['blend'][r]['blend'];J.append((b['url'],f'{n}/{n}.blend'));J+=[(v['url'],f'{n}/{k}') for k,v in b['include'].items()]
for n in('snow_02','snow_field_aerial'):
  d=json.load(open(n+'.json'))
  for k in('Diffuse','Displacement','Rough','nor_gl'):J.append((d[k]['2k']['jpg']['url'],f'tx/{n}_{k}.jpg'))
for n in('snowy_forest','snowy_forest_path_01'):
  d=json.load(open(n+'.json'));J.append((d['hdri']['4k']['hdr']['url'],n+'.hdr'));J.append((d['tonemapped']['url'],n+'.jpg'))
with cf.ThreadPoolExecutor(10) as e:
  for x in e.map(lambda j:g(*j),J):
    if not x[1] or x[1]>2e7:print(x)
