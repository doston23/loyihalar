# O'zbek uslubidagi metro bekati + 81-717 poyezdi + odamlar. quril() yig'iladigan bo'laklar ro'yxatini qaytaradi.
import bpy, math, random
from mathutils import Matrix, Vector
TREN = '22cd5748befa4dcdaa7050571e6c91da'
def mat(name, rgb, rough=.6, metal=0, fn=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*rgb,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if fn: fn(nt,b)
    return m
def nd(nt,t,**k):
    n = nt.nodes.new(t)
    for a,v in k.items(): setattr(n,a,v)
    return n
def noise(nt,scale,detail=8,stretch=(1,1,1),rough=.6):
    tc=nd(nt,'ShaderNodeNewGeometry'); mp=nd(nt,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch
    n=nd(nt,'ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail; n.inputs['Roughness'].default_value=rough
    nt.links.new(tc.outputs['Position'],mp.inputs[0]); nt.links.new(mp.outputs[0],n.inputs[0]); return n
def ramp(nt,src,stops):
    r=nd(nt,'ShaderNodeValToRGB'); e=r.color_ramp.elements
    while len(e)<len(stops): e.new(.5)
    for x,(p,c) in zip(e,stops): x.position=p; x.color=(*c,1) if len(c)==3 else c
    nt.links.new(src,r.inputs[0]); return r
def mix(nt,a,b,f,mode='MULTIPLY'):
    m=nd(nt,'ShaderNodeMix',data_type='RGBA',blend_type=mode)
    for s,i in ((f,0),(a,6),(b,7)):
        if isinstance(s,(int,float)): m.inputs[i].default_value=s
        elif isinstance(s,tuple): m.inputs[i].default_value=(*s,1)
        else: nt.links.new(s,m.inputs[i])
    return m.outputs[2]
def g(v): return (v,v,v)
def bump(nt,b,h,s,d):
    u=nd(nt,'ShaderNodeBump'); u.inputs['Strength'].default_value=s; u.inputs['Distance'].default_value=d
    nt.links.new(h,u.inputs['Height']); nt.links.new(u.outputs[0],b.inputs['Normal'])
def brick(nt,sx,sy,mortar,vec=None,off=0):
    k=nd(nt,'ShaderNodeTexBrick'); k.offset=off; k.inputs['Scale'].default_value=1; k.inputs['Brick Width'].default_value=sx; k.inputs['Row Height'].default_value=sy
    k.inputs['Mortar Size'].default_value=mortar; k.inputs['Color1'].default_value=(1,1,1,1); k.inputs['Color2'].default_value=(.72,.72,.72,1); k.inputs['Mortar'].default_value=(.25,.25,.25,1)
    if vec is None: vec=nd(nt,'ShaderNodeNewGeometry').outputs['Position']
    nt.links.new(vec,k.inputs[0]); return k
class Geo:
    def __init__(s): s.v=[];s.f=[]
    def box(s,lo,hi):
        i=len(s.v); (a,b,c),(d,e,f)=lo,hi
        s.v+=[(a,b,c),(d,b,c),(d,e,c),(a,e,c),(a,b,f),(d,b,f),(d,e,f),(a,e,f)]
        s.f+=[tuple(i+j for j in q) for q in ((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]; return s
    def bar(s,p,q,r=.03,n=6):
        p,q=Vector(p),Vector(q); d=(q-p).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); i=len(s.v)
        for c in (p,q):
            for k in range(n): a=2*math.pi*(k+.5)/n; s.v.append(tuple(c+(u*math.cos(a)+w*math.sin(a))*r))
        for k in range(n): s.f.append((i+k,i+(k+1)%n,i+n+(k+1)%n,i+n+k))
        return s
    def obj(s,name,m):
        me=bpy.data.meshes.new(name); me.from_pydata(s.v,[],s.f); me.materials.append(m); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o

def f_dirt(col,k=.45,sc=2.5):
    def f(nt,b):
        n=noise(nt,sc,10); nt.links.new(ramp(nt,n.outputs[0],[(.32,tuple(x*k for x in col)),(.6,col)]).outputs[0],b.inputs['Base Color'])
    return f
def f_marm(base,vein,sc=.9,slab=None):
    # marmar: buzilgan shovqindan tomirlar, xohishga ko'ra plita choklari
    def f(nt,b):
        n=noise(nt,sc,12,(1,1,.6),.68); c=ramp(nt,n.outputs[0],[(.40,base),(.485,tuple(x*.9 for x in base)),(.50,vein),(.515,tuple(x*.92 for x in base)),(.66,tuple(x*.8 for x in base))]); out=c.outputs[0]
        if slab: k=brick(nt,*slab,.006); out=mix(nt,out,k.outputs[0],.45)
        nt.links.new(out,b.inputs['Base Color']); n2=noise(nt,1.7,6); nt.links.new(ramp(nt,n2.outputs[0],[(.35,g(.06)),(.7,g(.22))]).outputs[0],b.inputs['Roughness'])
    return f
def f_kosh(col):
    # sirlangan koshin: har bo'lak rangi sal boshqacha
    def f(nt,b):
        n=noise(nt,1.3,3); n2=noise(nt,14,6); x=ramp(nt,n.outputs[0],[(.35,tuple(v*.55 for v in col)),(.65,tuple(min(1,v*1.35) for v in col))]).outputs[0]
        nt.links.new(mix(nt,x,ramp(nt,n2.outputs[0],[(.35,g(.7)),(.6,g(1))]).outputs[0],.6),b.inputs['Base Color']); bump(nt,b,n2.outputs[0],.12,.01)
    return f
SQ=lambda t:1/max(abs(math.cos(t)),abs(math.sin(t)))
STAR=lambda t:max(SQ(t),SQ(t+math.pi/4))       # sakkiz qirrali yulduz radiusi
def yulduz(G,c,a,ax,th):
    """c markazda, ax o'qi bo'ylab th qalin yulduz plita"""
    c=Vector(c); n=Vector(ax); u=Vector((0,1,0)) if abs(n.x)>.5 else Vector((1,0,0)); w=n.cross(u); i=len(G.v)
    for h in (0,th):
        for k in range(16): t=k*math.pi/8; r=a*STAR(t); G.v.append(tuple(c+n*h+(u*math.cos(t)+w*math.sin(t))*r))
    G.f+=[tuple(i+k for k in reversed(range(16))),tuple(i+16+k for k in range(16))]+[(i+k,i+(k+1)%16,i+16+(k+1)%16,i+16+k) for k in range(16)]
def halqa(G,cx,cy,fo,fi,zo,zi,ang):
    i=len(G.v); n=len(ang)
    for f,z in ((fo,zo),(fi,zi)):
        for t in ang: r=f(t); G.v.append((cx+r*math.cos(t),cy+r*math.sin(t),z))
    G.f+=[(i+n+k,i+n+(k+1)%n,i+(k+1)%n,i+k) for k in range(n)]
def prizma(G,cx,cy,prof,n=8):
    i=len(G.v)
    for r,z in prof:
        for k in range(n): t=2*math.pi*(k+.5)/n; G.v.append((cx+r*math.cos(t),cy+r*math.sin(t),z))
    for j in range(len(prof)-1):
        for k in range(n): a=i+j*n; G.f.append((a+k,a+(k+1)%n,a+n+(k+1)%n,a+n+k))
Y0,NB,BAY,CX,PX,WX,ZC=-12,12,8,5.5,9.3,13.8,5.7
YE=Y0+NB*BAY                                   # bekat oxiri
NURLAR={}                                      # nur materiali -> yorug'lik guruhi
def nur(name,rgb,e,grp):
    m=mat(name,(0,0,0),1); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*rgb,1); b.inputs['Emission Strength'].default_value=e; NURLAR[name]=(grp,e); return m
def arka(y0,y1,z0,apex,n=14):
    """uchli arka pastki chizig'i"""
    P=[]
    for k in range(2*n+1):
        u=k/(2*n); v=1-abs(2*u-1); P.append((y0+(y1-y0)*u,z0+(apex-z0)*(math.sin(v*math.pi/2)**.62*.86+.14*v)))
    return P
def quril(models, people):
    bpy.ops.wm.open_mainfile(filepath=people); sc=bpy.context.scene
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    random.seed(7); NURLAR.clear(); parts=[]
    add=lambda o,t,d: (parts.append((o,t,d)),o)[1]
    oq=mat('marmar_oq',(.8,.8,.8),.15,0,f_marm((.74,.71,.65),(.36,.31,.26))); pol=mat('pol',(.4,.4,.4),.12,0,f_marm((.40,.385,.36),(.17,.16,.15),.6,(1.33,1.0)))
    qora=mat('granit',(.03,.03,.035),.14,0,f_marm((.045,.045,.05),(.13,.12,.12),2)); gips=mat('gips',(.78,.74,.66),.75,0,f_dirt((.78,.74,.66),.82,1.2))
    fir=mat('firuza',(.02,.32,.36),.13,0,f_kosh((.022,.33,.37))); kok=mat('lojuvard',(.01,.04,.24),.12,0,f_kosh((.012,.05,.27))); olt=mat('oltin',(.83,.55,.20),.24,1)
    sariq=mat('sariq',(.75,.5,.05),.6); beton=mat('beton',(.1,.1,.1),.9,0,f_dirt((.11,.105,.10))); pol_r=mat('relsi',(.5,.5,.5),.25,1); yog=mat('yogoch',(.24,.12,.055),.4,0,f_dirt((.26,.13,.06),.5,6)); tem=mat('temir',(.05,.05,.05),.4,.6)
    n_qan=nur('n_qandil',(1,.74,.42),16,'gumbaz'); n_kov=nur('n_karniz',(1,.66,.32),5,'gumbaz'); n_yol=nur('n_yolak',(.82,.92,1),11,'yolak'); n_far=nur('n_fara',(1,.93,.78),120,'poyezd'); n_sal=nur('n_salon',(1,.90,.72),3.2,'poyezd')
    ys=[Y0+i*BAY for i in range(NB+1)]
    for i,y in enumerate(ys[:-1]):
        d=i/NB; yc=y+BAY/2
        add(Geo().box((-PX,y,-.25),(PX,y+BAY,0)).obj(f'pol{i}',pol),'pol',d)
        G=Geo(); yulduz(G,(0,yc,.002),1.75,(0,0,1),.004); add(G.obj(f'pu{i}',qora),'pol',d+.05)
        G=Geo(); yulduz(G,(0,yc,.007),1.45,(0,0,1),.004); add(G.obj(f'pv{i}',fir),'pol',d+.08)
        G=Geo(); yulduz(G,(0,yc,.012),.95,(0,0,1),.004); add(G.obj(f'pw{i}',oq),'pol',d+.1)
        G=Geo()
        for s in (-1,1): G.box((s*8.62-.16,y,.001),(s*8.62+.16,y+BAY,.014))
        add(G.obj(f'taktil{i}',sariq),'pol',d+.1)
        G=Geo()
        for s in (-1,1): G.box((s*9.05-.25,y,.001),(s*9.05+.25,y+BAY,.01)); G.box((s*CX-.5,y,.001),(s*CX+.5,y+BAY,.006))
        add(G.obj(f'chet{i}',qora),'pol',d+.1)
        # arkalar
        for s in (-1,1):
            G=Geo(); A=arka(y+.42,y+BAY-.42,3.35,4.95); A=[(y,3.35)]+A+[(y+BAY,3.35)]; n=len(A); j=len(G.v)
            for x in (s*CX-.24,s*CX+.24):
                G.v+=[(x,a,b) for a,b in A]+[(x,a,ZC) for a,b in A]
            for k in range(n-1):
                G.f+=[(j+k,j+k+1,j+n+k+1,j+n+k),(j+2*n+k+1,j+2*n+k,j+3*n+k,j+3*n+k+1),(j+k+1,j+k,j+2*n+k,j+2*n+k+1)]
            add(G.obj(f'arka{s}{i}',gips),'arka',d)
            G=Geo()
            for x in (s*CX-.26,s*CX+.26):
                for p,q in zip(A[1:-2],A[2:-1]): G.bar((x,p[0],p[1]),(x,q[0],q[1]),.035)
                G.bar((x,y,5.35),(x,y+BAY,5.35),.03)
            G2=Geo()
            for dx in (-.24,.24):
                for yy in (y+.55,y+1.15,y+BAY-.55,y+BAY-1.15): 
                    zz=4.95 if abs(yy-yc)>3 else 5.08; yulduz(G2,(s*CX+dx,yy,zz),.17 if abs(yy-yc)>3 else .12,(1 if dx>0 else -1,0,0),.03)
            add(G.obj(f'arkaz{s}{i}',olt),'arka',d+.06); add(G2.obj(f'arkay{s}{i}',fir),'arka',d+.1)
        # gumbaz: pog'onali yulduzlar
        hx,hy=CX-.24,BAY/2; ang=sorted(set([2*math.pi*k/64 for k in range(64)]+[math.atan2(a*hy,b*hx)%(2*math.pi) for a in(-1,1) for b in(-1,1)]))
        rect=lambda t:min(hx/max(1e-6,abs(math.cos(t))),hy/max(1e-6,abs(math.sin(t))))
        aa=[2.72,2.32,1.92,1.5,1.08,.66]; z=ZC; st=lambda a:(lambda t:a*STAR(t))
        G=Geo(); halqa(G,0,yc,rect,st(aa[0]),z,z,ang); add(G.obj(f'g{i}_0',gips),'gumbaz',d)
        G=Geo(); [G.box((-hx,yy-.2,5.25),(hx,yy+.2,ZC)) for yy in ((y,y+BAY) if i==NB-1 else (y,))]; add(G.obj(f'rig{i}',gips),'arka',d+.1)
        ms=[fir,gips,kok,gips,fir]
        for k in range(5):
            G=Geo(); halqa(G,0,yc,st(aa[k]),st(aa[k]),z,z+.40,ang); halqa(G,0,yc,st(aa[k]),st(aa[k+1]),z+.40,z+.40,ang); add(G.obj(f'g{i}_{k+1}',ms[k]),'gumbaz',d+.04*(k+1))
            G=Geo(); pr=[(aa[k]*STAR(q*math.pi/8)*math.cos(q*math.pi/8),yc+aa[k]*STAR(q*math.pi/8)*math.sin(q*math.pi/8),z+.01) for q in range(17)]
            for p,q in zip(pr,pr[1:]): G.bar(p,q,.032)
            add(G.obj(f'gz{i}_{k}',olt if k!=1 else n_kov),'gumbaz',d+.04*(k+1)+.01); z+=.40
        G=Geo(); yulduz(G,(0,yc,z),aa[5]*1.02,(0,0,1),.05); add(G.obj(f'g{i}_t',olt),'gumbaz',d+.25)
        # qandil
        G,L=Geo(),Geo(); G.bar((0,yc,z),(0,yc,5.05),.022); 
        for r,zz,m in ((1.05,5.35,24),(.72,5.75,18),(.40,6.1,10)):
            P=[(r*math.cos(2*math.pi*q/32),yc+r*math.sin(2*math.pi*q/32),zz) for q in range(33)]
            for p,q in zip(P,P[1:]): G.bar(p,q,.026)
            for q in range(4): t=q*math.pi/2+.4; G.bar((0,yc,zz+.25),(r*math.cos(t),yc+r*math.sin(t),zz),.012)
            for q in range(m): t=2*math.pi*q/m; c,s_=r*math.cos(t),yc+r*math.sin(t); L.bar((c,s_,zz-.03),(c,s_,zz-.30),.028,8)
        add(G.obj(f'qan{i}',olt),'qandil',d); add(L.obj(f'qal{i}',n_qan),'qandil',d)
        # yon yo'laklar shifti, devor koshinlari
        for s in (-1,1):
            a,b=sorted((s*(CX+.24),s*WX)); G=Geo().box((a,y,ZC),(b,y+BAY,ZC+.3)); G.box((a,y-.15,ZC-.28),(b,y+.15,ZC)); G.box((a,yc-.1,ZC-.14),(b,yc+.1,ZC)); add(G.obj(f'shift{s}{i}',gips),'shift',d)
            add(Geo().box((s*8.5-.09,y+.5,ZC-.24),(s*8.5+.09,y+BAY-.5,ZC-.19)).obj(f'lenta{s}{i}',n_yol),'shift',d+.1)
            a,b=sorted((s*WX,s*(WX+.3))); add(Geo().box((a,y,-1.3),(b,y+BAY,ZC)).obj(f'dev{s}{i}',kok),'devor',d)
            G=Geo(); p=.8
            for iy in range(10):
                for iz in range(5): yulduz(G,(s*WX,y+.4+iy*p,1.15+iz*p),p/2/math.sqrt(2)*.965,(-s,0,0),.045)
            add(G.obj(f'kosh{s}{i}',fir),'koshin',d+.05)
            G=Geo()
            for iy in range(10):
                for iz in range(5): yulduz(G,(s*(WX-.045),y+.4+iy*p,1.15+iz*p),.125,(-s,0,0),.02)
            for zz in (.66,4.86): G.box((min(s*WX,s*(WX-.07)),y,zz),(max(s*WX,s*(WX-.07)),y+BAY,zz+.07))
            add(G.obj(f'koz{s}{i}',olt),'koshin',d+.12)
            a,b=sorted((s*WX,s*(WX-.06))); G=Geo().box((a,y,-1.2),(b,y+BAY,.66)).box((a,y,4.93),(b,y+BAY,ZC)).box((min(s*(WX),s*(WX-.14)),y-.3,-1.2),(max(s*WX,s*(WX-.14)),y+.3,ZC)); add(G.obj(f'plin{s}{i}',oq),'devor',d+.08)
    # ustunlar
    for i,y in enumerate(ys):
        for s in (-1,1):
            x=s*CX; d=i/NB; G=Geo(); prizma(G,x,y,[(.62,0),(.62,.22),(.50,.34),(.40,.42),(.37,1.0),(.36,2.62)]); add(G.obj(f'us{s}{i}',oq),'ustun',d)
            G=Geo(); prizma(G,x,y,[(.38,.95),(.385,1.0),(.385,1.0)]); prizma(G,x,y,[(.36,2.62),(.40,2.64),(.40,2.98),(.36,3.0)]); add(G.obj(f'ub{s}{i}',fir),'ustun',d+.05)
            G=Geo(); 
            for k,(a,zz) in enumerate(((.33,3.0),(.38,3.1),(.44,3.2),(.50,3.3))): yulduz(G,(x,y,zz),a,(0,0,1),.10)
            G.box((x-.42,y-.55,3.4),(x+.42,y+.55,3.9)); add(G.obj(f'uk{s}{i}',gips),'ustun',d+.08)
            G=Geo(); 
            for zz,r in ((2.62,.41),(2.99,.41),(.42,.42)):
                P=[(x+r*math.cos(2*math.pi*(q+.5)/8),y+r*math.sin(2*math.pi*(q+.5)/8),zz) for q in range(9)]
                for p,q in zip(P,P[1:]): G.bar(p,q,.022)
            add(G.obj(f'uz{s}{i}',olt),'ustun',d+.1)
            if 0<i<NB:
                G=Geo().box((x-.3,y+2.9,.0),(x+.3,y+3.1,.42)).box((x-.3,y+4.9,0),(x+.3,y+5.1,.42)); add(G.obj(f'sk{s}{i}',qora),'skam',d); add(Geo().box((x-.34,y+2.6,.42),(x+.34,y+5.4,.49)).obj(f'sky{s}{i}',yog),'skam',d+.03)
    # yo'llar
    G,R=Geo(),Geo(); YT=YE+45
    for s in (-1,1):
        a,b=sorted((s*PX,s*(WX+.3))); G.box((a,Y0,-1.5),(b,YT,-1.3)); G.box((min(s*(PX-.35),s*PX),Y0,-1.3),(max(s*(PX-.35),s*PX),YE,-.25))
        for q in range(int((YT-Y0)/.9)): G.box((s*11.5-1.3,Y0+q*.9,-1.3),(s*11.5+1.3,Y0+q*.9+.25,-1.2))
        for dx in (-.76,.76): R.box((s*11.5+dx-.035,Y0,-1.2),(s*11.5+dx+.035,YT,-1.06))
        a,b=sorted((s*(PX-.35),s*(WX+.3))); G.box((a,YE,ZC-1),(b,YT,ZC)); G.box((min(s*WX,s*(WX+.3)),YE,-1.3),(max(s*WX,s*(WX+.3)),YT,ZC)); G.box((min(s*(PX-.35),s*(PX-.05)),YE,-1.3),(max(s*(PX-.35),s*(PX-.05)),YT,ZC)); G.box((a,YT,-1.5),(b,YT+.3,ZC))
    add(G.obj('yol',beton),'yol',0); add(R.obj('rels',pol_r),'yol',.3)
    # oxirgi devor va peshtoq (osmon ko'rinadigan joy)
    G=Geo(); A=arka(-3.6,3.6,3.0,5.3); n=len(A); j=len(G.v)
    for y in (YE,YE+.6): G.v+=[(x,y,z) for x,z in A]+[(x,y,ZC+2.2) for x,z in A]
    for k in range(n-1): G.f+=[(j+k,j+k+1,j+n+k+1,j+n+k),(j+k,j+k+1,j+2*n+k+1,j+2*n+k)]
    G.box((-PX,YE,0),(-3.6,YE+.6,ZC+2)); G.box((3.6,YE,0),(PX,YE+.6,ZC+2)); add(G.obj('peshtoq',oq),'devor',.9)
    G=Geo(); 
    for s in (-1,1):
        for iz in range(6): yulduz(G,(s*4.25,YE,.6+iz*.8),.27,(0,-1,0),.05)
    add(G.obj('peshtoqk',fir),'koshin',.95)
    G=Geo(); 
    for p,q in zip(A,A[1:]): G.bar((p[0],YE-.03,p[1]),(q[0],YE-.03,q[1]),.06)
    for s in (-1,1): G.bar((s*3.6,YE-.03,0),(s*3.6,YE-.03,3),.06)
    add(G.obj('peshtoqz',olt),'devor',.95)
    G=Geo()
    for k in range(6): G.box((-3.6,YE+.6+k*.4,0),(3.6,YE+6,.16*(k+1)))
    add(G.obj('zina',oq),'pol',.9)
    G=Geo().box((-PX,Y0-.3,0),(PX,Y0,ZC+2)); add(G.obj('orqa',oq),'devor',0)
    # osma ko'rsatkich
    add(Geo().box((-1.5,YE-14.2,3.9),(1.5,YE-14,4.5)).obj('tablo',tem),'qandil',.9)
    poyezd(models,add,n_far,n_sal)
    # odamlar
    pal=[(.55,.50,.42),(.26,.33,.46),(.62,.58,.5),(.20,.20,.22),(.45,.27,.18),(.72,.7,.66),(.26,.38,.33),(.52,.16,.13),(.75,.62,.30)]
    P=sorted(m.name for m in bpy.data.meshes if m.name.startswith('P_')); wts=[2.2 if 'eric' in p else (4 if 'dennis' in p else (2 if 'claudia' in p or 'carla' in p else 3.5)) for p in P]
    # mashinist kabinada
    m=bpy.data.objects.new('mashinist',bpy.data.meshes['P_eric_qol']); sc.collection.objects.link(m); m.color=(.16,.2,.3,.9); m.location=(TX+.35,TY+1.0,-.08); add(m,'poyezd',0)
    def person(x,y,yaw,name=None,tag='olomon'):
        o=bpy.data.objects.new('odam',bpy.data.meshes[name or random.choices(P,wts)[0]]); sc.collection.objects.link(o)
        c=random.choice(pal); j=random.uniform(.75,1.3); o.color=(*[v*j for v in c],.9 if tag=='olomon' else 0); k=random.uniform(.94,1.04)
        o.location=(x,y,.014); o.rotation_euler=(0,0,yaw); o.scale=(k,k,k); return add(o,tag,random.random())
    pts=[]; tries=0
    while len(pts)<250 and tries<20000:
        tries+=1; x=random.uniform(-8.3,8.3); y=random.uniform(13,YE-3) if random.random()<.9 else random.uniform(9,14)
        if abs(x)<2.9 and y<19: continue
        if abs(x)<1.1 and random.random()<.8: continue
        if abs(abs(x)-CX)<.85: continue
        if any((x-a)**2+(y-b)**2<.75**2 for a,b in pts): continue
        pts.append((x,y)); u=random.random()
        yaw=(math.pi/2 if x>-3 else -math.pi/2) if u<.5 else (0 if u<.75 else math.pi); person(x,y,yaw+random.gauss(0,.45))
        if random.random()<.35: # suhbatdosh
            x2=x+random.choice([-1,1])*.85
            if abs(x2)<8.3 and abs(abs(x2)-CX)>.8: pts.append((x2,y+.1)); person(x2,y+.1,math.pi/2 if x2<x else -math.pi/2)
    for x,y,n in ((-1.62,11.9,'P_dennis_poza'),(-.52,11.3,'P_eric_qol'),(.58,11.8,'P_claudia_tik'),(1.6,11.4,'P_carla_qol')): person(x,y,-.13*x,n,'rahbar')
    chiroqlar(ys); return parts
TX,TY=11.5,13.0                                # poyezd o'qi va tumshug'i turadigan joy
def poyezd(models,add,far,sal):
    old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{models}/{TREN}/x/scene.gltf'); new=[o for o in bpy.data.objects if o not in old]
    bpy.context.view_layer.update(); ms=[o for o in new if o.type=='MESH']
    c0=ms[0].matrix_world@Vector(ms[0].bound_box[0]); R=Matrix.Translation(-c0); V=[]
    for o in ms: o.data=o.data.copy(); o.data.transform(R@o.matrix_world); V+=[v.co.copy() for v in o.data.vertices]
    lo=Vector(map(min,zip(*V))); hi=Vector(map(max,zip(*V))); s=38.6/(hi.x-lo.x)
    T=Matrix.Translation((TX,TY,-1.06))@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Scale(s,4)@Matrix.Translation((-lo.x,-(lo.y+hi.y)/2,-lo.z))
    for o in new:
        if o.type!='MESH': bpy.data.objects.remove(o)
    for o in ms:
        o.parent=None; o.matrix_world=Matrix(); o.data.transform(T); add(o,'poyezd',0)
        for m in o.data.materials:
            b=next((n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None) if m else None
            if b: b.inputs['Roughness'].default_value=.22
        o2=bpy.data.objects.new(o.name+'_2',o.data); o2.location=(2*TX,2*TY+77.5,0); o2.rotation_euler=(0,0,math.pi);   # ikkinchi bosh vagon orqada
        bpy.context.scene.collection.objects.link(o2); add(o2,'poyezd',0)
    G=Geo()
    def disk(x,z,r,y=.175,n=24):
        i=len(G.v); G.v+=[(x+r*math.cos(2*math.pi*k/n),TY+y,z+r*math.sin(2*math.pi*k/n)) for k in range(n)]; G.f.append(tuple(range(i,i+n)))
    for a in (-1,1):
        disk(TX+a*.87,.69,.085); disk(TX+a*1.11,.69,.085,.20); disk(TX+a*.97,2.24,.045,.24); disk(TX+a*.09,2.25,.05)
    add(G.obj('fara',far),'poyezd',0)
    G=Geo()
    for k in range(4): 
        for dx in (-.55,.55): G.box((TX+dx-.07,TY+1.6+k*19.4,2.28),(TX+dx+.07,TY+18+k*19.4,2.31))
    add(G.obj('salon',sal),'poyezd',0)
def chiroqlar(ys):
    sc=bpy.context.scene
    def L(n,t,loc,rot,e,col,grp,**k):
        d=bpy.data.lights.new(n,t); d.energy=e; d.color=col
        for a,v in k.items(): setattr(d,a,v)
        o=bpy.data.objects.new(n,d); o.location=loc; o.rotation_euler=rot; o['guruh']=grp; sc.collection.objects.link(o); return o
    for y in ys[:-1]: L('qandil','POINT',(0,y+BAY/2,4.85),(0,0,0),330,(1,.70,.40),'gumbaz',shadow_soft_size=.45); L('gumbazich','POINT',(0,y+BAY/2,6.5),(0,0,0),75,(1,.62,.30),'gumbaz',shadow_soft_size=.3)
    for s in (-1,1): L('yolak','AREA',(s*8.5,(ys[0]+ys[-1])/2,ZC-.27),(0,0,0),3600,(.78,.90,1),'yolak',shape='RECTANGLE',size=.25,size_y=ys[-1]-ys[0]).visible_camera=False
    L('kabina','POINT',(TX,TY+.95,2.0),(0,0,0),14,(1,.86,.66),'poyezd',shadow_soft_size=.15)
    for dx in (-.99,.99): L('faranur','SPOT',(TX+dx,TY-.05,.69),(math.radians(-85),math.radians(0),math.radians(6)),5200,(1,.92,.76),'poyezd',spot_size=math.radians(46),spot_blend=.7,shadow_soft_size=.09)
    for k in range(4): L('salonnur','AREA',(TX,TY+9.6+k*19.4,2.25),(0,0,0),260,(1,.88,.68),'poyezd',shape='RECTANGLE',size=1.4,size_y=17).visible_camera=False
    o=L('portal','AREA',(0,ys[-1]+1.2,3.2),(-math.pi/2,0,0),2600,(1,.74,.5),'poyezd',shape='RECTANGLE',size=7,size_y=5); o.visible_camera=False
def kamera(pos,look,lens):
    sc=bpy.context.scene; c=sc.camera or bpy.data.objects.new('kam',bpy.data.cameras.new('kam'))
    if not sc.camera: sc.collection.objects.link(c); sc.camera=c
    c.data.lens=lens; c.data.clip_end=500; c.location=pos; c.rotation_euler=(Vector(look)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); return c
def sozla(w,h,spp,bounces=3):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=spp; cy.use_denoising=True; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.03
    cy.max_bounces=bounces; cy.diffuse_bounces=bounces; cy.glossy_bounces=2; cy.caustics_reflective=cy.caustics_refractive=False; cy.sample_clamp_indirect=8
    sc.render.resolution_x=w; sc.render.resolution_y=h; sc.render.resolution_percentage=100; sc.render.film_transparent=True; sc.render.use_persistent_data=True
