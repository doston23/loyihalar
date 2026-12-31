# Blender: qorli archazorda qora mashina. python sahna.py KADR W H SPP [kulrang]
import bpy,sys,math,random,numpy as np
from mathutils import Matrix,Vector
K,W,H,SPP=sys.argv[1],*map(int,sys.argv[2:5]);GREY=len(sys.argv)>5
D='/tmp/claude-0/s/154332433481/scratchpad/qor/'
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;random.seed(4)
# ---------- tugun yordamchilari
def nd(t,k,loc=None,**a):
    n=t.nodes.new(k)
    for x,v in a.items():setattr(n,x,v)
    return n
def inp(n,**a):
    for k,v in a.items():n.inputs[k.replace('_',' ')].default_value=v
def noise(t,vec,scale,det=6,rough=.6):
    n=nd(t,'ShaderNodeTexNoise');inp(n,Scale=scale,Detail=det,Roughness=rough);t.links.new(vec,n.inputs['Vector']);return n.outputs[0]
def ramp(t,x,a,b,o0=0.,o1=1.):
    n=nd(t,'ShaderNodeMapRange',interpolation_type='SMOOTHSTEP');t.links.new(x,n.inputs[0]);n.inputs[1].default_value=a;n.inputs[2].default_value=b;n.inputs[3].default_value=o0;n.inputs[4].default_value=o1;return n.outputs[0]
def mth(t,op,a,b=None):
    n=nd(t,'ShaderNodeMath',operation=op)
    for i,x in enumerate((a,b)):
        if x is None:continue
        if isinstance(x,(int,float)):n.inputs[i].default_value=x
        else:t.links.new(x,n.inputs[i])
    return n.outputs[0]
def qor_bsdf(t,geo,bump=None):
    b=nd(t,'ShaderNodeBsdfPrincipled');inp(b,Base_Color=(.86,.9,.95,1),Roughness=.62,Subsurface_Weight=.35,Subsurface_Scale=.03);b.inputs['Subsurface Radius'].default_value=(.6,.8,1)
    n=nd(t,'ShaderNodeBump');inp(n,Strength=.5,Distance=.004);t.links.new(noise(t,geo.outputs['Position'],170,4,.7),n.inputs['Height']);t.links.new(n.outputs[0],b.inputs['Normal']);return b
def qorla(m,lo,hi,sc1,dona=0.,kuch=1.,yon=0.):
    """tepaga qaragan yuzaga qor; dona - mayda zarralar; yon - pastki qismga sachragan qor"""
    t=m.node_tree;out=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL' and n.is_active_output);old=out.inputs[0].links[0].from_socket
    g=nd(t,'ShaderNodeNewGeometry');s=nd(t,'ShaderNodeSeparateXYZ');t.links.new(g.outputs['Normal'],s.inputs[0]);P=g.outputs['Position']
    up=ramp(t,s.outputs[2],lo,hi);f=mth(t,'MULTIPLY',up,ramp(t,noise(t,P,sc1),.42,.56));f=mth(t,'MULTIPLY',f,kuch)
    if dona:
        v=nd(t,'ShaderNodeTexVoronoi');inp(v,Scale=115);t.links.new(P,v.inputs['Vector']);d=ramp(t,v.outputs['Distance'],.30,.14);d=mth(t,'MULTIPLY',d,ramp(t,noise(t,P,2.6,8,.75),.55,.72));d=mth(t,'MULTIPLY',d,ramp(t,s.outputs[2],-.3,.5));f=mth(t,'MAXIMUM',f,mth(t,'MULTIPLY',d,dona))
    if yon:
        z=nd(t,'ShaderNodeSeparateXYZ');t.links.new(P,z.inputs[0]);q=mth(t,'MULTIPLY',ramp(t,z.outputs[2],.42,.1),ramp(t,noise(t,P,22,8,.8),.5,.6));f=mth(t,'MAXIMUM',f,mth(t,'MULTIPLY',q,yon))
    b=qor_bsdf(t,g);mx=nd(t,'ShaderNodeMixShader');t.links.new(f,mx.inputs[0]);t.links.new(old,mx.inputs[1]);t.links.new(b.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0])
# ---------- mashina
bpy.ops.import_scene.gltf(filepath=D+'../sk/u2013.glb');s=.001;CAR=[]
for o in list(sc.objects):
    if o.type=='MESH':
        m=o.matrix_world.copy();o.parent=None;o.matrix_world=Matrix.Translation((-.0075,0,.7467-.035))@Matrix.Scale(s,4)@Matrix.Rotation(math.pi/2,4,'Z')@m;CAR.append(o)
