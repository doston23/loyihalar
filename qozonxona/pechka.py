# "Pechka hisobi" reklamasi: sovuq zal va qahramonlar, 12 kadr/s. python pechka.py <papka> <foiz> <namuna> <kadr,kadr...|a-b>
import os
for k,v in dict(HAZE='8fa6c4',HAZE_D='900').items():os.environ.setdefault(k,v)
from umumiy import *
A=sys.argv
for o in list(col.objects):
    if o!=cam:o.hide_render=True  # modul bu sahnada yo'q
cam.location=(0,-4.1,1.2);cam.rotation_euler=(math.pi/2,0,0);cd.lens=36*1500/1080;cd.shift_y=-.06;cd.shift_x=0;cd.dof.use_dof=True;cd.dof.focus_distance=3.95;cd.dof.aperture_fstop=3.5;cd.clip_start=.1
# --- materiallar
def mato(name,c,c2,sc_=60,st=.35,r=.9):
    n=N(name);n.p(Base_Color=n.mix(n.ramp(n.noise(3,5),.3,.7),rgb(c),rgb(c2)),Roughness=r,Sheen_Weight=.35).bump(n.noise(sc_,4),st,.01);return n.end()
TERI=N('teri').p(Base_Color=rgb('d9a183'),Roughness=.5,Subsurface_Weight=.25,Subsurface_Scale=.04).end();QIZ=N('qizargan').p(Base_Color=rgb('cf6a5a'),Roughness=.5,Subsurface_Weight=.25,Subsurface_Scale=.04).end()
MUY=mato('moyna','4a3324','2c1d14',38,1,.95);PAL=mato('palto','23344f','1a2740');SHA=mato('sharf','b5231c','8e1712',90,.8);SHI=mato('shim','2b2b30','1d1d21');ETK=simple('etik','17110d',.35,0,.4,.3);QOL=mato('qolqop','6b2a1d','541e14');KOZ=simple('koz','060606',.05,0,1);OQK=simple('koz-oq','f0f0ee',.15,0,1);SOQ=mato('moylov','2a1c13','1a110b',70,.6)
MUZ=N('muz').p(Base_Color=rgb('d5e8f7'),Roughness=.08,Transmission_Weight=.75,IOR=1.31).end();SUV=panel('suvoq2','a9b0b6');SUV2=panel('suvoq3','6f8792')
n=N('pol2');s=n('ShaderNodeSeparateXYZ',{0:n.tc.outputs['Object']});e=n.math('MINIMUM',n.math('PINGPONG',s.outputs[0],.6),n.math('PINGPONG',s.outputs[1],.6));q=n.ramp(e,.006,.012);f=n.ramp(n.noise(.8,8,rough=.7),.45,.7)
POL=n.p(Base_Color=n.mix(q,rgb('4b5056'),n.mix(f,rgb('8c9298'),rgb('c5d1de'))),Roughness=n.math('SUBTRACT',.5,n.math('MULTIPLY',f,.28))).bump(q,.4,.004).end()
n=N('deraza');s=n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeUVMap').outputs[0]});ex=n.math('ABSOLUTE',n.math('SUBTRACT',s.outputs[0],.5));ez=n.math('ABSOLUTE',n.math('SUBTRACT',s.outputs[1],.5));m_=n.math('MULTIPLY',n.math('MAXIMUM',ex,ez),2)
AYOZ=n('ShaderNodeValue');AYOZ.outputs[0].default_value=0;fr=n.ramp(n.math('SUBTRACT',n.math('ADD',m_,n.math('MULTIPLY',n.math('SUBTRACT',n.noise(9,12,rough=.75),.5),1.5)),AYOZ.outputs[0]),.62,1.05);n.p(Base_Color=rgb('0a1018'),Roughness=.3,Emission_Color=n.mix(fr,rgb('7d9cc8'),rgb('e9f2ff')),Emission_Strength=1.15);DER=n.end()
KOS=mato('kostyum','20242e','151820',120,.25,.75);KOY=mato('koylak','eef1f4','dfe4ea',90,.15,.7);GAL=mato('galstuk','a3141c','7c0d14',110,.3,.45);SOC=mato('soch','2a2320','191412',30,.7,.6);OQS=mato('oq-soch','8d8a87','6d6a68',30,.7,.6);PAP=simple('papka','5a2412',.35,0,.4,.3);KAS=simple('kaska','f2b200',.25,0,.6);JIL=mato('jilet','e8590c','c94a08',120,.25,.7);YAL=simple('yaltiroq','e9f0c8',.3,.2,.3);KUY=simple('kuya','1c1a19',.9);CHO=simple('choyan','2a2b2e',.55,.6,0,.5,'5a3a26',4,.25,40);KOM=simple('komir','0b0b0d',.4,.1,.2,0,bs=.8,bsc=14)
n=N('olov');OLV=n('ShaderNodeValue');n.p(Base_Color=rgb('200a02'),Emission_Color=n.mix(n.ramp(n.noise(9,3),.35,.65),rgb('ff5a08'),rgb('ffc04a')),Emission_Strength=n.math('MULTIPLY',OLV.outputs[0],3.2));OLO=n.end();OLT=simple('oltin','c9973a',.22,1)
# --- zal
SHIFT=simple('shift','cdd0d2',.95);W,DP,HH=7.4,13,5.6;m=B('zal');m.box(POL,2*W,DP+8,.2,0,DP/2-4,-.1);m.box(SUV,2*W,.2,HH,0,DP+.1,HH/2);m.box(SHIFT,2*W,DP+8,.2,0,DP/2-4,HH+.1)
for x in(-W-.1,W+.1):m.box(SUV,.2,DP+8,HH,x,DP/2-4,HH/2)
m.box(SUV2,2*W,.03,1.5,0,DP-.015,.75);[m.box(SUV2,.03,DP+8,1.5,x*(W-.015),DP/2-4,.75) for x in(-1,1)]
for y in(1,5,9):m.box(SHIFT,2*W,.35,.45,0,y,HH-.2)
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
    m.end(.01);m=B('muzlar',M);rn=random.Random(int(w*100+M.translation.x*7))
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
RNG=dict(qiz='b8322f',yash='2f7d5b',sar='d99a2b',kok='3a6ea8',bin='7a4a9a',push='d9778a',krem='e6d9bd',fir='1f9aa0')
RM={k:mato('mato-'+k,v,v,70,.3,.85) for k,v in RNG.items()};QORA=mato('qora-mato','15151a','0d0d10',90,.3)
STOL=[(-2.62,3.3),(-.98,3.5),(.92,3.5),(2.68,3.3),(-3.5,6.3),(-1.75,6.4),(0,6.4),(1.75,6.4),(3.5,6.3)];TIK=simple('tikuv-mash','dfe3e2',.25,.1,.5);YOG=simple('stol','b08a5a',.45,0,.2,.4,'7c5a34',3)
for i,(x,y) in enumerate(STOL):
    ks=list(RM);m=B('stol',MX.Translation((x,y,0)));m.box(YOG,1.2,.62,.05,0,0,.74);m.box(YOG,1.12,.03,.5,0,-.2,.47)
    for a in(-.54,.54):m.box(GRY,.05,.5,.72,a,0,.36)
    m.box(TIK,.46,.19,.05,.05,-.02,.79);m.box(TIK,.1,.13,.27,.22,-.02,.93);m.box(TIK,.42,.12,.1,.06,-.02,1.05);m.box(TIK,.1,.11,.2,-.12,-.02,.98);m.tube(STEEL,(-.12,-.02,.8),(-.12,-.02,.9),.009);m.tube(DARK,(.27,-.02,1.02),(.31,-.02,1.02),.07,k=24)
    f=RM[ks[(i*3+1)%8]];m.tube(RM[ks[(i+2)%8]],(.18,-.02,1.1),(.18,-.02,1.2),.028);m.end(.018)
    m=B('gazlama',MX.Translation((x,y,0)));g_=[(a,b,.772+.018*math.sin(a*19+i)*math.cos(b*15)-(.0 if b>-.31 else (abs(b)-.31)*2.6)) for b in np.linspace(-.42,.2,12) for a in np.linspace(-.52,-.1,14)];m.add(f,g_,[(q*14+p,q*14+p+1,(q+1)*14+p+1,(q+1)*14+p) for q in range(11) for p in range(13)]);o=m.end(0,ang=80);md=o.modifiers.new('s','SOLIDIFY');md.thickness=.014
