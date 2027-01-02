import bpy,math,random,time,sys
from mathutils import Matrix,Vector
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath='glb/spark.glb')
for o in list(sc.objects):
    if o.type=='MESH':
        m=o.matrix_world.copy();o.parent=None
        o.matrix_world=Matrix.Translation((-.0075,0,.7467))@Matrix.Scale(.001,4)@Matrix.Rotation(math.pi/2,4,'Z')@m
def P(n):return next(x for x in bpy.data.materials[n].node_tree.nodes if x.type=='BSDF_PRINCIPLED')
def inp(b,**k):
    for a,v in k.items():
        s=b.inputs[a.replace('_',' ')]
        for l in list(s.links): b.id_data.links.remove(l)
        s.default_value=v
inp(P('body'),Base_Color=(.036,.041,.05,1),Metallic=.85,Roughness=.36,Coat_Weight=1,Coat_Roughness=.03)
inp(P('black'),Base_Color=(.012,.012,.013,1),Roughness=.5);inp(P('black_m'),Base_Color=(.012,.012,.014,1),Roughness=.45)
inp(P('chrome'),Base_Color=(.75,.76,.78,1),Metallic=1,Roughness=.1);inp(P('silver'),Base_Color=(.2,.205,.215,1),Metallic=1,Roughness=.27)
inp(P('gold'),Base_Color=(.75,.45,.08,1),Metallic=1,Roughness=.2);inp(P('material'),Base_Color=(.018,.018,.019,1),Roughness=.72)
inp(P('plate'),Base_Color=(.6,.6,.6,1),Roughness=.4);inp(P('r_glass'),Base_Color=(.5,.005,.005,1),Roughness=.08,Alpha=1,Emission_Color=(.55,.0,.0,1),Emission_Strength=.55,Coat_Weight=1,Coat_Roughness=.02)
inp(P('material_15'),Base_Color=(.03,.03,.033,1),Roughness=.8);inp(P('stripes'),Base_Color=(.8,.8,.8,1),Roughness=.2)
for n,a in(('glass',.12),('d_glass',.6)):
    t=bpy.data.materials[n].node_tree;N=t.nodes.new;out=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL');tr=N('ShaderNodeBsdfTransparent');c=1-a;tr.inputs[0].default_value=(c,c,c,1)
    gl=N('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.015;fr=N('ShaderNodeFresnel');mx=N('ShaderNodeMixShader')
    t.links.new(fr.outputs[0],mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(gl.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0])
for o in sc.objects:
    if o.type=='MESH' and o.data.materials and o.data.materials[0].name=='plate':o.hide_render=True
m=bpy.data.materials.new('raqam');m.use_nodes=True;t=m.node_tree;b=P('raqam');inp(b,Roughness=.38)
i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(sys.argv[1]+'/raq/raqam.png');t.links.new(i.outputs[0],b.inputs['Base Color'])
rm=bpy.data.materials.new('ramka');rm.use_nodes=True;inp(P('ramka'),Base_Color=(.01,.01,.011,1),Roughness=.45)
for x,z,yon,qiya in((-1.835,.49,-1,-.06),(1.768,.787,1,.28)):
    A=Matrix.Translation((x,0,z))@Matrix.Rotation(math.pi/2*yon,4,'Z')@Matrix.Rotation(math.pi/2-qiya,4,'X')
    me=bpy.data.meshes.new('r');w,h=.255,.055;me.from_pydata([(-w,-h,.004),(w,-h,.004),(w,h,.004),(-w,h,.004)],[],[(0,1,2,3)]);u=me.uv_layers.new()
    for q,c in enumerate(((0,0),(1,0),(1,1),(0,1))):u.data[q].uv=c
    me.materials.append(m);o=bpy.data.objects.new('r',me);sc.collection.objects.link(o);o.matrix_world=A
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.data.materials.append(rm);o.matrix_world=A@Matrix.Translation((0,0,-.003))@Matrix.Diagonal((.525,.124,.012,1))

# ---- kuzov: suv tomchilari
t=bpy.data.materials['body'].node_tree;N=t.nodes.new;L=t.links.new;g=N('ShaderNodeNewGeometry');bu=N('ShaderNodeBump');bu.inputs['Strength'].default_value=.55;bu.inputs['Distance'].default_value=.0022
nz=N('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=30;L(g.outputs['Position'],nz.inputs[0]);va=N('ShaderNodeVectorMath');va.operation='MULTIPLY_ADD';va.inputs[1].default_value=(.012,)*3;L(nz.outputs[1],va.inputs[0]);L(g.outputs['Position'],va.inputs[2])
H=None
for sc_,lo in((95,.30),(190,.34)):
    v=N('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=sc_;L(va.outputs[0],v.inputs['Vector']);r=N('ShaderNodeMapRange');r.interpolation_type='SMOOTHERSTEP';r.inputs[1].default_value=lo;r.inputs[2].default_value=.05;L(v.outputs['Distance'],r.inputs[0])
    q=N('ShaderNodeSeparateColor');L(v.outputs['Color'],q.inputs[0]);k=N('ShaderNodeMath');k.operation='GREATER_THAN';k.inputs[1].default_value=.55;L(q.outputs[0],k.inputs[0]);mu=N('ShaderNodeMath');mu.operation='MULTIPLY';L(k.outputs[0],mu.inputs[0]);L(r.outputs[0],mu.inputs[1])
    if H:ad=N('ShaderNodeMath');ad.operation='MAXIMUM';L(H,ad.inputs[0]);L(mu.outputs[0],ad.inputs[1]);H=ad.outputs[0]
    else:H=mu.outputs[0]
L(H,bu.inputs['Height']);L(bu.outputs[0],P('body').inputs['Coat Normal'])
# orqa chiroq: ichma-ich yonuvchi halqalar
t=bpy.data.materials['r_glass'].node_tree;N=t.nodes.new;L=t.links.new
def mt(op,a,b=None,c=None):
    n=N('ShaderNodeMath');n.operation=op
    for q_,v_ in enumerate((a,b,c)):
        if v_ is None:continue
        if isinstance(v_,(int,float)):n.inputs[q_].default_value=v_
        else:L(v_,n.inputs[q_])
    return n.outputs[0]
g=N('ShaderNodeNewGeometry');sx=N('ShaderNodeSeparateXYZ');L(g.outputs['Position'],sx.inputs[0])
dy=mt('SUBTRACT',mt('ABSOLUTE',sx.outputs[1]),.575);dz=mt('SUBTRACT',sx.outputs[2],1.005);rr=mt('SQRT',mt('ADD',mt('MULTIPLY',dy,dy),mt('MULTIPLY',dz,dz)))
def hal(r0,w_):return mt('EXPONENT',mt('MULTIPLY',mt('POWER',mt('ABSOLUTE',mt('DIVIDE',mt('SUBTRACT',rr,r0),w_)),2),-1))
v=N('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=150;L(g.outputs['Position'],v.inputs['Vector']);tek_=mt('SUBTRACT',1.15,mt('MULTIPLY',v.outputs['Distance'],1.1))
ic=mt('ADD',mt('ADD',.10,mt('MULTIPLY',hal(.074,.009),2.6)),mt('ADD',mt('MULTIPLY',hal(.045,.006),.9),mt('MULTIPLY',hal(0,.02),1.0)))
ich=mt('LESS_THAN',rr,.125);em_=mt('MULTIPLY',mt('ADD',mt('MULTIPLY',ich,ic),mt('MULTIPLY',mt('SUBTRACT',1,ich),.42)),tek_)
L(em_,P('r_glass').inputs['Emission Strength']);inp(P('r_glass'),Base_Color=(.22,.002,.002,1),Coat_Weight=.35,Emission_Color=(.8,.008,.004,1))
# truba silliq
for n in('Object_272','Object_275'):
    o=bpy.data.objects[n];bpy.context.view_layer.objects.active=o;w_=o.modifiers.new('w','WELD');w_.merge_threshold=.05;q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=2
    for f in o.data.polygons:f.use_smooth=True
    for an in('custom_normal','sharp_edge'):
        if an in o.data.attributes:o.data.attributes.remove(o.data.attributes[an])
em=bpy.data.materials.new('lampa');em.use_nodes=True;inp(P('lampa'),Emission_Color=(1,.95,.86,1),Emission_Strength=25)
for y_ in(-1,1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.016,location=(-1.47,y_*.605,.78));bpy.context.object.data.materials.append(em)
MASHINA=[o for o in sc.objects if o.type=='MESH']
# wet road
bpy.ops.mesh.primitive_plane_add(size=1);g=bpy.context.object;g.scale=(140,5.4,1);m=bpy.data.materials.new('road');m.use_nodes=True;g.data.materials.append(m);t=m.node_tree;N=t.nodes.new;L=t.links.new;b=P('road')
geo=N('ShaderNodeNewGeometry');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.5,.5,.5);L(geo.outputs['Position'],mp.inputs[0])
def img(f,nc):
    i=N('ShaderNodeTexImage');i.image=bpy.data.images.load(S+f);L(mp.outputs[0],i.inputs[0])
    if nc:i.image.colorspace_settings.name='Non-Color'
    return i.outputs[0]
S=sys.argv[1]+'/tex/'
mx=N('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L(img('diff.jpg',0),mx.inputs[6]);mx.inputs[7].default_value=(.4,.38,.38,1);L(mx.outputs[2],b.inputs['Base Color'])
nz=N('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.7;nz.inputs['Detail'].default_value=5;L(geo.outputs['Position'],nz.inputs[0]);r=N('ShaderNodeMapRange');r.inputs[1].default_value=.42;r.inputs[2].default_value=.58;r.inputs[3].default_value=.04;r.inputs[4].default_value=.42;L(nz.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Roughness'])
r2=N('ShaderNodeMapRange');r2.inputs[1].default_value=.42;r2.inputs[2].default_value=.58;r2.inputs[3].default_value=.05;r2.inputs[4].default_value=.9;L(nz.outputs[0],r2.inputs[0]);nm=N('ShaderNodeNormalMap');L(r2.outputs[0],nm.inputs[0]);L(img('nor_gl.jpg',1),nm.inputs[1]);L(nm.outputs[0],b.inputs['Normal'])

def tek(nm_,f,sca,tint,ro):
    m=bpy.data.materials.new(nm_);m.use_nodes=True;t=m.node_tree;N=t.nodes.new;L=t.links.new;b=P(nm_);g=N('ShaderNodeNewGeometry');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sca,)*3;L(g.outputs['Position'],mp.inputs[0]);o=[]
    for k,nc in(('Diffuse',0),('nor_gl',1)):
        i=N('ShaderNodeTexImage');i.image=bpy.data.images.load(f'{sys.argv[1]}/ph/tx/{f}_{k}.jpg');L(mp.outputs[0],i.inputs[0]);o.append(i.outputs[0])
        if nc:i.image.colorspace_settings.name='Non-Color'
    mx=N('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L(o[0],mx.inputs[6]);mx.inputs[7].default_value=tint;L(mx.outputs[2],b.inputs['Base Color']);nm=N('ShaderNodeNormalMap');nm.inputs[0].default_value=1.5;L(o[1],nm.inputs[1]);L(nm.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=ro;return m
import numpy as np
mg=tek('ot','grass_ground',.45,(.55,.5,.4,1),.8);ms=tek('dala','farm_soil',.4,(.5,.45,.42,1),.65)
for sg in(-1,1):   # o't chizig'i va haydalgan dala (notekis)
    for y0,y1,m,am,nx,ny in((2.6,5.2,mg,.05,400,24),(5.0,48,ms,.13,500,260)):
        X,Y=np.meshgrid(np.linspace(-38,38,nx),np.linspace(y0,y1,ny));rn=np.random.default_rng(5);Z=.03*rn.random(X.shape)+am*(.5+.5*np.sin(Y*7+.5*np.sin(X*.8)))*(Y-y0).clip(0,1)*(1 if m is ms else .6)-.015
        me=bpy.data.meshes.new('d');V=np.stack([X,sg*Y,Z],-1).reshape(-1,3);i=np.arange(nx*ny).reshape(ny,nx);F=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);F=F if sg>0 else F[:,::-1];me.from_pydata(V,[],F);me.shade_smooth();me.materials.append(m);sc.collection.objects.link(bpy.data.objects.new('d',me))
GR=[]
for a_ in('grass_medium_01','grass_medium_02'):
    with bpy.data.libraries.load(f'{sys.argv[1]}/ph/{a_}/{a_}.blend') as(A_,B_):print('NOM',list(A_.objects)[-6:]);B_.objects=[n for n in A_.objects if 'LOD0' in n]
    GR+=[o for o in B_.objects if o and o.type=='MESH' and 'LOD1' not in o.name and 'LOD2' not in o.name]
print('GRASS',[(o.name,len(o.data.polygons),tuple(round(v,2) for v in o.dimensions)) for o in GR][:12])
for m in bpy.data.materials:
    if 'grass' in m.name:
        t=m.node_tree
        for b in[n for n in t.nodes if n.type=='BSDF_PRINCIPLED']:
            l=b.inputs['Base Color'].links
            if l:
                f=l[0].from_socket;h=t.nodes.new('ShaderNodeMix');h.data_type='RGBA';h.blend_type='MULTIPLY';h.inputs[0].default_value=1;h.inputs[7].default_value=(.72,.56,.36,1);t.links.new(f,h.inputs[6]);t.links.new(h.outputs[2],b.inputs['Base Color'])
for o in GR:
    print('MOD',o.name,[m.type for m in o.modifiers]) if o.modifiers else 0;o.modifiers.clear()
random.seed(8)
for i in range(5200):
    o=random.choice(GR).copy();sc.collection.objects.link(o);y_=random.choice((-1,1))*(2.62+abs(random.gauss(0,1.1)));s=random.uniform(.5,1.25);o.matrix_world=Matrix.Translation((random.uniform(-16,20),y_,0))@Matrix.Rotation(random.random()*6.28,4,'Z')@Matrix.Scale(s,4)
# yo'ldagi yozuv
cu=bpy.data.curves.new('t','FONT');cu.body='SPARK';cu.font=bpy.data.fonts.load(sys.argv[1]+'/raq/pl.ttf');cu.align_x='CENTER';cu.size=.8;cu.shear=.12;to=bpy.data.objects.new('t',cu);sc.collection.objects.link(to);to.location=(-3.0,0,.004);to.rotation_euler=(0,0,-math.pi/2)
pm=bpy.data.materials.new('boyoq');pm.use_nodes=True;inp(P('boyoq'),Base_Color=(.75,.75,.74,1),Roughness=.35);cu.materials.append(pm)
t=pm.node_tree;g=t.nodes.new('ShaderNodeNewGeometry');z=t.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=55;z.inputs['Detail'].default_value=6;t.links.new(g.outputs['Position'],z.inputs[0]);r=t.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.36;r.inputs[2].default_value=.43;t.links.new(z.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],P('boyoq').inputs['Alpha'])
# yon kadr uchun kesaklar va qo'shimcha o't
from mathutils import noise as no_
KS=[];random.seed(21)
for k_ in range(5):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1);z_=bpy.context.object
    for v_ in z_.data.vertices:v_.co*=1+.55*no_.noise(v_.co*1.3+Vector((k_*9,0,0)))+.25*no_.noise(v_.co*3.5+Vector((k_*5,3,0)))
    z_.data.materials.append(ms);z_.hide_render=True;KS.append(z_)
