# Poly Haven daraxtidan: barg to'dasi va to'liq daraxt suratlari (faqat rang, shaffof fon)
import bpy,sys,os,math,numpy as np
from mathutils import Vector
n=sys.argv[-1];bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;bpy.ops.import_scene.gltf(filepath=os.path.abspath(f'../../ph/mo/{n}/{n}.gltf'))
O=[o for o in bpy.data.objects if o.type=='MESH'];O.sort(key=lambda o:-len(o.data.polygons));t=O[0]
for o in O[1:]:o.hide_render=True
for m in bpy.data.materials:
    if not m.use_nodes:continue
    N=m.node_tree.nodes;K=m.node_tree.links;p=next((x for x in N if x.type=='BSDF_PRINCIPLED'),None);o=next((x for x in N if x.type=='OUTPUT_MATERIAL'),None)
    if not p or not o:continue
    e=N.new('ShaderNodeEmission');b=p.inputs['Base Color'];a=p.inputs['Alpha']
    if b.links:K.new(b.links[0].from_socket,e.inputs[0])
    tr=N.new('ShaderNodeBsdfTransparent');mx=N.new('ShaderNodeMixShader')
    ge=N.new('ShaderNodeNewGeometry');
    if a.links:K.new(a.links[0].from_socket,mx.inputs[0])
    else:mx.inputs[0].default_value=1
    # chuqurlikdagi barglar to'qroq: AO
    ao=N.new('ShaderNodeAmbientOcclusion');ao.inputs['Distance'].default_value=1.2;ao.samples=6;mu=N.new('ShaderNodeMath');mu.operation='POWER';mu.inputs[1].default_value=.7;K.new(ao.outputs['AO'],mu.inputs[0]);K.new(mu.outputs[0],e.inputs[1])
    K.new(tr.outputs[0],mx.inputs[1]);K.new(e.outputs[0],mx.inputs[2]);K.new(mx.outputs[0],o.inputs[0])
bb=[t.matrix_world@Vector(c) for c in t.bound_box];lo=np.array([min(q[i] for q in bb) for i in range(3)]);hi=np.array([max(q[i] for q in bb) for i in range(3)]);h=hi[2]-lo[2];print(n,lo,hi)
c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));S.collection.objects.link(c);S.camera=c;c.data.type='ORTHO';c.rotation_euler=(math.radians(90),0,0);cx=(lo+hi)/2
R=S.render;R.engine='CYCLES';S.cycles.samples=10;S.cycles.use_denoising=False;S.cycles.transparent_max_bounces=24;S.cycles.max_bounces=1;R.film_transparent=True;S.view_settings.view_transform='Standard';R.image_settings.color_mode='RGBA'
w=max(h,hi[0]-lo[0])*1.02;c.data.ortho_scale=w;c.location=(cx[0],lo[1]-50,lo[2]+w/2);R.resolution_x=R.resolution_y=512;R.filepath=os.path.abspath(f'o/{n}_t.png');bpy.ops.render.render(write_still=True)
c.data.ortho_scale=h*.30;c.data.clip_end=50+(hi[1]-lo[1])*.35;c.location=(cx[0]+(hi[0]-lo[0])*.05,lo[1]-50,lo[2]+h*.70);R.resolution_x=R.resolution_y=512;R.filepath=os.path.abspath(f'o/{n}_k.png');bpy.ops.render.render(write_still=True);print('ok',w)
