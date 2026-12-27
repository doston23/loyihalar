# Sex sahnasi: modul yig'ilishi. python zavod.py <papka> still|anim 0 1 [foiz] [namuna] [soniyalar] [chegara]
import os
for k,v in dict(HAZE='b7bcc2',HAZE_D='420',CAM_D='12.6',FPX='1840').items():os.environ.setdefault(k,v)
from umumiy import *
from bpy_extras.object_utils import world_to_camera_view as wcv
A=sys.argv;OUT=A[1];MODE=A[2];cd.dof.aperture_fstop=2.8;cam.location.z=1.55
Z0=.28  # yog'och tagliklarda
BX=-1.72  # tushayotgan qozon
# materiallar
n=N('pol');f=n.ramp(n.noise(.45,12,rough=.72),.3,.72);g=n.ramp(n.noise(2.6,10,rough=.75),.5,.72);n.p(Base_Color=n.mix(n.math('MULTIPLY',g,.55),n.mix(f,rgb('a29c90'),rgb('77736a')),rgb('56524b')),Roughness=n.math('ADD',.48,n.math('MULTIPLY',f,.3))).bump(n.noise(22,8),.2,.012);FLR=n.end()
CNC=simple('beton-shift','cdbf9f',.85,0,0,.45,'9a8c70',.8,.15,14);LOW=simple('panel-past','8f9a94',.7,0,0,.5,'6f746c',1.2);CRB=simple('kran-balka','4f6272',.5,.15,0,.35,'3a434b',3);RDB=simple('qozon-qizil','cf1409',.22,0,.7,.08,'7a0d06');BLK=simple('qora-boyoq','0d0d0e',.32,.1,.3,.15);PLT=simple('list','8f9ca3',.42,.75,0,.55,'5d574e',2.4,.06,20);FRK=simple('karkas-metall','4a4c4e',.5,.4,0,.5,'6a4a34',4)
n=N('sendvich');s=n('ShaderNodeSeparateXYZ',{0:n.tc.outputs['Object']});q=n.math('FRACT',n.math('MULTIPLY',n.math('ADD',s.outputs[0],s.outputs[1]),5));n.p(Base_Color=n.mix(n.ramp(n.noise(.4,8,rough=.7),.5,.8),rgb('cfd4d8'),rgb('a7abae')),Roughness=.5).bump(n.math('GREATER_THAN',q,.86),.35,.01);WAL=n.end();HOL=simple('teshik','b5a98e',.9)
COL=simple('ustun','4d6f8f',.45,.1,.1,.3,'3c4650');PRM=simple('grunt','6b7076',.55,.2,0,.4,'8a5a3c',5);YLN=simple('chiziq-pol','d9a514',.55,0,0,.7,'77756e',5);RED2=simple('qizil2','b0271c',.35,0,.4,.2);BLU2=simple('qozon','1f5f96',.35,.1,.5,.15);GRN=simple('ballon','2f6f4f',.4,0,.3,.3);ORG=simple('oranj','d9660f',.4,0,.3,.3);INS=simple('ichki','d5d8da',.5,0,0,.2);BRS=simple('jez','b98a3c',.3,.9)
n=N('kun');n.p(Base_Color=rgb('000000'),Emission_Color=rgb('dcebff'),Emission_Strength=3.2);DAY=n.end();n=N('led');n.p(Base_Color=rgb('000000'),Emission_Color=rgb('fff3e0'),Emission_Strength=9);LED=n.end()
# --- sex binosi (x bo'ylab, orqa devor y=15, chap devor x=-24)
YB,XL,HT=15,-24,8.6
m=B('pol');m.box(FLR,70,60,.2,-5,5,-.1);m.end()
m=B('devor');m.box(CNC,60,.2,5.2,6,YB+.1,2.6);m.box(CNC,60,.2,1.6,6,YB+.1,HT-.2);m.box(CNC,.2,60,HT+1,XL-.1,-15,HT/2)
for i in range(40):m.box(WHT,.07,.12,2.4,XL+i*1.5,YB+.05,6.4);pass
for z in(5.2,6.4,7.6):m.box(WHT,60,.12,.07,6,YB+.05,z)
m.box(LOW,60,.04,3.1,6,YB-.02,1.55);m.box(LOW,.04,60,3.1,XL+.02,-15,1.55);m.box(CRB,60,.16,.1,6,YB-.08,3.15);m.box(CRB,.16,60,.1,XL+.08,-15,3.15)
m.end()
m=B('kun');m.box(DAY,60,.05,2.6,6,YB+.15,6.4);m.end().visible_shadow=False
def ibeam(m,mat,a,b,h=.4,w=.26):  # tik yoki yotiq qo'shtavr
    a,b=V(a),V(b);d=(b-a);M=MX.Translation(a)@d.to_track_quat('X','Z').to_matrix().to_4x4();l=d.length
    for y0,y1,z0,z1 in((-w/2,w/2,h/2-.03,h/2),(-w/2,w/2,-h/2,-h/2+.03),(-.012,.012,-h/2,h/2)):
        c=[M@V((x,y,z)) for z in(z0,z1) for y in(y0,y1) for x in(0,l)];m.add(mat,c,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)])
