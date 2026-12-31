# "Chizmadan qozonxonagacha": modul studiyada o'zi yig'iladi. python yigilish.py <papka> <foiz> <namuna> <kadr,kadr|a-b> (24 k/s)
import os
os.environ.setdefault('HAZE_D','9');os.environ.setdefault('HAZE','0b0e12')
from umumiy import *
A=sys.argv;OUT=A[1];FPS=24
for o in list(bpy.data.objects):
    if o!=cam:bpy.data.objects.remove(o)
L,D=4.6,2.0;GZ=-.17;S_=.125                      # uzunlik, eni, yer sathi, tom qiyaligi
top=lambda y:2.62-S_*y
ease=lambda k:k*k*(3-2*k)
clamp=lambda k:min(1,max(0,k))
# --- materiallar. XR: devorlar "rentgen" holatiga o'tadi, BP: chizma holati
XR,BPV,FLM=[],[],[]
def xray(m,k=1,edge='6fc8ff'):
    t=m.node_tree;o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL');src=o.inputs[0].links[0].from_socket;q=t.nodes.new
    v=q('ShaderNodeValue');v.outputs[0].default_value=0;XR.append((v,k));tr=q('ShaderNodeBsdfTransparent');em=q('ShaderNodeEmission');em.inputs[0].default_value=rgb(edge);em.inputs[1].default_value=.55
    lw=q('ShaderNodeLayerWeight');lw.inputs[0].default_value=.12;a=q('ShaderNodeMixShader');b=q('ShaderNodeMixShader');K=t.links.new
    K(lw.outputs[1],a.inputs[0]);K(tr.outputs[0],a.inputs[1]);K(em.outputs[0],a.inputs[2]);K(v.outputs[0],b.inputs[0]);K(src,b.inputs[1]);K(a.outputs[0],b.inputs[2]);K(b.outputs[0],o.inputs[0]);return m
MET=simple('metall','b4bac0',.3,.85,0,.18,'6d6a66',3,.04,50);ZNK=simple('rux','8d959c',.36,.8,0,.25,'5d5a55',3)
ORF=simple('pol-boyoq','d8790a',.24,0,.7,.1,'8a4a08',2)
BODY=lambda k:xray(simple('qozon-qizil',"d3140a",.2,0,.8,.05,'7a0d06'),k)
RB=BODY(.88);RP=simple('issiq-quvur','c8180d',.25,0,.6);BP_=simple('sovuq-quvur','1c56b0',.28,0,.6);GAS=simple('gaz-quvur','f0b400',.28,0,.6);BRS=simple('jez','c79a45',.25,.95)
BLK=simple('qora-boyoq','0e0f11',.34,.1,.3);BLX=xray(simple('qora-qozon','0e0f11',.34,.1,.3),.6);BUR=simple('gorelka','3b4652',.3,.2,.5);PMP=simple('nasos','0f7a5c',.3,.1,.5);CAB=simple('shkaf','dfe3e6',.35,0,.3)
OUTW=xray(simple('devor-tashqi','2c343d',.36,.35,.25,.12,'4a525a',3),.93);INW=xray(simple('devor-ichki','cfd5da',.45,.1,.1),.93);DOOR=xray(simple('eshik','1d2329',.3,.35,.35),.93);RFM=xray(simple('tom-tunuka','2f3943',.34,.4,.2,.1),.93)
FACE=xray(simple('devor-old','2c343d',.36,.35,.25,.12,'4a525a',3),1)
def emis(name,c,st,store=None):
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=rgb(c);e.inputs[1].default_value=st;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0])
    if store is not None:store.append((e.inputs[1],st))
    return m
WIRE=emis('chizma','8fdcff',2.6,BPV);SCR=emis('ekran','35e0a0',2.2);LEDG=emis('led','46ff8c',5);LEDR=emis('led2','ff9a20',4)
n=N('oyna2');n.p(Base_Color=rgb('10161c'),Roughness=.04,Coat_Weight=1);ov=n('ShaderNodeValue');ov.outputs[0].default_value=0;n.p(Emission_Color=rgb('ffa030'),Emission_Strength=ov.outputs[0]);WIN=xray(n.end(),.8)
# yer: studiya poli va chizma qog'ozi
n=N('studiya');s=n('ShaderNodeSeparateXYZ',{0:n.tc.outputs['Object']});bp=n('ShaderNodeValue');bp.outputs[0].default_value=0
def grid(step,w):
    r=0
    for i in(0,1):q=n.math('ABSOLUTE',n.math('SUBTRACT',n.math('FRACT',n.math('DIVIDE',s.outputs[i],step)),.5));g=n.math('GREATER_THAN',q,.5-w/step);r=n.math('MAXIMUM',r,g) if i else g
    return r
