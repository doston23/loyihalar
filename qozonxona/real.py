# Realistik kran sahnasi (Blender/Cycles). python real.py <papka> still|anim [qism qismlar] [foiz] [namuna]
import bpy,sys,math,random,os
import numpy as np
from mathutils import Vector as V,Matrix as MX
A=sys.argv;OUT=A[1];MODE=A[2];HERE=os.path.dirname(os.path.abspath(__file__))
random.seed(5);R=random.uniform
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;col=sc.collection
def rgb(h):
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c]+[1]
HAZE=rgb('a9bbd3')
class N:  # material yordamchisi
    def __init__(s,name):
        s.m=bpy.data.materials.new(name);s.m.use_nodes=True;s.t=s.m.node_tree;s.t.nodes.clear()
        s.b=s('ShaderNodeBsdfPrincipled');s.tc=s('ShaderNodeTexCoord')
    def __call__(s,k,ins={},**a):
        n=s.t.nodes.new(k)
        for q,v in a.items():setattr(n,q,v)
        for q,v in ins.items():s.set(n,q,v)
        return n
    def set(s,n,q,v):
        if isinstance(v,bpy.types.NodeSocket):s.t.links.new(v,n.inputs[q])
        else:n.inputs[q].default_value=v
    def math(s,op,a,b=0,c=0):return s('ShaderNodeMath',{0:a,1:b,2:c},operation=op).outputs[0]
    def noise(s,sc,det=6,vec=None,rough=.55):return s('ShaderNodeTexNoise',{'Vector':vec or s.tc.outputs['Object'],'Scale':sc,'Detail':det,'Roughness':rough}).outputs[0]
    def ramp(s,f,a,b):return s('ShaderNodeMapRange',{'Value':f,'From Min':a,'From Max':b}).outputs[0]
    def mix(s,f,a,b):
        n=s('ShaderNodeMix',data_type='RGBA');s.set(n,0,f);s.set(n,6,a);s.set(n,7,b);return n.outputs[2]
    def p(s,**k):
        for q,v in k.items():s.set(s.b,q.replace('_',' '),v)
        return s
    def bump(s,h,st=.3,d=.02):s.set(s.b,'Normal',s('ShaderNodeBump',{'Height':h,'Strength':st,'Distance':d}).outputs[0]);return s
    def end(s):
        d=s('ShaderNodeCameraData').outputs['View Distance'];f=s.math('SUBTRACT',1,s.math('EXPONENT',s.math('MULTIPLY',s.math('MAXIMUM',s.math('SUBTRACT',d,18),0),-1/260)))
        e=s('ShaderNodeEmission',{'Color':HAZE,'Strength':.42});x=s('ShaderNodeMixShader');s.set(x,0,f);s.set(x,1,s.b.outputs[0]);s.set(x,2,e.outputs[0])
        o=s('ShaderNodeOutputMaterial');s.set(o,'Surface',x.outputs[0]);return s.m
def simple(name,c,r=.5,met=0,coat=0,dirt=0,dc='3a342e',ns=3,bs=0,bsc=40):
    n=N(name);base=rgb(c)
    if dirt:
        f=n.math('MULTIPLY',n.ramp(n.noise(ns,9,rough=.68),.46,.74),dirt);n.p(Base_Color=n.mix(f,base,rgb(dc)),Roughness=n.math('ADD',r,n.math('MULTIPLY',f,.4)))
    else:n.p(Base_Color=base,Roughness=r)
    n.p(Metallic=met,Coat_Weight=coat,Coat_Roughness=.08)
    if bs:n.bump(n.noise(bsc,5),bs,.01)
    return n.end()
YEL=simple('sariq','dc9400',.34,0,.6,.36,'4b3c28',2.2,.04,60);DARK=simple('qora','15171a',.5,.1,0,.6,'4a4642',3,.1);TYR=simple('shina','121212',.85,0,0,.8,'6d6a66',5,.3,60)
STEEL=simple('polat','8b9096',.38,.9,0,.4);CHR=simple('xrom','e6e8ea',.08,1);RIM=simple('disk','b9bcc0',.42,.5,0,.6,'4a443c',6);GRY=simple('kulrang','5c6167',.5,.2,0,.5);ROPE=simple('arqon','3a3c40',.45,.8,0,0,bs=.4,bsc=90)
FRM=simple('rama','aeb4ba',.45,.3,0,.45,'5b5148',4);ROOF=simple('tom','39424e',.38,.35,.1,.3,'59606a',4);WHT=simple('oq','e4e6e6',.45,0,.2,.3,'8a8378',4);WOOD=simple('yogoch','8a6a48',.8,0,0,.6,'4a3828',5,.4,30);RED=simple('qizil','b3150c',.2,0,.6)
GLS=simple('oyna','0b1218',.03,0,1);LMP=simple('chiroq','f2efe4',.08,.3,1)
n=N('chiziq');s=n('ShaderNodeSeparateXYZ',{0:n.tc.outputs['Object']});f=n.math('GREATER_THAN',n.math('FRACT',n.math('MULTIPLY',n.math('ADD',n.math('ADD',s.outputs[0],s.outputs[1]),s.outputs[2]),4.2)),.5);HAZ=n.p(Base_Color=n.mix(f,rgb('e79a0c'),rgb('121212')),Roughness=.4).end()
def snowmat(name,dirtattr=False):
    n=N(name);c=n.mix(n.noise(.6,4),rgb('eef2f8'),rgb('dfe7f1'))
    if dirtattr:
        at=n('ShaderNodeAttribute',attribute_name='loy').outputs['Fac'];c=n.mix(n.math('MULTIPLY',at,n.ramp(n.noise(2.6,8,rough=.7),.32,.66)),c,rgb('837a70'))
    h=n.math('ADD',n.math('MULTIPLY',n.noise(5,8,rough=.65),1),n.math('MULTIPLY',n.noise(55,4),.22));n.bump(h,.55,.07)
    return n.p(Base_Color=c,Roughness=.72,Subsurface_Weight=.0 if dirtattr else .15,Subsurface_Scale=.05,Specular_IOR_Level=.35).end()
