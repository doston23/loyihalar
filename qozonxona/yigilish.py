# "Chizmadan qozonxonagacha": MTU-3000 (5000x6700) studiyada o'zi yig'iladi. python yigilish.py <papka> <foiz> <namuna> <kadr,kadr|a-b> (24 k/s)
import os
os.environ.setdefault('HAZE_D','14');os.environ.setdefault('HAZE','0b0e12')
from umumiy import *
A=sys.argv;OUT=A[1];FPS=24
for o in list(bpy.data.objects):
    if o!=cam:bpy.data.objects.remove(o)
W,D=5.0,6.7;GZ=-.2;EV,RG=2.72,3.06   # x: chapdan o'ngga, y: old devordan mo'rilarga; yer, qirg'oq va cho'qqi balandligi
roofz=lambda x:RG-(RG-EV)*abs(x-W/2)/(W/2)
ease=lambda k:k*k*(3-2*k)
clamp=lambda k:min(1,max(0,k))
# --- materiallar. XR: "rentgen", BPV: chizma nuri
XR,BPV=[],[]
def xray(m,k=1,edge='6fc8ff'):
    t=m.node_tree;o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL');src=o.inputs[0].links[0].from_socket;q=t.nodes.new
    v=q('ShaderNodeValue');v.outputs[0].default_value=0;XR.append((v,k));tr=q('ShaderNodeBsdfTransparent');em=q('ShaderNodeEmission');em.inputs[0].default_value=rgb(edge);em.inputs[1].default_value=.26
    lw=q('ShaderNodeLayerWeight');lw.inputs[0].default_value=.06;a=q('ShaderNodeMixShader');b=q('ShaderNodeMixShader');K=t.links.new
    K(lw.outputs[1],a.inputs[0]);K(tr.outputs[0],a.inputs[1]);K(em.outputs[0],a.inputs[2]);K(v.outputs[0],b.inputs[0]);K(src,b.inputs[1]);K(a.outputs[0],b.inputs[2]);K(b.outputs[0],o.inputs[0]);return m
FRG=simple('karkas','9aa5b0',.38,.25,.15,.14,'6d6a66',3);TIL=simple('pol','6e2a1f',.42,.1,.15,.25,'4c1d16',2)
ORG=xray(simple('qozon','f0500a',.24,0,.6,.03,'a03606'),.84);BLB=xray(simple('qozon-qora','141517',.42,.35,.1),.6);BLK=simple('qora','111214',.36,.15,.25);DGR=simple('toq','2a2d31',.4,.4)
RP=simple('issiq','c40f12',.2,0,.7);GP=simple('kulrang-quvur','8f9aa5',.28,.1,.5);GAS=simple('gaz','f2b200',.24,0,.6);BP_=simple('kok-quvur','1259c0',.28,0,.6);BLV=simple('kok-klapan','123f9e',.3,.1,.5);PVC=simple('oq-quvur','e8eaec',.35,0,.3)
MET=simple('rux','b4bac0',.3,.85,0,.1);CST=simple('quyma','a9aeb2',.45,.6);BRS=simple('jez','c79a45',.25,.95);BRR=simple('gorelka-qizil','e2400f',.25,0,.6);TNK=simple('bak','d0121a',.2,0,.8);FLT=simple('filtr','0f4fc0',.25,0,.6);SLT=simple('tuz-bak','d9dcdf',.5);CAB=simple('shkaf','dfe3e6',.35,0,.3)
def panelmat(name,c,step,r):  # mayda qovurg'ali sendvich tunuka
    n=N(name);s=n('ShaderNodeSeparateXYZ',{0:n.tc.outputs['Generated']});a=n('ShaderNodeAttribute',attribute_name='ch').outputs['Fac'];f=n.math('FRACT',n.math('DIVIDE',a,step))
    return n.p(Base_Color=n.mix(n.math('GREATER_THAN',f,.93),rgb(c),rgb('11161b' if c<'8' else 'a9b0b6')),Roughness=r,Metallic=.3,Coat_Weight=.25).bump(n.math('GREATER_THAN',f,.9),.5,.008).end()
OUTP=panelmat('panel-tashqi','2b3440',.125,.34);INP=panelmat('panel-ichki','dfe3e6',.2,.45);OUTP=xray(OUTP,1);INP=xray(INP,1);WOL=xray(simple('paxta','d9b94a',.95,0,0,.4,'a88a30',8,.5,40),1);TRM=xray(simple('hoshiya','d3d8dc',.4,.1,.2),1);DOOR=xray(simple('eshik','1a1f25',.3,.35,.35),.95);RFT=xray(simple('tom','c3cad0',.35,.4,.2),1)
def emis(name,c,st,store=None):
    m=bpy.data.materials.new(name);m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=rgb(c);e.inputs[1].default_value=st;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0])
    if store is not None:store.append((e.inputs[1],st))
    return m
SCR=emis('ekran','35e0a0',2.2);LEDG=emis('led','46ff8c',5);LEDR=emis('led2','ff9a20',4);TXT=emis('chizma-yozuv','a8e6ff',1.7,BPV)
# chizma chizig'i: 'u' atributi paydo bo'lish vaqti
WIRE=emis('chizma','8fdcff',2.3,BPV);t=WIRE.node_tree;o=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL');e=o.inputs[0].links[0].from_socket;q=t.nodes.new;at_=q('ShaderNodeAttribute');at_.attribute_name='u';WT=q('ShaderNodeValue');cm=q('ShaderNodeMath');cm.operation='GREATER_THAN';WO=q('ShaderNodeValue');cn=q('ShaderNodeMath');cn.operation='SUBTRACT';cn.inputs[0].default_value=1;mx2=q('ShaderNodeMath');mx2.operation='MAXIMUM';mxs=q('ShaderNodeMixShader');tr=q('ShaderNodeBsdfTransparent')
for a_,b_ in((at_.outputs['Fac'],cm.inputs[0]),(WT.outputs[0],cm.inputs[1]),(WO.outputs[0],cn.inputs[1]),(cn.outputs[0],mx2.inputs[1]),(cm.outputs[0],mx2.inputs[0]),(mx2.outputs[0],mxs.inputs[0]),(e,mxs.inputs[1]),(tr.outputs[0],mxs.inputs[2]),(mxs.outputs[0],o.inputs[0])):t.links.new(a_,b_)
n=N('oyna2');n.p(Base_Color=rgb('151c24'),Roughness=.04,Coat_Weight=1);ov=n('ShaderNodeValue');ov.outputs[0].default_value=0;n.p(Emission_Color=rgb('ffa030'),Emission_Strength=ov.outputs[0]);WIN=xray(n.end(),.9)
n=N('studiya');s=n('ShaderNodeSeparateXYZ',{0:n.tc.outputs['Object']});bp=n('ShaderNodeValue');bp.outputs[0].default_value=0
def grid(step,w):
    r=0
    for i in(0,1):v=n.math('ABSOLUTE',n.math('SUBTRACT',n.math('FRACT',n.math('DIVIDE',s.outputs[i],step)),.5));g=n.math('GREATER_THAN',v,.5-w/step);r=n.math('MAXIMUM',r,g) if i else g
    return r
g=n.math('ADD',n.math('MULTIPLY',grid(.25,.004),.3),grid(1.25,.007))
n.p(Base_Color=n.mix(bp.outputs[0],rgb('868b92'),rgb('0c2233')),Roughness=n.math('ADD',.5,n.math('MULTIPLY',n.noise(1.2,6),.12)),Specular_IOR_Level=.35,Emission_Color=n.mix(g,rgb('0a2a40'),rgb('2f7ba3')),Emission_Strength=n.math('MULTIPLY',bp.outputs[0],.3));FLR=n.end()
m=B('yer');m.box(FLR,120,120,.1,0,0,GZ-.05);m.end()
# --- qismlar: (obyekt, boshlanish, davomiylik, siljish, burilish, markaz)
PARTS=[];rr=random.Random(11)
def part(m,t,d,off,rot=(0,0,0),bev=.004,ch=None):
    vs=[V(p) for p in m.v];c=(V([min(p[i] for p in vs) for i in(0,1,2)])+V([max(p[i] for p in vs) for i in(0,1,2)]))/2
    m.v=[tuple(p-c) for p in vs];o=m.end(bev);o.location=c
    if ch:o.data.attributes.new('ch','FLOAT','POINT').data.foreach_set('value',[ch(p) for p in vs])
    PARTS.append((o,t,d,V(off),rot,c));return o
