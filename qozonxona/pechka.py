# "Pechka hisobi" reklamasi: sovuq zal va qahramonlar. python pechka.py <natija.png> <foiz> <namuna> [sahna]
import os
for k,v in dict(HAZE='8fa6c4',HAZE_D='900').items():os.environ.setdefault(k,v)
from umumiy import *
A=sys.argv
for o in list(col.objects):
    if o!=cam:o.hide_render=True  # modul bu sahnada yo'q
cam.location=(0,-4.1,1.2);cam.rotation_euler=(math.pi/2,0,0);cd.lens=36*1500/1080;cd.shift_y=-.06;cd.shift_x=0;cd.dof.use_dof=True;cd.dof.focus_distance=3.95;cd.dof.aperture_fstop=2.0;cd.clip_start=.1
# --- materiallar
def mato(name,c,c2,sc_=60,st=.35,r=.9):
    n=N(name);n.p(Base_Color=n.mix(n.ramp(n.noise(3,5),.3,.7),rgb(c),rgb(c2)),Roughness=r,Sheen_Weight=.35).bump(n.noise(sc_,4),st,.01);return n.end()
TERI=N('teri').p(Base_Color=rgb('d9a183'),Roughness=.5,Subsurface_Weight=.25,Subsurface_Scale=.04).end();QIZ=N('qizargan').p(Base_Color=rgb('cf6a5a'),Roughness=.5,Subsurface_Weight=.25,Subsurface_Scale=.04).end()
MUY=mato('moyna','4a3324','2c1d14',38,1,.95);PAL=mato('palto','23344f','1a2740');SHA=mato('sharf','b5231c','8e1712',90,.8);SHI=mato('shim','2b2b30','1d1d21');ETK=simple('etik','17110d',.35,0,.4,.3);QOL=mato('qolqop','6b2a1d','541e14');KOZ=simple('koz','060606',.05,0,1);OQK=simple('koz-oq','f0f0ee',.15,0,1);SOQ=mato('moylov','2a1c13','1a110b',70,.6)
MUZ=N('muz').p(Base_Color=rgb('d5e8f7'),Roughness=.08,Transmission_Weight=.75,IOR=1.31).end();SUV=panel('suvoq2','a9b0b6');SUV2=panel('suvoq3','6f8792')
n=N('pol2');s=n('ShaderNodeSeparateXYZ',{0:n.tc.outputs['Object']});e=n.math('MINIMUM',n.math('PINGPONG',s.outputs[0],.6),n.math('PINGPONG',s.outputs[1],.6));q=n.ramp(e,.006,.012);f=n.ramp(n.noise(.8,8,rough=.7),.45,.7)
POL=n.p(Base_Color=n.mix(q,rgb('4b5056'),n.mix(f,rgb('8c9298'),rgb('c5d1de'))),Roughness=n.math('SUBTRACT',.5,n.math('MULTIPLY',f,.28))).bump(q,.4,.004).end()
n=N('deraza');s=n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeUVMap').outputs[0]});ex=n.math('ABSOLUTE',n.math('SUBTRACT',s.outputs[0],.5));ez=n.math('ABSOLUTE',n.math('SUBTRACT',s.outputs[1],.5));m_=n.math('MULTIPLY',n.math('MAXIMUM',ex,ez),2)
fr=n.ramp(n.math('ADD',m_,n.math('MULTIPLY',n.math('SUBTRACT',n.noise(9,12,rough=.75),.5),1.5)),.62,1.05);n.p(Base_Color=rgb('0a1018'),Roughness=.3,Emission_Color=n.mix(fr,rgb('7d9cc8'),rgb('e9f2ff')),Emission_Strength=1.15);DER=n.end()
KOS=mato('kostyum','20242e','151820',120,.25,.75);KOY=mato('koylak','eef1f4','dfe4ea',90,.15,.7);GAL=mato('galstuk','a3141c','7c0d14',110,.3,.45);SOC=mato('soch','2a2320','191412',30,.7,.6);OQS=mato('oq-soch','8d8a87','6d6a68',30,.7,.6);PAP=simple('papka','5a2412',.35,0,.4,.3);OLT=simple('oltin','c9973a',.22,1)
# --- zal
W,DP,HH=7.4,13,5.6;m=B('zal');m.box(POL,2*W,DP+8,.2,0,DP/2-4,-.1);m.box(SUV,2*W,.2,HH,0,DP+.1,HH/2);m.box(WHT,2*W,DP+8,.2,0,DP/2-4,HH+.1)
for x in(-W-.1,W+.1):m.box(SUV,.2,DP+8,HH,x,DP/2-4,HH/2)
m.box(SUV2,2*W,.03,1.5,0,DP-.015,.75);[m.box(SUV2,.03,DP+8,1.5,x*(W-.015),DP/2-4,.75) for x in(-1,1)]
for y in(1,5,9):m.box(WHT,2*W,.35,.45,0,y,HH-.2)
for x in(-4.6,4.6):
    for y in(5,9):m.box(SUV,.5,.5,HH,x,y,HH/2)
