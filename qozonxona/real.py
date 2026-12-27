# Realistik kran sahnasi (Blender/Cycles). python real.py <papka> still|anim [qism qismlar] [foiz] [namuna]
from umumiy import *
import bpy,sys,math,random,os
A=sys.argv;OUT=A[1];MODE=A[2]
sl=[unit(.014) for _ in eyes];ho=[unit(.011) for _ in range(4)]
# --- avtokran: shassi (x=-oldinga)
CM=at(4.6,29,.62);m=B('shassi',CM);g=B('shassi-mayda',CM)
m.box(DARK,11.2,.9,.42,.3,0,1.08);m.box(YEL,8,2.6,.1,1.7,0,1.47)
for y in(-1,1):
    m.box(YEL,1.3,.5,.55,.2,y*1.03,1.12);m.box(DARK,.9,.45,.5,3.95,y*1.05,1.1)
    for x in(-3.6,-2,1.75,3.1):pass
kabina(CM,m,g)
g.box(DARK,1.0,1.7,.22,-4.1,0,3.1);m.box(DARK,1.3,2.3,1.0,-2.45,0,1.95)
for i in range(11):g.box(GRY,1.1,.02,.03,-2.45,-1.16,1.55+i*.08);g.box(GRY,1.1,.02,.03,-2.45,1.16,1.55+i*.08)
g.lathe(simple('mayoq','ff7a10',.15,0,1),[(.0001,0),(.08,0),(.075,.14),(.0001,.17)],MX.Translation((-3.8,.95,3.0)),20)
for x in(-4.6,-2.6,1.7,3.25):
    m.tube(DARK,(x,-1,.62),(x,1,.62),.09)
    for y in(-1,1):
        gildirak(m,g,x,y)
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
tree(-8.6,30,8,1);tree(8.8,41,10,2);tree(4.6,60,9,3);tree(9.6,58,9,4)
# --- yorug'lik
kunduz()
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
    