def fly(x,y,z):return(x+rr.uniform(-.6,.6),y+rr.uniform(-.6,.6),z)
def spin(a=1.):return tuple(rr.uniform(-a,a) for _ in range(3))
def bar(mat,a,b,w,h,t,d,off,rot=None):
    a,b=V(a),V(b);v=b-a;m=B('bar');m.box(mat,v.length,w,h,*((a+b)/2),v.to_track_quat('X','Z').to_matrix());return part(m,t,d,off,rot or spin(.8))
def bend(m,mat,pts,r,k=28,R0=None):  # burilishlari yumaloq quvur
    pts=[V(p) for p in pts];R0=R0 or r*1.7;P_=[pts[0]]
    for i in range(1,len(pts)-1):
        p=pts[i];a=(pts[i-1]-p);b=(pts[i+1]-p);d_=min(R0,a.length*.5,b.length*.5);a=p+a.normalized()*d_;b=p+b.normalized()*d_
        P_+=[a*(1-u)**2+p*2*u*(1-u)+b*u*u for u in np.linspace(0,1,11)]
    P_.append(pts[-1]);P_=[p for i,p in enumerate(P_) if not i or (p-P_[i-1]).length>1e-4]
    T_=[(P_[min(i+1,len(P_)-1)]-P_[max(i-1,0)]).normalized() for i in range(len(P_))];u=T_[0].orthogonal().normalized();vs=[]
    for p,tt in zip(P_,T_):u=(u-tt*u.dot(tt)).normalized();w_=tt.cross(u);vs+=[p+(u*math.cos(a)+w_*math.sin(a))*r for a in np.linspace(0,2*math.pi,k,endpoint=False)]
    L_=len(P_);m.add(mat,vs,[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(L_-1) for j in range(k)]+[list(range(k)),list(range((L_-1)*k,L_*k))])
AX={'X':MX.Rotation(math.pi/2,4,'Y'),'Y':MX.Rotation(-math.pi/2,4,'X'),'Z':MX()}
def flg(m,mat,p,ax,r,h=.022,k=8):
    M=MX.Translation(p)@AX[ax];m.lathe(mat,[(.0001,-h),(r,-h),(r,h),(.0001,h)],M,36)
    for a in np.linspace(0,2*math.pi,k,endpoint=False):m.lathe(CHR,[(.0001,-h-.014),(.012,-h-.014),(.012,h+.014),(.0001,h+.014)],M@MX.Translation((r*.86*math.cos(a),r*.86*math.sin(a),0)),6)
def butter(m,p,ax,r,fm,hd=(0,-1,0)):  # ko'k "kapalak" klapan ikki flanes orasida
    p=V(p);d=V({'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}[ax]);R_=r*1.45;flg(m,fm,p-d*.055,ax,R_);flg(m,fm,p+d*.055,ax,R_);m.lathe(BLV,[(.0001,-.03),(R_*.9,-.03),(R_*.9,.03),(.0001,.03)],MX.Translation(p)@AX[ax],36)
    h=V(hd);m.tube(BLV,p,p+h*(R_+.09),.022);m.tube(BLK,p+h*(R_+.08),p+h*(R_+.12),.035);m.tube(BLK,p+h*(R_+.1),p+h*(R_+.1)+(d if abs(d.z)<.5 else V((0,0,1)))*.2+h*.04,.012)
def gauge(m,p,s_=.05):m.lathe(BLK,[(.0001,-.02),(s_,-.02),(s_,.02),(s_*.88,.024)],MX.Translation(p)@MX.Rotation(math.pi/2,4,'X'),24);m.lathe(WHT,[(s_*.88,.02),(.0001,.02)],MX.Translation(p)@MX.Rotation(math.pi/2,4,'X'),24)
# 1) ikki blokning pol karkasi va plitalari
i=0
for bx in(0,2.5):
    for x in(.05,1.25,2.45):bar(FRG,(bx+x,0,-.08),(bx+x,D,-.08),.1,.16 if x!=1.25 else .1,1.6+i*.13,.8,fly((bx+x-2.5)*2,-1,2.6));i+=1
    for k in range(9):y=.05+k*(D-.1)/8;bar(FRG,(bx+.1,y,-.08),(bx+2.4,y,-.08),.09,.14,2.1+k*.1+bx*.06,.7,fly(-4 if bx==0 else 4,(y-3)*.6,2))
    for k in range(7):
        for j in(0,1):m=B('list');m.box(TIL,1.25-.012,D/7-.012,.012,bx+.625+j*1.25,(k+.5)*D/7,.006);part(m,3.2+k*.1+j*.06+bx*.08,.65,fly(-3 if bx==0 else 3,-1,3),spin(1.2),.001)
# 2) ustunlar, kosinkalar, ko'tarish quloqlari
PY=(.05,1.6,3.35,5.1,D-.05);PX=(.05,2.44,2.56,W-.05)
for a,x in enumerate(PX):
    for b,y in enumerate(PY):
        h=roofz(x)-.1;m=B('ustun');m.box(FRG,.1,.1,h,x,y,h/2)
        for sy in((1,) if b==0 else(-1,) if b==4 else(-1,1) if b in(1,3) else()):
            for z,sz in((.012,1),(h,-1)):q_=[(y,z),(y+sy*.3,z),(y,z+sz*.3)];m.add(FRG,[(x+dx,p,r_) for dx in(-.006,.006) for p,r_ in q_],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)])
        if b in(1,3) and a in(0,3):
            z=h+.02;m.box(FRG,.02,.13,.3,x+(-.05 if a==0 else .05),y,z+.02);m.lathe(FRG,[(.03,-.01),(.065,-.01),(.065,.01),(.03,.01),(.03,-.01)],MX.Translation((x+(-.05 if a==0 else .05),y,z+.2))@AX['X'],24)
        part(m,4.3+a*.18+b*.1,.8,fly((x-2.5)*1.4,(y-3)*.5,3),spin(.9))
for a,x in enumerate(PX):bar(FRG,(x,0,roofz(x)-.07),(x,D,roofz(x)-.07),.1,.1,17.0+a*.125,.8,fly((x-2.5)*1.5,0,3))
for a,x in enumerate((.05,W-.05)):bar(FRG,(x,.1,1.25),(x,D-.1,1.25),.05,.06,5.7+a*.1,.7,fly((x-2.5)*2,0,.5))
bar(FRG,(.1,D-.05,1.25),(W-.1,D-.05,1.25),.05,.06,5.8,.7,fly(0,5,.5))
for k in range(8):
    y=.05+k*(D-.1)/7
    for a,(x0,x1) in enumerate(((.05,2.44),(2.56,W-.05))):bar(FRG,(x0,y,roofz(x0)-.05),(x1,y,roofz(x1)-.05),.05,.06,17.4+k*.125+a*.06,.7,fly(-3+a*6,0,2.6))