m=B('karkas')
for i in range(8):  # temir-beton ustun, to'sin va qovurg'ali tom plitalari
    x=XL+.3+i*6;m.box(CNC,.55,.55,HT,x,YB-.28,HT/2);m.prism(CNC,[(x-.2,HT-.75),(x+.2,HT-.75),(x+.2,HT+.35),(x-.2,HT+.35)],-18,YB)
    for k in range(4):m.box(CNC,.14,36,.34,x+1.5*(k+.5)-.0,-2,HT+.2)
for k in range(9):m.box(CNC,60,.12,.2,6,YB-1-k*3.6,HT+.28)
ibeam(m,CRB,(XL,YB-.95,6.55),(30,YB-.95,6.55),.5,.26)
m.end(.012,seg=1)
m=B('tomyopma');m.box(CNC,60,40,.1,6,-3,HT+.42);m.end()
# chiroqlar
m=B('led')
for x in(-19,-13,-7,-1,5):
    for y in(11,5,-1):m.box(LED,1.0,.3,.02,x,y,HT-.9);m.box(GRY,1.1,.36,.06,x,y,HT-.86);[m.tube(DARK,(x+q*.4,y,HT-.85),(x+q*.4,y,HT+.3),.008,k=6) for q in(-1,1)]
m.end()
def area(p,sz,e,c,to):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size,l.size_y=sz;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);col.objects.link(o);o.location=p;o.rotation_euler=(V(to)-V(p)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
area((-4,3,8),(18,10),900,(1,.95,.87),(-4,3,0));area((6,-9,6.5),(6,4),1050,(1,.93,.84),(-2,0,1));area((-20,2,6),(3,10),500,(.78,.88,1),(-6,3,1))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bk=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground');bk.inputs[0].default_value=(.75,.83,1,1);bk.inputs[1].default_value=.28
if not any(x.type=='OUTPUT_WORLD' for x in w.node_tree.nodes):o=w.node_tree.nodes.new('ShaderNodeOutputWorld');w.node_tree.links.new(bk.outputs[0],o.inputs[0])
su=bpy.data.lights.new('q','SUN');su.energy=7;su.angle=.01;su.color=(1,.86,.66);so=bpy.data.objects.new('q',su);col.objects.link(so);so.rotation_euler=V((-.42,1,.50)).to_track_quat('Z','Y').to_euler()
# --- modul: karkas va ichki jihoz
root.matrix_world=MX.Translation((0,0,Z0))
m=B('taglik')
for x in(-4.3,-2.2,-.12):
    for y in(.1,1.47):m.box(WOOD,.3,.16,.09,x,y,.05)
m.end(.006)
m=B('ichki')
for x in(-L+.06,-.06):
    for y in(.06,D-.06):
        h=2.6-y*.127;m.box(FRK,.09,.09,h,x,y,h/2);sx=1 if x<-1 else -1;sy=1 if y<.5 else -1
        for z,sz in((.03,1),(h-.03,-1)):m.prism(FRK,[(x,z),(x+sx*.28,z),(x,z+sz*.28)],y-.006-sy*.0,y+.006)
for y in(.06,D-.06):m.box(FRK,.07,.07,2.58-y*.127,-2.42,y,1.29-y*.06);m.box(FRK,L,.09,.09,-L/2,y,2.6-y*.127)
for x in(-L+.06,-.06):o_=MX.Rotation(-math.atan(.127),3,'X');m.box(FRK,.09,D-.1,.09,x,D/2,2.6-D/2*.127,o_)
m.box(FRK,L,.04,.05,-L/2,D-.06,1.3)
for i in range(5):  # pol listlari
    for j in range(2):m.box(PLT,L/5-.012,D/2-.012,.012,-L+(i+.5)*L/5,(j+.5)*D/2,.012)
m.box(BLK,L-.02,D-.02,.01,-L/2,D/2,.002)
m.prism(BLK,[(-.52,.03),(0,.03),(0,1.1),(-.12,1.1),(-.52,.62)],.311,1.565);m.box(FRK,.06,D-.12,.06,-.06,D/2,1.13)
m.tube(RDB,(-L+.3,D-.17,2.02),(-1.2,D-.17,2.02),.055,k=24);m.tube(RDB,(-L+.3,D-.17,.42),(-1.2,D-.17,.42),.055,k=24);m.tube(RDB,(-L+.3,D-.17,2.02),(-L+.3,D-.17,.42),.055,k=24)
M=MX.Translation((-L+.36,.42,.0));m.lathe(RDB,[(.0001,.3),(.12,.33),(.2,.42),(.22,.55),(.22,.85),(.2,.98),(.12,1.07),(.0001,1.1)],M,36)
for t in(0,2.1,4.2):m.tube(RDB,(-L+.36+.15*math.cos(t),.42+.15*math.sin(t),.02),(-L+.36+.13*math.cos(t),.42+.13*math.sin(t),.42),.016)
m.end(.004,root)
def boiler(x):
    e=bpy.data.objects.new('qozon',None);col.objects.link(e);e.location=(x,.74,Z0+.02);m=B('qozon');q=.47;h=1.72
    m.lathe(BLK,[(.0001,0),(q-.01,0),(q-.01,.07),(.0001,.07)],MX(),64);m.lathe(RDB,[(q,.07),(q,h)],MX(),64);m.lathe(BLK,[(q+.004,h-.02),(q+.004,h+.01),(q*.75,h+.05),(.15,h+.08),(.0001,h+.08)],MX(),64);m.lathe(BLK,[(.13,h+.05),(.13,h+.36),(.115,h+.36),(.115,h+.05)],MX(),36);m.tube(STEEL,(.1,0,h+.25),(.2,0,h+.25),.012)
    for z,hh,w in((.88,.4,.5),(.3,.24,.44)):m.box(RDB,.16,w+.05,hh+.05,q-.03,0,z);m.box(BLK,.05,w,hh,q+.075,0,z);m.tube(BLK,(q+.11,-w/2+.07,z+.06),(q+.17,-w/2+.07,z-.08),.013);[m.box(BLK,.06,.05,.05,q+.06,w/2,z+a) for a in(-hh*.3,hh*.3)]
    for t in(-.35,.05):
        M=MX.Rotation(t,4,'Z')@MX.Translation((q,0,1.42))@MX.Rotation(math.pi/2,4,'Y');m.lathe(RDB,[(.045,-.02),(.045,.05),(.0001,.05)],M,20);m.lathe(BLK,[(.034,.05),(.034,.085),(.0001,.085)],M,20)
    M=MX.Rotation(-.95,4,'Z');m.add(WHT,[M@V((q+.004,y,z)) for z in(1.32,1.52) for y in(-.11,.11)],[(0,1,3,2)])
    for s_ in(-1,1):m.prism(BLK,[(s_*.33-.05,h+.03),(s_*.33+.05,h+.03),(s_*.33+.03,h+.16),(s_*.33-.03,h+.16)],-.012,.012)
    m.end(.008,e);return e
boiler(-3.02);fg=boiler(BX);EY=[V((s_*.33,0,1.86)) for s_ in(-1,1)]
# devor, tom, oyna: yopilish bosqichida ko'rinadi
OLD=[o for o in col.objects if o.name in('d','d.001','d.002','d.003','d.004','orqa','tom')]
# ko'prik kran: olti burchak teshikli balka
m=B('koprik')
for x in(BX-.5,BX+.5):
    ibeam(m,CRB,(x,YB-.9,7.2),(x,-16,7.2),.66,.26)
    for i in range(26):
        y=YB-2-i*1.05;hx=[(y+.21*math.cos(t*math.pi/3),7.2+.21*math.sin(t*math.pi/3)) for t in range(6)]
        for sg in(-1,1):m.add(HOL,[(x+sg*.0145,a,b) for a,b in hx],[tuple(range(6))])
m.box(CRB,1.7,.4,.4,BX,YB-.95,6.95)
m.end()
tl=bpy.data.objects.new('telejka',None);col.objects.link(tl);m=B('telejka');m.box(DARK,1.3,.8,.14,0,0,7.6);m.lathe(RED2,[(.0001,-.4),(.18,-.4),(.22,-.35),(.22,.3),(.18,.35),(.0001,.35)],MX.Translation((0,0,7.2))@MX.Rotation(math.pi/2,4,'Y'),32);m.end(.01,tl)
sl=[unit(.011) for _ in EY];ho=[unit(.009) for _ in range(4)]
# --- orqadagi tayyor modullar
def clone(M,skip=()):
    e=bpy.data.objects.new('nusxa',None);col.objects.link(e);e.matrix_world=M
    for o in list(col.objects):
        if o.parent==root and o.type=='MESH' and o.name.split('.')[0] not in('ichki',):q=o.copy();col.objects.link(q);q.parent=e
for p in((-9.6,7.4),(-15.6,7.4)):clone(MX.Translation((p[0],p[1],.27)))
# --- jihozlar
m=B('jihoz')
for dx in(0,):  # payvand apparati va ballonlar
    m.box(ORG,.45,.8,.6,-6.9,2.9,.45);m.box(DARK,.47,.6,.25,-6.9,2.9,.55)
    for y in():m.tube(TYR,(-7.15,y,.1),(-6.65,y,.1),.1)
    for q,mt in((0,GRN),(.32,GRY)):m.lathe(mt,[(.0001,0),(.13,0),(.13,1.25),(.1,1.38),(.04,1.44),(.04,1.55),(.0001,1.55)],MX.Translation((-7.6-q,3.4,.03)),28)
for i in range(7):m.box(STEEL,3,1.2,.012,2.6,6.8,.2+i*.02)
for x in(1.6,3.6):m.box(WOOD,.12,1.3,.16,x,6.8,.08)
for k in range(5):
    for j in range(5-k):m.tube(PRM if (j+k)%2 else STEEL,(-1.2,10.6+j*.17+k*.085,.35+k*.15),(4.6,10.6+j*.17+k*.085,.35+k*.15),.075,k=18)
for x in(-.4,3.8):m.box(COL,.12,1.4,.25,x,10.95,.13);m.box(COL,.1,.1,1.4,x,10.3,.7);m.box(COL,.1,.1,1.4,x,11.6,.7)
m.box(WOOD,2.6,.8,.06,-4.2,13.6,.92);[m.box(COL,.07,.07,.9,-4.2+a*1.2,13.6+b*.33,.45) for a in(-1,1) for b in(-1,1)];m.box(RED2,.6,.35,.35,-4.8,13.6,1.12);m.box(BLU2,.3,.25,.25,-3.7,13.5,1.07)
m.box(COL,2.4,.05,1.2,-4.2,14.8,1.9)
for i in range(9):m.box(STEEL,.05,.02,.35+.1*(i%3),-5.1+i*.22,14.76,1.95)
m.end(.006)
# simlar
cu=bpy.data.curves.new('sim','CURVE');cu.dimensions='3D';cu.bevel_depth=.014;sp=cu.splines.new('BEZIER');pt=[(-6.9,2.6,.3),(-6.3,1.6,.015),(-5.6,2.2,.015),(-5.1,1.3,.02),(-4.9,1.0,.5)];sp.bezier_points.add(len(pt)-1)
for b,p in zip(sp.bezier_points,pt):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
cu.materials.append(DARK);co=bpy.data.objects.new('sim',cu);col.objects.link(co)
# payvand chaqnashi
WP=V((-4.62,1.0,.62));wl=bpy.data.lights.new('p','POINT');wl.color=(.62,.78,1);wl.shadow_soft_size=.04;wo=bpy.data.objects.new('p',wl);col.objects.link(wo);wo.location=WP
def flash(i):
    if 36<=i<80:return 0
    q=random.Random(i*7+1);return 0 if (i//5)%4==3 else q.uniform(.35,1)
FRONT.hide_render=True
# yopilish: (obyekt, boshlanish, davomiylik, boshlang'ich siljish)
CX=[-L,-3.85,-2.96,-2.2,-1.48,-.575,0];SK=[]
for i,(a_,b_) in enumerate(list(zip(CX,CX[1:]))[::-1]):
    o,_,_=patch([(a_,0,0),(b_,0,0),(b_,0,2.64),(a_,0,2.64)],20);SK.append((o,1.95+i*.13,.5,V((-7.5,-.1,0))))
for o in OLD:
    if o in(FRONT,):continue
    SK.append((o,2.75,.55,V((-8,0,.3))) if o.name=='tom' else (o,1.95,.5,V((-8,.1,0))) if o.name=='orqa' else (o,2.3,.5,V((5,0,0))))
for o,a_,d_,v_ in SK:
    for i in range(-1,98):
        k=min(1,max(0,(i/24-a_)/d_));e=(1-k)**2.6;w_=min(1,(1-k)*3);o.location=(v_.x*e,v_.y*w_,v_.z*w_);o.keyframe_insert('location',frame=i);o.hide_render=k<=0;o.keyframe_insert('hide_render',frame=i)
sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=.45
gl.energy=0;obj.outputs[0].default_value=0
def state(t,fl):
    sc.frame_set(round(t*24));k=min(1,t/1.75);e=1-(1-k)**2.2;z=Z0+.02+2.75*(1-e);a=.03*(1-e)*math.sin(t*2)
    fg.matrix_world=MX.Translation((BX,.74,z))@MX.Rotation(a,4,'Y');tl.location=(BX,.74,0)
    u=min(1,max(0,(t-1.8)/.8));u=u*u*(3-2*u);h=V((BX,.74,z+2.75+1.75*u));hk.matrix_world=MX.Translation(h)@MX.Rotation(.5,4,'Z')@MX.Scale(.62,4);bpy.context.view_layer.update()
    for o,q in zip(sl,EY):span(o,fg.matrix_world@q if u<=0 else h+V((q.x*max(.25,1-u*3),0,-1.0)),h+V((0,0,-.12)))
    for i,o in enumerate(ho):d=hk.matrix_world.to_3x3()@V(((-.17 if i%2 else .17),(-.07 if i<2 else .08),0));span(o,h+d+V((0,0,.53)),V((h.x+d.x,h.y+d.y,7.2)))
    wl.energy=fl*260
r=sc.render;r.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=int(A[6]) if len(A)>6 else 24
r.resolution_x=1080;r.resolution_y=1920;r.resolution_percentage=int(A[5]) if len(A)>5 else 100;c.use_adaptive_sampling=True;c.adaptive_threshold=.06;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=3;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;r.use_persistent_data=True
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=E_('EXP','.3');r.image_settings.file_format='PNG'
def shot(t,g,f,border=None):
    state(t,g);r.use_border=bool(border)
    if border:r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=border
    r.use_crop_to_border=False;r.filepath=f;bpy.ops.render.render(write_still=True)
bpy.context.view_layer.update()
for p in(WP,V((-L,0,Z0)),V((-L,0,.0)),V((-L,0,Z0+2.6))):q=wcv(sc,cam,p);print('NUQTA',round(q.x*1080),round(1920-q.y*1920))
if MODE=='still':
    for x in A[7].split(','):shot(float(x),.8,f'{OUT}/s{x}.png',tuple(map(float,A[8].split(','))) if len(A)>8 else None)
else:
    for nm,v in(('base',0),('glow',1)):
        if not os.path.exists(f'{OUT}/{nm}.png'):shot(4,v,f'{OUT}/{nm}.png')
    import json;json.dump([flash(i) for i in range(96)],open(f'{OUT}/flash.json','w'))
    for i in range(0,81):
        f=f'{OUT}/{i:03d}.png'
        if not os.path.exists(f):shot(i/24,flash(i),f,(0,.87 if i<46 else 1,.27,.97))
