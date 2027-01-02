# Qatlamlar renderi:  python qatlam.py MODELS ODAMLAR CHIQISH vazifa [vazifa...] [--w 2112] [--spp 32]
import sys,time,os,math,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, sahna as S; from kadrlar import K; from mathutils import Vector
a=sys.argv[1:]; opt={}
while '--w' in a or '--spp' in a or '--step' in a or '--dan' in a:
    for k in ('--w','--spp','--step','--dan'):
        if k in a: i=a.index(k); opt[k]=int(a[i+1]); del a[i:i+2]
mo,pe,out,*tasks=a; W=opt.get('--w',2112); SPP=opt.get('--spp',32); STEP=opt.get('--step',1); os.makedirs(out,exist_ok=True)
parts=S.quril(mo,pe); sc=bpy.context.scene; vl=sc.view_layers[0]
TAG={id(o):t for o,t,_ in parts}; base={o.name:(o.location.copy(),o.rotation_euler.copy()) for o,_,_ in parts}
lights=[o for o in sc.objects if o.type=='LIGHT']
world=bpy.data.worlds.new('w'); sc.world=world; world.use_nodes=True; wn=world.node_tree
bg=next((n for n in wn.nodes if n.type=='BACKGROUND'),None) or wn.nodes.new('ShaderNodeBackground'); wo=next((n for n in wn.nodes if n.type=='OUTPUT_WORLD'),None) or wn.nodes.new('ShaderNodeOutputWorld'); wn.links.new(bg.outputs[0],wo.inputs[0])
def amb(v,c=(1,1,1)): bg.inputs[0].default_value=(*c,1); bg.inputs[1].default_value=v
amb(0)
vs=wn.nodes.new('ShaderNodeVolumeScatter'); vs.inputs['Density'].default_value=.02; vs.inputs['Anisotropy'].default_value=.45
def emis(name,build):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); nt.links.new(build(nt),e.inputs[0]); nt.links.new(e.outputs[0],o.inputs[0]); return m
def b_z(nt): n=nt.nodes.new('ShaderNodeCameraData'); return n.outputs['View Z Depth']
def b_id(nt):
    n=nt.nodes.new('ShaderNodeObjectInfo'); c=nt.nodes.new('ShaderNodeCombineColor'); c.mode='HSV'; nt.links.new(n.outputs['Random'],c.inputs[0]); c.inputs[1].default_value=.95; c.inputs[2].default_value=1; return c.outputs[0]
def b_n(nt):
    n=nt.nodes.new('ShaderNodeNewGeometry'); v=nt.nodes.new('ShaderNodeVectorTransform'); v.vector_type='NORMAL'; v.convert_from='WORLD'; v.convert_to='CAMERA'; m=nt.nodes.new('ShaderNodeMapping'); m.inputs['Scale'].default_value=(.5,.5,-.5); m.inputs['Location'].default_value=(.5,.5,.5); nt.links.new(n.outputs['Normal'],v.inputs[0]); nt.links.new(v.outputs[0],m.inputs[0]); return m.outputs[0]
def b_ao(nt): n=nt.nodes.new('ShaderNodeAmbientOcclusion'); n.inputs['Distance'].default_value=1.6; n.samples=8; return n.outputs[0]
def b_live(nt): n=nt.nodes.new('ShaderNodeObjectInfo'); return n.outputs['Object Index']
OV={'z':emis('oz',b_z),'id':emis('oid',b_id),'normal':emis('on',b_n),'ao':emis('oao',b_ao),'live':emis('ol',b_live)}
clay=S.mat('clay',(.62,.60,.60),.75); blk=S.mat('blk',(.0,.0,.0),1); blk.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0
def live(shot,o):
    t=TAG.get(id(o)); x,y,z=o.location
    if t=='rahbar': return shot!='C' or True
    if t!='olomon' or shot=='B': return False
    return y<18.5 if shot=='A' else (y<21 and x>2)
