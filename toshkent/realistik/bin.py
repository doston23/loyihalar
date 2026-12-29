# ===== MEHMONXONA =====
Mb=flat('beton',(.56,.52,.45),.85,0,.22);Mg=flat('oyna',(.012,.018,.024),.04,0,0);Mk=flat('parda',(.42,.38,.32),.8,0,.2);Mw=flat('oq',(.72,.70,.66),.7,0,.15)
FLR=17;FH=3.25;Y0=9.5;WG=38.5;NB=22;bw=WG/NB
def cell():
    o=[(-.5,0),(.5,0),(.5,1),(-.5,1)];m=10;ar=[(.34,.10)]+[(.34*math.cos(a_)**.8,.56+.36*math.sin(a_)**1.15) for a_ in np.linspace(0,math.pi/2,m)];ho=ar+[(-x,y) for x,y in ar[::-1][1:]] # teshik (o'ngdan chapga)
    outer=[(.5,.10)]+[(.5,.56+.44*i/(m-1)*1.0) for i in range(m)];outer=[(.5,0)]+outer[1:];outer+= [(-x,y) for x,y in outer[::-1][1:]]
    outer[m]=(0,1);outer=[(x if i!=m else 0,min(y,1)) for i,(x,y) in enumerate(outer)];k=len(ho);V=[];F=[]
    for y in(0,.62):V+=[(x*bw,-y+.31,z*FH) for x,z in outer]+[(x*bw,-y+.31,z*FH) for x,z in ho]
    for i in range(k-1):
        F.append([2*k+i,2*k+i+1,2*k+k+i+1,2*k+k+i]);F.append([k+i,k+i+1,3*k+i+1,3*k+i][::-1])
    F.append([2*k,3*k,3*k+k-1,2*k+k-1]);F.append([k,3*k,4*k-1,2*k-1]);# ostki
    # burchaklar: yuqori to'ldirish
    b=len(V);V+=[(.5*bw,-.31,FH),(-.5*bw,-.31,FH)];F.append([2*k+m,b,2*k+m-1]);F.append([2*k+m,2*k+m+1,b+1])
    me=bpy.data.meshes.new('cell');me.from_pydata(V,[],F);me.materials.append(Mb);return bpy.data.objects.new('cell',me)
cel=cell();HP=[];HRz=[]
hb=[]
for s_,an in((1,.26),(-1,.42)):
    # lokal: +X qanot bo'ylab, -Y old tomon.  dunyoda: old = g'arb (-X), +x lokal = janub (-Y)
    base=Matrix.Translation((249,4,0))@Matrix.Rotation(-math.pi/2,4,'Z')@Matrix.Rotation(-s_*an,4,'Z')
    nrm=lambda x,y,z:tuple(base@Vector((x,y,z)))
    rz=(base.to_euler()).z
    for f_ in range(FLR):
        for i in range(NB):HP.append(nrm(s_*(i+.5)*bw,0,Y0+f_*FH));HRz.append(rz)
    def bx(cx,cyy,cz,sx,sy,sz,mat):p=nrm(cx,cyy,cz);boxes('b',np.array([[p[0],p[1]]]),np.array([cz-sz/2]),np.array([sx]),np.array([sy]),np.array([sz]),np.array([rz]),mat)
    c_=s_*WG/2;HH=FLR*FH
    bx(c_,6.4,Y0+HH/2,WG,11.6,HH,Mg)
    # parda/xona: tasodifiy ochiq deraza
    for f_ in range(FLR):
        bx(c_,-.62,Y0+f_*FH,WG,.5,.22,Mb)
        for i in range(NB):
            if rng.random()<.45:w_=rng.uniform(.3,1)*bw*.7;bx(s_*(i+.5)*bw+rng.uniform(-.2,.2),.58,Y0+(f_+.5)*FH,w_,.05,FH*.95,Mk)
    for i in range(NB+1):bx(s_*i*bw,-.72,Y0+HH/2,.2,.62,HH,Mb)
    bx(s_*(WG+.55),5.4,Y0+HH/2+1,1.1,13.4,HH+3,Mb);bx(c_,5.3,Y0+HH+1.1,WG+1.6,13.6,2.2,Mb);bx(c_*.7,8,Y0+HH+3.6,WG*.45,7,3.4,Mw);bx(c_,12.5,Y0+HH/2,WG,.8,HH,Mb)
    for f_ in range(FLR):
        for i in range(12):bx(s_*(i+.5)*WG/12,12.95,Y0+(f_+.52)*FH,2,.12,1.7,Mg)
    bx(c_,3,4.2,WG+3,18,8.4,Mg);bx(c_,-1.4,8.9,WG+6,15,1.1,Mw);bx(c_,-1.4,.3,WG+5,14,.6,Mw)
    for i in range(16):bx(s_*(i+.5)*(WG+2)/16,-6.3,4.4,.45,.45,8.2,Mw)