g=n.math('ADD',n.math('MULTIPLY',grid(.25,.004),.35),grid(1.25,.007))
n.p(Base_Color=n.mix(bp.outputs[0],rgb('8b9095'),rgb('0c2233')),Roughness=n.math('ADD',.5,n.math('MULTIPLY',n.noise(1.2,6),.12)),Specular_IOR_Level=.35,Emission_Color=n.mix(g,rgb('0a2a40'),rgb('3f8fb8')),Emission_Strength=n.math('MULTIPLY',bp.outputs[0],.32));FLR=n.end()
m=B('yer');m.box(FLR,80,80,.1,0,0,GZ-.05);m.end()
# --- qismlar: (obyekt, boshlanish, davomiylik, siljish, burilish)
PARTS=[];rr=random.Random(11)
def part(m,t,d,off,rot=(0,0,0),bev=.004,piv=None):
    vs=[V(p) for p in m.v];c=V(piv) if piv else (V((min(p.x for p in vs),min(p.y for p in vs),min(p.z for p in vs)))+V((max(p.x for p in vs),max(p.y for p in vs),max(p.z for p in vs))))/2
    m.v=[tuple(p-c) for p in vs];o=m.end(bev);o.location=c;PARTS.append((o,t,d,V(off),rot,c));return o
def fly(x,y,z):return(x+rr.uniform(-.6,.6),y+rr.uniform(-.6,.6),z)
def spin(a=1.2):return tuple(rr.uniform(-a,a) for _ in range(3))
def bar(mat,a,b,w,h,t,d,off,rot=None):
    a,b=V(a),V(b);v=b-a;R3=v.to_track_quat('X','Z').to_matrix();m=B('bar');m.box(mat,v.length,w,h,*((a+b)/2),R3);return part(m,t,d,off,rot or spin(.9))
# 1) pol karkasi
i=0
for y in(.05,D/2,D-.05):bar(MET,(-L,y,-.06),(0,y,-.06),.1,.12,1.5+i*.2,.8,fly(0,-4 if y<1 else 5,1.6));i+=1
for k in range(9):
    x=-.05-k*(L-.1)/8
    for j in(0,1):bar(MET,(x,.1+j*D/2,-.06),(x,D/2-.05+j*D/2-(.05 if j else 0),-.06),.1,.12,2.1+k*.11+j*.06,.7,fly((x+L/2)*1.6,-3 if j==0 else 4,2.4))
# 2) pol listlari
for k in range(5):
    for j in(0,1):m=B('list');m.box(ORF,L/5-.008,D/2-.008,.012,-(k+.5)*L/5,(j+.5)*D/2,.006);part(m,3.3+k*.14+j*.08,.7,fly(3 if j else -3,-2+j*4,3),spin(1.4),.001)
# 3) ustunlar
PX=(-.05,-L/2,-L+.05)
for a,x in enumerate(PX):
    for b,y in enumerate((.05,D-.05)):
        h=top(y)-.1;m=B('ustun');m.box(MET,.09,.09,h,x,y,h/2)
        for sx in((-1,) if a==0 else(1,) if a==2 else(-1,1)):
            for z,sz in((.012,1),(h,-1)):m.prism(MET,[(x,z),(x+sx*.26,z),(x,z+sz*.26)],y-.006,y+.006)
        part(m,4.5+a*.22+b*.1,.8,fly((x+L/2)*1.2,-3 if b==0 else 3,2.8),spin(1.1))
# 4) tom karkasi
for b,y in enumerate((.05,D-.05)):bar(MET,(-L,y,top(y)-.055),(0,y,top(y)-.055),.09,.09,5.7+b*.2,.8,fly(0,-3+b*6,2.6))
for k in range(7):x=-.05-k*(L-.1)/6;bar(MET,(x,.05,top(.05)-.05),(x,D-.05,top(D-.05)-.05),.06,.07,6.2+k*.12,.7,fly((x+L/2)*1.5,0,3.2))
for y in(D-.05,):bar(MET,(-L+.1,y,1.3),(-.1,y,1.3),.05,.05,6.0,.8,fly(0,5,1))
# 5) qozonlar (eshigi va gorelkasi old tomonda)
BX=(-1.28,-2.62);BY=1.36;q=.47;H=1.72;FL=[]
def door_(m,x,z,w,h):
    f=BY-q;m.box(RB,w+.06,.16,h+.05,x,f+.02,z);m.box(BLX,w,.05,h,x,f-.075,z);m.tube(CHR,(x+w/2-.07,f-.12,z+.07),(x+w/2-.07,f-.12,z-.07),.013);[m.box(BLK,.05,.06,.05,x-w/2,f-.06,z+a*h) for a in(-.3,.3)]
