# Sex sahnasi: modul yig'ilishi. python zavod.py <papka> still|anim 0 1 [foiz] [namuna] [soniyalar] [chegara]
import os
for k,v in dict(HAZE='b7bcc2',HAZE_D='420',CAM_D='12.6',FPX='1840').items():os.environ.setdefault(k,v)
from umumiy import *
from bpy_extras.object_utils import world_to_camera_view as wcv
A=sys.argv;OUT=A[1];MODE=A[2];cd.dof.aperture_fstop=2.8;cam.location.z=1.55
Z0=.42  # modul stendda
# materiallar
n=N('pol');f=n.ramp(n.noise(.55,10,rough=.68),.32,.72);g=n.ramp(n.noise(3.2,8,rough=.7),.5,.75);n.p(Base_Color=n.mix(n.math('MULTIPLY',g,.5),n.mix(f,rgb('8a8c8c'),rgb('686b6d')),rgb('45474a')),Roughness=n.math('ADD',.2,n.math('MULTIPLY',f,.3)),Coat_Weight=.15).bump(n.noise(28,6),.08,.01);FLR=n.end()
n=N('sendvich');s=n('ShaderNodeSeparateXYZ',{0:n.tc.outputs['Object']});q=n.math('FRACT',n.math('MULTIPLY',n.math('ADD',s.outputs[0],s.outputs[1]),5));n.p(Base_Color=n.mix(n.ramp(n.noise(.4,8,rough=.7),.5,.8),rgb('cfd4d8'),rgb('a7abae')),Roughness=.5).bump(n.math('GREATER_THAN',q,.86),.35,.01);WAL=n.end()
COL=simple('ustun','4d6f8f',.45,.1,.1,.3,'3c4650');PRM=simple('grunt','6b7076',.55,.2,0,.4,'8a5a3c',5);YLN=simple('chiziq-pol','d9a514',.55,0,0,.7,'77756e',5);RED2=simple('qizil2','b0271c',.35,0,.4,.2);BLU2=simple('qozon','1f5f96',.35,.1,.5,.15);GRN=simple('ballon','2f6f4f',.4,0,.3,.3);ORG=simple('oranj','d9660f',.4,0,.3,.3);INS=simple('ichki','d5d8da',.5,0,0,.2);BRS=simple('jez','b98a3c',.3,.9)
n=N('kun');n.p(Base_Color=rgb('000000'),Emission_Color=rgb('dcebff'),Emission_Strength=3.2);DAY=n.end();n=N('led');n.p(Base_Color=rgb('000000'),Emission_Color=rgb('fff3e0'),Emission_Strength=9);LED=n.end()
# --- sex binosi (x bo'ylab, orqa devor y=15, chap devor x=-24)
YB,XL,HT=15,-24,8.6
m=B('pol');m.box(FLR,70,60,.2,-5,5,-.1);m.end()
m=B('devor');m.box(WAL,60,.2,5.2,6,YB+.1,2.6);m.box(WAL,60,.2,1.6,6,YB+.1,HT-.2);m.box(WAL,.2,60,5.2,XL-.1,-15,2.6);m.box(WAL,.2,60,1.6,XL-.1,-15,HT-.2)
m.box(DAY,60,.05,2.6,6,YB+.15,6.4);m.box(DAY,.05,60,2.6,XL-.15,-15,6.4)
for i in range(40):m.box(WHT,.07,.12,2.4,XL+i*1.5,YB+.05,6.4);m.box(WHT,.12,.07,2.4,XL-.05,YB-i*1.5,6.4)
for z in(5.2,6.4,7.6):m.box(WHT,60,.12,.07,6,YB+.05,z);m.box(WHT,.12,60,.07,XL-.05,-15,z)
m.box(BLU,60,.06,1.1,6,YB-.03,.55);m.box(BLU,.06,60,1.1,XL+.03,-15,.55)
m.end()
def ibeam(m,mat,a,b,h=.4,w=.26):  # tik yoki yotiq qo'shtavr
    a,b=V(a),V(b);d=(b-a);M=MX.Translation(a)@d.to_track_quat('X','Z').to_matrix().to_4x4();l=d.length
    for y0,y1,z0,z1 in((-w/2,w/2,h/2-.03,h/2),(-w/2,w/2,-h/2,-h/2+.03),(-.012,.012,-h/2,h/2)):
        c=[M@V((x,y,z)) for z in(z0,z1) for y in(y0,y1) for x in(0,l)];m.add(mat,c,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)])
