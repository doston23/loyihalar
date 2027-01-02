# truba ichidagi tunnel: python3 tunel.py W H SPP OUT BOSHI ; 24 kadr, oxiri oppoq
import bpy,math,sys,random,os
W,H,SP=map(int,sys.argv[1:4]);O=sys.argv[4];B=int(sys.argv[5]);N=24;os.makedirs(O,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(n,c,r,m=0,e=0):
    a=bpy.data.materials.new(n);a.use_nodes=True;b=a.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Emission Color'].default_value=(.80,.92,1,1);b.inputs['Emission Strength'].default_value=e;return a
po=mat('p',(.10,.105,.115),.38,.9);t=po.node_tree;nz=t.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=14;nz.inputs['Detail'].default_value=8;g=t.nodes.new('ShaderNodeNewGeometry');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.12);t.links.new(g.outputs['Position'],mp.inputs[0]);t.links.new(mp.outputs[0],nz.inputs[0]);bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.5;bu.inputs['Distance'].default_value=.03;t.links.new(nz.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],t.nodes['Principled BSDF'].inputs['Normal'])
ha=mat('h',(.35,.36,.38),.25,1);yo=mat('y',(1,1,1),.5,0,7)
def cyl(r,z0,z1,m):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=z1-z0,location=(0,0,(z0+z1)/2),vertices=96,end_fill_type='NOTHING');o=bpy.context.object;o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
cyl(1,-30,4,po)
for z in(-3,-6.5,-10,-14,-18,-22.5):
    bpy.ops.mesh.primitive_torus_add(major_radius=.985,minor_radius=.05,location=(0,0,z),major_segments=96);bpy.context.object.data.materials.append(ha);bpy.ops.object.shade_smooth()
random.seed(1)
for z in(-10,-18):       # uchta qanot va markaziy halqa
    r0=.36 if z==-10 else .5;cyl(r0,z-.5,z+.1,ha);a0=random.random()
    for k in range(3):
        a=a0+k*2.0944;bpy.ops.mesh.primitive_cube_add(size=1,location=((1+r0)/2*math.cos(a),(1+r0)/2*math.sin(a),z-.2));o=bpy.context.object;o.scale=(1-r0,.03,.5);o.rotation_euler[2]=a;o.data.materials.append(ha)
bpy.ops.mesh.primitive_circle_add(radius=1,fill_type='NGON',location=(0,0,-27));bpy.context.object.data.materials.append(yo)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[1].default_value=0
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;c.sensor_fit='VERTICAL';c.sensor_height=36;c.lens=22;c.clip_start=.01
for f in range(-1,N+1):
    u=max(0,f/(N-1));co.location=(0,0,1-27.6*u**1.45);co.rotation_euler=(0,0,.9*u);co.keyframe_insert('location',frame=f+10);co.keyframe_insert('rotation_euler',frame=f+10)
for la in co.animation_data.action.layers:
    for st in la.strips:
        for cb in st.channelbags:
            for fc in cb.fcurves:
                for kp in fc.keyframe_points:kp.interpolation='LINEAR'
r=sc.render;r.engine='CYCLES';r.resolution_x=W;r.resolution_y=H;y=sc.cycles;y.samples=SP;y.use_denoising=True;y.max_bounces=8;y.glossy_bounces=8;y.sample_clamp_indirect=4;r.use_motion_blur=True;r.motion_blur_shutter=.5;r.fps=30
sc.view_settings.view_transform='AgX';r.image_settings.file_format='JPEG';r.image_settings.quality=96
for f in range(N):
    sc.frame_set(f+10);r.filepath=f'{O}/{B+f:03d}.jpg';bpy.ops.render.render(write_still=True)