SNOW=snowmat('qor');GND=snowmat('yer',True)
n=N('beton');c=n.mix(n.ramp(n.noise(1.4,10,rough=.7),.35,.7),rgb('8f918f'),rgb('5f6264'));c=n.mix(n.ramp(n.noise(.9,8,rough=.7),.55,.66),c,rgb('e6ebf2'));CON=n.p(Base_Color=c,Roughness=.8).bump(n.noise(35,8),.35,.01).end()
def brick(name,c1,c2,mor):
    n=N(name);s=n('ShaderNodeSeparateXYZ',{0:n.tc.outputs['Object']});v=n('ShaderNodeCombineXYZ',{0:n.math('ADD',s.outputs[0],s.outputs[1]),1:s.outputs[2]}).outputs[0]
    b=n('ShaderNodeTexBrick',{'Vector':v,'Color1':rgb(c1),'Color2':rgb(c2),'Mortar':rgb(mor),'Scale':1,'Mortar Size':.008,'Brick Width':.26,'Row Height':.085,'Bias':-.1})
    c=n.mix(n.math('MULTIPLY',n.ramp(n.noise(.35,8,rough=.7),.45,.75),.45),b.outputs[0],rgb('7c6c58'));return n.p(Base_Color=c,Roughness=.88).bump(b.outputs[1],-.4,.01).end()
BRK=brick('gisht','c9ab80','b8966a','9f9484')
def panel(name,c):
    n=N(name);f=n.ramp(n.noise(.18,9,n('ShaderNodeMapping',{0:n.tc.outputs['Object'],3:(1,1,.35)}).outputs[0],.7),.4,.72);return n.p(Base_Color=n.mix(f,rgb(c),rgb('8b8d8e')),Roughness=.9).bump(n.noise(8,6),.2,.02).end()
PAN=panel('panel','c4c4bf');PAN2=panel('panel2','b7a48c');BLU=panel('kok','6e87a3');PLA=panel('suvoq','ddd6c8')
def lit(name,c,st):
    n=N(name);g=n.noise(1.1,2);n.p(Base_Color=rgb('20140a'),Roughness=.05,Coat_Weight=1,Emission_Color=n.mix(n.ramp(g,.3,.7),rgb(c),rgb('ffc868')),Emission_Strength=st);return n.end()
LIT=lit('chiroqli','ff9a28',.9)
# --- shakl yig'uvchi
class B:
    def __init__(s,name,mtx=None):s.n=name;s.v=[];s.f=[];s.m=[];s.mats=[];s.M=mtx or MX()
    def add(s,mat,vs,fs):
        if mat not in s.mats:s.mats.append(mat)
        i=s.mats.index(mat);o=len(s.v);s.v+=[tuple(p) for p in vs];s.f+=[[o+k for k in q] for q in fs];s.m+=[i]*len(fs)
    def box(s,mat,w,d,h,x,y,z,rot=None):
        c=[V((a*w/2,b*d/2,e*h/2)) for e in(-1,1) for b in(-1,1) for a in(-1,1)]
        if rot:c=[rot@p for p in c]
        s.add(mat,[p+V((x,y,z)) for p in c],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)])
    def prism(s,mat,pts,y0,y1,M=None):  # pts: xz, soat miliga qarshi
        k=len(pts);vs=[V((x,y0,z)) for x,z in pts]+[V((x,y1,z)) for x,z in pts]
        if M:vs=[M@p for p in vs]
        s.add(mat,vs,[list(range(k)),list(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)])
    def lathe(s,mat,pr,M,k=40):  # pr: (radius, balandlik), o'q = M ning z
        vs=[M@V((r*math.cos(a*2*math.pi/k),r*math.sin(a*2*math.pi/k),h)) for r,h in pr for a in range(k)]
        fs=[(i*k+a,i*k+(a+1)%k,(i+1)*k+(a+1)%k,(i+1)*k+a) for i in range(len(pr)-1) for a in range(k)];s.add(mat,vs,fs)
    def tube(s,mat,a,b,r,r2=None,k=16):
        a,b=V(a),V(b);d=b-a;s.lathe(mat,[(1e-4,0),(r,0),(r2 or r,d.length),(1e-4,d.length)],MX.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4(),k)
    def pipe(s,mat,pts,r,k=10):
        for a,b in zip(pts,pts[1:]):s.tube(mat,a,b,r,k=k)
    def loft(s,mat,sec,a,b):  # sec: (y,z) kesim, x bo'ylab
        k=len(sec);s.add(mat,[(a,y,z) for y,z in sec]+[(b,y,z) for y,z in sec],[list(range(k-1,-1,-1)),list(range(k,2*k))]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)])
    def end(s,bev=0,par=None,ang=35,seg=2):
        me=bpy.data.meshes.new(s.n);me.from_pydata(s.v,[],s.f)
        for m in s.mats:me.materials.append(m)
        me.polygons.foreach_set('material_index',s.m);me.polygons.foreach_set('use_smooth',[True]*len(s.f));me.update()
        import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
        me.set_sharp_from_angle(angle=math.radians(ang));o=bpy.data.objects.new(s.n,me);col.objects.link(o);o.matrix_world=s.M
        if bev:
            q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=seg;q.limit_method='ANGLE';q.angle_limit=math.radians(ang);q.harden_normals=True;q.use_clamp_overlap=True
        if par:o.parent=par
        return o
# --- kamera
n0=V((6.15,-7.5,0)).normalized();CEN=V((-2.2,.79,0));DIST=16.4;CAM=CEN+n0*DIST;CAM.z=1.4;FWD=-n0;RT=V((-n0.y,n0.x,0))
def P(r,d,z=0):return V((CAM.x,CAM.y,0))+RT*r+FWD*d+V((0,0,z))
def at(r,d,a=0):return MX.Translation(P(r,d))@MX.Rotation(math.atan2(RT.y,RT.x)+a,4,'Z')  # x=o'ng, y=ichkari
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);col.objects.link(cam);sc.camera=cam;cam.location=CAM;cam.rotation_euler=FWD.to_track_quat('-Z','Y').to_euler()
cd.sensor_fit='HORIZONTAL';cd.sensor_width=36;cd.lens=36*2060/1080;cd.shift_y=.19;cd.shift_x=.045;cd.clip_end=2000;cd.dof.use_dof=True;cd.dof.focus_distance=DIST-1.2;cd.dof.aperture_fstop=3.2
# --- modul
PAD=.24;L=4.42;D=1.57
root=bpy.data.objects.new('modul',None);col.objects.link(root)
img=bpy.data.images.load(HERE+'/modul.jpg')
n=N('foto');tx=n('ShaderNodeTexImage',{0:n('ShaderNodeUVMap').outputs[0]},image=img,extension='EXTEND');c=n('ShaderNodeHueSaturation',{'Saturation':.75,'Value':2.0,'Color':tx.outputs[0]}).outputs[0]
bw=n('ShaderNodeRGBToBW',{0:tx.outputs[0]}).outputs[0]
at_=n('ShaderNodeAttribute',attribute_name='oyna').outputs['Fac'];obj=n('ShaderNodeValue');obj.name='GLOW'
n.p(Base_Color=c,Roughness=n.math('SUBTRACT',.42,n.math('MULTIPLY',at_,.34)),Metallic=.15,Coat_Weight=n.math('ADD',.12,at_)).bump(bw,.35,.02)
s=n('ShaderNodeSeparateXYZ',{0:n.tc.outputs['Object']});gc=n.mix(n.ramp(s.outputs[2],1.25,2.1),rgb('ff8a14'),rgb('ffc04a'))
n.p(Emission_Color=gc,Emission_Strength=n.math('MULTIPLY',n.math('MULTIPLY',at_,obj.outputs[0]),n.math('ADD',.55,n.math('MULTIPLY',bw,3))));FOTO=n.end()
def px(p):
    X=1.319+.765*p[0]+.644*p[1];Z=7.7-.644*p[0]+.765*p[1];return 660+1985*X/Z,1200-1985*(p[2]-1.505)/Z