M={m.name:m for m in bpy.data.materials}
def P(n):return next(x for x in M[n].node_tree.nodes if x.type=='BSDF_PRINCIPLED')
if not GREY:
    b=P('body');inp(b,Base_Color=(.002,.0024,.0036,1),Metallic=0,Roughness=.4,Coat_Weight=1,Coat_Roughness=.025,Coat_IOR=1.45)
    t=M['body'].node_tree;g=nd(t,'ShaderNodeNewGeometry');bu=nd(t,'ShaderNodeBump');inp(bu,Strength=.12,Distance=.002);v=nd(t,'ShaderNodeTexVoronoi');inp(v,Scale=140);t.links.new(g.outputs['Position'],v.inputs['Vector']);t.links.new(ramp(t,v.outputs['Distance'],.34,.12),bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Coat Normal'])
    inp(P('black'),Base_Color=(.012,.012,.013,1),Roughness=.5);inp(P('black_m'),Base_Color=(.012,.012,.014,1),Roughness=.45)
    inp(P('chrome'),Base_Color=(.75,.76,.78,1),Metallic=1,Roughness=.1);inp(P('silver'),Base_Color=(.2,.205,.215,1),Metallic=1,Roughness=.27)
    inp(P('gold'),Base_Color=(.75,.45,.08,1),Metallic=1,Roughness=.2);inp(P('material'),Base_Color=(.018,.018,.019,1),Roughness=.72);inp(P('plate'),Base_Color=(.8,.8,.8,1),Roughness=.4)
    inp(P('r_glass'),Base_Color=(.5,.005,.005,1),Roughness=.08,Alpha=1,Emission_Color=(1,.02,.01,1),Emission_Strength=1.2);inp(P('material_15'),Base_Color=(.03,.03,.033,1),Roughness=.8);inp(P('o_glass'),Base_Color=(.7,.25,.01,1),Roughness=.1);inp(P('stripes'),Base_Color=(.8,.8,.8,1),Roughness=.2)
    for q in('dash','door','stwheel'):
        t=M[q].node_tree;b=P(q)
        for l in list(b.inputs['Base Color'].links):t.links.remove(l)
        inp(b,Base_Color=(.03,.03,.033,1),Roughness=.7)
    for n,a in(('glass',.12),('d_glass',.6)):
        t=M[n].node_tree;out=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL');tr=nd(t,'ShaderNodeBsdfTransparent');c=1-a;tr.inputs[0].default_value=(c,c,c*1.02,1);gl=nd(t,'ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.015;fr=nd(t,'ShaderNodeFresnel');fr.inputs[0].default_value=1.5;mx=nd(t,'ShaderNodeMixShader');t.links.new(mth(t,'ADD',fr.outputs[0],.03),mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(gl.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0])
    qorla(M['body'],.93,.992,2.3,.4,.9,.5);qorla(M['black_m'],.75,.95,4,.5,.9,.6);qorla(M['material'],.6,.9,9,.0,.5,.85);qorla(M['silver'],.5,.9,14,.0,.4,.35);qorla(M['chrome'],.7,.95,6,.35,.8,.3);qorla(M['d_glass'],.35,.75,2.6,.6,.42);qorla(M['glass'],.75,.95,5,.25,.4)
# ---------- davlat raqami (raqam.py chizgan rasm)
import os
if not GREY and os.path.exists(D+'raqam.png'):
    for o in CAR:
        if o.data.materials[0].name=='plate':o.hide_render=True
    m=bpy.data.materials.new('raqam');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];inp(b,Roughness=.38,Coat_Weight=.3)
    i=nd(t,'ShaderNodeTexImage');i.image=bpy.data.images.load(D+'raqam.png');t.links.new(i.outputs[0],b.inputs['Base Color']);j=nd(t,'ShaderNodeTexImage');j.image=bpy.data.images.load(D+'raqam_b.png');j.image.colorspace_settings.name='Non-Color'
    bu=nd(t,'ShaderNodeBump');inp(bu,Strength=.8,Distance=.0012);t.links.new(j.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal']);qorla(m,.5,.9,12,.35,.6,.3)
    rm=bpy.data.materials.new('ramka');rm.use_nodes=True;inp(rm.node_tree.nodes['Principled BSDF'],Base_Color=(.01,.01,.011,1),Roughness=.45)
    for x,z,yon,qiya in((-1.835,.455,-1,-.06),(1.768,.752,1,.28)):   # old, orqa
        A=Matrix.Translation((x,0,z))@Matrix.Rotation(math.pi/2*yon,4,'Z')@Matrix.Rotation(math.pi/2-qiya,4,'X')
        me=bpy.data.meshes.new('raqam');w,h=.255,.055;me.from_pydata([(-w,-h,.004),(w,-h,.004),(w,h,.004),(-w,h,.004)],[],[(0,1,2,3)]);u=me.uv_layers.new()
        for q,c in enumerate(((0,0),(1,0),(1,1),(0,1))):u.data[q].uv=c
        me.materials.append(m);o=bpy.data.objects.new('raqam',me);sc.collection.objects.link(o);o.matrix_world=A
        bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.data.materials.append(rm);o.matrix_world=A@Matrix.Translation((0,0,-.003))@Matrix.Diagonal((.525,.124,.012,1));f=o.modifiers.new('b','BEVEL');f.width=.004;f.segments=2
# ---------- qorli yer: notekis to'r, g'ildirak izlari, uyum
def fbm(x,y,f,o,seed):
    r=np.random.default_rng(seed);z=np.zeros_like(x);a=1.
    for i in range(o):
        G=r.random((64,64));u,v=x*f+r.random()*64,y*f+r.random()*64;i0,j0=np.floor(u).astype(int),np.floor(v).astype(int);fu,fv=u-i0,v-j0;fu=fu*fu*(3-2*fu);fv=fv*fv*(3-2*fv);g=lambda a,b:G[a%64,b%64]
        z+=a*((g(i0,j0)*(1-fu)+g(i0+1,j0)*fu)*(1-fv)+(g(i0,j0+1)*(1-fu)+g(i0+1,j0+1)*fu)*fv-.5);a*=.5;f*=2.03
    return z
def warp(n,near,far):
    t=np.linspace(-1,1,n);return np.sign(t)*(near*np.abs(t)+(far-near)*np.abs(t)**5)
N=1500;gx,gy=np.meshgrid(warp(N,5.5,70)-1.2,warp(N,5.,70),indexing='ij');sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
im=bpy.data.images.load(D+'tx/snow_02_Displacement.jpg');im.colorspace_settings.name='Non-Color';A=np.empty(im.size[0]*im.size[1]*4,'f4');im.pixels.foreach_get(A);A=A.reshape(im.size[1],im.size[0],4)[...,0]
def tx(x,y,sz):
    n=A.shape[0];u,v=(x/sz)%1*n,(y/sz)%1*n;i,j=u.astype(int)%n,v.astype(int)%n;fu,fv=u%1,v%1;k=(n and 1);I,J=(i+1)%n,(j+1)%n
    return A[j,i]*(1-fu)*(1-fv)+A[j,I]*fu*(1-fv)+A[J,i]*(1-fu)*fv+A[J,I]*fu*fv
yd=np.abs(gy);base=.16*fbm(gx,gy,.35,4,1)+.05*fbm(gx,gy,1.7,4,2)+.55*sm(yd,2.6,6)+(.8*fbm(gx,gy,.11,3,3))*sm(yd,3,14)
flat=1-sm(yd,1.1,2.3);base=base*(1-.8*flat);det=(tx(gx,gy,1.9)-.5)*.10+(tx(gy*1.3+.4,gx*1.3,3.1)-.5)*.09+.018*fbm(gx,gy,9,4,5)
# iz: mashina ortida ikkita, oldinda bitta eski yo'l izi
wob=.05*fbm(gx,gx*0,.25,2,8);TR=np.zeros_like(gx);tread=np.zeros_like(gx)
for y0 in(.671,-.671):
    q=np.abs(gy-y0-wob*sm(gx,2.2,5));k=(1-sm(q,.10,.135))*sm(gx,-1.2,-1.1);r=np.exp(-((q-.19)/.05)**2)*sm(gx,-1.33,-1.08);TR=np.maximum(TR,k);det+=r*(.03+.05*np.maximum(fbm(gx,gy,14,3,6),-.1));tread+=k*np.where(((gx*1+np.abs(gy-y0)*.8)/.045)%1<.5,.012,0)
h=base+det;h=h*(1-TR*.85)+TR*(-.075+tread)
# mashina tagida qor balandroq turmasin
u=(1-sm(np.abs(gx),1.72,2.1))*(1-sm(yd,.8,1.0))*(1-TR);h=np.minimum(h,h*(1-u)+u*.02)
# poyabzal izlari
r=np.random.default_rng(3)
for i in range(26):
    a=-6.2+i*.33;px,py=a,1.75+.35*math.sin(a*.7)+(.11 if i%2 else -.11);an=.25*math.cos(a*.7);dx,dy=gx-px,gy-py;X=dx*math.cos(an)+dy*math.sin(an);Y=-dx*math.sin(an)+dy*math.cos(an);e=np.sqrt((X/.15)**2+(Y/(.052+.012*np.sign(X)*np.minimum(np.abs(X)/.1,1)))**2);h-=.075*(1-sm(e,.8,1.12));h+=.016*np.exp(-((e-1.3)/.2)**2)
co=np.stack([gx,gy,h],-1).reshape(-1,3).astype('f4');id=np.arange(N*N).reshape(N,N);fa=np.stack([id[:-1,:-1],id[1:,:-1],id[1:,1:],id[:-1,1:]],-1).reshape(-1,4)
me=bpy.data.meshes.new('qor');me.vertices.add(len(co));me.vertices.foreach_set('co',co.ravel());me.loops.add(fa.size);me.loops.foreach_set('vertex_index',fa.ravel().astype('i4'));me.polygons.add(len(fa));me.polygons.foreach_set('loop_start',np.arange(0,fa.size,4,dtype='i4'));me.polygons.foreach_set('use_smooth',np.ones(len(fa),bool));me.update()
yer=bpy.data.objects.new('qor',me);sc.collection.objects.link(yer)
m=bpy.data.materials.new('qor_yer');m.use_nodes=True;t=m.node_tree;t.nodes.clear();g=nd(t,'ShaderNodeNewGeometry');b=qor_bsdf(t,g);o=nd(t,'ShaderNodeOutputMaterial');t.links.new(b.outputs[0],o.inputs[0]);me.materials.append(m)
def hz(x,y):
    i=np.argmin(np.abs(gx[:,0]-x));j=np.argmin(np.abs(gy[0]-y));return float(h[i,j])
def lib(f,names):
    with bpy.data.libraries.load(D+f'{f}/{f}.blend') as(a,b):b.objects=[n for n in a.objects if n in names]
    return {o.name:o for o in b.objects}
def qoy(ob,x,y,z,rz,s=1,rx=0,ry=0):
    q=ob.copy();sc.collection.objects.link(q);q.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Rotation(ry,4,'Y')@Matrix.Scale(s,4);return q
if not GREY:
    T=lib('fir_tree_01',['fir_tree_01_b_LOD0','fir_tree_01_c_LOD0','fir_tree_01_a_LOD1','fir_tree_01_b_LOD1','fir_tree_01_c_LOD1']);Bt=lib('dry_branches_medium_01',['dry_branches_medium_01_a','dry_branches_medium_01_b','dry_branches_medium_01_c'])
    for n in bpy.data.materials:
        if n.name.startswith('fir_tree') and n.node_tree:
            w='twig' in n.name;qorla(n,.05 if w else .15,.55 if w else .6,2.2 if w else 5,0,.93)
        if n.name.startswith('dry_br'):qorla(n,.3,.8,12,0,.8)
    F=lambda k:T['fir_tree_01_'+k]
    for x,y,k,s in((3.2,4.3,'b_LOD0',.62),(4.6,-4.4,'c_LOD0',.75),(-.6,5.4,'c_LOD0',.6),(.2,-5.6,'b_LOD0',.55),(8,4.6,'c_LOD0',.85),(9.5,-4.6,'b_LOD0',.8),(6,6.6,'a_LOD1',.8),(-4,6.8,'b_LOD1',.8),(-5,-6.6,'c_LOD1',.8)):qoy(F(k),x,y,hz(x,y)-.25,random.random()*6.28,s)
    for i in range(16):
        x=random.uniform(2,26);y=random.choice((-1,1))*random.uniform(3.3,6.5);qoy(F(random.choice(('c_LOD0','b_LOD1'))),x,y,hz(x,y)-.1,random.random()*6.28,random.uniform(.12,.3))
    for i in range(360):
        x=random.uniform(-60,62);y=random.choice((-1,1))*random.uniform(5,34)
        if -9<x<12 and abs(y)<8.5:continue
        qoy(F(random.choice(('a_LOD1','b_LOD1','c_LOD1'))),x,y,hz(x,y)-.3,random.random()*6.28,random.uniform(.6,1.15))
    for i in range(7):
        x,y=random.uniform(2,8),random.choice((-1,1))*random.uniform(2.6,4.2);qoy(list(Bt.values())[i%3],x,y,hz(x,y)+.01,random.random()*6.28,random.uniform(.25,.7),1.57)
    # uchayotgan qor zarralari
    me=bpy.data.meshes.new('z');import bmesh;bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1);bm.to_mesh(me);bm.free();me.materials.append(bpy.data.materials['qor_yer']);z=bpy.data.objects.new('z',me)
    for i in range(700):q=qoy(z,random.uniform(-6.5,6),random.uniform(-4,4),random.uniform(.1,4),0,random.uniform(.0018,.005))
