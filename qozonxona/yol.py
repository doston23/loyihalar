# Yo'l sahnasi: tayyor modul yuk mashinasida. python yol.py <papka> still|mashina|fon [foiz] [namuna] [kadrlar]
import os
for k,v in dict(HAZE='b3c3d8',HAZE_D='520',FPX='1950').items():os.environ.setdefault(k,v)
from umumiy import *
A=sys.argv;OUT=A[1];MODE=A[2];V_=11.5  # tezlik, m/s
C0=V((-.9,.8,0));dr=V((7.0,-7.2,0)).normalized();CP=C0+dr*18.6;CP.z=1.35;cam.location=CP;cam.rotation_euler=(-dr).to_track_quat('-Z','Y').to_euler();cd.shift_y=.17;cd.shift_x=.035;cd.dof.focus_distance=17;cd.dof.aperture_fstop=2.4
# --- mashina
for o in hk.children:o.hide_render=True
BED=1.22;root.matrix_world=MX.Translation((0,0,BED+.245))
CM=MX.Translation((-2.35,.785,0))@MX.Rotation(math.pi,4,'Z');PNT=simple('kok-kabina','123f86',.25,0,.9,.12,'59616b',2)
TR=[]
n0_=set(col.objects)
m=B('shassi',CM);g=B('shassi-mayda',CM);kabina(CM,m,g,PNT)
for y in(-.42,.42):m.box(DARK,8.4,.1,.26,-1.3,y,.92)
for x,q in((-4.65,True),(.35,False),(1.7,False)):
    m.tube(DARK,(x,-1,.6),(x,1,.6),.09)
    for y in(-1,1):  # aylanadigan g'ildirak: alohida obyekt, o'qi markazda
        gw=B('gild',CM);gildirak(m,gw,x,y,q);o=gw.end(.005);HB=CM@MX.Translation((x,y*1.08,.6));e=bpy.data.objects.new('oq',None);col.objects.link(e)
        for i in(0,2):e.matrix_world=HB@MX.Rotation(-(i-1)*.6283,4,'Y');e.rotation_mode='XYZ';e.keyframe_insert('rotation_euler',frame=i);e.keyframe_insert('location',frame=i)
        o.parent=e;o.matrix_parent_inverse=HB.inverted()
m.box(DARK,5.9,2.5,.12,.2,0,BED-.07);m.box(GRY,5.95,.06,.2,.2,1.26,BED-.1);m.box(GRY,5.95,.06,.2,.2,-1.26,BED-.1);m.box(GRY,.08,2.5,1.0,-2.78,0,BED+.45)
for i in range(5):m.box(DARK,.1,2.45,.12,-2.2+i*1.2,0,BED-.19)
for y in(-1.2,1.2):m.box(GRY,1.5,.35,.45,-1.15,y*.86,.82);m.box(DARK,2.3,.04,.42,1.02,y*1.04,1.02);m.box(RED,.05,.3,.14,3.2,y*.85,.95)
for i in range(6):
    for y in(-1.3,1.3):g.box(ORJ:=simple('gabarit','ff8a10',.15,0,1),.09,.02,.05,-2.4+i*1.05,y,BED-.08)
m.end(.02);g.end(.005)
STR=simple('kamar','e2570b',.7);m=B('kamar')
for x in(-2.45,-1.55,-.32):
    zt=BED+.245+2.74;m.box(STR,.06,.006,zt-BED,x,-.135,(zt+BED)/2);m.box(STR,.06,D+.27,.006,x,D/2,zt-.09,MX.Rotation(-math.atan(.2/D),3,'X'));m.box(STEEL,.09,.03,.16,x,-.15,BED+.5)
for x in(-3.9,-2.2,-.4):
    for y in(.15,1.42):m.box(WOOD,.2,.3,.1,x,y,BED+.04)
