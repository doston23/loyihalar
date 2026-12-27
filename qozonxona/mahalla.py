# Mahalla (1, 5, 6-sahnalar), qish oqshomi. python mahalla.py <papka> still <foiz> <namuna> <yoqilgan guruhlar yoki -> [modul 0|1]
import os
for k,v in dict(HAZE='8f9db5',HAZE_D='330').items():os.environ.setdefault(k,v)
from umumiy import *
A=sys.argv;OUT=A[1];MODE=A[2];ON=A[5].split(',') if len(A)>5 else [];MOD=len(A)>6 and A[6]=='1'
H0=17.;cam.location=(0,0,H0);cam.rotation_euler=(math.pi/2,0,0);cd.lens=36*1500/1080;cd.shift_y=-.17;cd.shift_x=0;cd.dof.use_dof=False;cd.clip_start=.5
W_=lambda x,y,a=0:MX.Translation((x,y,0))@MX.Rotation(a,4,'Z')
at=lambda r,d,a=0:W_(r,d,a)
import umumiy;umumiy.at=at
G={}
def chiroq(k,st=1.15):  # guruhning oyna materiali: o'chiq = sovuq qora oyna
    n=N('oyna-'+k);v=n('ShaderNodeValue');G[k]=v;v.outputs[0].default_value=1 if k in ON else 0
    g=n.mix(n.ramp(n.noise(.35,2),.3,.7),rgb('ff7d14'),rgb('ffb04a'));n.p(Base_Color=n.mix(v.outputs[0],rgb('0d1621'),rgb('20140a')),Roughness=.06,Coat_Weight=1,Emission_Color=g,Emission_Strength=n.math('MULTIPLY',v.outputs[0],n.math('MULTIPLY',st,n.math('ADD',.45,n.noise(.8,3)))));return n.end()
LM,LS=chiroq('maktab'),chiroq('shifoxona');SGN=simple('taxta','0d3f8a',.35,0,.3);GRN=simple('taxta2','11695c',.35,0,.3)
# maktab
M=building('maktab',-10,61,.16,31,11.4,12,9,3,BRK,1.0,2.3,1.95,.8,.85,LT=LM);m=B('maktab-detal',M);m.box(BLU,31.1,.34,.9,0,.1,10.95)
for z in(4.4,7.9):m.box(PLA,31.05,.36,.16,0,.13,z)
m.box(PLA,6,3,.35,5.2,-1.5,4.1);m.box(SNOW,5.9,2.9,.22,5.2,-1.5,4.38);m.box(LM,4.2,.05,2.6,5.2,-.02,1.6)
for x in(2.6,7.8):m.tube(PLA,(x,-2.7,0),(x,-2.7,4),.2,k=24)
for x in(-2.1,-1.05,0,1.05,2.1):m.box(WHT,.09,.09,2.7,5.2+x,-.06,1.6)
for i in range(3):m.box(CON,6.4+i*.5,.4,.45-i*.15,5.2,-3-i*.38,.22-i*.07)
m.box(SGN,7.4,.1,1.4,2.6,-.18,10.85);m.end(.015);yozuv('MAKTAB',M@MX.Translation((2.6,-.28,10.85)),1.3)
# shifoxona
M=building('shifoxona',18,92,-.2,34,19.5,14,11,5,PLA,1.2,2.0,1.8,.85,.85,LT=LS);m=B('shifo-detal',M);m.box(PLA,8,.8,21.5,0,-.2,10.75);m.box(SNOW,8.2,1.2,.25,0,-.2,21.6)
for r_ in range(5):m.box(LS,5.4,.05,2.1,0,-.63,2.6+r_*3.66);[m.box(WHT,.09,.09,2.2,q,-.66,2.6+r_*3.66) for q in(-2.7,-1.35,0,1.35,2.7)]
m.box(PLA,10,4,.4,0,-2.4,4.2);m.box(SNOW,9.9,3.9,.22,0,-2.4,4.5);[m.tube(PLA,(x,-4,0),(x,-4,4),.22,k=20) for x in(-4.4,4.4)];m.box(GRN,11.5,.12,1.7,0,-.72,20.3);m.end(.02);yozuv('SHIFOXONA',M@MX.Translation((0,-.82,20.3)),1.4)
# ko'p qavatli uylar
for i,(x,y,a,w,h,c,r_,mt,lg) in enumerate(((-34,128,.12,34,31,11,10,PAN,(2,5,8)),(4,142,-.06,30,40,10,13,PAN2,(1,4,5,8)),(43,150,-.25,32,34,11,11,PAN,(2,5,8)),(-66,175,.2,32,40,10,13,PAN2,(1,4,8)),(-22,205,0,34,46,11,15,PAN,(2,8)),(28,215,-.1,34,40,11,13,PAN2,(2,5,8)),(75,220,-.3,34,46,11,15,PAN,(2,8)))):building('uy%d'%i,x,y,a,w,h,13,c,r_,mt,1.2,litp=.72,loggia=lg,LT=chiroq('uy%d'%i,1.3))
# --- yer: yo'l, yo'lak, qor uyumlari
RX=lambda y:9.5+.02*(y-50)-.0009*(y-50)**2*0  # chuqurlikka ketgan yo'l o'qi
def yer(name,x0,x1,y0,y1,nx,ny,det):
    x,y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny));z=vn(x,y,6,1)*.35+vn(x,y,2.2,2)*.14;dm=np.zeros_like(z)
    q=np.minimum(np.abs(x-(7+.0*(y)))-3.2,np.abs(y-47)-3.0) if False else np.minimum(np.maximum(np.abs(x-8.5)-3.1,47-y-0),np.abs(y-46.5)-3.1)
    q=np.minimum(q,np.maximum(np.abs(y-78)-2.6,0*x))
    p=np.maximum(np.abs(x+3.7)-1.2,np.maximum(y-59,48-y));q2=np.minimum(q,p)
    k=np.clip(q2/1.2,0,1);z=z*k+np.exp(-((q2-.75-vn(x,y,1.5,5)*.4)/.42)**2)*(.32+vn(x,y,1.2,6)*.35)*(q2>0)+(vn(x,y,.6,3)*.07+vn(x,y,.28,4)*.03 if det else 0)
    u=np.where(np.abs(y-46.5)<3.1,y-46.5,x-8.5);tr=np.zeros_like(z)
    for o in(-2.2,-.75,.75,2.2):tr=np.maximum(tr,np.exp(-((u-o-vn(x,y,9,9)*.25)/.24)**4))
    rd=(q<0)&((np.abs(y-78)>2.6)|True);tr=tr*rd;z-=tr*.05;dm=np.where(rd,.3+.7*tr,np.where(p<0,.35,0))
    I=np.arange(nx*ny).reshape(ny,nx);f=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4);me=bpy.data.meshes.new(name);me.vertices.add(nx*ny);me.vertices.foreach_set('co',np.stack([x,y,z],-1).ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,4));me.polygons.foreach_set('use_smooth',np.ones(len(f),bool));me.update(calc_edges=True);me.validate()
    me.attributes.new('loy','FLOAT','POINT').data.foreach_set('value',dm.ravel().astype('f'));me.materials.append(GND);o=bpy.data.objects.new(name,me);col.objects.link(o)