def boiler(x,t):
    T=MX.Translation((x,BY,.02));m=B('qozon');m.lathe(BLX,[(.0001,0),(q-.01,0),(q-.01,.07),(.0001,.07)],T,64);m.lathe(RB,[(q,.07),(q,H)],T,72)
    for z in(.3,.92,1.52):m.lathe(RB,[(q,z-.012),(q+.007,z-.008),(q+.007,z+.008),(q,z+.012)],T,72)
    m.lathe(BLX,[(q+.004,H-.02),(q+.004,H+.01),(q*.75,H+.05),(.15,H+.08),(.0001,H+.08)],T,64)
    door_(m,x,1.22,.44,.34)
    m.box(RB,.42,.14,.42,x,BY-q+.02,.6);m.box(BLK,.38,.04,.38,x,BY-q-.06,.6)
    for a in(-1,1):
        for b in(-1,1):m.lathe(CHR,[(.0001,.02),(.016,.02),(.016,0)],MX.Translation((x+a*.155,BY-q-.08,.6+b*.155))@MX.Rotation(math.pi/2,4,'X'),6)
    m.box(WHT,.2,.01,.13,x,BY-q-.004,1.56)
    for a in(-.42,.42):  # termometr va manometr
        M=T@MX.Rotation(a,4,'Z')@MX.Translation((0,-q,1.5))@MX.Rotation(math.pi/2,4,'X');m.lathe(BLK,[(.058,-.02),(.058,.03),(.05,.034)],M,28);m.lathe(WHT,[(.05,.03),(.0001,.03)],M,28);m.box(RED,.006,.004,.04,*(M@V((.006,.012,.034))))
    part(m,t,1.15,(0,-6.2,.15),(0,0,0),.005)
    # olov (rentgenda ko'rinadi)
    for r,l,c,st in((.15,.62,'1f6bff',5),(.105,.5,'ff8a1c',14),(.06,.36,'ffe9a8',26)):
        m=B('olov');m.lathe(emis('olov',c,st,FLM),[(.0001,0)]+[(r*(math.sin(math.pi*min(1,.18+u*.82))**.8)+.001,u*l) for u in np.linspace(0,1,18)],MX.Translation((x,BY-q+.03,.6))@MX.Rotation(-math.pi/2,4,'X'),28);FL.append(m.end())
    l=bpy.data.lights.new('ol','POINT');l.color=(1,.5,.16);l.shadow_soft_size=.18;l.energy=0;o=bpy.data.objects.new('ol',l);col.objects.link(o);o.location=(x,BY-.08,.72);FL.append(o)
for x,t in zip(BX,(8.0,8.7)):boiler(x,t)
# 6) gaz gorelkasi: to'rtburchak korpus, ventilyator, dvigatel, gaz klapani
Yb=BY-q-.08
def burner(x,t):
    m=B('gorelka');Y=lambda y:MX.Translation((x,y,.6))@MX.Rotation(math.pi/2,4,'X')
    m.lathe(BLK,[(.13,0),(.13,.03),(.0001,.03)],Y(Yb),32);m.lathe(CHR,[(.085,.0),(.085,.12)],Y(Yb),32)
    m.box(BUR,.3,.27,.3,x,Yb-.24,.62);m.prism(BUR,[(x-.15,.76),(x+.15,.76),(x+.1,.83),(x-.1,.83)],Yb-.36,Yb-.12)
    m.lathe(BUR,[(.0001,.19),(.12,.19),(.165,.15),(.165,0),(.0001,0)],MX.Translation((x+.15,Yb-.24,.6))@MX.Rotation(math.pi/2,4,'Y'),36)
    for k in range(9):m.box(BLK,.012,.016,.2,x+.342,Yb-.24+(k-4)*.026,.6)
    m.lathe(BLK,[(.0001,.17),(.06,.17),(.075,.15),(.075,0),(.0001,0)],MX.Translation((x-.15,Yb-.24,.66))@MX.Rotation(-math.pi/2,4,'Y'),28)
    for k in range(7):m.lathe(BLK,[(.075,.02+k*.018),(.085,.022+k*.018),(.085,.027+k*.018),(.075,.03+k*.018)],MX.Translation((x-.15,Yb-.24,.66))@MX.Rotation(-math.pi/2,4,'Y'),28)
    m.box(CAB,.16,.012,.1,x,Yb-.38,.66);m.box(SCR,.07,.006,.035,x-.03,Yb-.388,.675);m.lathe(LEDG,[(.0001,.01),(.011,.01),(.011,0)],MX.Translation((x+.05,Yb-.386,.675))@MX.Rotation(math.pi/2,4,'X'),14)
    part(m,t,.9,(.5,-3.2,.7),(0,0,1.6),.009)
    # gaz yo'li: jo'mrak, filtr, klapan
    zg=.24;yg=Yb-.3;m=B('gaz');e=[V((x,yg,.47)),V((x,yg,zg)),V((x+.52,yg,zg)),V((x+.52,.34,zg)),V((x+.52,.34,.14))];m.pipe(GAS,e,.026,18)
    for p in e[1:-1]:m.lathe(GAS,[(.0001,-.036)]+[(.036*math.cos(a),.036*math.sin(a)) for a in np.linspace(-1.4,1.4,9)]+[(.0001,.036)],MX.Translation(p),18)
    m.box(BRS,.1,.08,.08,x+.17,yg,zg);m.box(BLK,.09,.09,.12,x+.17,yg,zg+.1);m.box(ZNK,.07,.075,.1,x+.34,yg,zg);m.tube(RED,(x+.34,yg,zg+.05),(x+.34,yg,zg+.075),.012);m.box(RED,.12,.018,.012,x+.38,yg,zg+.08)
    for a in(.095,.255,.42):m.tube(BRS,(x+a-.012,yg,zg),(x+a+.012,yg,zg),.038,k=6)
    part(m,t+.7,.8,(1.2,-2.6,.4),(0,.8,0),.003)