m.end(.002)
TRUCK=[o for o in col.objects if o.type=='MESH']
# --- atrof
w0=set(col.objects)
n=N('asfalt');s=n('ShaderNodeSeparateXYZ',{0:n.tc.outputs['Object']});y=s.outputs[1]
st=n('ShaderNodeMapping',{0:n.tc.outputs['Object'],3:(.05,1,1)}).outputs[0];ws=n.ramp(n.noise(2.4,9,st,.65),.5,.66)
tr=n.math('MULTIPLY',n.math('ABSOLUTE',n.math('SINE',n.math('MULTIPLY',y,1.55))),1);sn=n.math('MULTIPLY',ws,n.math('SUBTRACT',1.05,tr))
n.p(Base_Color=n.mix(sn,n.mix(n.noise(3,8),rgb('3b3d41'),rgb('55575a')),rgb('dfe6ef')),Roughness=n.math('ADD',.32,n.math('MULTIPLY',n.noise(1.2,5,st),.5))).bump(n.noise(60,5),.25,.008);ASF=n.end()
m=B('yol');m.box(ASF,460,8.2,.1,-60,2.55,-.05);m.end()
m=B('chiziq')
for i in range(56):m.box(WHT,3,.14,.006,-280+i*7,2.7,.004)
for y in(-1.25,6.35):m.box(WHT,460,.13,.006,-60,y,.004)
m.end()
def dala(name,x0,x1,y0,y1,nx,ny,near):
    x,y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny));q=np.maximum(np.maximum(-1.45-y,y-6.55),0);z=(vn(x,y,4,1)*.35+vn(x,y,1.1,2)*.12+vn(x,y,.4,3)*.05)*np.clip((q-1)/5,0,1)+.05*np.exp(-((q-.9-vn(x,y,2,5)*.6)/.55)**2)*(.8+vn(x,y,.7,6))-.06*(q<=.05)-np.clip(q/6,0,1)*.3
    I=np.arange(nx*ny).reshape(ny,nx);f=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4);me=bpy.data.meshes.new(name);me.vertices.add(nx*ny);me.vertices.foreach_set('co',np.stack([x,y,z],-1).ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,4));me.polygons.foreach_set('use_smooth',np.ones(len(f),bool));me.update(calc_edges=True);me.validate();me.materials.append(SNOW);o=bpy.data.objects.new(name,me);col.objects.link(o)
dala('oldi',-60,80,-24,-1.45,1100,190,1);dala('orqa1',-140,80,6.55,34,1300,170,1);dala('orqa2',-900,500,33.5,700,140,70,0)
# tog'lar
x,y=np.meshgrid(np.linspace(-3600,1200,420),np.linspace(1500,3300,150));r_=lambda s,k:1-np.abs(vn(x,y,s,k))*2
z=(r_(900,11)**2*430+r_(380,12)**2*210+r_(150,13)*85+r_(60,14)*30+r_(26,15)*12)*np.clip((y-1500)/900,0,1)*(.8+vn(x,y,1500,16)*.5)*1.9-20
n=N('tog');gz=n('ShaderNodeNewGeometry').outputs['Normal'];sz=n('ShaderNodeSeparateXYZ',{0:gz}).outputs[2];hz=n('ShaderNodeSeparateXYZ',{0:n.tc.outputs['Object']}).outputs[2]
k=n.ramp(n.math('ADD',n.math('ADD',sz,n.math('MULTIPLY',hz,.00034)),n.math('MULTIPLY',n.noise(.02,8),.5)),.92,1.18);n.p(Base_Color=n.mix(k,rgb('4e5663'),rgb('eef3fa')),Roughness=.9)
o=n('ShaderNodeOutputMaterial');e=n('ShaderNodeEmission',{'Color':rgb('9db4d3'),'Strength':.42});mx=n('ShaderNodeMixShader',{0:.58});n.set(mx,1,n.b.outputs[0]);n.set(mx,2,e.outputs[0]);n.set(o,'Surface',mx.outputs[0])
ny,nx=x.shape;I=np.arange(nx*ny).reshape(ny,nx);me=bpy.data.meshes.new('tog');me.from_pydata(np.stack([x,y,z],-1).reshape(-1,3).tolist(),[],np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4).tolist());me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(n.m);col.objects.link(bpy.data.objects.new('tog',me));cd.clip_end=9000
# daraxtlar va simyog'ochlar
base=[tree(0,0,h,sd_,V((0,0,-500))) for h,sd_ in((9,1),(11,2),(8,3),(10,5))];rn=random.Random(4)
def put(x,y):
    o=rn.choice(base).copy();col.objects.link(o);o.matrix_world=MX.Translation((x,y,0))@MX.Rotation(rn.uniform(0,6.28),4,'Z')@MX.Scale(rn.uniform(.8,1.15),4)