for i in range(5200):
    o=random.choice(KS).copy();o.hide_render=False;sc.collection.objects.link(o);yy=random.uniform(5.1,9.5);qt=.5+.5*math.sin(yy*7);z_=.018+.06*random.random()**3
    o.matrix_world=Matrix.Translation((random.uniform(-5,5),-yy,.078*qt+.015))@Matrix.Rotation(random.random()*6.28,4,'Z')@Matrix.Diagonal((z_*1.3,z_,z_*.8,1))
for i in range(1500):
    o=random.choice(GR).copy();sc.collection.objects.link(o);sz=random.uniform(.6,1.3);o.matrix_world=Matrix.Translation((random.uniform(-5,5),-random.triangular(3.0,5.7,4.9),0))@Matrix.Rotation(random.random()*6.28,4,'Z')@Matrix.Scale(sz,4)
# osmondagi shisha yozuv
cg=bpy.data.curves.new('tg','FONT');cg.body='YOMG\u2018IR';cg.font=cu.font;cg.align_x='CENTER';cg.size=2.15;cg.space_character=1.12;cg.shear=.14;cg.extrude=.07;cg.bevel_depth=.028;cg.bevel_resolution=3;tg=bpy.data.objects.new('tg',cg);sc.collection.objects.link(tg);tg.location=(-5,1.35,4.35);tg.rotation_euler=(math.pi/2,math.radians(-5),math.pi/2)
gm=bpy.data.materials.new('shisha');gm.use_nodes=True;inp(P('shisha'),Base_Color=(1,1,1,1),Roughness=.02,IOR=1.45,Transmission_Weight=1);cg.materials.append(gm)
co_=cg.copy();co_.materials.clear();co_.fill_mode='NONE' if False else co_.fill_mode;co_.extrude=0;co_.bevel_depth=.016;co_.fill_mode='NONE';tc_=bpy.data.objects.new('tc',co_);sc.collection.objects.link(tc_);tc_.parent=tg;tc_.matrix_parent_inverse=Matrix();tc_.location=(0,0,.1)
hm=bpy.data.materials.new('hoshiya');hm.use_nodes=True;inp(P('hoshiya'),Base_Color=(.8,.85,.9,1),Emission_Color=(.9,.96,1,1),Emission_Strength=.9);co_.materials.append(hm)
# frozen drops
d=bpy.data.materials.new('drop');d.use_nodes=True;inp(P('drop'),Base_Color=(1,1,1,1),Roughness=0,IOR=1.33,Transmission_Weight=1)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=20,ring_count=12);d0=bpy.context.object;d0.data.materials.append(d);bpy.ops.object.shade_smooth();random.seed(3);DROP=[]
for i in range(9000):
    o=d0.copy();DROP.append(o);sc.collection.objects.link(o);p=Vector((random.uniform(-6,6),random.uniform(-6,6),random.uniform(0,3)));s=random.uniform(.0018,.0045)
    if abs(p.x)<1.9 and abs(p.y)<.85 and p.z<1.55:p.z+=1.6
    o.matrix_world=Matrix.Translation(p)@Matrix.Diagonal((s,s,s*1.25,1))