else:
    c=bpy.data.materials.new('loy');c.use_nodes=True;inp(c.node_tree.nodes['Principled BSDF'],Base_Color=(.12,.12,.125,1),Roughness=.55)
    for o in CAR+[yer]:
        for i in range(len(o.data.materials)):
            if o is yer or o.data.materials[i].name not in('glass','d_glass'):o.data.materials[i]=c
# ---------- yorug'lik
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;t=w.node_tree;bg=t.nodes['Background']
if GREY:bg.inputs[0].default_value=(.16,.16,.17,1);bg.inputs[1].default_value=1.
else:
    e=nd(t,'ShaderNodeTexEnvironment');e.image=bpy.data.images.load(D+'snowy_forest_path_01.hdr');mp=nd(t,'ShaderNodeMapping');mp.inputs['Rotation'].default_value[2]=math.radians(20);tc=nd(t,'ShaderNodeTexCoord');t.links.new(tc.outputs['Generated'],mp.inputs[0]);t.links.new(mp.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.85
def quyosh(az,el,kuch,rang,bur):
    l=bpy.data.lights.new('s','SUN');l.energy=kuch;l.color=rang;l.angle=math.radians(bur);o=bpy.data.objects.new('s',l);sc.collection.objects.link(o);d=Vector((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)));o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