for a,x in enumerate((1.25,3.75)):bar(FRG,(x,.05,roofz(x)-.05),(x,D-.05,roofz(x)-.05),.05,.05,18.5+a*.125,.6,fly(0,-3,3))
# 3) qozonlar: to'q sariq qoplama, qora old eshik va tutun qutisi
FL=[];QZ=[(.86,2.86,6.1,1.52,1.78,.46),(3.26,3.36,5.7,1.25,1.42,.4)]  # o'q x, old y, orqa y, eni, balandligi, mo'ri diametri
im=bpy.data.images.load(HERE+'/logo.png');lm=bpy.data.materials.new('logo');lm.use_nodes=True;t_=lm.node_tree;p_=next(n for n in t_.nodes if n.type=='BSDF_PRINCIPLED');ti=t_.nodes.new('ShaderNodeTexImage');ti.image=im;t_.links.new(ti.outputs[0],p_.inputs['Base Color']);t_.links.new(ti.outputs[1],p_.inputs['Alpha']);p_.inputs['Roughness'].default_value=.3
INNER=[]   # qozon ichi: qoplama yopilgach yashiriladi
def boiler(q,L):   # tag -> o't quvuri -> halqalar -> tutun quvurlari -> qoplama -> eshik -> boltlar; L: birinchi qism tushishi
    x,y0,y1,w,h,df=q;a,b=y0+.42,y1-.52;zc=.06+h/2;yc=(a+b)/2;P=lambda m,l,off,rot=(0,0,0),bev=.006:part(m,l-.6,.8,off,rot,bev);IN=lambda *k,**e:INNER.append(P(*k,**e));zo=.62*h/1.78+.1;R_=w*.37
    m=B('qozon-tag');m.box(BLB,w-.16,y1-y0-.1,.1,x,(y0+y1)/2,.07);[m.box(BLK,w-.2,.08,.12,x,y,.17) for y in np.linspace(a+.15,b-.15,4)];P(m,L,(0,-5,1.5))
    m=B('ot-quvur');m.lathe(MET,[(R_*.72,0),(R_*.72,b-a-.1),(R_*.66,b-a-.1),(R_*.66,0),(R_*.72,0)],MX.Translation((x,a+.05,zo))@AX['Y'],48);IN(m,L+.25,(0,-6,.6),(0,2.5,0))
    n_=9
    for j in range(n_):
        y=a+.12+j*(b-a-.24)/(n_-1);m=B('halqa');mt=BRS if j%3==1 else CST;m.lathe(mt,[(R_*.76,-.03),(R_*1.02,-.03),(R_*1.06,0),(R_*1.02,.03),(R_*.76,.03),(R_*.76,-.03)],MX.Translation((x,y,zo))@AX['Y'],52)
        for u in np.linspace(0,2*math.pi,18,endpoint=False):m.lathe(MET,[(.0001,-.042),(.02,-.042),(.02,.042),(.0001,.042)],MX.Translation((x+R_*.9*math.cos(u),y,zo+R_*.9*math.sin(u)))@AX['Y'],8)
        sg=1 if (j%2==0)==(x<2.5) else -1;IN(m,L+.5+j*.125,(sg*rr.uniform(2.2,3.6),-rr.uniform(3,5.5),rr.uniform(.8,3)),(rr.uniform(-2.5,2.5),0,rr.uniform(-2.5,2.5)),bev=.002)
    for g in range(4):
        m=B('tutun-quvur')
        for c_ in range(7):px=x-w*.36+w*.72*c_/6;pz=zo+R_*1.12+.09+g*.1;m.tube(BRS if g==1 else MET,(px,a,pz),(px,b,pz),.034,k=16) if pz<h-.02 else None
        if m.v:IN(m,L+1.625+g*.125,(0,-6.5,.5+g*.3))
    for sx,l in((1,2.0),(-1,2.125)):
        m=B('qoplama');m.box(ORG,.05,b-a,h-.06,x+sx*(w/2-.025),yc,zc+.03);m.box(BLB,.052,.006,h-.08,x+sx*(w/2-.022),a+(b-a)*.5,zc+.03);m.box(CAB,.012,.2,.14,x+sx*(w/2+.005),a+.25,h-.2);P(m,L+l,(sx*3.2 if (sx>0)==(x>2.5) else 0,-3 if (sx>0)==(x>2.5) else -7,1.5),(0,sx*.6,0))
        me=bpy.data.meshes.new('belgi');s_=h*.2;c=V((x+sx*(w/2+.004),a+(b-a)*.27,zc+.12));me.from_pydata([(0,-sx*s_,-s_),(0,sx*s_,-s_),(0,sx*s_,s_),(0,-sx*s_,s_)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
        for l_,u_ in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[l_].uv=u_
        me.materials.append(lm);o=bpy.data.objects.new('belgi',me);col.objects.link(o);o.location=c;PARTS.append((o,L+2.65,.8,V((sx*2.5,-1,1)),(0,0,2),c))
    m=B('qoplama');m.box(ORG,w,b-a,.05,x,yc,h+.035);m.box(BLB,w-.1,b-a+.06,.03,x,yc,h+.075)
    for y in(a+.12,b-.12):m.lathe(BLK,[(.045,-.015),(.1,-.015),(.1,.015),(.045,.015),(.045,-.015)],MX.Translation((x,y,h+.16))@AX['Y'],24);m.box(BLK,.2,.03,.06,x,y,h+.09)
    P(m,L+2.25,(0,-5.5,1.2),(.5,0,0))
    m=B('tutun-quti');m.box(BLB,w-.1,.5,h-.1,x,b+.24,zc);m.lathe(BLK,[(df/2+.05,-.02),(df/2+.05,.03),(df/2-.01,.03)],MX.Translation((x,b+.49,h*.7))@AX['Y'],40);m.lathe(WHT,[(.0001,0),(df/2,0),(df/2,.02),(.0001,.02)],MX.Translation((x,b+.49,h*.26+.06))@AX['Y']@MX.Scale(.55,4),32);P(m,L+2.25,(0,5,1.5),(0,0,.8),.012)
    m=B('qozon-eshik');m.box(BLB,w-.12,.24,h-.12,x,a-.1,zc);m.box(BLB,w-.02,.12,h-.02,x,a-.28,zc)
    for sx in(-1,1):
        for z in(.3,.72):m.box(BLK,.09,.2,.16,x+sx*(w/2-.02),a-.2,z*h+.06);m.tube(CHR,(x+sx*(w/2-.02),a-.32,z*h+.06),(x+sx*(w/2-.02),a-.02,z*h+.06),.018)
    P(m,L+2.5,(0,-5,1.4),(-.7,0,.6),.012)
    for g in range(4):   # eshik boltlari
        m=B('bolt');sx=-1 if g%2 else 1
        for z in np.linspace(.14,.86,5):zz=(z*.5+(.5 if g>1 else 0))*h*.94+.09;m.lathe(CHR,[(.0001,.0),(.03,0),(.03,-.028),(.0001,-.034)],MX.Translation((x+sx*(w/2-.07),a-.34,zz))@AX['Y'],6)
        P(m,L+2.625+g*.125,(sx*.8,-3,.5),(0,4,0),0)
    zf=.62*h/1.78+.1;r0=.26*w/1.52;l0=(b-a)*.72
    for r,l,cc,st in((r0,l0,'ff4a08',2.2),(r0*.72,l0*.84,'ff8416',7),(r0*.45,l0*.34,'4f9dff',9)):
        mm=emis('olov',cc,st);mm.node_tree.nodes.new('ShaderNodeValue');T_=mm.node_tree;o_=next(n for n in T_.nodes if n.type=='OUTPUT_MATERIAL');em=o_.inputs[0].links[0].from_socket;ly=T_.nodes.new('ShaderNodeLayerWeight');ly.inputs[0].default_value=.35;tr_=T_.nodes.new('ShaderNodeBsdfTransparent');mi=T_.nodes.new('ShaderNodeMixShader');T_.links.new(ly.outputs[1],mi.inputs[0]);T_.links.new(em,mi.inputs[1]);T_.links.new(tr_.outputs[0],mi.inputs[2]);T_.links.new(mi.outputs[0],o_.inputs[0])
        m=B('olov');m.lathe(mm,[(.0001,0)]+[(r*(math.sin(math.pi*min(1,.14+u*.86))**.7)*(1+.07*math.sin(u*19+r*40))+.001,u*l) for u in np.linspace(0,1,30)],MX.Translation((0,0,0))@AX['Y'],36);o=m.end();o.location=(x,a-.1,zf);o.visible_shadow=False;FL.append(o)
    for u in(.25,.6):l=bpy.data.lights.new('ol','POINT');l.color=(1,.42,.12);l.shadow_soft_size=.25;o=bpy.data.objects.new('ol',l);col.objects.link(o);o.location=(x,a+(b-a)*u,zf+.25);o['e']=130*w/1.5;FL.append(o)
for q,t in zip(QZ,(6.5,6.625)):boiler(q,t)
# 4) gaz gorelkalari: flanes, quyma bo'yin, kulrang halqa, qizil baraban, qora dvigatel
def burner(q,t,s_):
    x,y0,_,w,h,_=q;zf=.62*h/1.78+.1;M=MX.Translation((x,y0+.08,zf))@MX.Rotation(math.pi/2,4,'X')@MX.Scale(s_,4);m=B('gorelka');bx=lambda mt,a,b,c,p:m.add(mt,[M@(V(p)+V((i_*a/2,j_*b/2,k_*c/2))) for k_ in(-1,1) for j_ in(-1,1) for i_ in(-1,1)],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)])
    bx(CST,.44,.44,.03,(0,0,.035));bx(GAS,.47,.47,.012,(0,0,.016));m.lathe(CST,[(.17,.05),(.15,.1),(.15,.24),(.2,.3),(.2,.34)],M,40)
    part(m,t-.35,.9,(-.6,-3.4,1.2),(0,2.4,.6),.004);m=B('gorelka-baraban');bx=lambda mt,a,b,c,p:m.add(mt,[M@(V(p)+V((i_*a/2,j_*b/2,k_*c/2))) for k_ in(-1,1) for j_ in(-1,1) for i_ in(-1,1)],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)])
    m.lathe(CST,[(.0001,.33),(.3,.33),(.33,.36),(.33,.44),(.3,.47)],M@MX.Translation((0,-.02,0)),56);m.lathe(BRR,[(.29,.46),(.29,.78),(.27,.86),(.2,.9),(.0001,.905)],M@MX.Translation((0,-.02,0)),56)
    for k in range(6):m.lathe(BLK,[(.292,.52+k*.035),(.296,.522+k*.035),(.296,.53+k*.035),(.292,.532+k*.035)],M@MX.Translation((0,-.02,0)),56)
    part(m,t,.9,(.7,-3.8,.9),(0,2.6,.5),.004);m=B('gorelka-motor')
    bx(BLK,.26,.02,.3,(0,.27,.64));bx(SCR,.1,.006,.06,(-.04,.283,.7));m.lathe(LEDG,[(.0001,.004),(.012,.004)],M@MX.Translation((.06,.282,.7))@MX.Rotation(-math.pi/2,4,'X'),12)
    M2=M@MX.Translation((-.3,-.16,.3))@MX.Rotation(0,4,'Y');m.lathe(BLK,[(.0001,.0),(.1,0),(.1,.3),(.08,.33),(.0001,.33)],M2,32)
    for k in range(10):m.lathe(BLK,[(.1,.03+k*.026),(.112,.032+k*.026),(.112,.04+k*.026),(.1,.042+k*.026)],M2,32)
    bx(CAB,.13,.1,.12,(-.12,.2,.2));m.tube(BRS,M@V((.12,.1,.19)),M@V((.36,.1,.19)),.05*s_,k=20)
    part(m,t+.25,.9,(-1.6,-3,1.4),(1.2,0,1.6),.004);return M@V((.36,.1,.19))