yer('yaqin',-26,26,20,66,900,800,True);yer('orta',-60,60,65.9,125,500,300,False);yer('uzoq',-500,500,124.8,900,120,90,False)
# --- daraxtlar, chiroq ustunlari, qor bosgan mashinalar
base=[tree(0,0,h,s_,V((0,0,-500))) for h,s_ in((8,1),(9,2),(7,3),(9,5))];rn=random.Random(8)
def put(x,y,s=1):
    o=rn.choice(base).copy();col.objects.link(o);o.matrix_world=MX.Translation((x,y,0))@MX.Rotation(rn.uniform(0,6.28),4,'Z')@MX.Scale(s*rn.uniform(.8,1.15),4)
for x,y in((-15.5,52),(-9.5,53),(14.5,52.5),(15,62),(-17,41),(14.2,70),(24,74),(30,76),(3.5,84),(-2,88),(-12,84),(-22,86),(15,39)):put(x,y)
for i in range(46):
    x,y=rn.uniform(-60,70),rn.uniform(98,190)
    if abs(x-8.5)>5:put(x,y)
SP=[];LPM=chiroq('chiroq',14);m=B('ustun')
for x,y,s_ in((4.4,51,1),(12.7,66,-1),(4.4,82,1),(12.7,100,-1),(4.4,118,1),(-13,42.6,0),(12.5,42.6,0)):
    dx,dy=(s_*1.6,0) if s_ else(0,1.6);m.tube(GRY,(x,y,0),(x,y,7.2),.09,.06,k=12);m.tube(GRY,(x,y,7.2),(x+dx,y+dy,7.5),.045,k=8);m.box(GRY,.3,.6,.12,x+dx,y+dy,7.52);m.box(LPM,.22,.5,.03,x+dx,y+dy,7.45);m.box(SNOW,.3,.6,.08,x+dx,y+dy,7.62)
    if 1:
        l=bpy.data.lights.new('l','SPOT');l.energy=900;l.color=(1,.72,.4);l.spot_size=2.3;l.spot_blend=.8;l.shadow_soft_size=.2;o=bpy.data.objects.new('l',l);col.objects.link(o);o.location=(x+dx,y+dy,7.35);SP.append(o)