d0.hide_render=True
d0.hide_render=True

for lo_,ta,en,si in(((4.2,-2.6,1.5),(1.8,-.4,.45),130,1.6),((3.2,1.6,.5),(1.8,-.3,.35),40,.8)):
    l=bpy.data.lights.new('f','AREA');l.energy=en;l.size=si;l.color=(.85,.93,1);o=bpy.data.objects.new('f',l);sc.collection.objects.link(o);o.location=lo_;o.rotation_euler=(Vector(ta)-Vector(lo_)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;o.visible_glossy=False;o.name='orqa_nur'
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;t=w.node_tree;e=t.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(sys.argv[1]+'/ph/sky4k.hdr');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value[2]=math.radians(34);tc=t.nodes.new('ShaderNodeTexCoord');t.links.new(tc.outputs['Generated'],mp.inputs[0]);t.links.new(mp.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],t.nodes['Background'].inputs[0]);t.nodes['Background'].inputs[1].default_value=1.15
r=sc.render;r.engine='CYCLES';W_,H_,SP=map(int,sys.argv[3:6]);r.resolution_x=W_;r.resolution_y=H_;y=sc.cycles;y.samples=SP;y.use_denoising=True;y.max_bounces=5;y.diffuse_bounces=2;y.glossy_bounces=3;y.transmission_bounces=4;y.transparent_max_bounces=8;y.adaptive_threshold=.05;y.sample_clamp_indirect=4;y.caustics_reflective=y.caustics_refractive=False;y.denoising_prefilter='FAST'
r.use_persistent_data=True;r.use_motion_blur=True;r.motion_blur_shutter=.55;r.fps=30
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=0;r.image_settings.file_format='JPEG';r.image_settings.quality=96
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;c.sensor_fit='VERTICAL';c.sensor_height=36;c.clip_start=.005;c.clip_end=500;c.dof.use_dof=True;co.rotation_mode='QUATERNION'
# nom: uzunlik, joy0->joy1, nishon0->nishon1, linza, f, burilish (kirish, chiqish) daraja, qiyalik
V3=Vector
SH=[('yomgir',22,(6.3,-3.0,.75),(4.6,.6,.8),(.0,-.1,1.55),(.2,0,1.5),30,8,(0,0),(0,-24),0),
    ('orqa',21,(5.2,1.0,.55),(6.1,-.7,.8),(.6,0,.95),(.6,0,.95),33,8,(0,24),(24,4),0),
    ('old34',22,(-4.9,-3.1,1.05),(-5.3,-1.5,.8),(-.9,-.15,.8),(-1.0,-.05,.78),33,8,(-24,0),(-24,6),4),
    ('fara',22,(-2.75,-2.0,.42),(-2.6,-.95,.95),(-1.35,-.55,.62),(-1.5,-.42,.72),36,4,(0,-22),(28,0),0),
    ('kapot',20,(-3.1,.75,1.5),(-3.55,-.2,1.3),(-1.1,.05,.85),(-1.2,0,.78),30,5,(20,-8),(0,0),0),
    ('spark',22,(-6.3,-.55,.86),(-5.5,1.15,.62),(-1.25,0,.72),(-1.4,0,.7),34,8,(0,0),(0,22),0),
    ('qiya',22,(-4.3,2.5,.35),(-3.9,2.9,.45),(-1.0,.2,.85),(-.9,.25,.85),32,6,(0,-16),(26,0),-13),
    ('chiroq',43,(0,0,0),(0,0,0),(0,0,0),(0,0,0),36,4,(0,0),(0,22),0),
    ('yon',22,(1.2,-9.3,1.0),(-.6,-8.8,1.05),(.2,0,1.25),(-.1,0,1.2),39,11,(-20,0),(22,0),0),
    ('truba',24,(4.0,-1.5,.95),(1.55,-.337,.311),(1.75,-.25,.5),(.8,-.337,.311),30,8,(-24,0),(0,0),0),
    ('vaqt',1,(5.9,.35,1.5),(5.9,.35,1.5),(.5,.05,.62),(.5,.05,.62),29,16,(0,0),(0,0),0),
    ('niqob',1,(-6.3,-.55,.86),(-5.5,1.15,.62),(-1.25,0,.72),(-1.4,0,.7),34,64,(0,0),(0,22),0)]
