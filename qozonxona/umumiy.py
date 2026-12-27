# Umumiy qism: materiallar, shakl yig'uvchi, kamera va rasmdan olingan modul
import bpy,sys,math,random,os
import numpy as np
from mathutils import Vector as V,Matrix as MX
E_=lambda k,d:float(os.environ.get(k,d))
HERE=os.path.dirname(os.path.abspath(__file__))
random.seed(5);R=random.uniform
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;col=sc.collection
def rgb(h):
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c]+[1]
HAZE=rgb(os.environ.get('HAZE','a9bbd3'))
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
        d=s('ShaderNodeCameraData').outputs['View Distance'];f=s.math('SUBTRACT',1,s.math('EXPONENT',s.math('MULTIPLY',s.math('MAXIMUM',s.math('SUBTRACT',d,18),0),-1/E_('HAZE_D',260))))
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
n0=V((6.15,-7.5,0)).normalized();CEN=V((-2.2,.79,0));DIST=E_('CAM_D',16.4);CAM=CEN+n0*DIST;CAM.z=1.4;FWD=-n0;RT=V((-n0.y,n0.x,0))
def P(r,d,z=0):return V((CAM.x,CAM.y,0))+RT*r+FWD*d+V((0,0,z))
def at(r,d,a=0):return MX.Translation(P(r,d))@MX.Rotation(math.atan2(RT.y,RT.x)+a,4,'Z')  # x=o'ng, y=ichkari
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);col.objects.link(cam);sc.camera=cam;cam.location=CAM;cam.rotation_euler=FWD.to_track_quat('-Z','Y').to_euler()
cd.sensor_fit='HORIZONTAL';cd.sensor_width=36;cd.lens=36*E_('FPX',2060)/1080;cd.shift_y=.19;cd.shift_x=.045;cd.clip_end=2000;cd.dof.use_dof=True;cd.dof.focus_distance=DIST-1.2;cd.dof.aperture_fstop=3.2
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
FRONT=patch([(-L,0,0),(0,0,0),(0,0,2.64),(-L,0,2.64)])[0]
patch([(0,0,1.1),(0,D,1.1),(0,D,2.44),(0,0,2.64)]);patch([(0,0,0),(0,.31,0),(0,.31,1.1),(0,0,1.1)],6)
def unpx(x,y,off=0):  # x=off tekisligida nuqta
    k=(x-660)/1985;yy=(k*(7.7-.644*off)-1.319-.765*off)/(.644-.765*k);Z=7.7-.644*off+.765*yy;return(off,yy,1.505-(y-1200)*Z/1985)
for q in([(1041,1250),(1081,1251),(1081,1061),(1041,1059)],[(1096,1261),(1144,1262),(1144,1060),(1096,1057)]):
    o,vs,a=patch([V(unpx(*p,off=0))+V((.004,0,0)) for p in q],12);a.data.foreach_set('value',[1.0]*len(vs))
e,a,b=.43,.311,1.565;patch([(0,a,1.1),(e,a,.57),(e,b,.555),(0,b,1.095)]);patch([(e,a,.06),(e,b,.06),(e,b,.555),(e,a,.57)]);patch([(0,a,.06),(e,a,.06),(e,a,.57),(0,a,1.1)])
m=B('orqa');m.box(ROOF,L-.06,.03,2.36,-L/2,D,1.2);m.box(ROOF,.03,D-.04,2.36,-L+.03,D/2,1.2);m.end(0,root);m=B('korpus');m.box(DARK,e,1.24,.04,e/2,(a+b)/2,.045)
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
def span(o,a,b):
    d=b-a;o.matrix_world=MX.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4()@MX.Diagonal((1,1,d.length,1))
