# Skan odamlarni pozaga keltirib, statik mesh kutubxonasini yasaydi: odamlar.blend
import bpy, sys, math, os
from mathutils import Matrix, Vector
M, OUT = sys.argv[1], sys.argv[2]
RIG = {'eric':'a46bc9f67aaa415bb4f3241eef900e7f','carla':'acf520f450d14dd799f98a6fede3edf5','claudia':'c659bd0accab47c6bbe390cf822a2b92'}
POSED = {'mei':'07f308b81bc045c8917104a72ce2ffe4','dennis':'e211ffd52a96416e89c0cc415a388d61','sophia':'dc448c3be0e74f96a55fb475a13433cf'}
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def load(u):
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{M}/{u}/x/scene.gltf')
    new = [o for o in bpy.data.objects if o not in old]
    return new, next(o for o in new if o.type=='MESH' and o.data.materials and 'Ico' not in o.name), next((o for o in new if o.type=='ARMATURE'),None)
def rot(arm, name, axis, deg):
    pb = next(b for b in arm.pose.bones if b.name.startswith(name+'_') and b.name[len(name)+1:].isdigit())
    W = arm.matrix_world; h = W @ pb.head
    R = Matrix.Translation(h) @ Matrix.Rotation(math.radians(deg),4,axis) @ Matrix.Translation(-h)
    pb.matrix = W.inverted() @ R @ W @ pb.matrix
    bpy.context.view_layer.update()
def bake(mesh, name):
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); e = mesh.evaluated_get(dg)
    me = bpy.data.meshes.new_from_object(e, depsgraph=dg); me.transform(Matrix.Scale(.01,4) @ e.matrix_world)
    lo = min(v.co.z for v in me.vertices); cx = sum(v.co.x for v in me.vertices)/len(me.vertices); cy = sum(v.co.y for v in me.vertices)/len(me.vertices)
    me.transform(Matrix.Translation((-cx,-cy,-lo))); me.name = name; me.use_fake_user = True
    for p in me.polygons: p.use_smooth = True
# poza: (suyak, o'q, burchak) — chap qo'l +x tomonda
POSES = {
 'tik':   [('upperarm_l','Y',38),('upperarm_r','Y',-38),('lowerarm_l','X',-8),('lowerarm_r','X',-10)],
 'qaragan':[('upperarm_l','Y',40),('upperarm_r','Y',-36),('lowerarm_r','X',-18),('neck','Z',22),('head','X',-8)],
 'qol':   [('upperarm_l','Y',36),('upperarm_r','Y',-36),('upperarm_l','X',-14),('upperarm_r','X',-14),('lowerarm_l','X',-52),('lowerarm_r','X',-52),('lowerarm_l','Z',-46),('lowerarm_r','Z',46)],
 'yuqori':[('upperarm_l','Y',39),('upperarm_r','Y',-39),('neck','X',-10),('head','X',-14),('head','Z',-12)],
}
for n,u in RIG.items():
    new, mesh, arm = load(u)
    for p,steps in POSES.items():
        for b in arm.pose.bones: b.matrix_basis = Matrix()
        bpy.context.view_layer.update()
        for s in steps: rot(arm,*s)
        bake(mesh, f'P_{n}_{p}')
for n,u in POSED.items():
    new, mesh, arm = load(u); sc.frame_set(20); bake(mesh, f'P_{n}_poza')
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
# terisi saqlanib, kiyimi tasodifiy bo'yaladigan material
for m in bpy.data.materials:
    if not m.use_nodes: continue
    nt = m.node_tree; b = next((x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'),None)
    if not b or not b.inputs['Base Color'].links: continue
    src = b.inputs['Base Color'].links[0].from_socket
    N = nt.nodes.new; L = nt.links.new
    sep = N('ShaderNodeSeparateColor'); sep.mode='HSV'; L(src,sep.inputs[0])
    mr = N('ShaderNodeMapRange'); mr.inputs[1].default_value=.14; mr.inputs[2].default_value=.30; mr.inputs[3].default_value=1; mr.inputs[4].default_value=0; L(sep.outputs[1],mr.inputs[0])
    oi = N('ShaderNodeObjectInfo'); mul = N('ShaderNodeMath'); mul.operation='MULTIPLY'; L(mr.outputs[0],mul.inputs[0]); L(oi.outputs['Alpha'],mul.inputs[1])
    mx = N('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; L(mul.outputs[0],mx.inputs[0]); L(src,mx.inputs[6]); L(oi.outputs['Color'],mx.inputs[7]); L(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .7
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=OUT); print([m.name for m in bpy.data.meshes])
