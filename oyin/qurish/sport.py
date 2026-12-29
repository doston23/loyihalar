# "Car Concept" (Khronos, CC BY 4.0) -> rang/teg nuqtalarda
import bpy,os,numpy as np,re
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=os.path.abspath('../../mash/car.glb'));bpy.context.view_layer.update()
def mcol(m):
    if not m:return(.03,.03,.03),0
    n=m.name;p=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None);c=tuple(p.inputs['Base Color'].default_value)[:3] if p else (.1,.1,.1)
    if 'Paint 1' in n:return(1,1,1),1
    if 'Paint 2' in n:return(.02,.02,.022),0
    if 'Glass' in n or 'Mirror' in n:return(.02,.025,.03),2
    if 'Headlight' in n:return(1,.95,.85),3
    if 'Brakelight' in n:return(.8,.02,.02),4
    if 'Signal' in n:return(.8,.25,.02),0
    if 'Rim' in n or 'Disc' in n:return(.55,.56,.58),5
    if 'Tire' in n:return(.02,.02,.02),0
    if 'License' in n:return(.7,.7,.7),0
    return(.035,.035,.037),0
B=[];W={}
for o in bpy.data.objects:
    if o.type!='MESH':continue
    q=o;nm='';
    while q:nm+='/'+q.name;q=q.parent
    if re.search('Interior|Engine|Wipers|HoodInterior|HoodUnder|Pedal|Axles',nm):continue
    m=o.data;m.calc_loop_triangles();M=np.array(o.matrix_world);R=np.linalg.inv(M[:3,:3]).T
    v=np.array([x.co[:] for x in m.vertices])@M[:3,:3].T+M[:3,3];nn=np.array([x.vector[:] for x in m.corner_normals])@R.T;nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9)
    t=np.array([list(x.vertices) for x in m.loop_triangles]);l=np.array([list(x.loops) for x in m.loop_triangles]);mi=np.array([x.material_index for x in m.loop_triangles]);C=np.array([[*c,g] for c,g in[mcol(x) for x in(m.materials or [None])]])
    P=v[t];N=nn[l];c=np.repeat(C[np.minimum(mi,len(C)-1)][:,None],3,1);wh=re.search(r'Wheel(Front|Rear)[LR]',nm)
    if wh:W.setdefault(wh[0],[]).append((P,N,c))
    else:B.append((P,N,c))
cat=lambda L:[np.concatenate([x[i] for x in L]) for i in range(3)]
P,N,C=cat(B);f=lambda a:np.stack([a[...,0],a[...,2],-a[...,1]],-1);P,N=f(P),f(N);lo,hi=P.reshape(-1,3).min(0),P.reshape(-1,3).max(0);print('BB',lo,hi)
hz=P[C[:,0,3]==3].reshape(-1,3).mean(0);print('fara',hz);s=1 if hz[2]>(lo[2]+hi[2])/2 else -1;q=np.array([s,1,s]);off=np.array([(lo[0]+hi[0])/2,0,(lo[2]+hi[2])/2])
ws={};
for k,L in W.items():
    p,n,c=cat(L);p,n=f(p),f(n);ws[k]=((p-off)*q,n*q,c);a=ws[k][0].reshape(-1,3);print(k,((a.min(0)+a.max(0))/2).round(3),np.ptp(a,0)/2,len(p))
y0=min(v[0][...,1].min() for v in ws.values());P=(P-off)*q-[0,y0,0];sv=lambda nm,p,n,c:np.savez(f'o/{nm}.npz',p=p.reshape(-1,3).astype('f4'),n=n.reshape(-1,3).astype('f4'),c=c.reshape(-1,4).astype('f4'))
sv('sport',P,N*q,C);k=max(ws,key=lambda k:(ws[k][0][...,0].mean()>0,ws[k][0][...,2].mean()));p,n,c=ws[k];a=p.reshape(-1,3);ce=(a.min(0)+a.max(0))/2;sv('sport_g',p-ce,n,c);print('uch',len(P),len(p),k,'y0',y0)
