import bpy,sys,os,numpy as np,json
n=sys.argv[-1];bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=os.path.abspath(n+'.glb'));bpy.context.view_layer.update()
P=[];N=[];U=[];K=[];M=[m.name for m in bpy.data.materials]
for o in bpy.data.objects:
    if o.type!='MESH':continue
    m=o.data;m.calc_loop_triangles();t=len(m.loop_triangles)
    if not t:continue
    W=np.array(o.matrix_world);co=np.zeros(len(m.vertices)*3);m.vertices.foreach_get('co',co);co=co.reshape(-1,3)@W[:3,:3].T+W[:3,3]
    li=np.zeros(t*3,int);m.loop_triangles.foreach_get('loops',li);vi=np.zeros(t*3,int);m.loop_triangles.foreach_get('vertices',vi);mi=np.zeros(t,int);m.loop_triangles.foreach_get('material_index',mi)
    no=np.array([c.vector[:] for c in m.corner_normals])@np.linalg.inv(W[:3,:3]);no=no/np.maximum(np.linalg.norm(no,axis=1,keepdims=True),1e-9)
    uv=np.zeros((len(m.loops),2))
    if m.uv_layers.active:u=np.zeros(len(m.loops)*2);m.uv_layers.active.data.foreach_get('uv',u);uv=u.reshape(-1,2)
    if np.linalg.det(W[:3,:3])<0:vi=vi.reshape(-1,3)[:,[0,2,1]].ravel();li=li.reshape(-1,3)[:,[0,2,1]].ravel()
    sl=[M.index(s.material.name) if s.material else 0 for s in o.material_slots] or [0]
    P.append(co[vi].reshape(-1,3,3));N.append(no[li].reshape(-1,3,3));U.append(uv[li].reshape(-1,3,2));K.append(np.array(sl)[mi])
P,N,U,K=map(np.concatenate,(P,N,U,K));I=[]
for m in bpy.data.materials:
    d=dict(n=m.name)
    if m.use_nodes:
        b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
        if b:
            def img(s):
                q=[s];z=0
                while q and z<40:
                    s=q.pop();z+=1
                    for l in s.links:
                        if l.from_node.type=='TEX_IMAGE':return l.from_node.image.name
                        q+=list(l.from_node.inputs)
            d.update(c=[round(x,3) for x in b.inputs['Base Color'].default_value],tex=img(b.inputs['Base Color']),m=round(b.inputs['Metallic'].default_value,2),r=round(b.inputs['Roughness'].default_value,2),a=round(b.inputs['Alpha'].default_value,2))
    I.append(d)
os.makedirs('x/'+n,exist_ok=True)
for i in bpy.data.images:
    if i.size[0]:i.filepath_raw=os.path.abspath(f'x/{n}/{i.name}.png');i.file_format='PNG';i.save()
np.savez(f'x/{n}.npz',P=P.astype('f4'),N=N.astype('f4'),U=U.astype('f4'),K=K);json.dump(I,open(f'x/{n}.json','w'))
lo,hi=P.reshape(-1,3).min(0),P.reshape(-1,3).max(0);out=[f'== {n} {(hi-lo).round(3)}']
for i,d in enumerate(I):
    k=K==i
    if k.any():
        q=(P[k].reshape(-1,3)-lo)/(hi-lo);u=U[k];out.append(f"{i} {d['n'][:18]} {k.sum()} c{d.get('c',[])[:3]} t={d.get('tex')} a{d.get('a')} m{d.get('m')} r{d.get('r')} lo{q.min(0).round(2)} hi{q.max(0).round(2)} uv{u.min((0,1)).round(1)}{u.max((0,1)).round(1)}")
print('\n'.join(out))