peep=[o for o,t,_ in parts if t in('olomon','rahbar')]
# studiya (yashil fon)
def studio():
    gm=S.mat('yashil',(.045,.26,.06),.85,0,S.f_dirt((.055,.27,.075),.86,.5)); dk=S.mat('studiya',(.05,.05,.05),.8); bt=S.mat('st_pol',(.2,.2,.2),.45,0,S.f_dirt((.20,.19,.175),.6,.7)); G=S.Geo(); o=[]
    o.append(S.Geo().box((-16,-12,-.2),(16,25,.008)).obj('stpol',bt))
    G.box((-16,24,0),(16,24.3,9)); G.box((-16.3,2,0),(-16,24,9)); G.box((16,2,0),(16.3,24,9)); G.box((9.6,13,0),(13.2,23.9,2.4)); o.append(G.obj('yashil',gm))
    G=S.Geo()
    for i in range(3): G.box((-16,23.93,2.9*i+2.8),(16,23.99,2.9*i+2.82))
    for y in range(-10,25,5): G.bar((-16,y,8.6),(16,y,8.6),.07)
    for x in range(-15,17,5): G.bar((x,-12,8.45),(x,24,8.45),.06)
    for x,y in ((-6.5,16),(7.2,17.5),(-9.5,9)):
        for k in range(3): z=k*2.094; G.bar((x+math.cos(z)*.8,y+math.sin(z)*.8,0),(x,y,1.4),.025)
        G.bar((x,y,1),(x,y,3.4),.03); G.box((x-.5,y-.2,3.2),(x+.5,y+.15,4.1))
    o.append(G.obj('rig',dk))
    em=emis('sb',lambda nt:(lambda n:(setattr(n.outputs[0],'default_value',(5,4.8,4.3,1)),n.outputs[0])[1])(nt.nodes.new('ShaderNodeRGB')))
    G=S.Geo(); G2=S.Geo()
    for x in (-2.9,.4,3.9): G.bar((x,18,3.75),(x,18,4.6),.34,24); G2.bar((x,18,4.6),(x,18,8.5),.02); G2.bar((x,18,4.6),(x,18,4.7),.36,24); G2.bar((x,18,3.7),(x,18,3.76),.36,24)
    o+=[G.obj('softboks',em),G2.obj('osma',dk)]
    for n,loc,e,sz,tg in (('s1',(-7,2,7.5),620,4,(0,12,1)),('s2',(8,4,7.5),420,4,(1,12,1)),('s3',(0,17,8),900,9,(0,23,3)),('s4',(0,-4,8),300,6,(0,2,0))):
        d=bpy.data.lights.new(n,'AREA'); d.energy=e; d.size=sz; d.color=(1,.95,.86); l=bpy.data.objects.new(n,d); l.location=loc; sc.collection.objects.link(l); l.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); l.visible_camera=False; o.append(l)
    return o
st=studio()
NB_={n:next(x for x in bpy.data.materials[n].node_tree.nodes if x.type=='BSDF_PRINCIPLED') for n in S.NURLAR}
def guruh(g):
    """faqat g guruh chiroqlari yonadi (None = hammasi)"""
    for o in lights: o.hide_render= g is not None and o['guruh']!=g
    for n,(gr,e) in S.NURLAR.items(): NB_[n].inputs['Emission Strength'].default_value= e if g in(None,gr) else 0
EN={o.name:o.data.energy for o in lights}; CO={o.name:tuple(o.data.color) for o in lights}
sun=bpy.data.lights.new('sun','SUN'); sun.energy=3.2; sun.angle=.02; sun=bpy.data.objects.new('sun',sun); sc.collection.objects.link(sun); sun.rotation_euler=Vector((.55,.5,-.8)).to_track_quat('-Z','Y').to_euler(); st.append(sun)
def reset():
    vl.material_override=None; amb(0); sc.render.film_transparent=True
    for l in list(wo.inputs[1].links): wn.links.remove(l)
    for o,_,_ in parts: o.hide_render=False; o.location,o.rotation_euler=base[o.name][0].copy(),base[o.name][1].copy(); o.scale=o.scale
    guruh(None)
    for o in lights: o.data.energy=EN[o.name]; o.data.color=CO[o.name]
    for o in st: o.hide_render=True
    vl.use_pass_diffuse_color=False