for i in range(34):put(-190+i*7.4+rn.uniform(-1,1),12.5+rn.uniform(-.8,.8))
for i in range(60):put(rn.uniform(-420,60),rn.uniform(45,150))
m=B('ustun')
for i in range(9):
    x=-200+i*31;m.tube(CON,(x,9.4,-.2),(x,9.4,8.4),.15,.1,k=16);m.box(GRY,.1,2.0,.1,x,9.4,8.0);[m.tube(WHT,(x,9.4+q,8.05),(x,9.4+q,8.22),.04,k=8) for q in(-.9,0,.9)]
    for q in(-.9,0,.9):m.pipe(DARK,[V((x+31*t,9.4+q,8.2-1.1*4*t*(1-t))) for t in np.linspace(0,1,9)],.011,5)
for i in range(60):
    x=-150+i*4;
    if i%5==0:m.box(WHT,.1,.05,1.0,x,7.2,.45);m.box(RED,.11,.055,.16,x,7.2,.78)
m.end()
def bino(x,y,a,W,H,c,rw,mat):  # uzoqdagi uylar
    M=MX.Translation((x,y,0))@MX.Rotation(a,4,'Z');m=B('uy',M);m.box(mat,W,12,H,0,6,H/2);m.box(SNOW,W+.4,12.4,.3,0,6,H+.1)
    for i in range(c):
        for j in range(rw):q=LIT if rn.random()<.15 else GLS;m.box(q,W/c*.5,.1,1.5,-W/2+(i+.5)*W/c,-.02,1.9+j*3)
    m.end()
for i,(x,y,a) in enumerate(((-215,170,.1),(-160,190,-.1),(-108,175,.05),(-265,200,.15),(-60,205,0),(-320,185,0))):bino(x,y,a,34,28+(i%2)*9,12,9+(i%2)*3,(PAN,PAN2)[i%2])
WORLD=[o for o in col.objects if o not in w0 and o not in base]
kunduz(.86,-.5);
r=sc.render;r.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=int(A[4]) if len(A)>4 else 20
r.resolution_x=1080;r.resolution_y=1920;r.resolution_percentage=int(A[3]) if len(A)>3 else 50;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=4;c.diffuse_bounces=2;c.sample_clamp_indirect=4;c.caustics_reflective=c.caustics_refractive=False;r.use_persistent_data=True
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';r.image_settings.file_format='PNG'
gl.energy=0;obj.outputs[0].default_value=0
def FC(o):
    a=o.animation_data.action
    try:return list(a.fcurves)
    except AttributeError:return[f for l in a.layers for q in l.strips for cb in q.channelbags for f in cb.fcurves]
def shot(f):
    r.filepath=f;bpy.ops.render.render(write_still=True)
from bpy_extras.object_utils import world_to_camera_view as wcv
bpy.context.view_layer.update()
for x in(-2.35+4.65,-2.35-.35,-2.35-1.7):q=wcv(sc,cam,V((x,-.3,0)));print('GILDIRAK',round(q.x*1080),round(1920-q.y*1920))
if MODE=='still':sc.frame_set(1);shot(OUT+'/yol.png')
elif MODE=='mashina':  # mashina alohida qatlam, soyasi bilan
    for o in WORLD:o.hide_render=True
    m=B('soya');m.box(CON,60,40,.1,0,0,-.05);p=m.end();p.is_shadow_catcher=True;r.film_transparent=True;r.image_settings.color_mode='RGBA';sc.frame_set(1);r.use_motion_blur=True;r.motion_blur_shutter=1.0;[setattr(k,'interpolation','LINEAR') for e in col.objects if e.name.startswith('oq') for f in FC(e) for k in f.keyframe_points];shot(OUT+'/mashina.png')
else:
    for o in TRUCK:o.hide_render=True
    for i in(-1,98):cam.location=CP+V((V_*i/24,0,0));cam.keyframe_insert('location',frame=i)
    fc=FC(cam)
    for f in fc:
        for k in f.keyframe_points:k.interpolation='LINEAR'
    r.use_motion_blur=True;r.motion_blur_shutter=.5
    for i in (map(int,A[5].split(',')) if len(A)>5 else range(96)):
        f=f'{OUT}/{i:03d}.png'
        if not os.path.exists(f):sc.frame_set(i);shot(f)