for x,t in zip(BX,(10.0,10.5)):burner(x,t)
m=B('gaz-mag');m.tube(GAS,(-L+.35,.34,.14),(-.62,.34,.14),.034,k=20)
for x in(-L+1,-2.7,-1.1):m.box(ZNK,.03,.08,.11,x,.34,.06)
part(m,11.6,.8,(-4,-1.5,.6),(0,0,.5),.002)
# 7) quvurlar, nasoslar, kengaytirish baki, boshqaruv shkafi
def valve(m,mat,p):
    p=V(p);m.lathe(BRS,[(.0001,-.06),(.05,-.06),(.05,-.04),(.066,0),(.05,.04),(.05,.06),(.0001,.06)],MX.Translation(p),20);m.tube(CHR,p,p+V((0,-.09,0)),.012);m.box(mat,.02,.012,.16,p.x,p.y-.095,p.z-.05)
def flg(m,mat,p,ax='X',r=.09):
    M=MX.Translation(p)@{'X':MX.Rotation(math.pi/2,4,'Y'),'Y':MX.Rotation(math.pi/2,4,'X'),'Z':MX()}[ax]
    m.lathe(mat,[(.0001,-.02),(r,-.02),(r,.02),(.0001,.02)],M,28);[m.lathe(CHR,[(.0001,.034),(.011,.034),(.011,0)],M@MX.Translation((r*.76*math.cos(a),r*.76*math.sin(a),0)),6) for a in np.linspace(0,2*math.pi,7)[:-1]]
ZH,ZC,YP=2.12,.2,D-.14
m=B('issiq');m.tube(RP,(-L+.42,YP,ZH),(-.72,YP,ZH),.06,k=28);[flg(m,RP,V((x,YP,ZH))) for x in(-.74,-1.95,-3.3)];part(m,13.0,.9,(-5,1.5,.8),(0,0,.4),.002)
for x in BX:
    m=B('ulama');p=[V((x+.34,BY+.1,1.74)),V((x+.34,BY+.1,ZH)),V((x+.34,YP,ZH))];m.pipe(RP,p,.042,20);m.lathe(RP,[(.0001,-.055)]+[(.055*math.cos(a),.055*math.sin(a)) for a in np.linspace(-1.4,1.4,9)]+[(.0001,.055)],MX.Translation(p[1]),20);valve(m,RED,(x+.34,BY+.1,1.92));part(m,13.6+(x<-2)*.25,.7,(0,1.5,2),(0,0,1.2),.002)
m=B('sovuq');m.tube(BP_,(-L+1.0,YP,ZC),(-.8,YP,ZC),.06,k=28);[flg(m,BP_,V((x,YP,ZC))) for x in(-.82,-1.95,-3.3)];part(m,13.3,.9,(5,1.5,.5),(0,0,-.4),.002)
# nasos guruhi (chap tomonda)
for k,y in enumerate((D-.32,D-.78)):
    x=-L+.62+k*.0;m=B('nasos');zz=.62;m.tube(BP_,(x,y,.14),(x,y,1.28),.042,k=22);flg(m,BP_,V((x,y,zz-.17)),'Z',.085);flg(m,BP_,V((x,y,zz+.17)),'Z',.085)
    m.lathe(PMP,[(.045,-.15),(.09,-.08),(.11,0),(.09,.08),(.045,.15)],MX.Translation((x,y,zz)),32);m.lathe(PMP,[(.1,0),(.105,.05),(.085,.07),(.085,.21),(.07,.23),(.0001,.23)],MX.Translation((x+.04,y,zz))@MX.Rotation(math.pi/2,4,'Y'),32);m.box(BLK,.09,.1,.07,x+.2,y,zz+.1);m.box(SCR,.05,.004,.03,x+.2,y-.053,zz+.105)
    valve(m,BP_,(x,y,.98));part(m,14.3+k*.35,.8,(-2.6,-1.4,.6),(0,0,-1.3),.003)