m=B('rulon')  # mato rulonlari
for i,(x,y,z) in enumerate([(4.9+a*.34,2.3,.17+b*.3) for b in range(4) for a in np.arange(4-b)+b*.5]):m.tube(RM[list(RNG)[i%8]],(x-1.6,y+1.2,z),(x-1.6,y+2.6,z),.165,k=28);m.tube(WOOD,(x-1.6,y+1.17,z),(x-1.6,y+1.25,z),.035,k=12)
m.end(.01)
m=B('ilgich')  # tayyor kiyimlar
for x in(-5.9,-3.7):m.tube(STEEL,(x,10.8,0),(x,10.8,1.75),.025);m.box(STEEL,.06,.6,.04,x,10.8,.03)
m.tube(STEEL,(-5.95,10.8,1.75),(-3.65,10.8,1.75),.022)
for i in range(9):x=-5.75+i*.24;m.prism(RM[list(RNG)[(i*3)%8]],[(-.0-.0,1.68),(.3,1.55),(.34,1.2),(.24,1.2),(.24,.75),(-.24,.75),(-.24,1.2),(-.34,1.2),(-.3,1.55)],-.04,.04,MX.Translation((x,10.8,0))@MX.Rotation(1.1,4,'Z'))
m.end(.02)
# --- qahramon: o'yinchoqsimon odam
SHM={}
def shar(p,r,mat,sx=1,sy=1,sz=1,par=None,k=36,rot=None):
    key=(mat.name,k)
    if key not in SHM:
        q=B('shar');q.lathe(mat,[(max(1e-4,math.sin(a)),-math.cos(a)) for a in np.linspace(0,math.pi,k//2+1)],MX(),k);o=q.end(0,ang=180);me=o.data;me.use_fake_user=True;bpy.data.objects.remove(o);SHM[key]=me
    o=bpy.data.objects.new('s',SHM[key]);col.objects.link(o);o.matrix_basis=MX.Translation(p)@(rot or MX())@MX.Diagonal((r*sx,r*sy,r*sz,1));o.parent=par;return o
def naycha(pts,rr,mat,par):  # silliq qo'l-oyoq
    hc=bpy.data.curves.new('n','CURVE');hc.dimensions='3D';hc.bevel_depth=1;hc.bevel_resolution=8;hc.use_fill_caps=True;sp=hc.splines.new('NURBS');sp.points.add(len(pts)-1);sp.order_u=3;sp.use_endpoint_u=True;sp.resolution_u=14
    for i,p in enumerate(pts):sp.points[i].co=(*p,1);sp.points[i].radius=rr[i] if isinstance(rr,(list,tuple)) else rr
    hc.materials.append(mat);o=bpy.data.objects.new('n',hc);col.objects.link(o);o.parent=par;return o
def odam(x,y,a,palto,bosh='telpak',qol=None,boshbur=(0,0,0),egil=0,yuz='gam',ogiz='tish',qor=1,romol=None,oyoq=0,qora=0):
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
    if bosh not in('direktor','ayol','doppi'):
        c=[(.2*math.cos(t),.17*math.sin(t),1.13+.02*math.sin(3*t)) for t in np.linspace(0,2*math.pi,14)];naycha(c,.075,SHA,T);naycha([(c_[0]*.96,c_[1]*.96,c_[2]+.09) for c_ in c],.065,SHA,T);naycha([(.1,-.2,1.12),(.13,-.29,1.0),(.14,-.3,.84),(.15,-.31,.7)],[.05,.055,.06,.055],SHA,T)
    # qo'llar
    for s_ in(-1,1):
        p=(qol or(lambda s_:[(s_*.25,.0,1.03),(s_*.40,-.07,.86),(s_*.36,-.24,.79),(-s_*.0+s_*.02,-.345,.86+(.05 if s_>0 else -.045)),(-s_*.17,-.33,.92+(.05 if s_>0 else -.04))]))(s_);naycha(p,[.095,.09,.082,.075,.07],palto,T);h=V(p[-1])+(V(p[-1])-V(p[-2])).normalized()*.05;KQ=TERI if bosh=='direktor' else QOL;shar(h,.07,KQ,1.15,.8,1,T,24);[shar(h+V((-s_*.045,-.028,.04-.027*i)),.021,KQ,1.7,1,.95,T,16) for i in range(4)];bosh=='direktor' and naycha([V(p[-1])*(1-u)+V(p[-2])*u+V((0,-.003,0)) for u in(-.12,.06,.2)],.071,KOY,T)
    z0,z1,z2=dict(gam=(.158,.135,.088),xursand=(.15,.175,.14),jahl=(.112,.135,.15),hayrat=(.185,.2,.165))[yuz]
    H=bpy.data.objects.new('bosh',None);col.objects.link(H);H.parent=T;H.matrix_basis=MX.Translation((0,-.03,1.49))@MX.Rotation(boshbur[2],4,'Z')@MX.Rotation(boshbur[0],4,'X')@MX.Rotation(boshbur[1],4,'Y')@MX.Scale(1.22,4)
    shar((0,0,0),.255,TERI,1,.95,1.02,H,48);shar((0,-.255,-.03),.058,QIZ,1,.95,.9,H,24)
    for s_ in(-1,1):
        shar((s_*.083,-.212,.052),.062,OQK,1,.6,1.15,H,32);shar((s_*.07,-.243,.045),.03,KOZ,1,.55,1.1,H,24);shar((s_*.07+.011,-.259,.058),.009,OQK,1,.6,1,H,12)
        naycha([(s_*.03,-.262,z0),(s_*.085,-.262,z1),(s_*.15,-.232,z2)],[.013,.018,.009],SOQ,H);shar((s_*.15,-.19,-.045),.055,QIZ,1,.5,.8,H,20)
        romol or naycha([(0,-.255,-.088),(s_*.055,-.262,-.095),(s_*.12,-.235,-.125)],[.024,.032,.008],SOQ,H)
    if ogiz=='tabassum':naycha([(-.1,-.228,-.125),(-.05,-.238,-.165),(.05,-.238,-.165),(.1,-.228,-.125)],.012,DARK,H)
    elif ogiz=='oh':shar((0,-.225,-.165),.042,DARK,1,.5,1.15,H,20)
    else:
      m=B('ogiz');m.box(DARK,.1,.02,.035,0,-.236,-.155);[m.box(OQK,.018,.024,.028,-.036+i*.018+0,-.238,-.155) for i in range(5)];m.end(.004,H)
    if bosh=='direktor':  # taralgan soch, ko'zoynak, quloq
        shar((0,.08,.075),.25,SOC,1.07,1,1.0,H,48)
        for i in range(9):a_=-.17+i*.042;naycha([(a_+.03,-.205+abs(a_)*.35,.17),(a_+.0,-.17+abs(a_)*.3,.27-abs(a_)*.25),(a_-.02,-.03,.325-abs(a_)*.4),(a_-.02,.12,.29-abs(a_)*.4)],[.02,.036,.036,.02],SOC,H)
        for s_ in(-1,1):
            shar((s_*.257,.03,-.005),.055,TERI,.45,.8,1.1,H,24);shar((s_*.235,.0,.09),.06,OQS,.4,1,1.1,H,24)
            naycha([(s_*.083+.077*math.cos(t),-.272+.02*abs(math.cos(t)),.05+.07*math.sin(t)) for t in np.linspace(0,2*math.pi,20)],.0085,DARK,H);naycha([(s_*.158,-.25,.06),(s_*.24,-.1,.07),(s_*.262,.03,.05)],.007,DARK,H)
        naycha([(-.012,-.29,.055),(0,-.296,.065),(.012,-.29,.055)],.0085,DARK,H)
    if bosh=='ishchi':
        shar((0,.03,.12),.272,KAS,1.02,1.02,.86,H,48);m=B('soyabon');m.lathe(KAS,[(.2,.125),(.3,.115),(.315,.125),(.3,.14),(.2,.15)],MX.Translation((0,-.02,.0))@MX.Diagonal((.98,1.08,1,1)),48);m.end(0,H);naycha([(0,-.22,.2),(0,-.15,.325),(0,.05,.362),(0,.22,.28)],.022,KAS,H)
        for s_ in(-1,1):shar((s_*.257,.03,-.005),.055,TERI,.45,.8,1.1,H,24)
        for x_,z_,q_ in((-.155,-.075,.03),(.14,.0,.028),(.05,.1,.028)):shar((x_,-.95*math.sqrt(.255**2-x_*x_-z_*z_)+.006,z_),q_,KUY,1.2,.35,.8,H,16)
        for z_ in(.62,.84):
            m=B('lenta');rr=float(np.interp(z_,[.4,.5,.72,.95,1.09],[.315,.33,.315,.27,.215]));m.lathe(YAL,[(rr+.006,z_-.028),(rr+.012,z_),(rr+.004,z_+.028)],MX.Diagonal((1,.86,1,1)),56);m.end(0,T)
    if romol:  # ro'mol
        shar((0,.055,.03),.272,romol,1.03,1,1.06,H,40);naycha([(.262*math.cos(t),-.06-.105*abs(math.sin(t))*(1 if math.sin(t)>0 else .55),.03+.262*math.sin(t)) for t in np.linspace(0,2*math.pi,22)],.032,romol,H)
        for s_ in(-1,1):shar((s_*.05,-.215,-.27),.055,romol,1.3,.6,.8,H,16);shar((s_*.045,-.236,.185),.045,SOC,1.4,.5,.6,H,16)
    if bosh=='doppi':
        shar((0,.045,.06),.256,SOC,1.03,1,.98,H,40);q=B('doppi');q.lathe(QORA,[(.235,.15),(.245,.17),(.21,.33),(.19,.35),(.001,.365)],MX.Translation((0,.02,.0)),4*12);q.end(0,H)
        for a_ in(-2.3,-1.57,-.84,0,3.14):shar((.224*math.cos(a_),.02+.224*math.sin(a_),.25),.032,OQK,1,1,1.3,H,12)
    if bosh=='telpak':
        o=shar((0,.04,.12),.262,MUY,1.03,1,.86,H,48);naycha([(.25*math.cos(t),.015+.235*math.sin(t),.235) for t in np.linspace(0,2*math.pi,16)],.06,MUY,H);shar((0,-.225,.285),.08,MUY,1.6,.45,.8,H,28)
        for s_ in(-1,1):naycha([(s_*.25,.05,.2),(s_*.285,.05,.05),(s_*.275,.03,-.12)],[.05,.07,.055],MUY,H)
        shar((0,.03,.335),.15,SNOW,1.05,1,.22,H,28)
    shar((0,-.01,1.2),.1,TERI,1,1,1,T,24)
    for s_ in(-1,1):shar((s_*.235,.0,1.03),.103,palto,1,1,1,T,32);qor and shar((s_*.225,.0,1.115),.07,SNOW,1.05,.9,.32,T,20)
    return R_,T,H
# --- yorug'lik
def area(p,t_,sx,sy,en,c):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=en;l.color=c;o=bpy.data.objects.new('a',l);col.objects.link(o);o.location=p;o.rotation_euler=(V(t_)-V(p)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
LT=[area((-4.6,-2.2,3.4),(0,0,1.1),2.4,2.4,230,(.72,.84,1)),area((3.6,2.8,3.3),(0,0,1.2),1.4,2.2,210,(.62,.78,1)),area((2.6,-4.6,2.2),(0,0,1.0),2.6,2.6,42,(1,.86,.74)),area((0,DP-.6,3.2),(0,2,.5),10,2.6,420,(.7,.83,1)),area((-W+.4,6,3.2),(0,5,.8),8,2.6,300,(.7,.83,1))]
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.5,.75,1);w.node_tree.nodes['Background'].inputs[1].default_value=.25
r=sc.render;r.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=int(A[3]);r.resolution_x=1080;r.resolution_y=1920;r.resolution_percentage=int(A[2]);c.use_adaptive_sampling=True;c.adaptive_threshold=.04;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=E_('EXP',0);r.image_settings.file_format='PNG';
from bpy_extras.object_utils import world_to_camera_view as wcv
import json
STAT=set(col.objects);FPS=12
lerp=lambda a,b,k:a+(b-a)*k
def sm(a,b,t):k=min(1,max(0,(t-a)/(b-a)));return k*k*(3-2*k)
def aral(P1,P2,k):return lambda s_:[tuple(lerp(a,b,k) for a,b in zip(p,q)) for p,q in zip(P1(s_),P2(s_))]
QUCH=lambda s_:[(s_*.25,.0,1.03),(s_*.40,-.07,.86),(s_*.36,-.24,.79),(s_*.02,-.345,.86+(.05 if s_>0 else -.045)),(-s_*.17,-.33,.92+(.05 if s_>0 else -.04))]
OSIL=lambda s_:[(s_*.25,0,1.03),(s_*.37,-.02,.9),(s_*.42,-.05,.76),(s_*.41,-.1,.64),(s_*.4,-.13,.56)]
KENG=lambda s_:[(s_*.25,0,1.03),(s_*.42,-.05,.92),(s_*.55,-.14,.92),(s_*.62,-.22,1.03),(s_*.66,-.26,1.13)]
BOSHDA=lambda s_:[(s_*.25,0,1.03),(s_*.46,-.08,1.0),(s_*.58,-.16,1.14),(s_*.5,-.2,1.36),(s_*.385,-.17,1.53)]
YOTAL=lambda s_:OSIL(s_) if s_>0 else [(-.25,0,1.03),(-.4,-.08,.9),(-.38,-.24,.84),(-.2,-.38,1.0),(-.1,-.42,1.2)]
CHOY=lambda s_:OSIL(s_) if s_>0 else [(-.25,0,1.03),(-.38,-.04,.85),(-.36,-.22,.8),(-.27,-.38,.9),(-.22,-.42,.98)]
SORA=lambda s_:OSIL(s_) if s_>0 else [(-.25,0,1.03),(-.38,-.08,.9),(-.42,-.26,.88),(-.42,-.42,.94),(-.42,-.52,.97)]
def belkurak(u):  # u: 0 ko'mirda, 1 pechkada
    b=V((lerp(-.34,-.78,u),lerp(-.48,-.42,u),lerp(.14,.62,math.sin(u*math.pi/2))));e=V((lerp(.06,.12,u),lerp(-.3,-.26,u),lerp(1.02,.92,u)))
    return e,b
def ISH(u):
    e,b=belkurak(u);h1=e.lerp(b,.12);h2=e.lerp(b,.55)
    return lambda s_:[(s_*.25,0,1.03),(s_*.4,-.06,.88),tuple(V((s_*.36,-.2,.84)).lerp(h1 if s_>0 else h2,.25)),tuple(V((s_*.3,-.24,.88)).lerp(h1 if s_>0 else h2,.7)),tuple(h1 if s_>0 else h2)]
def belk_chiz(T,u,yuk):
    e,b=belkurak(u);d=(b-e).normalized();m=B('belkurak');m.tube(WOOD,e,b-d*.05,.016);m.tube(WOOD,e+V((-.06,0,0)),e+V((.06,0,0)),.017);R_=d.to_track_quat('Y','Z').to_matrix();m.box(CHO,.2,.24,.014,*(b+d*.08),R_);m.end(.004,T)
    if yuk:komirlar([b+d*.08+V((a*.05,c*.05,.04)) for a,c in((-1,0),(1,.4),(0,-1),(.1,.8))],.045,T,3)
KMESH=[]
def komirlar(ps,r_,par=None,sd=1):
    if not KMESH:
        rk=random.Random(4)
        for i in range(5):
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1);o=bpy.context.object;me=o.data;bpy.data.objects.remove(o)
            for v in me.vertices:v.co*=.75+.4*rk.random()
            me.use_fake_user=True;me.materials.append(KOM);KMESH.append(me)
    rk=random.Random(sd)
    for p in ps:o=bpy.data.objects.new('k',rk.choice(KMESH));col.objects.link(o);o.parent=par;o.matrix_basis=MX.Translation(p)@MX.Rotation(rk.uniform(0,6),4,V((rk.random(),rk.random(),.5)))@MX.Scale(r_*rk.uniform(.75,1.25),4)
rk_=random.Random(12);UYUM=sorted([(lambda a,q,z:(q*math.cos(a)*(1-z),q*math.sin(a)*.8*(1-z),z*.52+.04))(rk_.uniform(0,6.28),.55*rk_.random()**.5,rk_.random()**1.6) for _ in range(230)],key=lambda p:p[2])
def uyum(x,y,k):komirlar([(x+a,y+b,c) for a,b,c in UYUM[:int(230*k)]],.075,None,2)
def pechka(x,y,z,olov,sq=1,mori=0,tt=0):
    e=bpy.data.objects.new('pechka',None);col.objects.link(e);e.matrix_world=MX.Translation((x,y,z))@MX.Diagonal((1+(1-sq)*.6,1+(1-sq)*.6,sq,1));m=B('pechka')
    m.lathe(CHO,[(.001,.17),(.2,.17),(.235,.2),(.25,.26),(.3,.42),(.305,.55),(.27,.72),(.22,.8),(.27,.815),(.285,.835),(.27,.855),(.12,.87),(.115,.93),(.095,.93),(.095,.87),(.001,.86)],MX(),56)
    for a in(.8,2.35,3.9,5.5):m.tube(CHO,(.17*math.cos(a),.17*math.sin(a),.2),(.25*math.cos(a),.25*math.sin(a),0),.028,.022)
    for z_ in(.34,.66):m.lathe(CHO,[(.29 if z_<.5 else .295,z_-.015),(.31 if z_<.5 else .31,z_),(.29 if z_<.5 else .285,z_+.015)],MX(),56)
    m.box(CHO,.26,.06,.24,0,-.285,.49);m.box(OLO,.19,.02,.17,0,-.312,.49);[m.box(CHO,.014,.03,.18,-.07+i*.035,-.318,.49) for i in range(5)];m.box(CHO,.19,.03,.014,0,-.319,.49);m.tube(OLT,(.15,-.32,.45),(.15,-.32,.53),.013);m.end(.008,e)
    if mori>0:
        zb=lerp(6.2,.9,mori);m=B('mori');m.tube(CHO,(0,0,zb),(0,0,zb+5.2),.088,k=32);[m.lathe(CHO,[(.088,zb+a-.02),(.1,zb+a),(.088,zb+a+.02)],MX(),32) for a in(.05,1.1,2.15,3.2)];m.end(0,e)
    OLV.outputs[0].default_value=olov*(.85+.15*math.sin(tt*23)+.1*math.sin(tt*41));l=bpy.data.lights.new('o','POINT');l.color=(1,.45,.14);l.energy=olov*(26+5*math.sin(tt*19)+3*math.sin(tt*37));l.shadow_soft_size=.12;o=bpy.data.objects.new('o',l);col.objects.link(o);o.location=(x,y-.5,z+.5)
def piyola(T):
    m=B('piyola',MX.Identity(4));M=MX.Translation((-.215,-.53,.97))@MX.Scale(1.75,4);m.lathe(PIY,[(.001,0),(.035,0),(.035,.012),(.075,.055),(.085,.085),(.079,.085),(.068,.055),(.001,.03)],M,32);m.lathe(simple('choy','7a3208',.1,0,.5) if 'choy' not in bpy.data.materials else bpy.data.materials['choy'],[(.001,.068),(.074,.068)],M,32);m.end(0,T)
def kam(p,f,sh,foc,fs=3.6,sx=0):cam.location=p;cd.lens=36*f/1080;cd.shift_y=sh;cd.shift_x=sx;cd.dof.focus_distance=foc;cd.dof.aperture_fstop=fs
E0=[230,210,42,420,300];C0_=[tuple(l.data.color) for l in LT]
def muhit(k):  # 0 sovuq, 1 iliq
    for l,e,c_,ew,cw in zip(LT,E0,C0_,(330,260,120,330,230),((1,.78,.52),(1,.66,.36),(1,.84,.66),(1,.8,.55),(1,.8,.55))):l.data.energy=lerp(e,ew,k);l.data.color=[lerp(a,b,k) for a,b in zip(c_,cw)]
    AYOZ.outputs[0].default_value=k*.35;w.node_tree.nodes['Background'].inputs[0].default_value=(lerp(.35,1,k),lerp(.5,.75,k),lerp(.75,.52,k),1)
    for o in STAT:
        if o.name.split('.')[0] in('muzlar','qor-uyumi'):o.hide_render=k>.5
PIY=simple('piyola','1f4fa8',.12,0,1);SAH=[0,2.95,7.9,9.65,13.8,19.3,24.4,26.7,32.2,35.5,38.1]
DX,PX,IX,KX=-.95,-.12,1.12,.72
def ish_davri(t,per=1.0):
    u=(t%per)/per;return sm(.0,.42,u)*(1-sm(.62,.95,u)),.02<u<.5
TIKDI=[('krem','push'),('qiz','yash'),('kok','krem'),(None,'kok'),('yash','sar'),('push','bin'),('fir','qiz'),('sar','fir'),('bin','kok')]
def tikuvchilar(T,hol):  # hol: sovuq | umid | tutun | iliq
    out={}
    for i,(x,y) in enumerate(STOL):
        rm,kb=TIKDI[i];ph=i*1.7;tt=math.sin(T*47+ph)*.006
        TIKK=lambda s_:[(s_*.25,0,1.03),(s_*.38,-.08,.9),(s_*.36,-.24,.86),(s_*.2-.07,-.36,.93),(s_*.11-.1,-.43+.03*math.sin(T*7+ph),.95)]
        if hol=='iliq':k=dict(qol=TIKK,yuz='xursand',ogiz='tabassum',qor=0,boshbur=(.1,0,.12*math.sin(T*1.3+ph)))
        elif hol=='umid':k=dict(qol=QUCH,yuz='hayrat',ogiz='oh' if i%3==0 else 'tabassum',qor=0,boshbur=(0,0,-.35*x/3+.05*math.sin(T*2+ph)))
        elif hol=='tutun':k=dict(qol=YOTAL,yuz='hayrat',ogiz='oh',qor=0,boshbur=(.1+.08*math.sin(T*15+ph),0,0))
        else:k=dict(qol=QUCH,yuz='gam',ogiz='tish',qor=0,boshbur=(0,.04*math.sin(T*2.1+ph),.16*math.sin(T*1.6+ph)))
        o=odam(x+tt*(hol=='sovuq'),y+.5,0,RM[kb],'doppi' if rm is None else 'ayol',romol=RM[rm] if rm else None,**k);o[0].matrix_world=MX.Translation((x+tt*(hol=='sovuq'),y+.52,-.12))@MX.Scale(.98,4);out['t%d'%i]=o[2]
    return out
def qahr(T):
    """T - umumiy vaqt; sahnani quradi"""
    n_=[i for i in range(len(SAH)) if SAH[i]<=T+1e-6][-1];t=T-SAH[n_];tit=math.sin(T*47)*.006;ex={}
    muhit(1 if n_==9 else 0);ex.update(tikuvchilar(T,'iliq' if n_==9 else 'tutun' if n_==2 else 'umid' if (n_==1 and t>.2) or(n_==3 and .8<t<2.7) else 'sovuq'))
    if n_==0:
        kam((0,lerp(-4.15,-3.95,t/3),1.2),1500,-.06,3.95);H=odam(tit,.1,.16+tit*2,KOS,'direktor',aral(QUCH,QUCH,0),(-.02,.06,-.1+.14*math.sin(t*2.2)),.05)[2]
    elif n_ in(1,2,3):
        kam((0,-4.95,1.2),1500,-.06,4.9,5);t2=T-SAH[1]
        k=min(1,t2/.3);z=2.9*(1-k*k);sq=1-.22*math.exp(-max(0,t2-.3)*9)*math.cos(max(0,t2-.3)*26) if t2>.3 else 1
        ol=sm(.75,1.3,t2)*(1-.0*t2);pechka(PX,.35,z,ol,sq,sm(.0,.7,t) if n_==3 else 0,T)
        kx=lerp(3.4,IX,sm(1.75,2.45,t2));uyum(.63,.42,sm(1.6,1.75,t2)*(1-.02*max(0,t2-3)))
        if n_==1:
            s1=sm(.15,.35,t2)*(1-sm(.9,1.4,t2));xs=sm(.9,1.3,t2);D=dict(qol=aral(aral(QUCH,KENG,s1),OSIL,xs),yuz='hayrat' if .1<t2<.95 else 'xursand' if t2>=.95 else 'gam',ogiz='oh' if .1<t2<.95 else 'tabassum' if t2>=.95 else 'tish',boshbur=(-.02,0,.35*sm(.1,.4,t2)))
        elif n_==2:D=dict(qol=YOTAL,yuz='hayrat',ogiz='oh',boshbur=(.12+.08*math.sin(t*16),0,.1))
        else:
            q=sm(2.7,3.1,t);D=dict(qol=aral(aral(YOTAL,OSIL,sm(.5,1.1,t)),QUCH,q),yuz='gam' if q>.4 else 'xursand',ogiz='tish' if q>.4 else 'tabassum',boshbur=(-.25*sm(.2,.6,t)*(1-q),0,.45*(1-q)+.1))
        cold=tit if n_==3 and t>2.8 else 0;H=odam(DX+cold,.1,.3,KOS,'direktor',qor=t2<1,**D)[2]
        if t2>1.75 and n_!=2:
            u,y_=ish_davri(max(0,t2-2.45)) if n_==1 else ish_davri(t,1.1);R1,T1,H1=odam(kx,.15,-.62+.1*u,JIL,'ishchi',ISH(u),(.1,0,-.15),.06+.1*u,'xursand','tabassum',0);belk_chiz(T1,u,y_);ex['ishchi']=H1
        ex['pechka']=V((PX,.35,.95+z));ex['mori']=V((PX,.35,4.2))
    elif n_==4:
        z_=sm(0,1.6,t);kam((0,lerp(-6.2,-7.9,z_),lerp(1.4,2.7,z_)),lerp(1400,1130,z_),lerp(-.06,-.02,z_),lerp(6.6,8.3,z_),6);pechka(PX,.35,0,1,1,1,T);uyum(.63,.42,max(.03,1-sm(1.6,5.2,t)));u,y_=ish_davri(t,.5 if t>2.4 else .9)
        R1,T1,H1=odam(IX,.15,-.62+.1*u,JIL,'ishchi',ISH(u),(.1,0,-.15),.06+.1*u,'hayrat' if t>2.4 else 'xursand','oh' if t>2.4 else 'tabassum',0);belk_chiz(T1,u,y_);H=odam(DX+tit,.1,.3,KOS,'direktor',QUCH,(0,0,.25+.35*math.sin(t*2.5)),.05,qor=0)[2];ex.update(pechka=V((PX,.35,.95)),mori=V((PX,.35,5)))
    elif n_==5:
        kam((lerp(-.05,0,t/5),lerp(-3.75,-3.5,t/5),1.32),1500,-.06,3.7);pechka(.35,1.7,0,.18*(1-t/5),1,1,T);b=.09*math.sin(t*5.5)*(1-sm(3,3.4,t));H=odam(-.42+(tit if t>2.8 else 0),.1,.18,KOS,'direktor',aral(BOSHDA,QUCH,sm(2.7,3.1,t)),(.1*(1-sm(2.7,3.1,t)),b,b),.07,qor=t>2.8)[2]
        x=lerp(2.6,.72,sm(1.15,1.7,t));odam(x,.55,-.5,JIL,'ishchi',aral(OSIL,SORA,sm(1.4,1.8,t)) if t<3 else aral(SORA,lambda s_:SORA(s_)[:4]+[(SORA(s_)[4][0],SORA(s_)[4][1],SORA(s_)[4][2]+.03*math.sin(t*9)*(s_<0))],1),(0,.05,-.1),0,'xursand','tabassum',0);uyum(1.0,2.2,.05)
    elif n_>=9:
        kam((0,lerp(-3.85,-3.6,t/2.6),1.25),1500,-.05,3.7);R1,T1,H=odam(.02,.1,.12+.03*math.sin(t*2),KOS,'direktor',aral(CHOY,lambda s_:[(a,b,c+(.0 if s_>0 else .02*i*math.sin(t*2.4)/4)) for i,(a,b,c) in enumerate(CHOY(s_))],0),(-.03,.05*math.sin(t*2.4),.1),0,'xursand','tabassum',0);piyola(T1);ex['piyola']=T1.matrix_world@V((-.215,-.5,1.06))
    ex['bosh']=H;return ex
c.samples=int(A[3]);r.use_persistent_data=False
def kadr(i,f):
    for o in list(col.objects):
        if o not in STAT:
            d=o.data;bpy.data.objects.remove(o)
            if d and d.users==0 and not d.use_fake_user:(bpy.data.meshes if isinstance(d,bpy.types.Mesh) else bpy.data.curves if isinstance(d,bpy.types.Curve) else bpy.data.lights).remove(d)
    ex=qahr(i/FPS);bpy.context.view_layer.update();P_={}
    for k,v in ex.items():
        if not isinstance(v,V):v=v.matrix_world.translation
        q=wcv(sc,cam,v);P_[k]=[round(q.x*1080,1),round(1920-q.y*1920,1)]
    json.dump(P_,open(f[:-4]+'.json','w'));r.filepath=f;bpy.ops.render.render(write_still=True)
KD=[]
for q in A[4].split(','):
    a,_,b=q.partition('-');KD+=list(range(int(a),int(b)+1)) if b else [int(a)]
for i in KD:
    f=f'{A[1]}/{i:03d}.png'
    if not os.path.exists(f):kadr(i,f)