m.end(.015)
def deraza(M,w,h):
    uv=B('oyna',M);uv.add(DER,[(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[(0,1,2,3)]);o=uv.end();l=o.data.uv_layers.new()
    for lp in o.data.loops:c=o.data.vertices[lp.vertex_index].co;l.data[lp.index].uv=((c.x+w/2)/w,c.z/h)
    m=B('rom',M)
    for x in(-w/2,0,w/2):m.box(WHT,.1,.12,h+.1,x,-.05,h/2)
    for z in(0,h*.68,h):m.box(WHT,w+.1,.12,.1,0,-.05,z)
    m.box(WHT,w+.3,.4,.07,0,-.2,-.08);sn=[(-w/2-.1,-.04)]+[(x,.03+.09*abs(math.sin(x*2.3+1))) for x in np.linspace(-w/2-.05,w/2+.05,24)]+[(w/2+.1,-.04)];m.prism(SNOW,sn,-.36,-.06)
    rn=random.Random(int(w*100+M.translation.x*7))
    for i in range(16):x=rn.uniform(-w/2-.1,w/2+.1);ln=rn.uniform(.08,.34);m.tube(MUZ,(x,-.38,-.1),(x,-.38,-.1-ln),.022,.002,k=8)
    m.end(.01)
for x in(-3.6,0,3.6):deraza(MX.Translation((x,DP-.03,1.75)),2.6,2.7)
for y in(2.6,6.6,10.6):
    deraza(MX.Translation((-W+.03,y,1.75))@MX.Rotation(math.pi/2,4,'Z'),2.4,2.7)
m=B('radiator',MX.Translation((2.55,DP-.35,0)))  # muzlagan radiator
for i in range(14):m.box(WHT,.075,.13,.75,-.65+i*.1,0,.6);m.tube(MUZ,(-.65+i*.1,-.05,.24),(-.65+i*.1,-.05,.24-.05-.13*abs(math.sin(i*2.1))),.02,.002,k=8)
m.end(.02)
m=B('qor-uyumi')  # derazadan kirgan qor
for x,y,r_ in((-6.7,3,1.2),(-6.6,6.8,1.4),(6.6,8,1.3),(0,12.3,1.6),(-3.6,12.4,1.3)):m.lathe(SNOW,[(r_*c,.26*(1-c*c)**.8) for c in np.linspace(1,.001,14)],MX.Translation((x,y,-.01)),40)
m.end()
m=B('quti')
for x,y,z,a in((3.6,4.6,0,.2),(4.5,4.9,0,-.1),(3.95,4.75,.62,.4)):m.box(WOOD,.75,.6,.6,x,y,z+.31,MX.Rotation(a,3,'Z'))
m.end(.02)
# --- qahramon: o'yinchoqsimon odam
def shar(p,r,mat,sx=1,sy=1,sz=1,par=None,k=36,rot=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=k,ring_count=k//2,radius=1);o=bpy.context.object
    for c in list(o.users_collection):c.objects.unlink(o)
    col.objects.link(o);o.data.materials.append(mat);o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons));o.matrix_basis=MX.Translation(p)@(rot or MX())@MX.Diagonal((r*sx,r*sy,r*sz,1));o.parent=par;return o
def naycha(pts,rr,mat,par):  # silliq qo'l-oyoq
    hc=bpy.data.curves.new('n','CURVE');hc.dimensions='3D';hc.bevel_depth=1;hc.bevel_resolution=8;hc.use_fill_caps=True;sp=hc.splines.new('NURBS');sp.points.add(len(pts)-1);sp.order_u=3;sp.use_endpoint_u=True;sp.resolution_u=14
    for i,p in enumerate(pts):sp.points[i].co=(*p,1);sp.points[i].radius=rr[i] if isinstance(rr,(list,tuple)) else rr
    hc.materials.append(mat);o=bpy.data.objects.new('n',hc);col.objects.link(o);o.parent=par;return o
def odam(x,y,a,palto,bosh='telpak',qol=None,boshbur=(0,0,0),egil=0):
    R_=bpy.data.objects.new('odam',None);col.objects.link(R_);R_.matrix_world=MX.Translation((x,y,0))@MX.Rotation(a,4,'Z')
    for s_ in(-1,1):naycha([(s_*.115,.0,.46),(s_*.12,0,.28),(s_*.12,0,.13)],[.105,.095,.09],SHI,R_);shar((s_*.125,-.05,.085),.1,ETK,1,1.65,.85,R_);bosh!='direktor' and naycha([(s_*.12,.0,.08),(s_*.12,0,.2),(s_*.12,0,.31)],[.1,.1,.108],ETK,R_);bosh!='direktor' and naycha([(s_*.12+.1*math.cos(t),.1*math.sin(t),.31) for t in np.linspace(0,2*math.pi,10)],.03,MUY,R_)
    T=bpy.data.objects.new('tana',None);col.objects.link(T);T.parent=R_;T.matrix_basis=MX.Translation((0,0,.4))@MX.Rotation(egil,4,'X')@MX.Translation((0,0,-.4))
    m=B('tana');pr=[(.001,.4),(.27,.38),(.315,.4),(.33,.5),(.315,.72),(.27,.95),(.215,1.09),(.12,1.16),(.001,1.18)]
    m.lathe(palto,pr,MX.Diagonal((1,.86,1,1)),56);o=m.end(0,T,ang=80);q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=2
    m=B('palto-chok');bosh!='direktor' and m.box(DARK,.012,.03,.62,0,-.268,.74,MX.Rotation(-.09,3,'X'));m.end(.004,T)
    for z in(() if bosh=='direktor' else(.58,.76,.94)):shar((.055,-.287+(z-.58)*.12,z),.022,DARK,1,.5,1,T,16)
    bosh!='direktor' and naycha([(-.3,-.05,.4),(-.2,-.25,.4),(0,-.3,.4),(.2,-.25,.4),(.3,-.05,.4),(.2,.23,.4),(0,.28,.4),(-.2,.23,.4),(-.3,-.05,.4)],.045,MUY,T)
    if bosh=='direktor':
        def yuza(x,z,o=.0):  # tana old yuzasidagi nuqta
            ps=[p for p in pr[1:-1]];rr=np.interp(z,[p[1] for p in ps],[p[0] for p in ps]);return(x,-.86*math.sqrt(max(rr*rr-x*x,.0004))-o,z)
        def yamoq(mat,qat,o,th=.012):  # qat: [(z, x chap, x o'ng)]
            q=B('yamoq');k=9;vs=[];
            for z,a_,b_ in qat:
                for i in range(k):vs.append(yuza(a_+(b_-a_)*i/(k-1),z,o))
            q.add(mat,vs,[(j*k+i,j*k+i+1,(j+1)*k+i+1,(j+1)*k+i) for j in range(len(qat)-1) for i in range(k-1)]);ob=q.end(0,T,ang=80);md=ob.modifiers.new('s','SOLIDIFY');md.thickness=th;md.offset=0
        yamoq(KOY,[(z,-.1*(z-.66)/.42-.004,.1*(z-.66)/.42+.004) for z in np.linspace(.66,1.12,12)],.012)
        for s_ in(-1,1):
            yamoq(palto,[(z,s_*(.1*(z-.66)/.42),s_*(.1*(z-.66)/.42+.075*math.sin(math.pi*min(1,(z-.63)/.47))**.7+.012)) for z in np.linspace(.66,1.1,14)],.024,.016)
            naycha([(s_*.02,-.215,1.1),(s_*.085,-.2,1.135),(s_*.15,-.1,1.165)],[.03,.034,.03],KOY,T)
        m=B('galstuk');P_=lambda x,z:V(yuza(x,z,.034))
        q=[(1.075,.034),(1.03,.026),(.86,.044),(.74,.052),(.69,.0)]
        m.add(GAL,[P_(sg*w_,z) for z,w_ in q for sg in(-1,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(4)]);ob=m.end(0,T);md=ob.modifiers.new('s','SOLIDIFY');md.thickness=.018;shar(P_(0,1.085),.036,GAL,1.05,.7,.9,T,20)
        shar(yuza(.0,.6,.012),.02,OLT,1,.5,1,T,16);shar(yuza(.0,.5,.012),.02,OLT,1,.5,1,T,16)
        yamoq(WHT,[(.9,-.2,-.13),(.935,-.205,-.12)],.02)
    # sharf
    if bosh!='direktor':
        c=[(.2*math.cos(t),.17*math.sin(t),1.13+.02*math.sin(3*t)) for t in np.linspace(0,2*math.pi,14)];naycha(c,.075,SHA,T);naycha([(c_[0]*.96,c_[1]*.96,c_[2]+.09) for c_ in c],.065,SHA,T);naycha([(.1,-.2,1.12),(.13,-.29,1.0),(.14,-.3,.84),(.15,-.31,.7)],[.05,.055,.06,.055],SHA,T)
    # qo'llar
    for s_ in(-1,1):
        p=(qol or(lambda s_:[(s_*.25,.0,1.03),(s_*.40,-.07,.86),(s_*.36,-.24,.79),(-s_*.0+s_*.02,-.345,.86+(.05 if s_>0 else -.045)),(-s_*.17,-.33,.92+(.05 if s_>0 else -.04))]))(s_);naycha(p,[.095,.09,.082,.075,.07],palto,T);h=V(p[-1])+(V(p[-1])-V(p[-2])).normalized()*.05;KQ=TERI if bosh=='direktor' else QOL;shar(h,.07,KQ,1.15,.8,1,T,24);[shar(h+V((-s_*.045,-.028,.04-.027*i)),.021,KQ,1.7,1,.95,T,16) for i in range(4)];bosh=='direktor' and naycha([V(p[-1])*(1-u)+V(p[-2])*u+V((0,-.003,0)) for u in(-.12,.06,.2)],.071,KOY,T)
    H=bpy.data.objects.new('bosh',None);col.objects.link(H);H.parent=T;H.matrix_basis=MX.Translation((0,-.03,1.49))@MX.Rotation(boshbur[2],4,'Z')@MX.Rotation(boshbur[0],4,'X')@MX.Rotation(boshbur[1],4,'Y')@MX.Scale(1.22,4)
    shar((0,0,0),.255,TERI,1,.95,1.02,H,48);shar((0,-.255,-.03),.058,QIZ,1,.95,.9,H,24)
    for s_ in(-1,1):
        shar((s_*.083,-.212,.052),.062,OQK,1,.6,1.15,H,32);shar((s_*.07,-.243,.045),.03,KOZ,1,.55,1.1,H,24);shar((s_*.07+.011,-.259,.058),.009,OQK,1,.6,1,H,12)
        naycha([(s_*.03,-.262,.158),(s_*.085,-.262,.135),(s_*.15,-.232,.088)],[.013,.018,.009],SOQ,H);shar((s_*.15,-.19,-.045),.055,QIZ,1,.5,.8,H,20)
        naycha([(0,-.255,-.088),(s_*.055,-.262,-.095),(s_*.12,-.235,-.125)],[.024,.032,.008],SOQ,H)
    m=B('ogiz');m.box(DARK,.1,.02,.035,0,-.236,-.155);[m.box(OQK,.018,.024,.028,-.036+i*.018+0,-.238,-.155) for i in range(5)];m.end(.004,H)
    if bosh=='direktor':  # taralgan soch, ko'zoynak, quloq
        shar((0,.08,.075),.25,SOC,1.07,1,1.0,H,48)
        for i in range(9):a_=-.17+i*.042;naycha([(a_+.03,-.205+abs(a_)*.35,.17),(a_+.0,-.17+abs(a_)*.3,.27-abs(a_)*.25),(a_-.02,-.03,.325-abs(a_)*.4),(a_-.02,.12,.29-abs(a_)*.4)],[.02,.036,.036,.02],SOC,H)
        for s_ in(-1,1):
            shar((s_*.257,.03,-.005),.055,TERI,.45,.8,1.1,H,24);shar((s_*.235,.0,.09),.06,OQS,.4,1,1.1,H,24)
            naycha([(s_*.083+.077*math.cos(t),-.272+.02*abs(math.cos(t)),.05+.07*math.sin(t)) for t in np.linspace(0,2*math.pi,20)],.0085,DARK,H);naycha([(s_*.158,-.25,.06),(s_*.24,-.1,.07),(s_*.262,.03,.05)],.007,DARK,H)
        naycha([(-.012,-.29,.055),(0,-.296,.065),(.012,-.29,.055)],.0085,DARK,H)
    if bosh=='telpak':
        o=shar((0,.04,.12),.262,MUY,1.03,1,.86,H,48);naycha([(.25*math.cos(t),.015+.235*math.sin(t),.235) for t in np.linspace(0,2*math.pi,16)],.06,MUY,H);shar((0,-.225,.285),.08,MUY,1.6,.45,.8,H,28)
        for s_ in(-1,1):naycha([(s_*.25,.05,.2),(s_*.285,.05,.05),(s_*.275,.03,-.12)],[.05,.07,.055],MUY,H)
        shar((0,.03,.335),.15,SNOW,1.05,1,.22,H,28)
    shar((0,-.01,1.2),.1,TERI,1,1,1,T,24)
    for s_ in(-1,1):shar((s_*.235,.0,1.03),.103,palto,1,1,1,T,32);shar((s_*.225,.0,1.115),.07,SNOW,1.05,.9,.32,T,20)
    return R_,T,H
odam(.0,.1,.16,KOS,'direktor',egil=.05,boshbur=(-.02,.06,-.1))
# --- yorug'lik
def area(p,t_,sx,sy,en,c):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=en;l.color=c;o=bpy.data.objects.new('a',l);col.objects.link(o);o.location=p;o.rotation_euler=(V(t_)-V(p)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
area((-4.6,-2.2,3.4),(0,0,1.1),2.4,2.4,230,(.72,.84,1));area((3.6,2.8,3.3),(0,0,1.2),1.4,2.2,210,(.62,.78,1));area((2.6,-4.6,2.2),(0,0,1.0),2.6,2.6,42,(1,.86,.74));area((0,DP-.6,3.2),(0,2,.5),10,2.6,420,(.7,.83,1));area((-W+.4,6,3.2),(0,5,.8),8,2.6,300,(.7,.83,1))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.5,.75,1);w.node_tree.nodes['Background'].inputs[1].default_value=.25
r=sc.render;r.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=int(A[3]);r.resolution_x=1080;r.resolution_y=1920;r.resolution_percentage=int(A[2]);c.use_adaptive_sampling=True;c.adaptive_threshold=.04;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=E_('EXP',0);r.image_settings.file_format='PNG';r.filepath=A[1];bpy.ops.render.render(write_still=True)