m=B('kollektor');m.tube(BP_,(-L+.62,D-.14,.14),(-L+.62,.72,.14),.055,k=24);m.tube(BP_,(-L+.62,D-.14,ZC),(-L+1.02,D-.14,ZC),.055,k=24);m.tube(RP,(-L+.42,YP,ZH),(-L+.42,YP,1.5),.06,k=24);m.tube(BP_,(-L+.62,D-.2,1.3),(-L+.62,.95,1.3),.055,k=24);m.tube(BP_,(-L+.62,1.22,1.3),(-L+.16,1.22,1.3),.05,k=24);part(m,14.0,.8,(-3,0,1.6),(0,.6,0),.002)
m=B('bak');M=MX.Translation((-L+1.16,1.5,.0));m.lathe(RP,[(.0001,.26)]+[(.21*math.sin(a),.46-.2*math.cos(a)) for a in np.linspace(.12,math.pi/2,10)]+[(.21*math.cos(a),.92+.2*math.sin(a)) for a in np.linspace(0,1.45,10)]+[(.0001,1.12)],M,44);m.lathe(RP,[(.21,.68),(.217,.685),(.217,.695),(.21,.7)],M,44)
for a in(.3,2.4,4.5):m.tube(RP,(-L+1.16+.17*math.cos(a),1.5+.17*math.sin(a),.012),(-L+1.16+.15*math.cos(a),1.5+.15*math.sin(a),.4),.015)
m.lathe(CHR,[(.0001,1.16),(.02,1.16),(.02,1.1)],M,16);part(m,15.0,.8,(-1.2,-3.4,.5),(0,0,2),.002)
m=B('shkaf');cx,cy=-L+1.92,D-.2;m.box(CAB,.5,.2,.74,cx-.0,cy,1.5);m.box(CAB,.45,.012,.69,cx,cy-.106,1.5);m.box(BLK,.24,.01,.16,cx,cy-.114,1.68);m.box(SCR,.21,.006,.13,cx,cy-.12,1.68)
for k,mt in enumerate((LEDG,LEDG,LEDR)):m.lathe(mt,[(.0001,.014),(.016,.014),(.016,0)],MX.Translation((cx-.1+k*.1,cy-.112,1.5))@MX.Rotation(math.pi/2,4,'X'),16)
m.lathe(RED,[(.0001,.03),(.028,.03),(.028,.014),(.018,.014),(.018,0)],MX.Translation((cx,cy-.112,1.36))@MX.Rotation(math.pi/2,4,'X'),20);part(m,15.8,.8,(.4,-3,1.2),(0,0,-1.4),.004)
m=B('kabel')
m.box(ZNK,L-.9,.1,.045,-L/2+.05,D-.1,2.28)
for x in BX:
    p=[V((x-.3,D-.12,2.27)),V((x-.52,BY-.2,2.1)),V((x-.53,BY-.45,1.3)),V((x-.36,Yb-.22,.78)),V((x-.12,Yb-.24,.76))];c=[];  # egri chiziq
    for a in np.linspace(0,1,24):
        z=[w.copy() for w in p]
        while len(z)>1:z=[u.lerp(w,a) for u,w in zip(z,z[1:])]
        c.append(z[0])
    m.pipe(BLK,c,.012,8)
part(m,16.4,.8,(0,2.5,1.5),(0,0,0),0)
# 8) ko'mir bunkeri (zaxira)
BN=[(0,.12),(.46,.12),(.46,.62),(0,1.12),(-.5,1.12),(-.5,.3)];m=B('bunker');m.prism(DOOR,BN,.42,1.58);a,b=V((.012,0,1.13)),V((.475,0,.63));m.prism(DOOR,[(a.x,a.z),(b.x,b.z),(b.x+.012,b.z+.016),(a.x+.012,a.z+.016)],.4,1.6);m.pipe(CHR,[V((.3,.93,.84)),V((.33,.93,.87)),V((.33,1.07,.87)),V((.3,1.07,.84))],.012,10);part(m,17.2,.9,(4.5,0,.4),(0,0,.5),.006)
# 9) devorlar: profilli tunuka
def prof(a,b,step=.19):
    w=b-a;k=max(1,round(w/step));s=w/k;o=[]
    for i in range(k):x=a+i*s;o+=[(x,0),(x+s*.5,0),(x+s*.6,.028),(x+s*.9,.028)]
    return o+[(b,0)]
def sheet(m,mo,mi,o,u,nrm,a,b,z0,z1):  # o: boshlang'ich nuqta, u: yo'nalish, nrm: tashqi tomon
    P_=prof(a,b);o,u,nrm=V(o),V(u),V(nrm)
    for mt,h in((mo,.045),(mi,.0)):
        vs=[o+u*p+nrm*(d*(1 if h else -.4)+h)+V((0,0,z)) for p,d in P_ for z in((z0(p) if callable(z0) else z0),(z1(p) if callable(z1) else z1))];m.add(mt,vs,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(P_)-1)])