m=B('karkas')
for i in range(8):
    x=XL+.3+i*6;ibeam(m,COL,(x,YB-.35,0),(x,YB-.35,HT));zt=HT-.1
    ibeam(m,COL,(x,YB-.3,zt),(x,-18,zt),.22,.2);ibeam(m,COL,(x,YB-.3,zt+1.3),(x,-18,zt+1.3),.22,.2)
    for k in range(13):y=YB-.4-k*2.5;m.tube(COL,(x,y,zt),(x,y-1.25,zt+1.3),.05,k=8);m.tube(COL,(x,y-1.25,zt+1.3),(x,y-2.5,zt),.05,k=8)
    m.box(YLN,.3,.32,1.2,x,YB-.36,.6);m.box(COL,.5,.5,.03,x,YB-.35,.015)
for i in range(5):y=YB-6-i*6;ibeam(m,COL,(XL+.35,y,0),(XL+.35,y,HT))
ibeam(m,YEL,(XL,YB-.8,6.75),(30,YB-.8,6.75),.45,.24)  # kran yo'li
for i in range(12):m.tube(GRY,(XL,YB-1.5-i*2.6,HT+1.35),(30,YB-1.5-i*2.6,HT+1.35),.05,k=8)
m.end(.004,seg=1)
m=B('tomyopma');m.box(WAL,60,40,.1,6,-3,HT+1.5);m.end()
# chiroqlar
m=B('led')
for x in(-19,-13,-7,-1,5):
    for y in(11,5,-1):m.box(GRY,2.4,.3,.08,x,y,HT-.42);m.box(LED,2.3,.22,.02,x,y,HT-.47);[m.tube(DARK,(x+q,y,HT-.4),(x+q,y,HT+.9),.008,k=6) for q in(-1,1)]