m.end(.01)
def avto(x,y,a,c):
    M=W_(x,y,a);pt=simple('avto-'+c,c,.3,.2,.8,.4,'8a8f96');m=B('avto',M)
    m.prism(pt,[(-2.1,.35),(2.1,.35),(2.15,.75),(1.2,.92),(-2.05,.95)],-.86,.86);m.prism(GLS,[(-1.75,.9),(1.15,.9),(.4,1.42),(-1.2,1.44)],-.76,.76);m.prism(SNOW,[(-1.35,1.4),(.5,1.38),(.35,1.6),(-1.15,1.63)],-.74,.74);m.prism(SNOW,[(1.0,.88),(2.05,.76),(1.95,.9),(1.1,1.03)],-.8,.8)
    for q in(-1.3,1.3):[m.tube(TYR,(q,s_*.7,.33),(q,s_*.9,.33),.33,k=24) for s_ in(-1,1)]
    m.end(.07,seg=3)
avto(-14,49.6,.03,'7a1a1a');avto(-20,49.5,-.02,'c9ced4');avto(12.4,57,1.6,'24425f');avto(12.5,74,1.55,'d8dadb');avto(4.7,92,1.6,'5a5f66');avto(-7,46,0,'dfe2e4')
# modul maydonchasi
MP=V((3.2,53.2,0));m=B('maydoncha',W_(*MP.xy));m.box(CON,5.6,2.8,.3,-2.2,.8,.1);m.end(.02)
root.matrix_world=MX.Translation((MP.x,MP.y,.5));obj.outputs[0].default_value=1.7 if 'modul' in ON else 0;gl.energy=90 if 'modul' in ON else 0
for o in col.objects:
    if o.parent in(root,hk) and(o.parent==hk or not MOD):o.hide_render=True
# --- oqshom osmoni
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;t=w.node_tree;bg=t.nodes['Background'];tc=t.nodes.new('ShaderNodeTexCoord');sp_=t.nodes.new('ShaderNodeSeparateXYZ');cr=t.nodes.new('ShaderNodeValToRGB');t.links.new(tc.outputs['Generated'],sp_.inputs[0]);nz=t.nodes.new('ShaderNodeTexNoise');mp=t.nodes.new('ShaderNodeMapping');mp.inputs[3].default_value=(1,1,5);t.links.new(tc.outputs['Generated'],mp.inputs[0]);t.links.new(mp.outputs[0],nz.inputs[0]);nz.inputs['Scale'].default_value=2.4;nz.inputs['Detail'].default_value=7
ma=t.nodes.new('ShaderNodeMath');ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=.16;t.links.new(nz.outputs[0],ma.inputs[0]);t.links.new(sp_.outputs[2],ma.inputs[2]);t.links.new(ma.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements
for p_,c_ in((.07,'c3bfca'),(.13,'a3aec4'),(.3,'6d82a3'),(.7,'3f5474')):
    q=e.new(p_);q.color=rgb(c_)
e.remove(e[0]);e.remove(e[-1]);t.links.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=E_('SKY',.62)
su=bpy.data.lights.new('q','SUN');su.energy=.5;su.angle=.25;su.color=(.72,.82,1);so=bpy.data.objects.new('q',su);col.objects.link(so);so.rotation_euler=V((.75,-.55,.55)).to_track_quat('Z','Y').to_euler()
r=sc.render;r.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=int(A[4]);r.resolution_x=1080;r.resolution_y=1920;r.resolution_percentage=int(A[3]);c.use_adaptive_sampling=True;c.adaptive_threshold=.04;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=4;c.diffuse_bounces=2;c.sample_clamp_indirect=4;c.caustics_reflective=c.caustics_refractive=False;r.use_persistent_data=True
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=E_('EXP',.6);r.image_settings.file_format='PNG'
MODOBJ=[o for o in col.objects if o.parent==root]
def holat(on,mod):
    for k,v in G.items():v.outputs[0].default_value=1 if k in on or(k[:2]=='uy' and 'uylar' in on) else 0
    for o in SP:o.hide_render='chiroq' not in on
    for o in MODOBJ:o.hide_render=not mod
    g_='modul' in on;obj.outputs[0].default_value=1.7 if g_ else 0;gl.energy=60 if g_ else 0
def shot(f,on,mod):holat(on,mod);r.filepath=f;bpy.ops.render.render(write_still=True)
if MODE=='still':shot(OUT,ON,MOD)
else:  # qatlamlar: modulsiz (1-sahna) va modul bilan (5, 6-sahna)
    for k in A[5].split(','):
        n_,_,on=k.partition(':');shot(f'{OUT}/{n_}.png',on.split('+') if on else [],n_[0]=='m')