G0=[burner(q,t,s_) for q,t,s_ in zip(QZ,(9.85,10.35),(1.05,.92))]
# 5) gaz: katta sariq kollektor va har gorelkaga tushuvchi yo'l
YG,ZG=1.575,2.12
m=B('gaz-koll');m.tube(GAS,(-.22,YG,ZG),(4.35,YG,ZG),.13,k=40);m.lathe(GAS,[(.13,0),(.11,.05),(.06,.075),(.0001,.08)],MX.Translation((4.35,YG,ZG))@AX['X'],36);flg(m,GAS,(-.2,YG,ZG),'X',.18)
for x in(.4,2.35,4.0):m.box(FRG,.05,.3,.04,x,YG,ZG-.15)
part(m,11.3,.9,(-7,0,.6),(0,0,0),.002)
for k,(p,q) in enumerate(zip(G0,QZ)):
    m=B('gaz-yoli');x=p.x+.2;yv=YG;r_=.034 if k==0 else .03;bend(m,GAS,[(x,yv,ZG),(x,yv,p.z),(x,p.y,p.z),p],r_,20,.09)
    for z in(1.86,1.2):m.lathe(MET,[(.0001,-.05),(.05,-.05),(.062,0),(.05,.05),(.0001,.05)],MX.Translation((x,yv,z)),20);flg(m,MET,(x,yv,z+.07),'Z',.07,.01,4);flg(m,MET,(x,yv,z-.07),'Z',.07,.01,4)
    m.box(GAS,.02,.17,.014,x,yv-.1,1.2);m.lathe(CST,[(.0001,-.05),(.09,-.05),(.115,-.02),(.115,.02),(.09,.05),(.0001,.05)],MX.Translation((x,yv,1.53))@MX.Rotation(math.pi/2,4,'X'),36);m.lathe(MET,[(.0001,.05),(.045,.05),(.045,.075),(.0001,.075)],MX.Translation((x,yv,1.53))@MX.Rotation(math.pi/2,4,'X'),24)
    bend(m,GAS,[(x,yv,1.94),(x+.17,yv,1.94),(x+.17,yv,1.05),(x,yv,1.05)],.011,10,.05);gauge(m,(x+.17,yv-.05,1.72),.04);m.box(BLK,.1,.09,.13,(x+p.x)/2+.1,(yv+p.y)/2,p.z+.07);part(m,11.9+k*.3,.8,(1.4,-2.6,1.6),(.5,0,.8),.002)
# 6) isitish quvurlari: qizil uzatish, kulrang qaytish
R1,ZR,ZQ=.13,2.36,2.42;YS,YQ=5.12,3.9
for k,(q,ys,yq) in enumerate(((QZ[0],YS,YQ),(QZ[1],YS-.02,YQ+.02))):
    for nm,mt,y,zt in(('s',RP,ys,ZR),('q',GP,yq,ZQ)):
        m=B('ulama');zz=q[4]+.1;m.tube(mt,(q[0],y,zz-.02),(q[0],y,zt),.085,k=30);butter(m,(q[0],y,zz+.17),'Z',.085,mt);part(m,13.0+k*.2+(nm=='q')*.15,.7,(0,0,3),(0,0,1.5),.002)
    m=B('saqlagich')
    for dx in(-.08,.08):m.tube(RP,(q[0]+dx,4.55,q[4]+.08),(q[0]+dx,4.55,q[4]+.2),.022);m.lathe(BRS,[(.0001,0),(.035,0),(.035,.06),(.022,.08),(.026,.2),(.012,.24),(.0001,.24)],MX.Translation((q[0]+dx,4.55,q[4]+.2)),20)
    part(m,13.8+k*.1,.6,(0,0,2.4),(0,0,2),.001)
XR_=4.62;m=B('qizil');bend(m,RP,[(QZ[0][0]-.12,YS,ZR),(XR_,YS,ZR),(XR_,YS-.0,1.72),(XR_,1.62,1.72),(XR_,1.62,.42),(W+.28,1.62,.42)],R1,40,.26);butter(m,(XR_,1.62,.95),'Z',R1,RP,(-1,0,0));m.lathe(RP,[(R1,0),(.1,-.05),(.0001,-.08)],MX.Translation((QZ[0][0]-.12,YS,ZR))@AX['X'],36);flg(m,RP,(2.5,YS,ZR),'X',.19)
for y in(2.05,2.35):m.tube(BRS,(XR_,y,1.84),(XR_,y,1.95),.012);gauge(m,(XR_,y,2.0),.055)
part(m,13.9,1.0,(5.5,.6,1.6),(0,0,-.35),.001)
YM,ZM=.78,.52;PXN=(2.88,3.42,3.96)
m=B('kollektor');m.tube(GP,(2.66,YM,ZM),(4.35,YM,ZM),.13,k=40);m.lathe(GP,[(.13,0),(.11,-.05),(.0001,-.08)],MX.Translation((2.66,YM,ZM))@AX['X'],36);flg(m,GP,(4.36,YM,ZM),'X',.2)
for x in(2.8,4.15):m.box(FRG,.08,.08,ZM-.13,x,YM,(ZM-.13)/2);m.box(FRG,.16,.2,.012,x,YM,.02)
part(m,14.4,.8,(1,-4,.6),(0,0,.5),.002)
m=B('filtr');m.lathe(BLV,[(.0001,0),(.19,0),(.19,.04),(.13,.05),(.13,.3),(.19,.31),(.19,.35),(.0001,.35)],MX.Translation((4.385,YM,ZM))@AX['X'],36);m.tube(BLV,(4.52,YM,ZM),(4.42,YM-.12,ZM-.24),.09,k=28);m.tube(BLV,(4.425,YM-.115,ZM-.23),(4.41,YM-.135,ZM-.27),.12,k=28);m.tube(GP,(4.73,YM,ZM),(W+.28,YM,ZM),.13,k=40);gauge(m,(4.85,YM-.04,ZM+.26),.055);m.tube(BRS,(4.85,YM,ZM+.1),(4.85,YM,ZM+.22),.012);part(m,14.9,.8,(5,-1,.4),(1,0,0),.003)
for k,x in enumerate(PXN):
    m=B('nasos');m.tube(GP,(x,YM,ZM+.1),(x,YM,2.3),.055,k=26);butter(m,(x,YM,ZM+.27),'Z',.055,GP,(-1,0,0));z=1.08
    m.lathe(BLK,[(.055,-.17),(.1,-.12),(.13,-.04),(.13,.04),(.1,.12),(.055,.17)],MX.Translation((x,YM,z)),36);m.lathe(BLK,[(.0001,.0),(.14,0),(.14,.06),(.115,.09),(.115,.36),(.09,.39),(.0001,.39)],MX.Translation((x,YM-.06,z))@MX.Rotation(math.pi/2,4,'X'),40)
    for j in range(12):m.lathe(BLK,[(.115,.11+j*.02),(.127,.112+j*.02),(.127,.118+j*.02),(.115,.12+j*.02)],MX.Translation((x,YM-.06,z))@MX.Rotation(math.pi/2,4,'X'),40)
    m.lathe(BRR,[(.142,.02),(.142,.045)],MX.Translation((x,YM-.06,z))@MX.Rotation(math.pi/2,4,'X'),40);m.box(BLK,.14,.13,.1,x,YM-.28,z+.15);m.box(SCR,.05,.004,.03,x,YM-.347,z+.16)
    for zz in(1.42,1.78):butter(m,(x,YM,zz),'Z',.055,GP,(-1,0,0))
    part(m,15.2+k*.28,.8,(-.8+k*.8,-3.4,1.2),(.4,0,1.2),.002)