NM=[x[0] for x in SH]
def prof(u,a=.36,p=3.4):x=2*u-1;return .5+.5*(a*x+(1-a)*math.copysign(abs(x)**p,x))
def hol(k,u):
    nom,n,p0,p1,q0,q1,l,f,i,o,ro=SH[k]
    p0,p1,q0,q1=map(V3,(p0,p1,q0,q1))
    if nom=='niqob':u=0
    if nom=='chiroq':   # old burchakdan orqa chiroqqa aylanib o'tish, so'ng sekin
        e=1-(1-min(1,u/.5))**1.9;an=math.radians(205-183*e);R_=3.3-.25*e
        s2=max(0,(u-.42)/.58);p=V3((R_*math.cos(an)*1.02,R_*math.sin(an),1.0+.06*e))-V3((.25*s2,.3*s2,0));q=V3((-1.0,.6,.8)).lerp(V3((1.6,.43,.97)),e)
    elif nom in('spark','niqob'):e=.4*u+.6*u**4;p=p0.lerp(p1,e);q=q0.lerp(q1,e)
    elif nom!='truba':e=prof(u);p=p0.lerp(p1,e);q=q0.lerp(q1,e)
    else:   # trubaga kirish: tez-sekin-tez, avval truba o'qiga chiqadi
        e=.5*(1-(1-min(1,u/.4))**3) if u<.4 else .5+.13*(u-.4)/.28 if u<.68 else .63+.37*((u-.68)/.32)**1.9
        mid=V3((2.75,-.56,.44));p=p0.lerp(mid,min(1,e/.5)) if e<.5 else V3((mid.x+(p1.x-mid.x)*(e-.5)/.5,mid.y+(p1.y-mid.y)*(1-max(0,1-(e-.5)/.5)**2.6),mid.z+(p1.z-mid.z)*(1-max(0,1-(e-.5)/.5)**2.6)));q=q0.lerp(V3((1.75,-.337,.311)),min(1,e/.5)) if e<.5 else V3((1.75,-.337,.311)).lerp(q1,((e-.5)/.5)**2)
    d=q-p;R=d.to_track_quat('-Z','Y').to_matrix();a=max(0,1-u/.22)**2.2;b=max(0,(u-.78)/.22)**2.2
    yaw=math.radians(i[0]*a+o[0]*b);pit=math.radians(i[1]*a+o[1]*b);R=R@Matrix.Rotation(yaw,3,'Y')@Matrix.Rotation(pit,3,'X')@Matrix.Rotation(math.radians(ro),3,'Z')
    return p,R.to_quaternion(),l*(1+.10*(a+b)*-1),f,max(.05,(V3((1.81,-.337,.311))-p).length if nom=='truba' else d.length-(.1 if nom=='chiroq' else .4 if nom=='kapot' else .15 if nom=='fara' else 1.0))