def exr(multi=False):
    im=sc.render.image_settings; im.media_type='MULTI_LAYER_IMAGE' if multi else 'IMAGE'; im.file_format='OPEN_EXR_MULTILAYER' if multi else 'OPEN_EXR'; im.color_depth='16'
    try: im.color_mode='RGBA'
    except Exception: pass
def go(name,w=W,spp=SPP,b=3,multi=False,dn=True):
    f=f'{out}/{name}.exr'
    if os.path.exists(f): return
    S.sozla(w,round(w*9/16/2)*2,spp,b); sc.cycles.use_denoising=dn; exr(multi); sc.render.filepath=f; t=time.time(); bpy.ops.render.render(write_still=True); print('OK',name,round(time.time()-t,1),flush=True)
def only(shot,keep): 
    for o,t,_ in parts: o.hide_render=not keep(o,t)
ease=lambda t:1-(1-max(0,min(1,t)))**4
smooth=lambda t:(lambda u:u*u*u*(u*(u*6-15)+10))(max(0,min(1,t)))
# yig'ilish oynalari: guruh -> (boshlanish, davomiylik, tarqoqlik) kadrda
WIN={'yol':(0,14,10),'pol':(0,14,26),'devor':(8,16,26),'ustun':(20,15,24),'koshin':(28,15,26),'arka':(34,15,24),'skam':(42,12,22),'shift':(46,16,24),'gumbaz':(52,20,26),'qandil':(66,16,24),'olomon':(74,15,30),'rahbar':(106,11,4),'poyezd':(70,46,0)}
NB=128; NA=46
def yig(f):
    for o,t,d in parts:
        s,n,sp=WIN[t]; u=(f-s-d*sp)/n; L,R=base[o.name]; o.hide_render=u<=0; e=1-ease(u); r=random.Random(o.name); side=1 if sum(v[0] for v in o.bound_box)>0 else -1
        D=Vector((0,0,0)); rz=0
        if t in('pol','yol'): D=Vector((0,0,-9*e))
        elif t in('devor','koshin'): D=Vector((side*(18 if t=='devor' else -5)*e,0,(0 if t=='devor' else 9)*e))
        elif t=='ustun': D=Vector((0,0,-7*e if 'us' in o.name else 12*e))
        elif t in('arka','shift'): D=Vector((side*5*e if t=='shift' else 0,0,14*e))
        elif t in('gumbaz','qandil'): D=Vector((0,0,(10 if t=='gumbaz' else 7)*e))
        elif t=='skam': D=Vector((0,0,8*e))
        elif t=='poyezd': D=Vector((0,75*(1-max(0,min(1,u)))**2.4,0))
        else: D=Vector((r.uniform(-1,1)*e,r.uniform(-1,1)*e,5*e)); rz=3*e
        o.location=L+D; o.rotation_euler=(R[0],R[1],R[2]+rz)
    k=smooth((f-50)/50)
    for o in lights: o.data.energy=EN[o.name]*k
    p,l,z=K['B']; k=smooth(f/(NB-10)); p0,l0=Vector((3.2,-9.5,1.1)),Vector((-1.5,16,3.4)); S.kamera(p0.lerp(Vector(p),k),l0.lerp(Vector(l),k),17+(z-17)*k)
def claylight():
    for o in lights: w=sum(CO[o.name])/3; o.data.color=(w,w*.985,w*.97)
    amb(.55,(.95,.97,1)); sun.hide_render=False; vl.material_override=clay
def plate(shot):
    only(shot,lambda o,t:live(shot,o))
    for o in lights: o.hide_render=True
    for o in st: o.hide_render=False
    for o in lights: o.hide_render=True
    sun.hide_render=True
    for o in st:
        if shot=='C' and o.name in('softboks','osma'): o.hide_render=True