quyosh(math.radians(14),math.radians(24),1.1 if GREY else 7.5,(1,1,1) if GREY else (1,.83,.62),1.2)
if not GREY:
    em=bpy.data.materials.new('chiroq');em.use_nodes=True;inp(em.node_tree.nodes['Principled BSDF'],Emission_Color=(1,.93,.8,1),Emission_Strength=60)
    for y in(-1,1):  # yoqilgan faralar
        for x,yy,z,R in((-1.47,.605,.745,.024),(-1.525,.555,.305,.02)):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=R,location=(x,y*yy,z));bpy.context.object.data.materials.append(em)
        l=bpy.data.lights.new('f','SPOT');l.energy=50;l.spot_size=1.3;l.spot_blend=.6;l.color=(1,.93,.8);l.shadow_soft_size=.05;o=bpy.data.objects.new('f',l);sc.collection.objects.link(o);o.location=(-1.86,y*.6,.7);o.rotation_euler=Vector((-1,0,-.12)).to_track_quat('-Z','Y').to_euler()
# ---------- kamera
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
P0,Q,L,FS={'old':((-6.2,-2.25,1.12),(-.1,.08,1.36),42,4),'yaqin':((-3.05,-1.6,.88),(-1.4,-.4,.68),50,2.8),'orqa':((5.1,-2.5,1.25),(.2,.05,1.12),40,4)}[K]
co.location=P0;co.rotation_euler=(Vector(Q)-co.location).to_track_quat('-Z','Y').to_euler();c.sensor_fit='VERTICAL';c.sensor_height=36;c.lens=L;c.dof.use_dof=not GREY;c.dof.focus_distance=(Vector((-1.65 if K!='orqa' else 1.75,-.5,.7))-co.location).length;c.dof.aperture_fstop=FS
r=sc.render;r.engine='CYCLES';sc.cycles.samples=SPP;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.03;sc.cycles.use_denoising=True;sc.cycles.max_bounces=8;sc.cycles.transparent_max_bounces=16;sc.cycles.sample_clamp_indirect=6;sc.cycles.caustics_reflective=False;sc.cycles.caustics_refractive=False;r.use_persistent_data=False
r.resolution_x=W;r.resolution_y=H;sc.view_layers[0].use_pass_z=True;r.image_settings.media_type='MULTI_LAYER_IMAGE';r.image_settings.file_format='OPEN_EXR_MULTILAYER';r.image_settings.color_depth='16';r.filepath=D+f'r_{K}{"_g" if GREY else ""}.exr'
if '--saqla' in sys.argv:bpy.ops.wm.save_as_mainfile(filepath=D+'sahna.blend',compress=True)
bpy.ops.render.render(write_still=True)