def wall(name,o,u,nn,a,b,z0,z1,t,off,rot=(0,0,0),mo=OUTW):m=B(name);sheet(m,mo,INW,o,u,nn,a,b,z0,z1);return part(m,t,.75,off,rot,0)
for k in range(4):wall('orqa',(0,D,0),(-1,0,0),(0,1,0),k*L/4,(k+1)*L/4,-.1,top(D)-.02,18.4+k*.14,(0,5,1.2),(.5,0,0))
wall('chap',(-L,0,0),(0,1,0),(-1,0,0),0,D,-.1,lambda y:top(y)-.02,18.9,(-5,0,1),(0,-.5,0))
# o'ng devor: oyna va bunker atrofida
RW=((0,0,0),(0,1,0),(1,0,0));wall('ong1',*RW,0,.42,-.1,lambda y:top(y)-.02,19.1,(5,-1,1),(0,.5,0));wall('ong2',*RW,1.58,D,-.1,lambda y:top(y)-.02,19.2,(5,1,1),(0,.5,0));wall('ong3',*RW,.42,1.58,2.18,lambda y:top(y)-.02,19.4,(4,0,2),(0,.8,0))
m=B('oyna');m.box(WIN,.02,1.1,.98,.03,1.0,1.66)
for y in(.45,1.0,1.55):m.box(OUTW,.07,.07,1.06,.04,y,1.65)
for z in(1.15,2.15):m.box(OUTW,.07,1.16,.07,.04,1.0,z)
part(m,19.8,.8,(4.5,0,.6),(0,0,.8),.004)
# old devor va ikki eshik
DX=((-.62,-1.42),(-3.42,-4.22));FW=((0,0,0),(-1,0,0),(0,-1,0));k=0
for a,b in((0,.62),(1.42,2.42),(2.42,3.42),(4.22,L)):wall('old',*FW,a,b,-.1,top(0)-.02,20.3+k*.16,(3-k*2,-5,.8),(-.6,0,0),FACE);k+=1
for a,b in DX:wall('eshik-usti',*FW,-a,-b,2.12,top(0)-.02,20.8,(0,-4,2),(-.6,0,0),FACE)
for i,(a,b) in enumerate(DX):
    w=a-b;x=(a+b)/2;m=B('eshik');m.box(DOOR,w,.08,2.2,x,-.03,1.02);m.box(DOOR,w-.12,.03,2.06,x,-.08,1.02)
    for z,h in((1.62,.62),(.62,1.0)):
        for q1,y in((0,-.1),(.05,-.112),(.1,-.1)):m.box(DOOR,w-.3-q1*2,.022,h-q1*2,x,y,z)
    m.box(CHR,.05,.02,.2,b+.13,-.105,1.05);m.tube(CHR,(b+.13,-.115,1.08),(b+.13,-.16,1.08),.012);m.tube(CHR,(b+.13,-.155,1.08),(b+.26,-.155,1.08),.012);part(m,21.2+i*.2,.8,(1.5-3*i,-4.5,.4),(0,0,1.0),.006)
# 10) tom va mo'rilar
for k in range(4):
    a,b=.1-k*(L+.2)/4,.1-(k+1)*(L+.2)/4;P_=prof(b,a);m=B('tom')
    for h in(.03,.018):m.add(RFM,[V((x,y,top(y)+z+h)) for x,z in P_ for y in(-.18,D+.18)],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(P_)-1)])
    part(m,21.9+k*.15,.8,(1.5-k,0,4),(.4,.5,0),0)
for x in BX:
    m=B('mori');M=MX.Translation((x,BY,0));m.lathe(CHR if 0 else MET,[(.125,H+.1),(.125,3.5)],M,44);[m.lathe(CHR,[(.125,z),(.133,z+.005),(.133,z+.03),(.125,z+.035)],M,44) for z in(2.55,2.95,3.3)]
    m.lathe(BLK,[(.12,2.36),(.26,2.47),(.13,2.6)],M,40);m.lathe(MET,[(.0001,3.76),(.2,3.62),(.2,3.605),(.0001,3.7)],M,40);[m.tube(MET,(x+.11*math.cos(a),BY+.11*math.sin(a),3.48),(x+.14*math.cos(a),BY+.14*math.sin(a),3.65),.008) for a in(.5,2.6,4.7)];part(m,22.8+(x<-2)*.2,.8,(0,0,4),(0,0,0),0)
# --- chizma chiziqlari
WR=[]
def wire(pts,t,r=.009):
    for a,b in zip(pts,pts[1:]):
        a,b=V(a),V(b);m=B('chiziq');m.tube(WIRE,(0,0,0),(0,0,1),r,k=6);o=m.end();o.visible_shadow=False;WR.append((o,a,b,t))