m=B('kulrang');bend(m,GP,[(W-.42,YM,2.42),(2.2,YM,2.42),(2.2,YQ,2.42)],R1,40,.26);m.tube(GP,(QZ[0][0]-.12,YQ,ZQ),(QZ[1][0]+.12,YQ,ZQ),R1,k=40);[m.lathe(GP,[(R1,0),(.1,.05),(.0001,.08)],MX.Translation((x,y,z))@AX['X']@MX.Rotation(0 if s_>0 else math.pi,4,'X'),36) for x,y,z,s_ in((QZ[0][0]-.12,YQ,ZQ,-1),(QZ[1][0]+.12,YQ,ZQ,1),(W-.42,YM,2.42,1))];flg(m,GP,(2.2,2.7,2.42),'Y',.19);part(m,16.1,.9,(0,-1.5,4.5),(0,.4,0),.001)
# 7) baklar, suv tayyorlash, shkaf
def tank(x,y,r,h,t):
    m=B('bak');M=MX.Translation((x,y,0));z0,z1=.32,.32+h;m.lathe(TNK,[(.0001,z0)]+[(r*math.sin(a),z0+r*.6*(1-math.cos(a))) for a in np.linspace(.15,math.pi/2,10)]+[(r*math.cos(a),z1-r*.6*(1-math.sin(a))) for a in np.linspace(0,1.45,10)]+[(.0001,z1)],M,48);m.lathe(TNK,[(r,(z0+z1)/2-.01),(r+.008,(z0+z1)/2),(r,(z0+z1)/2+.01)],M,48)
    for a in(.6,2.7,4.8):m.tube(TNK,(x+r*.82*math.cos(a),y+r*.82*math.sin(a),.012),(x+r*.78*math.cos(a),y+r*.78*math.sin(a),z0+.2),.02)
    m.lathe(CHR,[(.0001,z1+.05),(.022,z1+.05),(.022,z1-.02)],M,16);m.box(WHT,.14,.004,.1,x,y-r-.001,(z0+z1)/2+.15);part(m,t,.8,(-1,-3.6,.8),(0,0,2.4),.002)
tank(4.5,3.0,.3,.92,16.6);tank(4.5,2.28,.3,.92,16.85);tank(2.05,2.3,.19,.6,17.05)
m=B('suv');x,y=2.05,.42;m.lathe(FLT,[(.0001,.03),(.14,.03),(.17,.1),(.17,1.32),(.15,1.42),(.06,1.48),(.0001,1.48)],MX.Translation((x,y,0)),44);m.lathe(BLK,[(.19,.0),(.19,.16),(.17,.17)],MX.Translation((x,y,0)),36);m.box(BLK,.2,.2,.16,x,y,1.56);m.box(SCR,.09,.005,.05,x,y-.103,1.57)
m.box(SLT,.36,.36,.62,1.52,.4,.33);m.box(BLK,.38,.38,.05,1.52,.4,.66);part(m,17.2,.8,(-1.5,-3.6,.6),(0,0,1.2),.008)
m=B('suv-nasos');m.box(MET,.46,.24,.03,.85,.5,.05);m.lathe(BLK,[(.0001,0),(.1,0),(.1,.24),(.08,.27),(.0001,.27)],MX.Translation((.82,.5,.19))@AX['X']@MX.Rotation(math.pi,4,'X'),32);m.lathe(BRR,[(.0001,0),(.115,0),(.115,.05),(.0001,.05)],MX.Translation((.82,.5,.19))@AX['X'],32);m.lathe(BLK,[(.0001,.05),(.11,.05),(.09,.14),(.0001,.14)],MX.Translation((.82,.5,.19))@AX['X'],32)
bend(m,BP_,[(.96,.5,.19),(1.2,.5,.19),(1.2,.18,.19),(1.2,.18,1.25),(1.9,.18,1.25),(1.9,.3,1.55)],.024,16,.07);bend(m,PVC,[(2.15,.3,1.55),(2.15,.18,1.75),(1.0,.18,1.75),(1.0,.18,2.2)],.024,16,.07);part(m,17.45,.8,(-2.5,-2.6,.6),(0,0,-1),.003)
m=B('shkaf');m.box(CAB,.22,.6,.85,.22,.85,1.45);m.box(CAB,.012,.55,.8,.336,.85,1.45);m.box(BLK,.01,.26,.17,.345,.85,1.65);m.box(SCR,.006,.23,.14,.351,.85,1.65)
for k,mt in enumerate((LEDG,LEDG,LEDR)):m.lathe(mt,[(.0001,.012),(.017,.012),(.017,0)],MX.Translation((.342,.75+k*.1,1.45))@AX['X'],16)
part(m,17.6,.8,(-3.6,-1,.8),(0,0,1.4),.005)
# 8) mo'rilar: gorizontal tutun yo'li, asos, qizil-oq ustun
STK=[]
for k,(q,H_) in enumerate(zip(QZ,(6.6,6.0))):
    x,y1,h,df=q[0],q[2],q[4],q[5];r=df/2;z=h*.7;yc=D+1.5;m=B('mori-yol');m.tube(MET,(x,y1-.03,z),(x,yc,z),r*.92,k=44);[m.lathe(MET,[(r*.92,-.02),(r*1.0,-.015),(r*1.0,.015),(r*.92,.02)],MX.Translation((x,y,z))@AX['Y'],44) for y in(y1+.3,D+.35,D+.9)];part(m,17.9+k*.2,.8,(0,5,.8),(0,0,0),.001)
    m=B('mori-asos');m.box(CON,1.1,1.1,.12,x,yc,GZ+.06);[m.tube(FRG,(x+a*.48,yc+b*.48,GZ+.12),(x+a*r*.75,yc+b*r*.75,.75),.03) for a in(-1,1) for b in(-1,1)];m.lathe(FRG,[(r*1.5,GZ+.12),(r*1.5,GZ+.15),(r,GZ+.15)],MX.Translation((x,yc,0)),44);part(m,18.0+k*.2,.8,(0,4,1.5),(0,0,.6),.004)
    nb=6;z0=GZ+.15;hb=(H_-z0)/nb
    for j in range(nb):m=B('mori');M=MX.Translation((x,yc,0));mt=RP if (nb-j)%2 else WHT;m.lathe(mt,[(r-.012,z0+j*hb+.004),(r,z0+j*hb+.004),(r,z0+(j+1)*hb),(r-.012,z0+(j+1)*hb)],M,48);m.lathe(mt,[(r,z0+j*hb+.004),(r+.022,z0+j*hb+.004),(r+.022,z0+j*hb+.03),(r,z0+j*hb+.03)],M,48);part(m,18.3+k*.2+j*.16,.7,(0,1.5,5),(0,0,0),.001)
    m=B('mori-soyabon');m.lathe(MET,[(.0001,H_+.42),(r*1.7,H_+.2),(r*1.7,H_+.18),(.0001,H_+.36)],M,44);[m.tube(MET,(x+r*.9*math.cos(a),yc+r*.9*math.sin(a),H_-.05),(x+r*1.2*math.cos(a),yc+r*1.2*math.sin(a),H_+.25),.012) for a in(.5,2.6,4.7)];part(m,19.5+k*.2,.6,(0,0,3),(0,0,1),.001)