for tk in tasks:
    shot,kind=tk.split('_',1); reset()
    for o in sc.objects: o.pass_index=0
    for o in peep: o.pass_index=1 if live(shot,o) else 0
    S.kamera(*K[shot])
    nol=kind.startswith('bg'); 
    if nol: only(shot,lambda o,t:not live(shot,o)); kind=kind[2:]
    nm=f'{shot}_{"bg" if nol else ""}{kind}'
    if kind in OV: vl.material_override=OV[kind]; go(nm,spp=8 if kind!='ao' else 24,b=0,dn=kind in('ao',))
    elif kind in('gumbaz','yolak','poyezd'):
        guruh(kind); vl.use_pass_diffuse_color=kind=='yolak'; go(nm,multi=kind=='yolak')
    elif kind=='hamma': vl.use_pass_diffuse_color=True; go(nm,multi=True)
    elif kind=='clay': claylight(); go(nm,spp=16,b=2)
    elif kind=='hajm':
        vl.material_override=blk; wn.links.new(vs.outputs[0],wo.inputs[1]); sc.render.film_transparent=False
        go(nm,w=W//2,spp=64,b=1)
    elif kind=='plate': plate(shot); go(nm)
    elif kind=='sinovclay':
        claylight()
        for f in (22,48,66,90): yig(f); go(f'{nm}{f}',w=640,spp=6,b=1)
    elif kind=='anim' and shot=='B':
        claylight()
        for f in range(opt.get('--dan',0),NB,STEP): yig(f); go(f'Banim/{f:04d}',w=1600,spp=5,b=1)
    elif kind=='anim' and shot=='A':
        plate('A'); p,l,z=map(lambda v:Vector(v) if isinstance(v,tuple) else v,K['A'])
        for f in range(0,NA,STEP):
            k=smooth(f/(NA-1)); e=1-k; S.kamera(p+Vector((.5*e,1.15*e,-.35*e)),l+Vector((.25*e,0,-.42*e)),z+3*e)
            for o in peep:
                r=random.Random(o.name); R=base[o.name][1]; o.rotation_euler=(R[0]+.012*e*math.sin(f*.11+r.random()*6),.012*e*math.sin(f*.09+r.random()*6),R[2]+.05*e*math.sin(f*.08+r.random()*6))
            go(f'Aanim/{f:04d}',w=1600,spp=10)
    elif kind=='keldi':   # poyezd kirib keladi: to'liq yorug'lik bilan haqiqiy kadrlar
        tr=[o for o,t,_ in parts if t=='poyezd']+[o for o in lights if o['guruh']=='poyezd' and o.name[:6]!='portal']; L0={o.name:o.location.copy() for o in tr}; N=60
        for f in range(opt.get('--dan',0),N,STEP):
            u=min(1,f/(N-10)); d=46*(1-u)**2.2
            for o in tr: o.location=L0[o.name]+Vector((0,d,0))
            p,l,z=K['C']; e=1-smooth(f/(N-1)); S.kamera(Vector(p)+Vector((-.25*e,-.5*e,.12*e)),l,z)
            for o in peep:
                r=random.Random(o.name); R=base[o.name][1]; o.rotation_euler=(R[0]+.01*math.sin(f*.09+r.random()*6),.01*math.sin(f*.07+r.random()*6),R[2]+.04*math.sin(f*.05+r.random()*6))
            go(f'Canim/{f:04d}',w=opt.get('--w',1600),spp=12)
    elif kind=='tile':    # qo'shimcha odamlar yashil fonda, 8 ta kichik syomka
        plate('B'); only('B',lambda o,t:False); pool=[o for o in peep if TAG[id(o)]=='olomon']; random.Random(3).shuffle(pool); S.kamera((0,7.5,1.5),(0,15,1.05),34)
        for k in range(8):
            for j in range(3):
                o=pool[k*3+j]; o.hide_render=False; o.location=(-1.02+1.02*j+.06*((k*7+j*3)%3-1),14.5+.25*((j+k)%2),.014); o.rotation_euler=(0,0,.25*((j*5+k)%5-2))
            go(f'tile{k}',w=960,spp=16)
            for j in range(3): pool[k*3+j].hide_render=True