def rect(x0,x1,y,z0,z1,t,r=.006):wire([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1),(x0,y,z0)],t,r)
b0=[(0,0),(-L,0),(-L,D),(0,D),(0,0)];wire([(x,y,-.12) for x,y in b0],0,.012)
for i,(x,y) in enumerate(b0[:4]):wire([(x,y,-.12),(x,y,top(y))],.35+i*.05,.012)
wire([(x,y,top(y)) for x,y in b0],.7,.012)
for a,b in DX:rect(a,b,0,-.05,2.12,.8)
wire([(x,1.58 if j else .42,z) for j in(0,) for x,z in((0,.12),(.46,.12),(.46,.62),(0,1.12))],.9,.006);wire([(x,1.58,z) for x,z in((0,.12),(.46,.12),(.46,.62),(0,1.12))],.9,.006)
for x,z in((.46,.12),(.46,.62),(0,1.12)):wire([(x,.42,z),(x,1.58,z)],1,.006)
wire([(0,.45,1.15),(0,1.55,1.15),(0,1.55,2.15),(0,.45,2.15),(0,.45,1.15)],1,.006)
for x in BX:
    for z,r in((0,q),(H,q),(3.5,.125)):wire([(x+r*math.cos(a),BY+r*math.sin(a),z) for a in np.linspace(0,2*math.pi,25 if r>.2 else 13)],1,.005)
    for s_ in(-1,1):wire([(x+s_*q,BY,0),(x+s_*q,BY,H)],1,.005);wire([(x+s_*.125,BY,H),(x+s_*.125,BY,3.5)],1.1,.005)
def dim(a,b,o):  # o'lcham chizig'i (raqamsiz)
    a,b,o=V(a),V(b),V(o);wire([a+o,b+o],1.2,.004)
    for p in(a,b):wire([p,p+o*1.15],1.2,.003);u=(b-a).normalized()*.09;e=o.normalized()*.035;s_=1 if p==a else -1;wire([p+o+u*s_+e,p+o,p+o+u*s_-e],1.3,.004)
dim((-L,0,-.12),(0,0,-.12),(0,-.5,0));dim((.0,0,-.12),(0,D,-.12),(.95,0,0));dim((-L,0,-.12),(-L,0,top(0)),(-.5,0,0))
# --- yorug'lik: ustida softboks, orqada kontur
def area(p,sz,e,c,to):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size,l.size_y=sz;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);col.objects.link(o);o.location=p;o.rotation_euler=(V(to)-V(p)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
C0=V((-L/2,D/2,.9));LG=[(area((-3.6,-2.2,7.5),(4.5,3),620,(1,.97,.93),C0),620),(area((4.5,4.5,4.2),(1.2,5),420,(.62,.8,1),C0),420),(area((-8.5,3.5,3.5),(1,5),260,(.7,.85,1),C0),260),(area((3.5,-7,2.6),(5,2.5),190,(1,.93,.85),C0),190)]
sp=bpy.data.lights.new('sp','SPOT');sp.spot_size=math.radians(62);sp.spot_blend=1;sp.shadow_soft_size=.7;so=bpy.data.objects.new('sp',sp);col.objects.link(so);so.location=(-1.6,-.6,10);so.rotation_euler=(C0-so.location).to_track_quat('-Z','Y').to_euler();LG.append((so,1500))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;t=w.node_tree;t.nodes.clear();q_=t.nodes.new;lp=q_('ShaderNodeLightPath');tc=q_('ShaderNodeTexCoord');sx=q_('ShaderNodeSeparateXYZ');mr=q_('ShaderNodeMapRange');mr.inputs[1].default_value=-.2;mr.inputs[2].default_value=1;mr.inputs[3].default_value=.12;mr.inputs[4].default_value=.75
a=q_('ShaderNodeBackground');a.inputs[0].default_value=(.8,.9,1,1);b=q_('ShaderNodeBackground');b.inputs[0].default_value=rgb('0b0e12');b.inputs[1].default_value=.42;mx=q_('ShaderNodeMixShader');ow=q_('ShaderNodeOutputWorld');K=t.links.new
K(tc.outputs['Generated'],sx.inputs[0]);K(sx.outputs[2],mr.inputs[0]);K(mr.outputs[0],a.inputs[1]);K(lp.outputs['Is Glossy Ray'],mx.inputs[0]);K(b.outputs[0],mx.inputs[1]);K(a.outputs[0],mx.inputs[2]);K(mx.outputs[0],ow.inputs[0])
# --- kamera yo'li: (soniya, azimut, balandlik burchagi, masofa, nishon, fokus)
CAMK=[(0,-66,48,13.6,(-2.15,.9,.75)),(3,-62,46,12.6,(-2.2,.9,.6)),(6,-50,34,12.2,(-2.2,1,.9)),(8,-58,26,11,(-2.1,1,1)),(10.2,-64,20,8.2,(-1.9,.8,.95)),(12.2,-60,16,4.7,(-1.35,.55,.72)),(13.6,-72,24,7.6,(-2.2,1,1)),(16.4,-112,24,7.6,(-2.9,1.1,1.05)),(18.2,-70,30,11,(-2.2,1,1.1)),(21,-48,26,12.4,(-2.1,1,1.2)),(24,-46,15,12.4,(-2.05,1,1.45)),(27.5,-60,13,11.6,(-2.05,1,1.45)),(31,-66,48,13.6,(-2.15,.9,.75))]
def camera(t):
    i=max(0,min(len(CAMK)-2,sum(t>=k[0] for k in CAMK)-1));K=[CAMK[max(0,min(len(CAMK)-1,i+j))] for j in(-1,0,1,2)];h=K[2][0]-K[1][0];u=clamp((t-K[1][0])/h)
    f=lambda k:V((k[1],k[2],k[3])).to_tuple()+k[4];P0,P1,P2,P3=[np.array(f(k)) for k in K];m1=(P2-P0)/max(1e-6,K[2][0]-K[0][0])*h;m2=(P3-P1)/max(1e-6,K[3][0]-K[1][0])*h
    v=(2*u**3-3*u**2+1)*P1+(u**3-2*u*u+u)*m1+(3*u*u-2*u**3)*P2+(u**3-u*u)*m2;a,e,d=math.radians(v[0]),math.radians(v[1]),v[2];T=V(v[3:]);p=T+V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))*d
    return p,(T-p).to_track_quat('-Z','Y').to_euler(),d