scatter('panj',HP,np.ones((len(HP),3)),[(0,0,a_) for a_ in HRz],np.zeros(len(HP)),[cel])
cu=bpy.data.curves.new('yz','FONT');cu.body='O‘ZBEKISTON';cu.font=bpy.data.fonts.load(os.path.abspath('../i8.ttf'));cu.size=6.2;cu.extrude=.25;cu.align_x='CENTER';cu.materials.append(flat('yz',(.50,.045,.03),.4,0,0));to=bpy.data.objects.new('yz',cu);S.collection.objects.link(to);to.matrix_world=Matrix.Translation((241.5,4,Y0+FLR*FH+2.5))@Matrix.Rotation(-math.pi/2,4,'Z')@Matrix.Rotation(math.pi/2,4,'X')
# ===== TELEMINORA =====
TX,TY=428,3821;Ms=flat('polat',(.60,.63,.66),.45,.3,.12);Mc=flat('ozak',(.30,.34,.38),.4,.3,.2);Mq=flat('qiz',(.55,.035,.025),.45,0,.1);Bm=[]
def P3(an,r,z):return(TX+math.sin(an)*r,TY-math.cos(an)*r,z)
def tr_(z0,z1,r0,r1,m,st):
    for j in range(st):
        za,zb=z0+(z1-z0)*j/st,z0+(z1-z0)*(j+1)/st;ra,rb=r0+(r1-r0)*j/st,r0+(r1-r0)*(j+1)/st
        for i in range(m):
            p,q=i/m*6.28319,(i+1)/m*6.28319;Bm.extend([(P3(p,ra,za),P3(p,rb,zb),.34),(P3(p,ra,za),P3(q,rb,zb),.15),(P3(q,ra,za),P3(p,rb,zb),.15),(P3(p,ra,za),P3(q,ra,za),.18)])
tr_(0,94,8.6,7.2,9,18);tr_(116,214,7,5.6,9,20)
for i in range(3):
    an=i/3*6.28319-.26;F0=np.array(P3(an,44,0));U0=np.array(P3(an,7,96));d=U0-F0;sx=np.array([math.cos(an),math.sin(an),0]);up=np.cross(d/np.linalg.norm(d),sx);pt_=lambda k,j:F0+d*k+sx*[1,1,-1,-1][j%4]*(5-2.4*k)+up*[1,-1,-1,1][j%4]*(5-2.4*k)*.7
    for k in range(16):
        for j in range(4):p,q=k/16,(k+1)/16;Bm.extend([(pt_(p,j),pt_(q,j),.42),(pt_(p,j),pt_(q,j+1),.16),(pt_(p,j+1),pt_(q,j),.16),(pt_(p,j),pt_(p,j+1),.18)])
    lathe('poy',[(9.4,0),(8.6,4.6),(0,4.8)],F0[0],F0[1],Mb,32)
beams('ferma',Bm,Ms);lathe('ozak',[(4.6,0),(4.6,230)],TX,TY,Mc)
for z in(21,42,63,84,132,152,172,192):lathe('halqa',[(9.9-z*.012,z-.7),(9.9-z*.012,z+.7),(5,z+.8)],TX,TY,Ms)
for n_,pr in(('d1',[(6,93),(9.5,93.2),(14,97),(14,98.2)]),('d2',[(14,101),(14.6,101.2),(14.6,102.4)]),('d3',[(14.2,105),(14.2,106.4),(12.4,107)]),('d4',[(12.2,110),(12.2,111.4),(8,116),(6,118)])):lathe(n_,pr,TX,TY,Mw)
for r_,z0,z1 in((13.6,98.2,101),(13.9,102.4,105),(11.8,107,110)):
    lathe('oy',[(r_,z0),(r_,z1)],TX,TY,Mg);beams('rm',[((TX+math.sin(q)*r_,TY+math.cos(q)*r_,z0),(TX+math.sin(q)*r_,TY+math.cos(q)*r_,z1),.09) for q in np.arange(48)/48*6.28319],Mw,4)
lathe('u1',[(5.6,212),(9.2,215.5),(9.8,217)],TX,TY,Mw);lathe('u2',[(9.5,217),(9.5,220)],TX,TY,Mg);lathe('u3',[(9.9,220),(9.9,221.4),(7,226),(4,230)],TX,TY,Mw)
z=228;k=0
while z<375:
    z1=min(375,z+13.4);r_=lambda q:2.4 if q<268 else 1.75 if q<308 else 1.15 if q<343 else .6;lathe('an',[(r_(z),z),(r_(z),z1)],TX,TY,Mq if k%2==0 else Mw,20);z=z1;k+=1
for q in(268,308,343):lathe('hl',[(1,q-.6),(3.1-(q-268)*.016,q-.5),(3.1-(q-268)*.016,q+.5),(.8,q+.6)],TX,TY,Ms,24)
lg('bin')
