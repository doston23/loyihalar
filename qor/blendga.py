# sahna.py -> bitta mustaqil .blend (rasmlar ichida, tuman/yog'du kompozitori, kamera harakati)
import sys,math
Dq='/tmp/claude-0/s/154332433481/scratchpad/qor/'
s=open(Dq+'sahna.py').read().replace("bpy.ops.render.render(write_still=True)","").replace("N=1500;","N=1100;").replace("'b_LOD0'","'c_LOD0'")
KUL='kulrang' in sys.argv
sys.argv=['sahna.py','old','1080','1920','96']+(['g'] if KUL else []);exec(s)
# kamera: 12 s, old burchakdan faraga yaqinlashib boradi
sc.render.fps=24;sc.frame_start=1;sc.frame_end=288
nish=bpy.data.objects.new('nishon',None);sc.collection.objects.link(nish);co.rotation_euler=(0,0,0)
tr=co.constraints.new('TRACK_TO');tr.target=nish;tr.track_axis='TRACK_NEGATIVE_Z';tr.up_axis='UP_Y'
fo=bpy.data.objects.new('fokus',None);sc.collection.objects.link(fo);fo.location=(-1.65,-.5,.7);c.dof.focus_object=fo
for f,p,q in((1,P0,Q),(150,(-5.3,-3.0,1.0),(-.3,0,1.12)),(288,(-4.4,-2.9,.92),(-1.15,-.1,.92))):
    co.location=p;co.keyframe_insert('location',frame=f);nish.location=q;nish.keyframe_insert('location',frame=f)
sc.frame_set(1)
for n,l in(('old',P0),('yaqin',(-3.05,-1.6,.88)),('orqa',(5.1,-2.5,1.25))):
    q,L,FS={'old':(Q,42,4),'yaqin':((-1.4,-.4,.68),50,2.8),'orqa':((.2,.05,1.12),40,4)}[n]
    d=bpy.data.cameras.new('KADR_'+n);o=bpy.data.objects.new('KADR_'+n,d);sc.collection.objects.link(o);o.location=l;o.rotation_euler=(Vector(q)-o.location).to_track_quat('-Z','Y').to_euler();d.sensor_fit='VERTICAL';d.sensor_height=36;d.lens=L;d.dof.use_dof=True;d.dof.aperture_fstop=FS;d.dof.focus_distance=(Vector((-1.65 if n!='orqa' else 1.75,-.5,.7))-o.location).length
# kompozitor: chuqurlik tumani + yog'du
g=bpy.data.node_groups.new('kompozitor','CompositorNodeTree');sc.compositing_node_group=g;g.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor')
rl=nd(g,'CompositorNodeRLayers');z=mth(g,'SUBTRACT',mth(g,'MINIMUM',rl.outputs['Depth'],140),7);z=mth(g,'DIVIDE',mth(g,'MAXIMUM',z,0),-62);k=mth(g,'MULTIPLY',mth(g,'SUBTRACT',1,mth(g,'EXPONENT',z)),.66)
h,w0=192,108;Y,X=np.mgrid[0:h,0:w0];X=X/w0;Y=1-Y/h;gl=np.exp(-(((X-.6)/.5)**2+((Y-.3)/.34)**2))[...,None];m=(np.array([.52,.62,.76])*(1-gl)+np.array([1.4,1.2,.98])*gl)*.72
im=bpy.data.images.new('tuman',w0,h,float_buffer=True);im.colorspace_settings.name='Linear Rec.709';im.pixels.foreach_set(np.concatenate([m,np.ones((h,w0,1))],-1).astype('f4').ravel());im.pack()
i=nd(g,'CompositorNodeImage');i.image=im;sl=nd(g,'CompositorNodeScale');sl.inputs['Type'].default_value='Render Size';g.links.new(i.outputs[0],sl.inputs[0])
mx=nd(g,'ShaderNodeMix',data_type='RGBA');g.links.new(k,mx.inputs[0]);g.links.new(rl.outputs[0],mx.inputs[6]);g.links.new(sl.outputs[0],mx.inputs[7])
gr=nd(g,'CompositorNodeGlare');gr.inputs['Type'].default_value='Bloom';gr.inputs['Threshold'].default_value=1.1;gr.inputs['Strength'].default_value=.35;gr.inputs['Size'].default_value=.6
g.links.new(mx.outputs[2],gr.inputs['Image']);ou=nd(g,'NodeGroupOutput');g.links.new(gr.outputs[0],ou.inputs[0])
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.1
r.image_settings.media_type='IMAGE';r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB';r.image_settings.color_depth='8';r.filepath='//kadrlar/k_';sc.cycles.device='GPU';r.use_persistent_data=True
for a in list(bpy.data.images):
    if a.name.startswith(('tuman','raqam')) or not a.users:continue
    if max(a.size)>2048 and not a.filepath.endswith('.hdr'):a.scale(a.size[0]//2,a.size[1]//2);a.pack()
sc.render.compositor_device='GPU'
for q in bpy.data.meshes:
    if 'Col' in q.color_attributes:q.color_attributes.remove(q.color_attributes['Col'])
if KUL:  # butunlay rangsiz: hamma narsa bitta neytral kulrang
    g.links.new(rl.outputs[0],ou.inputs[0]);bg.inputs[0].default_value=(.3,.3,.3,1)
    inp(c0:=bpy.data.materials['loy'].node_tree.nodes['Principled BSDF'],Base_Color=(.2,.2,.2,1))
    for o in sc.objects:
        if o.type=='MESH':
            for i in range(len(o.data.materials)):o.data.materials[i]=bpy.data.materials['loy']
    for m in bpy.data.materials:m.diffuse_color=(.4,.4,.4,1)
    sc.view_settings.look='None';sc.view_settings.exposure=.4
bpy.ops.outliner.orphans_purge(do_recursive=True);bpy.ops.file.pack_all()
print('rasm',[(a.name,*a.size,a.packed_file.size>>10 if a.packed_file else 'YOQ') for a in bpy.data.images])
bpy.ops.wm.save_as_mainfile(filepath=Dq+('Spark_kulrang.blend' if KUL else 'Spark_qorli_ormon.blend'),compress=True)