cd.lens=36*1750/1080;cd.shift_x=0;cd.shift_y=-.04;cd.dof.aperture_fstop=4
# --- holat
def key(o,p,f):setattr(o,p[0],p[1]);o.keyframe_insert(p[0],frame=f)
def pose(f0):  # harakat xiralashishi uchun 3 kadr kalitlanadi
    t=f0/FPS
    for o,t0,d,off,rot,c in PARTS:
        o.animation_data_clear();o.hide_render=t<t0-.02 or t>30.6
        if o.hide_render:continue
        for f in((f0-1,f0,f0+1) if t<t0+d+.1 else(f0,)):
            k=clamp((f/FPS-t0)/d);e=(1-k)**2.4
            o.location=c+off*e;o.rotation_euler=[r*e for r in rot]
            if t<t0+d+.1:o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
    cam.animation_data_clear()
    pe=None
    for f in(f0-1,f0,f0+1):
        p,e,d=camera(f/FPS)
        if pe:e.make_compatible(pe)
        pe=e;cam.location=p;cam.rotation_euler=e;cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
        if f==f0:cd.dof.focus_distance=d*.97
    b=max(1-ease(clamp((t-3.2)/2.6)),ease(clamp((t-29)/1.2)));wv=max(1-ease(clamp((t-5)/3)),ease(clamp((t-28.6)/1.2)));bp.outputs[0].default_value=b
    for s_,v in BPV:s_.default_value=v*(.15+.85*b)*wv
    for o,p,q1,t0 in WR:
        k=max(ease(clamp((t+.25-t0*.8)/.6)),1 if t>20 else 0);o.hide_render=wv<.02 or k<.02
        if not o.hide_render:span(o,p,p.lerp(q1,k))
    x=ease(clamp((t-24.6)/1.0))*(1-ease(clamp((t-28.4)/.9)))
    for v,k in XR:v.outputs[0].default_value=x*k
    fl=clamp((t-25.4)/.18)*(1-ease(clamp((t-29)/.8)));fk=1+.12*math.sin(t*31)+.08*math.sin(t*53)
    for o in FL:
        o.hide_render=fl<=0
        if o.type=='LIGHT':o.data.energy=95*fl*fk
        else:o.scale=(1,1,1)
    ov.outputs[0].default_value=fl*1.6
    for o,e in LG:o.data.energy=e*(1-.55*b)*(1-.45*x)*(1.25 if o.data.type=='AREA' else 1)
    sc.frame_set(f0)
r=sc.render;r.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=int(A[3]);r.resolution_x,r.resolution_y=1080,1920;r.resolution_percentage=int(A[2]);c.use_adaptive_sampling=True;c.adaptive_threshold=.04;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=6;c.diffuse_bounces=2;c.glossy_bounces=3;c.transparent_max_bounces=24;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;r.use_persistent_data=True
r.use_motion_blur=True;r.motion_blur_shutter=.5;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=E_('EXP','0');r.image_settings.file_format='PNG'
for a in A[4].split(','):
    a=a.split('-')
    for i in range(int(a[0]),int(a[-1])+1):
        f=f'{OUT}/{i:04d}.png'
        if not os.path.exists(f):pose(i);r.filepath=f;bpy.ops.render.render(write_still=True)
