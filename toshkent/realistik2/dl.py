import json,os,concurrent.futures as cf,subprocess,sys
def get(u,o):
    os.makedirs(os.path.dirname(o),exist_ok=True)
    if not os.path.exists(o):subprocess.run(['curl','-sf','-m','90','--retry','2','-A','texture-fetch/1.0','-o',o,u])
    return o,os.path.exists(o) and os.path.getsize(o)
F=lambda n:json.loads(subprocess.run(['curl','-s','-m','20','-A','texture-fetch/1.0','https://api.polyhaven.com/files/'+n],capture_output=True).stdout)
J=[]
TX='aerial_asphalt_01 asphalt_02 leafy_grass sparse_grass dirt_aerial_02 concrete_pavement white_rough_plaster concrete_wall_008 painted_plaster_wall brick_wall_10 grey_roof_tiles corrugated_iron_02 clay_roof_tiles_02 bitumen precast_concrete_wall'.split()
MO='island_tree_01 island_tree_02 jacaranda_tree tree_small_02 fir_sapling_medium street_lamp_01'.split()
HD='qwantani_late_afternoon_puresky kloofendal_48d_partly_cloudy_puresky industrial_sunset_puresky qwantani_puresky belfast_sunset_puresky rustig_koppie_puresky'.split()
with cf.ThreadPoolExecutor(12) as e:
    R=dict(zip(TX+MO+HD,e.map(F,TX+MO+HD)))
    for n in TX:
        for k in('Diffuse','Displacement'):
            if k in R[n]:J.append((R[n][k]['2k']['jpg']['url'],f'tx/{n}_{k[:4].lower()}.jpg'))
    for n in MO:
        g=R[n]['gltf']['1k']['gltf'];J.append((g['url'],f'mo/{n}/{n}.gltf'));J+=[(v['url'],f'mo/{n}/{k}') for k,v in g['include'].items()]
    for n in HD:J.append((R[n]['hdri']['4k']['hdr']['url'],f'hd/{n}.hdr'))
    r=list(e.map(lambda j:get(*j),J))
print('olinmadi',[x for x in r if not x[1]],'jami',sum(x[1] or 0 for x in r)>>20,'MB')
t=json.load(open('textures.json'));print({n:t[n].get('dimensions') for n in TX})