# 9) sendvich-panellar: ichi oq, orasi mineral paxta, tashqarisi to'q kulrang
TH=.09
def spanel(o,u,nn,a,b,z0,z1,t,off,rot=(0,0,0),holes=()):  # o+u*p, nn tashqariga
    o,u,nn=V(o),V(u),V(nn);f=lambda p,z,d:o+u*p+nn*d+V((0,0,z));Z=lambda z,p:z(p) if callable(z) else z;m=B('panel');mid=[W/2] if callable(z1) and a<W/2<b else []
    xs=[a+.004]+mid+[b-.004];segs=list(zip(xs,xs[1:]))
    for p0,p1 in segs:
        q=[(p0,z0),(p1,z0),(p1,Z(z1,p1)),(p0,Z(z1,p0))];m.add(OUTP,[f(p,z,TH) for p,z in q]+[f(p,z,TH-.004) for p,z in q],[(0,1,2,3),(4,5,6,7)]);m.add(INP,[f(p,z,0) for p,z in q]+[f(p,z,.004) for p,z in q],[(0,1,2,3),(4,5,6,7)])
        vs=[f(p,z,d) for d in(.004,TH-.004) for p,z in q];m.add(WOL,vs,[(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)])
    return part(m,t,.75,off,rot,0,lambda p:(p-o).dot(u))
zb=GZ+.02
RF=lambda p:roofz(p)-.02
# orqa va o'ng devor
for k in range(5):spanel((0,D,0),(1,0,0),(0,1,0),k,k+1,zb,RF,20.0+k*.1,(0,5,1),(.4,0,0))
YW=[i*D/7 for i in range(8)]
for k in range(7):spanel((W,0,0),(0,1,0),(1,0,0),YW[k],YW[k+1],zb,EV-.02,20.5+k*.1,(5.5,0,1),(0,.4,0))
# old devor: oyna 3.46–4.35
F=((0,0,0),(1,0,0),(0,-1,0));wx0,wx1,wz0,wz1=3.46,4.36,1.25,2.15
for k,(a,b) in enumerate(((0,1),(1,2),(2,3),(3,wx0),(wx1,W))):spanel(*F,a,b,zb,RF,21.3+k*.1,(0,-6,.8),(-.4,0,0))
spanel(*F,wx0,wx1,zb,wz0,21.6,(0,-6,.8),(-.4,0,0));spanel(*F,wx0,wx1,wz1,RF,21.7,(0,-5,2),(-.4,0,0))
def window(o,u,nn,a,b,t,off):
    o,u,nn=V(o),V(u),V(nn);m=B('oyna');R3=MX((u,nn,V((0,0,1)))).transposed();c=lambda p,z,d:tuple(o+u*p+nn*d+V((0,0,z)));w_=b-a;h_=wz1-wz0
    m.box(WIN,w_-.1,.02,h_-.1,*c((a+b)/2,(wz0+wz1)/2,.05),R3)
    for p in(a+.03,(a+b)/2,b-.03):m.box(TRM,.06,.1,h_,*c(p,(wz0+wz1)/2,.05),R3)
    for z in(wz0+.03,wz1-.03):m.box(TRM,w_,.1,.06,*c((a+b)/2,z,.05),R3)
    m.box(TRM,w_+.1,.2,.02,*c((a+b)/2,wz0-.01,.12),R3);part(m,t,.8,off,(0,0,.5),.004)
window(*F,wx0,wx1,22.3,(0,-4,.4))
# chap devor: eshik .5–1.4, oyna 1.75–2.6
Lw=((0,0,0),(0,1,0),(-1,0,0))
for k,(a,b) in enumerate(((0,.5),(1.4,1.85),(2.7,3.6),(3.6,4.6),(4.6,5.6),(5.6,D))):spanel(*Lw,a,b,zb,EV-.02,21.8+k*.1,(-6,0,1),(0,-.4,0))
spanel(*Lw,.5,1.4,2.1,EV-.02,22.2,(-5,0,1.5),(0,-.4,0));spanel(*Lw,1.85,2.7,zb,wz0,22.2,(-6,0,.5),(0,-.4,0));spanel(*Lw,1.85,2.7,wz1,EV-.02,22.3,(-5,0,1.5),(0,-.4,0));window(*Lw,1.85,2.7,22.7,(-4,0,.4))
m=B('eshik');m.box(DOOR,.1,.9,2.28,-.05,.95,.96)
for z,h_ in((1.55,.8),(.5,.8)):
    for q1,x in((0,-.105),(.06,-.115),(.12,-.105)):m.box(DOOR,.022,.6-q1*2,h_-q1*2,x,.95,z)
m.box(CHR,.02,.05,.2,-.105,1.3,1.02);m.tube(CHR,(-.11,1.3,1.05),(-.16,1.3,1.05),.013);m.tube(CHR,(-.155,1.3,1.05),(-.155,1.17,1.05),.013);part(m,22.8,.8,(-4,-1,.3),(0,0,1),.006)
m=B('burchak')
for x in(-TH/2,W+TH/2):
    for y in(-TH/2,D+TH/2):m.box(TRM,TH+.03,TH+.03,EV-zb,x,y,(EV+zb)/2)
part(m,23.0,.6,(0,0,3),(0,0,0),.003)
# 10) tom
for k in range(7):
    for a,(x0,x1) in enumerate(((-.25,W/2),(W/2,W+.25))):
        y0,y1=-.2+k*(D+.4)/7,-.2+(k+1)*(D+.4)/7;rz=lambda x:RG-(RG-EV)*abs(x-W/2)/(W/2);m=B('tom');st=[]
        for j in range(4):y=y0+j*(y1-y0)/4;s_=(y1-y0)/4;st+=[(y+.002,.1),(y+s_*.6,.1),(y+s_*.7,.135),(y+s_*.9,.135)]
        st.append((y1-.002,.1));m.add(RFT,[V((x,y,rz(x)+z)) for y,z in st for x in(x0,x1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(st)-1)])
        c=[V((x,y,rz(x)+z)) for z in(.0,.098) for y in(y0+.002,y1-.002) for x in(x0,x1)];m.add(WOL,c,[(4,5,7,6),(0,1,5,4),(2,6,7,3)]);m.add(TRM,c,[(0,4,6,2)] if a==0 else [(1,3,7,5)]);m.add(INP,[p-V((0,0,.003)) for p in c[:4]],[(0,2,3,1)]);part(m,22.55+k*.1+a*.05,.75,(-2+4*a,0,3.4),(0,.5-a,0),0,lambda p:p.y)
m=B('konyok');[m.prism(TRM,[(x0,RG+.12-(RG-EV)/2.5*.2+.02),(W/2,RG+.16),(x1,RG+.12-(RG-EV)/2.5*.2+.02),(W/2,RG+.14)],-.22,D+.22) for x0,x1 in((W/2-.2,W/2+.2),)]
for y in(-.21,D+.21):
    for x0,x1 in((-.25,W/2),(W/2,W+.25)):m.add(TRM,[V((x,y+d_,roofz(x)+z)) for d_ in(-.012,.012) for x in(x0,x1) for z in(-.06,.13)],[(0,2,3,1),(4,5,7,6),(1,3,7,5),(0,4,6,2)])