def patch(q,k=46):  # to'rtburchak -> rasm proyeksiyasi
    q=[V(p) for p in q];vs=[];uv=[];gl=[];fs=[]
    for j in range(k+1):
        for i in range(k+1):
            u,w=i/k,j/k;p=(q[0]*(1-u)+q[1]*u)*(1-w)+(q[3]*(1-u)+q[2]*u)*w;vs.append(p);x,y=px(p);uv.append(((x-260)/1030,1-(y-860)/760))
    fs=[(j*(k+1)+i,j*(k+1)+i+1,(j+1)*(k+1)+i+1,(j+1)*(k+1)+i) for j in range(k) for i in range(k)]
    me=bpy.data.meshes.new('d');me.from_pydata(vs,[],fs);me.materials.append(FOTO);l=me.uv_layers.new();
    for lp in me.loops:l.data[lp.index].uv=uv[lp.vertex_index]
    a=me.attributes.new('oyna','FLOAT','POINT');o=bpy.data.objects.new('d',me);col.objects.link(o);o.parent=root;return o,vs,a
patch([(-L,0,0),(0,0,0),(0,0,2.64),(-L,0,2.64)])
patch([(0,0,1.1),(0,D,1.1),(0,D,2.44),(0,0,2.64)]);patch([(0,0,0),(0,.31,0),(0,.31,1.1),(0,0,1.1)],6)
def unpx(x,y,off=0):  # x=off tekisligida nuqta
    k=(x-660)/1985;yy=(k*(7.7-.644*off)-1.319-.765*off)/(.644-.765*k);Z=7.7-.644*off+.765*yy;return(off,yy,1.505-(y-1200)*Z/1985)
for q in([(1041,1250),(1081,1251),(1081,1061),(1041,1059)],[(1096,1261),(1144,1262),(1144,1060),(1096,1057)]):
    o,vs,a=patch([V(unpx(*p,off=0))+V((.004,0,0)) for p in q],12);a.data.foreach_set('value',[1.0]*len(vs))
e,a,b=.43,.311,1.565;patch([(0,a,1.1),(e,a,.57),(e,b,.555),(0,b,1.095)]);patch([(e,a,.06),(e,b,.06),(e,b,.555),(e,a,.57)]);patch([(0,a,.06),(e,a,.06),(e,a,.57),(0,a,1.1)])
m=B('korpus');m.box(ROOF,L-.06,.03,2.36,-L/2,D,1.2);m.box(ROOF,.03,D-.04,2.36,-L+.03,D/2,1.2);m.box(DARK,e,1.24,.04,e/2,(a+b)/2,.045)
m.box(FRM,L,D,.05,-L/2,D/2,-.03)
for i in range(7):m.box(FRM,.08,D-.1,.1,-L+.2+i*.67,D/2,-.1)
for y in(.05,D-.05):m.box(FRM,L,.1,.13,-L/2,y,-.11)
for x in(-L+.05,-.05):m.box(FRM,.1,D-.21,.12,x,D/2,-.11)
for x in(-3.4,-1.0):
    for y in(.12,D-.12):m.lathe(FRM,[(.0001,0),(.13,0),(.13,.015),(.08,.02),(.08,.07),(.0001,.07)],MX.Translation((x,y,-.245)),24)
m.end(.006,root)
w=L+.24;k=26;sec=[]
for i in range(k):
    q=w/k;x=-L-.12+i*q;sec+=[(x,.03),(x+q*.12,.068),(x+q*.52,.068),(x+q*.64,.03)]
sec+=[(-L-.12+w,.03),(-L-.12+w,.024)];sec+=[(x,z-.006) for x,z in sec[-3::-1]]
tilt=MX.Translation((0,0,2.645))@MX.Rotation(-math.atan(.2/D),4,'X');m=B('tom')
half=len(sec)//2;top=[(x,z) for x,z in sec[:4*k+1]];vs=[tilt@V((x,y,z)) for y in(-.12,D+.12) for x,z in top];K=len(top);m.add(ROOF,vs,[(i,i+1,i+1+K,i+K) for i in range(K-1)])
o=m.end(0,root,ang=20);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.006
m=B('qor-tom');rn=[(x,z+.004+R(.0,.012)) for x,z in top]
eyes=[]
m=B('ilgak')
for x in(-3.3,-1.15):
    for y in(.25,1.3):
        z=2.645-y*.127+.05;eyes.append(V((x,y,z+.13)));m.box(STEEL,.22,.08,.02,x,y,z+.0);c=[V((x+.075*math.cos(t),y,z+.07+.085*math.sin(t))) for t in np.linspace(-.6,math.pi+.6,16)];m.pipe(STEEL,c,.017,10)
        # skoba
        m.pipe(CHR,[V((x,y+.05*math.cos(t),z+.17+.06*math.sin(t))) for t in np.linspace(0,2*math.pi,14)],.013,8)