K=0
ST=[]
for k,s_ in enumerate(SH):
    n=s_[1];ST.append(K);pq=None
    for j in range(-1,n+1):
        u=j/max(1,n-1);p,q,l,f,fd=hol(k,min(max(u,-.03),1.03));
        if pq and pq.dot(q)<0:q.negate()
        pq=q;F_=k*100+10+j;co.location=p;co.rotation_quaternion=q;c.lens=l;c.dof.focus_distance=fd;c.dof.aperture_fstop=f
        co.keyframe_insert('location',frame=F_);co.keyframe_insert('rotation_quaternion',frame=F_)
        for dp in('lens','dof.focus_distance','dof.aperture_fstop'):c.keyframe_insert(dp,frame=F_)
    K+=n
for ac in(co.animation_data.action,c.animation_data.action):
    for la in ac.layers:
        for st in la.strips:
            for cb in st.channelbags:
                for fc in cb.fcurves:
                    for kp in fc.keyframe_points:kp.interpolation='LINEAR'
import os
OUT=sys.argv[6];os.makedirs(OUT,exist_ok=True)   # kadr nomi: yomgir_07 yoki oraliq kadr: yomgir_10.5
fr=sys.argv[2].split(',')
for i,nj in enumerate(fr):
    o=f'{OUT}/{nj}.jpg'
    if os.path.exists(o):continue
    nom,j=nj.split('_');k=NM.index(nom);j=float(j)
    if nom in('vaqt','niqob') and len(fr)>1:raise SystemExit('vaqt/niqob alohida ishga tushirilsin')
    to.hide_render=nom!='spark';tg.hide_render=tc_.hide_render=nom!='yomgir'
    for z_ in sc.objects:
        if z_.name.startswith('orqa_nur'):z_.hide_render=nom not in('truba','chiroq')
    mx=nom in('vaqt','niqob');r.use_motion_blur=not mx
    if nom=='vaqt':
        r.resolution_x,r.resolution_y=int(W_*1.25),int(H_*1.25);y.samples=SP*3
        for z_ in DROP:z_.hide_render=True
    if nom=='niqob':
        r.resolution_x,r.resolution_y=W_,H_;r.film_transparent=True;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA'
        for z_ in sc.objects:
            if z_.type in('MESH','FONT') and z_ not in MASHINA:z_.hide_render=True
        o=o[:-4]+'.png'
    sc.frame_set(k*100+10+int(j),subframe=j%1);t0=time.time();r.filepath=o;y.seed=k*100+int(j);bpy.ops.render.render(write_still=True);print('KADR',i,nom,round(time.time()-t0,1),flush=True)
    if nom=='niqob':break   # sahna o'zgardi: bundan keyin kadr chiqarilmaydi
