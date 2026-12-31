import json,subprocess,sys
for k in sys.argv[1:]:
  r=subprocess.run(['curl','-sL','-m','25','https://api.polyhaven.com/files/'+k],capture_output=True).stdout
  json.dump(json.loads(r),open(k+'.json','w'));d=json.loads(r);print(k,list(d)[:12], {q:list(v) for q,v in d.get('blend',{}).items()}, {q:sum([v['blend']['size']]+[i['size'] for i in v['blend'].get('include',{}).values()])//10**6 for q,v in d.get('blend',{}).items() if 'blend' in v})