m.end(0,root)
gl=bpy.data.lights.new('g','POINT');gl.color=(1,.55,.22);gl.shadow_soft_size=.3;glo=bpy.data.objects.new('g',gl);col.objects.link(glo);glo.parent=root;gl.specular_factor=0;glo.visible_glossy=False;glo.location=(.55,.85,1.75)
# --- ilgak bloki
hk=bpy.data.objects.new('hk',None);col.objects.link(hk);m=B('blok')
pr=[(.2*math.cos(t),.86+.2*math.sin(t)) for t in np.linspace(0,math.pi,12)]+[(-.25,.55),(-.17,.3),(.17,.3),(.25,.55)]
for y in(-.17,-.03,.11):m.prism(YEL if y!=-.03 else DARK,pr,y,y+.06)
for y in(-.215,.175):m.prism(HAZ,[(.17,.4),(.21,.56),(.17,.74),(-.17,.74),(-.21,.56),(-.17,.4)],y,y+.04)
for y in(-.1,.05):m.lathe(STEEL,[(.05,-.03),(.21,-.03),(.18,0),(.21,.03),(.05,.03)],MX.Translation((0,y+.03,.86))@MX.Rotation(math.pi/2,4,'X'),36)
m.lathe(DARK,[(.0001,-.24),(.05,-.24),(.05,.24),(.0001,.24)],MX.Translation((0,0,.86))@MX.Rotation(math.pi/2,4,'X'),6)
m.box(DARK,.26,.3,.1,0,0,.27);m.lathe(STEEL,[(.0001,.24),(.075,.24),(.075,.17),(.045,.15),(.045,.02),(.0001,.02)],MX(),20)
hp=[V((0,0,.05))]+[V((.115*math.cos(t),0,-.09+.115*math.sin(t))) for t in np.linspace(math.pi/2,-math.pi*1.05,26)]
hc=bpy.data.curves.new('h','CURVE');hc.dimensions='3D';hc.bevel_depth=1;hc.bevel_resolution=6;hc.use_fill_caps=True;sp=hc.splines.new('POLY');sp.points.add(len(hp)-1)
for i,p in enumerate(hp):sp.points[i].co=(*p,1);sp.points[i].radius=.036+.018*math.sin(min(1,i/len(hp))*math.pi)-.02*max(0,(i-20)/7)
sp.use_smooth=True;hc.materials.append(DARK);ho_=bpy.data.objects.new('h',hc);col.objects.link(ho_);ho_.parent=hk
m.end(.008,hk)
def unit(r):
    m=B('tros');m.tube(ROPE,(0,0,0),(0,0,1),r,k=10);return m.end()
sl=[unit(.014) for _ in eyes];ho=[unit(.011) for _ in range(4)]
def span(o,a,b):
    d=b-a;o.matrix_world=MX.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@MX.Diagonal((1,1,d.length,1))
# --- avtokran: shassi (x=-oldinga)
CM=at(4.6,29,.62);m=B('shassi',CM);g=B('shassi-mayda',CM)
m.box(DARK,11.2,.9,.42,.3,0,1.08);m.box(YEL,8,2.6,.1,1.7,0,1.47)
for y in(-1,1):
    m.box(YEL,1.3,.5,.55,.2,y*1.03,1.12);m.box(DARK,.9,.45,.5,3.95,y*1.05,1.1)
    for x in(-3.6,-2,1.75,3.1):pass
# kabina: yumaloq burchakli korpus, qora bamper, oyna atrofida qora hoshiya
def rnd(p,rr,k=5):  # burchaklarni yumaloqlash (xz)
    o=[]
    for i,q in enumerate(p):
        q=V(q);a=V(p[i-1])-q;b=V(p[(i+1)%len(p)])-q;d=min(rr,a.length*.45,b.length*.45);u=q+a.normalized()*d;w=q+b.normalized()*d;o+=[tuple(u*(1-t)**2+q*2*t*(1-t)+w*t*t) for t in[h/k for h in range(k+1)]]
    return o
body=rnd([(-5.9,1.02),(-3.35,1.02),(-3.35,2.9),(-3.5,3.02),(-5.25,3.02),(-5.6,2.84),(-5.95,1.8)],.16)
hb=B('kabina',CM);hb.prism(YEL,body,-1.27,1.27);hb.end(.13,seg=5,ang=50)
hb=B('bamper',CM);hb.prism(DARK,rnd([(-6.06,.5),(-5.35,.5),(-5.35,1.06),(-6.06,1.06)],.1),-1.3,1.3);hb.prism(DARK,rnd([(-4.0,.55),(-3.35,.55),(-3.35,1.06),(-4.0,1.06)],.06),-1.27,1.27)
hb.prism(DARK,rnd([(-5.42,3.0),(-5.36,3.06),(-5.86,2.86),(-5.9,2.78)],.02),-1.05,1.05);hb.end(.07,seg=4,ang=50)
nf=V((-1.04,0,.35)).normalized();
def fr(z):return -5.95+(z-1.8)*.35/1.04  # old oyna qiyaligi
g.prism(DARK,[(fr(1.78)-.006,1.78),(fr(2.78)-.006,2.78),(fr(2.78)+.05,2.78),(fr(1.78)+.05,1.78)],-1.13,1.13);g.prism(GLS,[(fr(1.86)-.014,1.86),(fr(2.72)-.014,2.72),(fr(2.72)+.05,2.72),(fr(1.86)+.05,1.86)],-1.07,1.07)
for y in(-.55,.35):g.pipe(DARK,[V((fr(1.84)-.03,y,1.84)),V((fr(2.4)-.03,y+.42,2.4))],.011);g.pipe(DARK,[V((fr(1.95)-.03,y+.02,1.95)),V((fr(2.62)-.03,y+.5,2.62))],.008)
for y in(-1,1):
    Y1=y*1.274;pn=lambda mat,p,q,rr=.06:g.prism(mat,rnd(p,rr),min(Y1,Y1+y*q),max(Y1,Y1+y*q))
    pn(DARK,[(-5.66,1.8),(-4.52,1.74),(-4.52,2.8),(-5.36,2.8)],.004,.09);pn(GLS,[(-5.58,1.87),(-4.59,1.81),(-4.59,2.73),(-5.32,2.73)],.009,.08)
    pn(DARK,[(-4.36,1.8),(-3.6,1.8),(-3.6,2.8),(-4.36,2.8)],.004,.09);pn(GLS,[(-4.29,1.87),(-3.67,1.87),(-3.67,2.73),(-4.29,2.73)],.009,.08)
    for a_,b_ in(((-4.45,1.1),(-4.45,2.86)),((-4.45,2.86),(-5.36,2.86)),((-5.36,2.86),(-5.74,1.8)),((-5.74,1.8),(-5.74,1.1))):g.tube(DARK,(a_[0],Y1,a_[1]),(b_[0],Y1,b_[1]),.009,k=6)
    pn(DARK,[(-4.78,1.56),(-4.54,1.56),(-4.54,1.63),(-4.78,1.63)],.035,.02);g.tube(DARK,(-4.4,Y1+y*.05,1.3),(-4.4,Y1+y*.05,2.5),.016)
    for z in(.62,.86):g.box(GRY,.55,.16,.03,-5.62,y*1.33,z)
    g.pipe(DARK,[V((-5.6,y*1.2,2.86)),V((-6.0,y*1.36,2.88)),V((-6.05,y*1.4,2.7))],.02);g.prism(DARK,rnd([(-6.11,2.12),(-5.99,2.12),(-5.99,2.72),(-6.11,2.72)],.04),min(y*1.3,y*1.54),max(y*1.3,y*1.54))
    g.box(GRY,.02,.5,.2,-6.055,y*.92,.82);g.lathe(LMP,[(.0001,.05),(.05,.045),(.085,.0)],MX.Translation((-6.06,y*.8,.82))@MX.Rotation(-math.pi/2,4,'Y'),24);g.lathe(LMP,[(.0001,.05),(.05,.045),(.085,.0)],MX.Translation((-6.06,y*1.01,.82))@MX.Rotation(-math.pi/2,4,'Y'),24)
    g.box(simple('burilish','e8720c',.15,0,1),.03,.07,.17,-6.06,y*1.13,.82)
    g.box(simple('marker','f08a10',.15,0,1),.12,.02,.05,-3.75,Y1+y*.01,1.25)