part(m,23.55,.6,(0,0,3),(0,0,0),0)
# --- chizma: haqiqiy plan (MTU-3000.11.EP) polga chiziladi
m=B('chizma');U=[];ZL=GZ+.012
def wire(pts,t,r=.011,d=.5):
    P_=[V(p) if len(p)==3 else V((*p,ZL)) for p in pts];tot=sum((b-a).length for a,b in zip(P_,P_[1:]));s_=0
    for a,b in zip(P_,P_[1:]):
        l=(b-a).length;n_=max(1,int(l/.4))
        for i in range(n_):
            p,q=a.lerp(b,i/n_),a.lerp(b,(i+1)/n_);k0=len(m.v);m.tube(WIRE,p,q,r,k=6);w_=len(m.v)-k0;U.extend([t+d*(s_+l*i/n_)/tot]*(w_//2)+[t+d*(s_+l*(i+1)/n_)/tot]*(w_-w_//2))
        s_+=l
rect=lambda x0,y0,x1,y1,t,r=.008:wire([(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)],t,r)
circ=lambda x,y,R_,t,r=.007,k=28:wire([(x+R_*math.cos(a),y+R_*math.sin(a)) for a in np.linspace(0,2*math.pi,k)],t,r)
rect(0,0,2.5,D,0,.017);rect(2.5,0,W,D,.1,.017);rect(.07,.07,2.43,D-.07,.25,.006);rect(2.57,.07,W-.07,D-.07,.3,.006)
for k,(x,y0,y1,w_,h_,df) in enumerate(QZ):
    t=.5+k*.12;rect(x-w_/2,y0+.28,x+w_/2,y1-.26,t,.011);rect(x-w_/2+.05,y1-.26,x+w_/2-.05,y1,t+.1);rect(x-w_/2,y0,x+w_/2,y0+.28,t+.1);[(circ(x,y,.13,t+.3),circ(x,y,.09,t+.3)) for y in(YS,YQ)];rect(x-.12,y0-.95,x+.12,y0,t+.3);rect(x-.33,y0-.62,x-.12,y0-.36,t+.35);rect(x+.12,y0-.75,x+.25,y0-.36,t+.35)
    r=df/2;wire([(x-r,y1),(x-r,8.2)],t+.35);wire([(x+r,y1),(x+r,8.2)],t+.35);circ(x,8.2,r,t+.5,.011);rect(x-.5,7.7,x+.5,8.7,t+.5,.011);[wire([(x+a*.5,8.2+b*.5),(x+a*r*.72,8.2+b*r*.72)],t+.55) for a in(-1,1) for b in(-1,1)];wire([(x,y0-1.3),(x,8.95)],t+.5,.004)
for x in PXN:rect(x-.17,.18,x+.17,.72,1.0);rect(x-.15,.72,x+.15,.82,1.05);circ(x,.95,.12,1.05)
for x,y,r in((4.5,3.0,.3),(4.5,2.28,.3),(2.05,2.3,.19),(2.05,.42,.31)):circ(x,y,r,1.05);wire([(x-r-.1,y),(x+r+.1,y)],1.1,.004);wire([(x,y-r-.1),(x,y+r+.1)],1.1,.004)
rect(.09,.1,.28,.55,1.1);rect(1.42,.22,1.62,.45,1.1);rect(.62,.42,1.0,.58,1.1)
for y,s_ in((1.62,1),(1.3,-1),(.98,-1)):wire([(W,y),(W+.5,y)],1.2,.005);wire([(W+(.4 if s_>0 else .12),y+.05),(W+(.5 if s_>0 else .02),y),(W+(.4 if s_>0 else .12),y-.05)],1.25,.005)
def dim(a,b,o,t):
    a,b,o=V((*a,ZL)),V((*b,ZL)),V((*o,0));wire([a+o,b+o],t,.005);u=(b-a).normalized();e=o.normalized()*.04
    for p,s_ in((a,1),(b,-1)):wire([p,p+o*1.1],t,.004);wire([p+o+u*s_*.13+e,p+o,p+o+u*s_*.13-e],t+.3,.006)
dim((0,0),(2.5,0),(0,-.5),.9);dim((2.5,0),(W,0),(0,-.5),.95);dim((0,0),(W,0),(0,-.95),1.0);dim((0,0),(0,D),(-.75,0),1.0);dim((0,D),(0,8.2),(-.75,0),1.1)
# hajm: qirralar yuqoriga ko'tariladi
for a,(x,y) in enumerate(((0,0),(W,0),(W,D),(0,D))):wire([(x,y,ZL),(x,y,EV)],2.5+a*.05,.013)
wire([(0,0,EV),(W/2,0,RG),(W,0,EV),(W,D,EV),(W/2,D,RG),(0,D,EV),(0,0,EV)],2.8,.013,.8);wire([(W/2,0,RG),(W/2,D,RG)],3.2,.013)
wo_=m.end();wo_.data.attributes.new('u','FLOAT','POINT').data.foreach_set('value',U);wo_.visible_shadow=False
TX=[]
for s_,x,y,a,z in(('2500',1.25,-.38,0,.24),('2500',3.75,-.38,0,.24),('5000',2.5,-.8,0,.3),('6700',-.88,3.35,math.pi/2,.3),('1500',-.88,7.45,math.pi/2,.24),('T1',W+.72,1.62,0,.2),('T2',W+.72,1.3,0,.2)):
    o=yozuv(s_,MX.Translation((x,y,ZL)),z,TXT);o.matrix_world=MX.Translation((x,y,ZL))@MX.Rotation(a,4,'Z');o.data.extrude=.002;o.visible_shadow=False;TX.append(o)
# --- yorug'lik
def area(p,sz,e,c,to):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size,l.size_y=sz;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);col.objects.link(o);o.location=p;o.rotation_euler=(V(to)-V(p)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o,e
C0=V((2.5,3.2,.9));LG=[area((2,-3.5,9.5),(7,4),1150,(1,.97,.93),C0),area((10.5,8.5,5.5),(1.6,7),800,(.62,.8,1),C0),area((-7.5,8,5),(1.4,7),620,(.7,.85,1),C0),area((8.5,-7,3.4),(6,3),420,(1,.93,.85),C0),area((-6.5,-6,3.2),(6,3),380,(1,.95,.88),C0)]
sp=bpy.data.lights.new('sp','SPOT');sp.spot_size=math.radians(50);sp.spot_blend=1;sp.shadow_soft_size=.45;so=bpy.data.objects.new('sp',sp);col.objects.link(so);so.location=(3,1,14);so.rotation_euler=(C0-so.location).to_track_quat('-Z','Y').to_euler();LG.append((so,9000))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;t=w.node_tree;t.nodes.clear();q_=t.nodes.new;lp=q_('ShaderNodeLightPath');tc=q_('ShaderNodeTexCoord');sx=q_('ShaderNodeSeparateXYZ');mr=q_('ShaderNodeMapRange');mr.inputs[1].default_value=-.2;mr.inputs[2].default_value=1;mr.inputs[3].default_value=.1;mr.inputs[4].default_value=.7
a=q_('ShaderNodeBackground');a.inputs[0].default_value=(.8,.9,1,1);b=q_('ShaderNodeBackground');b.inputs[0].default_value=rgb('0b0e12');b.inputs[1].default_value=.42;mx=q_('ShaderNodeMixShader');ow=q_('ShaderNodeOutputWorld');K=t.links.new
K(tc.outputs['Generated'],sx.inputs[0]);K(sx.outputs[2],mr.inputs[0]);K(mr.outputs[0],a.inputs[1]);K(lp.outputs['Is Glossy Ray'],mx.inputs[0]);K(b.outputs[0],mx.inputs[1]);K(a.outputs[0],mx.inputs[2]);K(mx.outputs[0],ow.inputs[0])
HEAVY={'gorelka-baraban','gaz-koll','qizil','kulrang','kollektor','nasos','filtr','bak','suv','shkaf','mori-yol','mori-asos','konyok','eshik'}
WARM=('gorelka','qozon','qoplama','gaz','mori','olov','tutun-quti')
q_=[]
for o,t0,d,off,rot,c in PARTS:
    nm=o.name.split('.')[0];g=.25 if nm in HEAVY else .125;L=round((t0+d*.75)/g)*g;q_.append((o,L,1.35,off,rot,c,nm,(1,.16,.07) if nm.startswith(WARM) else (.22,.72,1)))
PARTS=q_;INN={o.name for o in INNER}
def path(k):   # 1: uzoqda, 0: joyida
    if k<.68:u=k/.68;return .24+.76*(1-u)**2.2
    u=(k-.68)/.32;return .24*(1-u**2.6)
for mt in list(bpy.data.materials):   # joyiga tushganda chaqnash: kuchi obyekt rangida
    t=mt.node_tree;o=next((n for n in t.nodes if n.type=='OUTPUT_MATERIAL'),None) if t else None
    if not o or not o.inputs[0].links or mt.name.split('.')[0] in('studiya','chizma','chizma-yozuv','olov','ekran','led','led2'):continue
    src=o.inputs[0].links[0].from_socket;q=t.nodes.new;K=t.links.new;oi=q('ShaderNodeObjectInfo');lw=q('ShaderNodeLayerWeight');lw.inputs[0].default_value=.4
    def M_(op,*k):
        n_=q('ShaderNodeMath');n_.operation=op
        for i_,v in enumerate(k):
            if isinstance(v,(int,float)):n_.inputs[i_].default_value=v
            else:K(v,n_.inputs[i_])
        return n_.outputs[0]
    tc_=q('ShaderNodeTexCoord');sx_=q('ShaderNodeSeparateXYZ');K(tc_.outputs['Generated'],sx_.inputs[0]);a_,b_,c_=[M_('ABSOLUTE',M_('MULTIPLY_ADD',sx_.outputs[i_],2,-1)) for i_ in range(3)]
    sec=M_('SUBTRACT',M_('ADD',M_('ADD',a_,b_),c_),M_('ADD',M_('MAXIMUM',M_('MAXIMUM',a_,b_),c_),M_('MINIMUM',M_('MINIMUM',a_,b_),c_)))   # quti qirralari
    eg=M_('POWER',M_('MAXIMUM',M_('MULTIPLY_ADD',sec,12,-11),0),2);tot=M_('ADD',M_('ADD',M_('MULTIPLY',eg,9),M_('MULTIPLY',lw.outputs[1],.7)),.05);ml=tot.node
    em=q('ShaderNodeEmission');ad=q('ShaderNodeAddShader');K(lw.outputs[1],ml.inputs[0]);K(ml.outputs[0],em.inputs[1]);K(oi.outputs['Color'],em.inputs[0]);K(src,ad.inputs[0]);K(em.outputs[0],ad.inputs[1]);K(ad.outputs[0],o.inputs[0])
# --- kamera: (soniya, azimut, balandlik burchagi, masofa, nishon)
TP=(-90,88.5,16.8,(2.25,2.75,0))
CAMK=[(0,)+TP,(1.9,-90,87,16.4,(2.3,2.75,0)),(4.2,-72,52,15.5,(2.4,3.2,.6)),(6.0,-58,44,13.8,(2.5,3.3,.8)),(7.6,-64,42,9.4,(2.2,4.1,.8)),(9.2,-72,32,9.2,(2.2,3.4,.9)),(10.9,-84,19,6.6,(2.1,2.2,1.0)),(12.6,-72,23,7.4,(2.4,2.2,1.2)),(14.2,-56,32,11.5,(3,2.6,1.3)),(16.2,-66,24,8.2,(3.2,1.6,1.1)),(18.2,-84,30,13.5,(2.5,3,1.4)),(20.2,-66,24,17,(2.5,3.9,2.4)),(23.2,-124,22,17.5,(2.4,3.9,2.1)),(25.0,-138,17,17.2,(2.3,4.1,1.9)),(27.8,-146,18,16.0,(2.2,4.35,1.7)),(30.4,)+TP,(31.5,)+TP]
def camera(t):
    i=max(0,min(len(CAMK)-2,sum(t>=k[0] for k in CAMK)-1));K=[CAMK[max(0,min(len(CAMK)-1,i+j))] for j in(-1,0,1,2)];h=K[2][0]-K[1][0];u=clamp((t-K[1][0])/h)
    P0,P1,P2,P3=[np.array((k[1],k[2],k[3],*k[4]),float) for k in K];m1=(P2-P0)/max(1e-6,K[2][0]-K[0][0])*h;m2=(P3-P1)/max(1e-6,K[3][0]-K[1][0])*h
    if P1[1]>88:m1=m1*0
    if P2[1]>88:m2=m2*0
    v=(2*u**3-3*u**2+1)*P1+(u**3-2*u*u+u)*m1+(3*u*u-2*u**3)*P2+(u**3-u*u)*m2;a,e,d=math.radians(v[0]),math.radians(v[1]),v[2];T=V(v[3:]);p=T+V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)))*d
    return p,(T-p).to_track_quat('-Z','Y').to_euler(),d