m.end()
def area(p,sz,e,c,to):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size,l.size_y=sz;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);col.objects.link(o);o.location=p;o.rotation_euler=(V(to)-V(p)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
area((-4,3,8),(18,10),900,(1,.95,.87),(-4,3,0));area((6,-9,6.5),(6,4),1050,(1,.93,.84),(-2,0,1));area((-20,2,6),(3,10),500,(.78,.88,1),(-6,3,1))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bk=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground');bk.inputs[0].default_value=(.75,.83,1,1);bk.inputs[1].default_value=.28
if not any(x.type=='OUTPUT_WORLD' for x in w.node_tree.nodes):o=w.node_tree.nodes.new('ShaderNodeOutputWorld');w.node_tree.links.new(bk.outputs[0],o.inputs[0])
# --- modul: karkas va ichki jihoz
root.matrix_world=MX.Translation((0,0,Z0))
m=B('stend')
for x in(-3.9,-2.2,-.5):
    for y in(.12,1.45):m.box(YEL,.12,.12,.2,x,y,.12);m.box(YEL,.36,.3,.03,x,y,.015);m.box(YEL,.3,.2,.03,x,y,.235)
m.end(.006)
m=B('ichki')
for x in(-L+.09,-L*.62,-L*.36,-.09):
    for y in(.13,D-.09):m.box(PRM,.08,.08,2.42 if y>1 else 2.55,x,y,1.23 if y>1 else 1.29)
for z in(.05,1.3,2.5):m.box(PRM,L-.1,.06,.08,-L/2,D-.09,z) if z<2.4 else m.box(PRM,L-.1,.06,.08,-L/2,D-.09,2.38)
for z in(.04,2.54):m.box(PRM,L-.1,.07,.08,-L/2,.13,z)
for x in(-L+.09,-.09):m.box(PRM,.07,D-.2,.07,x,D/2,2.42)
m.tube(PRM,(-L+.12,D-.1,.1),(-L*.62,D-.1,2.3),.02);m.box(GRY,L-.06,D-.06,.02,-L/2,D/2,.01);m.box(INS,L-.12,.03,2.34,-L/2,D-.035,1.19);m.box(INS,.03,D-.1,2.3,-.045,D/2,1.18);m.box(INS,.03,D-.1,2.3,-L+.07,D/2,1.18)
# qozonlar
for cx in(-3.35,-2.05):
    M=MX.Translation((cx,.32,.85))@MX.Rotation(-math.pi/2,4,'X');m.lathe(BLU2,[(.0001,0),(.40,0),(.43,.03),(.43,.95),(.40,.98),(.0001,.98)],M,48);m.lathe(DARK,[(.0001,-.05),(.3,-.05),(.33,-.02),(.33,.01)],M,40);m.lathe(STEEL,[(.436,.3),(.44,.3),(.44,.34),(.436,.34)],M,48);m.lathe(STEEL,[(.436,.7),(.44,.7),(.44,.74),(.436,.74)],M,48)
    m.box(RED2,.24,.2,.24,cx,.2,.85);m.lathe(DARK,[(.0001,-.14),(.09,-.14),(.09,-.02)],M@MX.Translation((.0,0,-.08)),24)
    for y in(.45,1.15):m.box(DARK,.6,.06,.42,cx,y,.23)
    m.tube(AL_:=STEEL,(cx,1.1,1.2),(cx,1.1,2.35),.1,k=24);m.tube(RED2,(cx-.18,.6,1.2),(cx-.18,.6,1.9),.04);m.tube(BLU2,(cx+.18,.6,1.2),(cx+.18,.6,1.72),.04)
    m.lathe(BRS,[(.0001,0),(.055,0),(.055,.1),(.0001,.1)],MX.Translation((cx-.18,.6,1.5)),16);m.box(RED2,.16,.02,.03,cx-.18,.54,1.56);m.lathe(WHT,[(.0001,0),(.05,0),(.05,.03),(.0001,.03)],MX.Translation((cx+.18,.56,1.5))@MX.Rotation(math.pi/2,4,'X'),20)
m.tube(RED2,(-3.9,.6,1.9),(-.9,.6,1.9),.05);m.tube(BLU2,(-3.7,.6,1.72),(-.9,.6,1.72),.05);m.tube(RED2,(-.9,.6,1.9),(-.9,.6,.5),.05);m.tube(BLU2,(-1.12,.6,1.72),(-1.12,.6,.5),.05)
for x in(-.9,-1.12):m.lathe(GRN,[(.0001,-.12),(.09,-.12),(.09,.12),(.0001,.12)],MX.Translation((x,.5,.75))@MX.Rotation(math.pi/2,4,'X'),24)
m.lathe(RED2,[(.0001,0),(.16,.05),(.19,.15),(.19,.5),(.16,.6),(.0001,.65)],MX.Translation((-.45,1.1,.2)),32);m.box(WHT,.42,.14,.6,-.42,1.42,1.6);m.box(DARK,.2,.01,.1,-.42,1.345,1.75)
m.end(.004,root)
# oldingi devor: alohida guruh
fg=bpy.data.objects.new('devor',None);col.objects.link(fg);FRONT.parent=fg
m=B('devor-orqa');m.box(INS,L-.02,.045,2.6,-L/2,.03,1.32);EY=[V((-3.3,-.03,2.72)),V((-1.1,-.03,2.72))]
for p in EY:m.box(YEL,.14,.09,.2,p.x,.02,2.63);m.lathe(STEEL,[(.0001,-.055),(.03,-.055),(.03,.055),(.0001,.055)],MX.Translation((p.x,.02,2.68))@MX.Rotation(math.pi/2,4,'X'),12)
m.end(.004,fg);EY=[V((p.x,.02,2.72)) for p in EY]
# ko'prik kran
m=B('koprik')
for x in(-2.75,-1.65):ibeam(m,YEL,(x,YB-.8,7.35),(x,-16,7.35),.62,.3)
m.box(YEL,1.9,.4,.4,-2.2,YB-.8,7.1);m.box(HAZ,.02,2.2,.2,-1.49,5,7.35)
m.end(.01)
tl=bpy.data.objects.new('telejka',None);col.objects.link(tl);m=B('telejka');m.box(DARK,1.5,.9,.16,0,0,7.72);m.lathe(YEL,[(.0001,-.45),(.2,-.45),(.24,-.4),(.24,.3),(.2,.35),(.0001,.35)],MX.Translation((0,0,7.3))@MX.Rotation(math.pi/2,4,'Y'),32);m.box(GRY,.3,.5,.35,.5,0,7.4);m.end(.01,tl)
hs=bpy.data.objects.new('hs',None);col.objects.link(hs)
sl=[unit(.011) for _ in EY];ho=[unit(.009) for _ in range(4)]
# --- orqadagi tayyor modullar
def clone(M,skip=()):
    e=bpy.data.objects.new('nusxa',None);col.objects.link(e);e.matrix_world=M
    for o in list(col.objects):
        if(o.parent==root or o==FRONT) and o.type=='MESH' and o.name.split('.')[0] not in('ichki',):q=o.copy();col.objects.link(q);q.parent=e
for p in((-9.6,7.4),(-15.6,7.4)):clone(MX.Translation((p[0],p[1],.27)))
# --- jihozlar
m=B('jihoz')
for dx in(0,):  # payvand apparati va ballonlar
    m.box(ORG,.45,.8,.6,-6.9,2.9,.45);m.box(DARK,.47,.6,.25,-6.9,2.9,.55)
    for y in(2.6,3.2):m.tube(TYR,(-7.15,y,.1),(-6.65,y,.1),.1)
    for q,mt in((0,GRN),(.32,GRY)):m.lathe(mt,[(.0001,0),(.13,0),(.13,1.25),(.1,1.38),(.04,1.44),(.04,1.55),(.0001,1.55)],MX.Translation((-7.6-q,3.4,.03)),28)
for i in range(7):m.box(STEEL,3,1.2,.012,2.6,6.8,.2+i*.02)
for x in(1.6,3.6):m.box(WOOD,.12,1.3,.16,x,6.8,.08)
for k in range(5):
    for j in range(5-k):m.tube(PRM if (j+k)%2 else STEEL,(-1.2,10.6+j*.17+k*.085,.35+k*.15),(4.6,10.6+j*.17+k*.085,.35+k*.15),.075,k=18)
for x in(-.4,3.8):m.box(COL,.12,1.4,.25,x,10.95,.13);m.box(COL,.1,.1,1.4,x,10.3,.7);m.box(COL,.1,.1,1.4,x,11.6,.7)
m.box(WOOD,2.6,.8,.06,-4.2,13.6,.92);[m.box(COL,.07,.07,.9,-4.2+a*1.2,13.6+b*.33,.45) for a in(-1,1) for b in(-1,1)];m.box(RED2,.6,.35,.35,-4.8,13.6,1.12);m.box(BLU2,.3,.25,.25,-3.7,13.5,1.07)
m.box(COL,2.4,.05,1.2,-4.2,14.8,1.9)
for i in range(9):m.box(STEEL,.05,.02,.35+.1*(i%3),-5.1+i*.22,14.76,1.95)
for x in(-6,1.6):m.box(YLN,.1,24,.006,x,2,.003)
for y in(-1.7,3.9):m.box(YLN,7.7,.1,.006,-2.2,y,.003)
m.end(.006)
# simlar
cu=bpy.data.curves.new('sim','CURVE');cu.dimensions='3D';cu.bevel_depth=.014;sp=cu.splines.new('BEZIER');pt=[(-6.9,2.6,.3),(-6.3,1.6,.015),(-5.6,2.2,.015),(-5.1,1.3,.02),(-4.9,1.0,.5)];sp.bezier_points.add(len(pt)-1)
for b,p in zip(sp.bezier_points,pt):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
cu.materials.append(DARK);co=bpy.data.objects.new('sim',cu);col.objects.link(co)
il=area((-2.2,.5,Z0+2.35),(3.6,.5),55,(1,.95,.87),(-2.2,.7,0))
# payvand chaqnashi
WP=V((-4.62,1.0,.62));wl=bpy.data.lights.new('p','POINT');wl.color=(.62,.78,1);wl.shadow_soft_size=.04;wo=bpy.data.objects.new('p',wl);col.objects.link(wo);wo.location=WP
def flash(i):
    q=random.Random(i*7+1);return 0 if (i//5)%4==3 else q.uniform(.35,1)
gl.energy=0;obj.outputs[0].default_value=0
def state(t,fl):
    k=min(1,t/2.2);e=k*k*(3-2*k)*.35+(1-(1-k)**2.4)*.65;p=min(1,max(0,(t-2.1)/.55));p=p*p*(3-2*p);z=Z0+.02+2.35*(1-e);y=-.62*(1-p);a=.02*(1-p)*math.sin(t*2)
    z-=.02*p;fg.matrix_world=MX.Translation((-L/2,y,z))@MX.Rotation(a,4,'Z')@MX.Translation((L/2,0,0));tl.location=(-2.2,y+.02,0)
    h=V((-2.2,y+.02,z+3.75));hk.matrix_world=MX.Translation(h)@MX.Rotation(.5,4,'Z')@MX.Scale(.62,4);bpy.context.view_layer.update()
    for o,q in zip(sl,EY):span(o,fg.matrix_world@q,h+V((0,0,-.12)))
    for i,o in enumerate(ho):d=hk.matrix_world.to_3x3()@V(((-.17 if i%2 else .17),(-.07 if i<2 else .08),0));span(o,h+d+V((0,0,.53)),V((h.x+d.x,h.y+d.y,7.25)))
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
    for i in range(0,65):
        f=f'{OUT}/{i:03d}.png'
        if not os.path.exists(f):shot(i/24,flash(i),f,(0,.87,.27,.97))