g.prism(DARK,rnd([(-5.96,1.16),(-5.9,1.16),(-5.93,1.66),(-5.99,1.66)],.02),-.95,.95)
g.box(CHR,.012,.5,.07,-5.985,0,1.56);g.box(WHT,.012,.52,.12,-6.07,0,.66)
g.box(DARK,1.0,1.7,.22,-4.1,0,3.1);m.box(DARK,1.3,2.3,1.0,-2.45,0,1.95)
for i in range(11):g.box(GRY,1.1,.02,.03,-2.45,-1.16,1.55+i*.08);g.box(GRY,1.1,.02,.03,-2.45,1.16,1.55+i*.08)
for i in range(6):g.box(GRY,.03,1.8,.018,-5.985+i*-.002,0,1.21+i*.055)
g.lathe(simple('mayoq','ff7a10',.15,0,1),[(.0001,0),(.08,0),(.075,.14),(.0001,.17)],MX.Translation((-3.8,.95,3.0)),20)
for x in(-4.6,-2.6,1.7,3.25):
    m.tube(DARK,(x,-1,.62),(x,1,.62),.09)
    for y in(-1,1):
        M=MX.Translation((x,y*1.08,.6))@MX.Rotation(math.pi/2*-y,4,'X')
        g.lathe(TYR,[(.34,-.2),(.5,-.21),(.565,-.17),(.6,-.12),(.6,.12),(.565,.17),(.5,.21),(.34,.2)],M,64)
        g.lathe(RIM,[(.345,.2),(.335,.2),(.3,.1),(.27,.04),(.17,.06),(.15,.17),(.1,.2),(.0001,.2)],M,40)
        for i in range(10):t=i*.6283;g.lathe(STEEL,[(.0001,.095),(.018,.095),(.018,.06)],M@MX.Translation((.225*math.cos(t),.225*math.sin(t),0)),6)
        for i in range(44):
            t=i*2*math.pi/44
            for q in(-1,1):g.box(TYR,.035,.1,.022,0,0,0,None) if 0 else g.add(TYR,[M@(MX.Rotation(t+q*.03,4,'Z')@V((.6+c*.016,a*.018,q*.07+b*.05))) for c in(0,1) for b in(-1,1) for a in(-1,1)],[(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)])
        M2=[(x+.72*math.cos(t),.6+.72*math.sin(t)) for t in np.linspace(.25,math.pi-.25,14)];m.prism(DARK,M2+[(p*1.0+(x-p)*.04,z-.03) for p,z in M2[::-1]],y*1.08-.23,y*1.08+.23)
for x in(-1.35,4.75):  # tayanchlar
    m.box(YEL,.42,2.6,.4,x,0,1.0)
    for y in(-1,1):
        m.box(YEL,.3,1.4,.28,x,y*1.9,1.0);m.box(HAZ,.32,.12,.36,x,y*2.6,1.0);m.tube(YEL,(x,y*2.55,1.3),(x,y*2.55,.62),.11);g.tube(CHR,(x,y*2.55,.66),(x,y*2.55,.2),.07);g.lathe(STEEL,[(.0001,.2),(.12,.2),(.26,.14),(.26,.11),(.0001,.11)],MX.Translation((x,y*2.55,0)),28);m.box(WOOD,.85,.85,.1,x,y*2.55,.06)
for x in(-.6,.6):
    for z in(.55,.85):g.tube(STEEL,(-.2+x*.3-.2,-1.32,z),(.2+x*.3+.2,-1.32,z),.015)
for a_,b_ in(((-2.9,-1.2,1.5),(-2.9,-1.2,2.3)),((5.5,-1.2,1.5),(5.5,-1.2,2.3)),((-2.9,-1.2,2.3),(-.8,-1.2,2.3)),((-.8,-1.2,2.3),(-.8,-1.2,1.5)),((-2.9,-1.2,1.9),(-.8,-1.2,1.9))):g.tube(YEL,a_,b_,.017)
for y in(-1,1):g.box(RED,.05,.3,.12,5.93,y,.95)
m.end(.03);g.end(.006)
# yuqori qism: +x strela tomonga
SW=CM@V((1.2,0,0));TIP=V((-2.22,.79,21));az=math.atan2(TIP.y-SW.y,TIP.x-SW.x);UM=MX.Translation(SW)@MX.Rotation(az,4,'Z');m=B('ustki',UM);g=B('ustki-mayda',UM)
m.lathe(DARK,[(.0001,1.5),(.85,1.5),(.85,1.62),(.78,1.64),(.78,1.78),(.0001,1.78)],MX(),48)
m.box(YEL,3.9,1.5,.35,-.6,0,1.95)
for y in(-.62,.62):m.prism(YEL,[(-2.4,2.1),(1.0,2.1),(.6,2.5),(-.9,3.35),(-1.5,3.35),(-2.1,2.8)],y-.04,y+.04)
m.prism(YEL,[(-2.9,1.85),(-1.7,1.85),(-1.7,2.95),(-1.9,3.05),(-2.9,3.05)],-1.25,-.68);m.prism(YEL,[(-2.9,1.85),(-1.0,1.85),(-1.0,2.8),(-1.2,2.95),(-2.9,2.95)],.7,1.25)
for i in range(9):g.box(DARK,.8,.02,.035,-2.35,-1.255,2.1+i*.085)
for i,z in enumerate((1.95,2.42)):m.box(GRY,.95,2.7,.44,-3.35,0,z)
m.box(HAZ,.03,2.6,.16,-3.84,0,2.0)
# operator kabinasi (kamera tomonda)
for sg in(1,):
    y0,y1=.72,1.72;pr=[(.0,1.75),(1.75,1.75),(1.95,2.2),(1.62,3.45),(1.45,3.55),(.0,3.55)];m.prism(YEL,pr,y0,y1)
    for y in(y1,y0):g.prism(GLS,[(.85,2.05),(1.66,2.05),(1.8,2.25),(1.5,3.38),(.85,3.38)],y-.008,y+.008);g.prism(GLS,[(.12,2.5),(.72,2.5),(.72,3.38),(.12,3.38)],y-.008,y+.008)
    g.prism(GLS,[(1.965,2.24),(1.66,3.4),(1.63,3.4),(1.9,2.24)],y0+.07,y1-.07);g.pipe(DARK,[V((1.96,1.1,2.3)),V((1.84,1.35,2.85))],.012);g.box(LMP,.08,.2,.14,1.62,.95,3.62);g.box(LMP,.08,.2,.14,1.62,1.45,3.62)