cd.lens=36*1750/1080;cd.shift_x=0;cd.shift_y=-.05;cd.dof.aperture_fstop=5.6
def pose(f0):
    t=f0/FPS
    for o,L,d,off,rot,c,nm,gc in PARTS:
        o.animation_data_clear();o.hide_render=t<L-d or t>30.25 or (o.name in INN and t>10.6) or bool(os.environ.get('FAQAT_CHIZMA'))
        if o.hide_render:continue
        mv=t<L+.06;g=math.exp(-(t-L)*6.5) if t>=L-.001 else 0;g=0 if g<.02 else g*1.5;o.color=(gc[0]*g,gc[1]*g,gc[2]*g,1)
        for f in((f0-1,f0,f0+1) if mv else(f0,)):
            e=path(clamp((f/FPS-L+d)/d));o.location=c+off*e;o.rotation_euler=[r*e for r in rot]
            if mv:o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
    cam.animation_data_clear();pe=None
    for f in(f0-1,f0,f0+1):
        p,e,d=camera(f/FPS)
        if pe:e.make_compatible(pe)
        pe=e;cam.location=p;cam.rotation_euler=e;cam.keyframe_insert('location',frame=f);cam.keyframe_insert('rotation_euler',frame=f)
        if f==f0:cd.dof.focus_distance=d*.95
    b=max(1-ease(clamp((t-3.4)/2.6)),ease(clamp((t-29)/1.0)));wv=max(1-ease(clamp((t-5)/2.6)),ease(clamp((t-28.7)/1.0)));bp.outputs[0].default_value=b
    for s_,v in BPV:s_.default_value=v*(.35+.65*b)
    WT.outputs[0].default_value=t+.25 if t<20 else 2.4;WO.outputs[0].default_value=wv;wo_.hide_render=wv<.02
    for i,o in enumerate(TX):o.hide_render=wv<.6 or t<1.1+i*.06
    x=ease(clamp((t-24.9)/.9))*(1-ease(clamp((t-28.6)/.7)));fl=clamp((t-25.5)/.12)*(1-ease(clamp((t-28.8)/.6)));fk=1+.1*math.sin(t*31)+.07*math.sin(t*53)
    for v,k in XR:v.outputs[0].default_value=x*k
    for i,o in enumerate(FL):
        o.hide_render=fl<=0
        if o.type=='LIGHT':o.data.energy=o['e']*fl*fk
        else:k=1+.05*math.sin(t*37+i*2);o.scale=(k,1+.06*math.sin(t*29+i),k)
    ov.outputs[0].default_value=fl*1.4
    for o,e in LG:o.data.energy=e*(1-.6*b)*(1-.5*x)*(1 if e>5000 else .62)
    sc.frame_set(f0)
r=sc.render;r.engine='CYCLES';c=sc.cycles;c.device='CPU';c.samples=int(A[3]);r.resolution_x,r.resolution_y=1080,1920;r.resolution_percentage=int(A[2]);c.use_adaptive_sampling=True;c.adaptive_threshold=E_('ATH','.04');c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.diffuse_bounces=int(E_('DB','2'));c.glossy_bounces=3;c.transparent_max_bounces=32;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;r.use_persistent_data=True
r.use_motion_blur=not os.environ.get('XIRASIZ');r.motion_blur_shutter=.5;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=E_('EXP','0');r.image_settings.file_format='PNG'
if os.environ.get('VAQT'):  # ovoz uchun: har qism qachon joyiga tushadi
    import json;json.dump([[p[1],p[6],round(p[5].x,2),round(p[0].dimensions.length,2)] for p in PARTS],open(os.environ['VAQT'],'w'));sys.exit()
for a in A[4].split(','):
    a=a.split('-')
    for i in range(int(a[0]),int(a[-1])+1):
        f=f'{OUT}/{i:04d}.png'
        if not os.path.exists(f):pose(i);r.filepath=f;bpy.ops.render.render(write_still=True)
