import json,subprocess,concurrent.futures as cf
S=dict(niev='0fcbd3af815141c5b781ce4946fd7358',u2013='eb18b11b97834da295fc170b39fd2a84',u2016='7bc40fb11966421b8fa2cd0ef52350e6',mk3='131573e2229e47e7ac626328bebb1848',cobalt='6bbacfcb4c224acda978f5ee74554b58')
def f(a):
    n,u=a;r=subprocess.run(['curl','-s','-m','20','-w','\n%{http_code}',f'https://api.sketchfab.com/v3/models/{u}/download'],capture_output=True,text=True).stdout
    b,c=r.rsplit('\n',1)
    if c!='200':return n,c,b[:200]
    d=json.loads(b);g=d.get('glb') or d['gltf'];e='glb' if 'glb' in d else 'zip';h=g['url'].split('/')[2]
    k=subprocess.run(['curl','-sL','-m','80','-o',f'{n}.{e}','-w','%{http_code}',g['url']],capture_output=True,text=True).stdout
    return n,h,g['size'],e,k
with cf.ThreadPoolExecutor(5) as e:
    for x in e.map(f,S.items()):print(x)