g.lathe(STEEL,[(.0001,-.45),(.36,-.45),(.36,-.42),(.24,-.42),(.24,.42),(.36,.42),(.36,.45),(.0001,.45)],MX.Translation((-1.95,0,2.75))@MX.Rotation(math.pi/2,4,'X'),36)
for i in range(26):g.lathe(ROPE,[(.24,-.012),(.262,0),(.24,.012)],MX.Translation((-1.95,-.41+i*.033,2.75))@MX.Rotation(math.pi/2,4,'X'),30)
m.end(.03);g.end(.005)
# strela: yumaloq ostli teleskop
PV=UM@V((-1.2,0,3.05));bd=TIP-PV;BL=bd.length;X=bd.normalized();Y=V((0,0,1)).cross(X).normalized();Z=X.cross(Y);BM=MX((X,Y,Z)).transposed().to_4x4();BM.translation=PV
m=B('strela',BM);g=B('strela-mayda',BM)
def bsec(h,w):return[(w/2,h*.42),(w/2*.86,h*.5),(-w/2*.86,h*.5),(-w/2,h*.42)]+[(-w/2*math.cos(t),-h*.12-h*.38*math.sin(t)) for t in np.linspace(0,math.pi,13)]
S=[(0,.42,1.0,.78),(.4,.6,.88,.68),(.58,.78,.77,.59),(.76,1,.66,.5)]
for i,(a,b,h,w) in enumerate(S):
    m.loft(YEL,bsec(h,w),a*BL,b*BL)
    if i<3:
        m.loft(YEL,bsec(h+.1,w+.1),b*BL-.32,b*BL-.02);m.loft(DARK,bsec(h+.02,w+.02),b*BL-.02,b*BL+.03);m.loft(YEL,bsec(h+.07,w+.07),b*BL-1.1,b*BL-1.04)
        for y in(-1,1):
            for q in range(3):g.lathe(STEEL,[(.0001,.03),(.025,.03),(.025,0)],MX.Translation((b*BL-.25+q*.08,y*(w/2+.05),.15))@MX.Rotation(-y*math.pi/2,4,'X'),6)
for y in(-1,1):g.box(DARK,3.4,.012,.13,.24*BL,y*.396,.1)
m.loft(DARK,bsec(1.06,.84),.1,.5);m.tube(STEEL,(0,-.72,0),(0,.72,0),.12)
for y in(-.12,.12):g.tube(ROPE,(.6,y,.62),(BL,y,.42),.012)
for f in(.15,.3,.41):m.box(DARK,.12,.4,.14,f*BL,0,.55)
g.pipe(DARK,[V((x*BL,-.43,-.12+.02*math.sin(x*40))) for x in np.linspace(.02,.4,14)],.022,8)
m.end(.012);g.end()
a=UM@V((.75,0,2.15));b=BM@V((.3*BL,0,-.55));m=B('silindr');mid=a.lerp(b,.56);m.tube(YEL,a,mid,.2,k=32);m.tube(DARK,a.lerp(b,.545),a.lerp(b,.575),.225,k=32);m.tube(CHR,mid,b,.13,k=32);m.tube(DARK,b-Y*.4,b+Y*.4,.1);m.tube(DARK,a-Y*.6,a+Y*.6,.11);m.tube(DARK,a+Z*-.24,mid+Z*-.24,.025);m.end(.006)
m=B('quloq',BM)
for y in(-.3,.3):m.prism(YEL,[(.3*BL-.6,-.35),(.3*BL-.12,-.7),(.3*BL+.12,-.7),(.3*BL+.6,-.35)],y-.03,y+.03)
m.end(.01)
# --- binolar
def facade(m,W,H,cols,rows,y,wall,z0,frame,ww,wh,sill,litp,loggia=(),side=None):
    rh=(H-z0)/rows;cw=W/cols;t=.28;x0=-W/2
    m.box(wall,W,t,z0,0,y+t/2,z0/2)
    for r in range(rows):
        zb=z0+r*rh;zs=zb+sill;m.box(wall,W,t,sill,0,y+t/2,zb+sill/2);tp=rh-sill-wh;m.box(wall,W,t,tp,0,y+t/2,zs+wh+tp/2)
        for c in range(cols+1):
            w=cw-ww;x=x0+c*cw
            if c in(0,cols):w/=2;x+=w/2*(1 if c==0 else -1)
            m.box(wall,w,t,wh,x,y+t/2,zs+wh/2)
        for c in range(cols):
            x=x0+(c+.5)*cw;l=R(0,1)<litp;m.box(LIT if l else GLS,ww,.02,wh,x,y+.21,zs+wh/2)
            if not l and R(0,1)<.6:m.box(CUR,ww*R(.15,.4),.012,wh*.96,x+R(-.3,.3)*ww,y+.196,zs+wh/2)
            for q in(-1,1):m.box(frame,.07,.07,wh,x+q*(ww/2-.035),y+.17,zs+wh/2);m.box(frame,ww,.07,.07,x,y+.17,zs+wh/2+q*(wh/2-.035))
            for q in([0] if ww<2 else[-ww/4,0,ww/4]):m.box(frame,.06,.06,wh,x+q,y+.17,zs+wh/2)
            if ww>=2:m.box(frame,ww,.06,.05,x,y+.17,zs+wh*.72)
            m.box(frame,ww+.12,.2,.04,x,y-.04,zs-.02);m.box(SNOW,ww+.1,.17,.05,x,y-.04,zs+.02)
            if c in loggia:m.box(PLA,cw*.92,1.0,1.05,x,y-.5,zb+.55);m.box(GLS,cw*.9,.03,1.35,x,y-.96,zb+1.75);m.box(PLA,cw*.94,1.05,.12,x,y-.5,zb+2.5);[m.box(frame,.06,.06,1.35,x+q*cw*.44,y-.98,zb+1.75) for q in(-1,-.33,.33,1)]
            elif rows>5 and c<cols-1 and R(0,1)<.16:m.box(WHT,.8,.3,.55,x+ww/2+.1,y-.17,zs-.35)
CUR=simple('parda','8c8f92',.9)
def building(name,r,d,a,W,H,Dp,cols,rows,wall,z0=.8,ww=1.5,wh=1.45,sill=.85,litp=.2,loggia=(),frame=WHT,scol=4):
    M=at(r,d,a);m=B(name,M);facade(m,W,H,cols,rows,0,wall,z0,frame,ww,wh,sill,litp,loggia);m.box(wall,W-.6,Dp-.4,H-.1,0,Dp/2+.3,H/2);m.box(GRY,W+.5,Dp+.7,.2,0,Dp/2,H+.1);m.box(SNOW,W+.45,Dp+.6,.16,0,Dp/2,H+.27)
    o=m.end();M2=M@MX.Translation((W/2,Dp/2,0))@MX.Rotation(math.pi/2,4,'Z');m=B(name+'-yon',M2);facade(m,Dp,H,scol,rows,0,wall,z0,frame,min(ww,1.6),wh,sill,litp*.6);m.end();return M
M=building('maktab',-9.6,43,.3,31,11.4,12,9,3,BRK,1.0,2.3,1.95,.8,.22)
m=B('maktab-detal',M);m.box(BLU,31.1,.34,.9,0,.1,10.95)
for z in(4.4,7.9):m.box(PLA,31.05,.36,.16,0,.13,z)
m.box(PLA,6,3,.35,5.2,-1.5,4.1);m.box(SNOW,5.9,2.9,.16,5.2,-1.5,4.35)
for x in(2.6,7.8):m.tube(PLA,(x,-2.7,0),(x,-2.7,4),.2,k=24)
m.box(LIT,4.2,.05,2.6,5.2,-.02,1.6)
for x in(-2.1,-1.05,0,1.05,2.1):m.box(WHT,.09,.09,2.7,5.2+x,-.06,1.6)
for x in(-15.3,-5.2,15.3):m.tube(GRY,(x,-.12,.2),(x,-.12,10.6),.07)
m.box(simple('taxta','0d3f8a',.35,0,.3),6.2,.1,1.2,2.6,-.18,10.85);m.end(.015)
tc=bpy.data.curves.new('t','FONT');tc.body='MAKTAB';tc.align_x='CENTER';tc.align_y='CENTER';tc.size=1.05;tc.extrude=.05;tc.space_character=1.12
import glob
for f in glob.glob('/usr/share/fonts/**/*nter*',recursive=True)+glob.glob('/root/.fonts/**/*nter*',recursive=True):
    if f.lower().endswith(('.ttf','.otf')) and 'italic' not in f.lower():
        try:tc.font=bpy.data.fonts.load(f)
        except Exception:continue
        if 'xtrabold' in f.lower() or f.lower().endswith('-bold.otf') or f.lower().endswith('-bold.ttf'):break
tc.materials.append(WHT);to=bpy.data.objects.new('t',tc);col.objects.link(to);to.matrix_world=M@MX.Translation((2.6,-.28,10.85))@MX.Rotation(math.pi/2,4,'X')
building('uy1',-19,98,.22,33,28.5,13,11,9,PAN,1.2,litp=.2,loggia=(2,5,8))
building('uy2',13,106,-.24,30,37,13,10,12,PAN2,1.2,litp=.2,loggia=(1,4,5,8));building('uy3',44,130,-.4,30,29,13,10,9,PAN,1.2,loggia=(2,7))
# --- yer
def vn(x,y,s,seed):
    rs=np.random.RandomState(seed);G=rs.rand(256,256);x=x/s;y=y/s;i=np.floor(x).astype(int);j=np.floor(y).astype(int);f=x-i;g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);q=lambda a,b:G[(i+a)%256,(j+b)%256];return(q(0,0)*(1-f)+q(1,0)*f)*(1-g)+(q(0,1)*(1-f)+q(1,1)*f)*g-.5
def ground(name,r0,r1,d0,d1,nr,nd,det):
    r,d=np.meshgrid(np.linspace(r0,r1,nr),np.linspace(d0,d1,nd));o=P(0,0);x=o.x+RT.x*r+FWD.x*d;y=o.y+RT.y*r+FWD.y*d
    z=vn(x,y,3.1,1)*.12+vn(x,y,1.1,2)*.05;dm=np.zeros_like(z)
    if det:
        z+=vn(x,y,.35,3)*.03+vn(x,y,.13,4)*.014
        dx=np.maximum(np.abs(x+2.0)-3.3,0);dy=np.maximum(np.abs(y-.79)-1.75,0);q=np.hypot(dx,dy)  # maydoncha atrofi
        ridge=np.exp(-((q-.55-vn(x,y,1.3,5)*.35)/.26)**2)*(.17+vn(x,y,.8,6)*.2+vn(x,y,.28,7)*.1);z=z*np.clip((q-.1)/.7,0,1)+np.maximum(ridge,0);z[q<.06]=-.1
        dm=np.maximum(dm,np.exp(-(q/1.5)**2)*.75)
        for off in(-1.05,1.05):  # kran izlari
            c=3.3+off+(d-22)*-.12+np.sin(d*.25)*.12;u=r-c;k=np.exp(-(u/.24)**6);lug=(np.sin((d+np.abs(u)*.8)*2*np.pi/.16)>0)*.018;z=z*(1-k*.8)+k*(-.075+lug)+np.exp(-((np.abs(u)-.36)/.09)**2)*.045*(.6+vn(x,y,.3,8));dm=np.maximum(dm,k*.8)
        rs=np.random.RandomState(3)
        for w in range(2):  # oyoq izlari
            for i in range(26):
                fr=-3.6+w*4.4+i*.05+rs.randn()*.05+(.13 if i%2 else -.13);fd=7+i*.42;k=np.exp(-(((r-fr)/.065)**4+((d-fd)/.15)**4));z-=k*.07
    vs=np.stack([x,y,z],-1).reshape(-1,3);I=np.arange(nr*nd).reshape(nd,nr);f=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new(name);me.vertices.add(len(vs));me.vertices.foreach_set('co',vs.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,4));me.polygons.foreach_set('use_smooth',np.ones(len(f),bool));me.update(calc_edges=True);me.validate()
    me.attributes.new('loy','FLOAT','POINT').data.foreach_set('value',dm.ravel().astype('f'));me.materials.append(GND);ob=bpy.data.objects.new(name,me);col.objects.link(ob);return ob
ground('yaqin',-9,10,3,24,1000,1000,True);ground('orta',-24,24,23.9,70,260,260,False);g=ground('uzoq',-400,400,-100,800,80,80,False);g.location.z=-.35
m=B('maydoncha');m.box(CON,6.6,3.5,PAD+.3,-2.0,.79,PAD/2-.15);m.end(.02)
# quvurlar
m=B('quvur');AL=simple('folga','c9ced4',.28,.85,0,.25,'7d7f82',5,.25,9)
for k in(0,.44):
    a=V((-4.85,1.0+k,.58));m.tube(AL,a,a+V((-7,0,0)),.14,k=28);m.lathe(AL,[(.0001,.17),(.14,.17),(.14,-.5),(.0001,-.5)],MX.Translation(a-V((-.0,0,.05))),28)
    for i in range(9):p=a+V((-.4-i*.75,0,0));m.tube(STEEL,p,p+V((-.03,0,0)),.146,k=28)
for x in(-6.2,-8.6,-11):m.box(CON,.22,1.0,.62,x,1.22,.12)
m.end(.006)
# daraxtlar
BARK=simple('postloq','3b322b',.9,0,0,.5,'6b6258',6,.5,25)
def tree(r,d,h,seed):
    rn=random.Random(seed);m=B('daraxt',MX.Translation(P(r,d)))
    def go(a,dr,l,rad,k):
        pts=[a]
        for i in range(3):dr=(dr+V((rn.uniform(-.13,.13),rn.uniform(-.13,.13),rn.uniform(-.02,.08)))).normalized();pts.append(pts[-1]+dr*l/3)
        for i in range(3):m.tube(BARK,pts[i],pts[i+1],rad*(1-.12*i),rad*(1-.12*(i+1)),k=8 if k>3 else 4)
        if not k:return
        for i in range(3 if k>1 else 4):
            s=rn.choice(pts[2:]) if i else pts[-1];go(s,(dr+V((rn.uniform(-.75,.75),rn.uniform(-.75,.75),rn.uniform(-.1,.45)))).normalized(),l*rn.uniform(.62,.82),rad*rn.uniform(.5,.68),k-1)
    go(V((0,0,-.1)),V((0,0,1)),h*.27,h*.018,6);m.end()
tree(-8.6,30,8,1);tree(8.8,41,10,2);tree(4.6,60,9,3);tree(9.6,58,9,4)
# --- yorug'lik
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;t=w.node_tree;t.nodes.clear()
sky=t.nodes.new('ShaderNodeTexSky');
try:sky.sky_type='MULTIPLE_SCATTERING'
except Exception as x:print(x)
SD=V((.80,-.60,0)).normalized();sky.sun_elevation=math.radians(11);sky.sun_rotation=math.atan2(SD.x,SD.y);sky.sun_disc=False
tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs[3].default_value=(1,1,3.4);nz=t.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.1;nz.inputs['Detail'].default_value=9;nz.inputs['Roughness'].default_value=.58;nz.inputs['Distortion'].default_value=.35
mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.45;mr.inputs[2].default_value=.78;mr.inputs[4].default_value=.75;mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(4.2,4.3,4.7,1)
bgd=t.nodes.new('ShaderNodeBackground');bgd.inputs[1].default_value=float(os.environ.get('SKY','.115'));ow=t.nodes.new('ShaderNodeOutputWorld');K=t.links.new
K(tc.outputs['Generated'],mp.inputs[0]);K(mp.outputs[0],nz.inputs['Vector']);K(nz.outputs[0],mr.inputs[0]);K(mr.outputs[0],mx.inputs[0]);K(sky.outputs[0],mx.inputs[6]);K(mx.outputs[2],bgd.inputs[0]);K(bgd.outputs[0],ow.inputs[0])
su=bpy.data.lights.new('q','SUN');su.energy=float(os.environ.get('SUN','5.5'));su.angle=math.radians(1.2);su.color=(1,.74,.5);so=bpy.data.objects.new('q',su);col.objects.link(so);so.rotation_euler=(SD+V((0,0,.24))).to_track_quat('Z','Y').to_euler()
# --- holat
LAND=2.65;PIV=V((-2.22,.79,0))
def state(t,glow):
    k=min(1,t/LAND);e=1-(1-k)**2.1;s=min(1,max(0,(t-LAND+.9)/.9));am=.018*(1-s*s*(3-2*s));z=PAD+.245+2.5*(1-e)
    root.matrix_world=MX.Translation(PIV+V((0,0,z)))@MX.Rotation(am*2.2*math.sin(t*1.5+.6),4,'Z')@MX.Rotation(am*.7*math.sin(t*2.1),4,'Y')@MX.Translation(-PIV)
    h=PIV+V((math.sin(t*1.5+.6)*am,0,z+4.75));hk.matrix_world=MX.Translation(h)@MX.Rotation(.5,4,'Z');bpy.context.view_layer.update()
    for o,q in zip(sl,eyes):span(o,root.matrix_world@q,h+V((0,0,-.19)))
    for i,o in enumerate(ho):d=hk.matrix_world.to_3x3()@V(((-.17 if i%2 else .17),(-.07 if i<2 else .08),0));span(o,h+d+V((0,0,.86)),TIP+d)
    obj.outputs[0].default_value=glow*1.7;gl.energy=glow*70
r=sc.render;r.engine='CYCLES';c=sc.cycles;c.device='CPU';pct=int(A[5]) if len(A)>5 else 100;c.samples=int(A[6]) if len(A)>6 else 40
r.resolution_x=1080;r.resolution_y=1920;r.resolution_percentage=pct;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=2;c.sample_clamp_indirect=4;c.caustics_reflective=c.caustics_refractive=False;r.use_persistent_data=True
sc.view_settings.view_transform='AgX'
try:sc.view_settings.look='AgX - Medium High Contrast'
except Exception as x:print(x)
sc.view_settings.exposure=float(os.environ.get('EXP','0'));r.image_settings.file_format='PNG'
def shot(t,g,f,border=None):
    state(t,g);r.use_border=bool(border)
    if border:r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=border
    r.use_crop_to_border=False;r.filepath=f;bpy.ops.render.render(write_still=True)
if MODE=='still':
    for x in A[7].split(','):shot(float(x),1 if float(x)>3 else 0,f'{OUT}/s{x}.png',tuple(map(float,A[8].split(','))) if len(A)>8 else None)
else:
    i0,n_=int(A[3]),int(A[4])
    if i0==0:shot(4,0,f'{OUT}/base.png');shot(4,1,f'{OUT}/glow.png')
    for i in range(i0,65,n_):
        f=f'{OUT}/{i:03d}.png'
        if not os.path.exists(f):shot(i/24,0,f,(0,.82,.25,1))
    
