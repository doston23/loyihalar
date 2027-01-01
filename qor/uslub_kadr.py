# 10 bosqichli sahna. bosqich.py A a b [qadam] | G | S nom,... | sinov
import sys,os,math,json,subprocess,time
Dq='/tmp/claude-0/s/154332433481/scratchpad/qor/';E='/tmp/claude-0/s/154332433481/scratchpad/sp/';NAM=bool(os.environ.get('NAM'));AR=sys.argv[1:];K=json.load(open(E+'sched.json'))['st']
KK=K
if NAM:E+='N/'
for q in 'AGSx':os.makedirs(E+q,exist_ok=True)
s=open(Dq+'sahna.py').read().replace("bpy.ops.render.render(write_still=True)","").replace("N=1500;","N=1100;").replace("'b_LOD0'","'c_LOD0'")
a="t.links.new(f,mx.inputs[0])";assert a in s
s=s.replace(a,"f=mth(t,'MULTIPLY',f,1.);SNOW.append(f.node);"+a);SNOW=[]
sys.argv=['s','old']+(['360','640','10'] if NAM else ['720','1280','18']);exec(s);K=KK
TREE=[o for o in sc.objects if o.data and o.name.split('_')[0] in('fir','dry')];FL=[o for o in sc.objects if o.data and o.data.name=='z']
for o in FL:o.hide_render=True
LAMP=[o for o in sc.objects if (o.type=='LIGHT' and o.data.type=='SPOT') or (o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name=='chiroq')];SUN=next(o for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN')
b0=P('body');inp(b0,Base_Color=(.05,.056,.066,1),Metallic=.85,Roughness=.36,Coat_Weight=1,Coat_Roughness=.025,Coat_IOR=1.5)
t=M['body'].node_tree;g=nd(t,'ShaderNodeNewGeometry');v=nd(t,'ShaderNodeTexVoronoi');inp(v,Scale=900);t.links.new(g.outputs['Position'],v.inputs['Vector']);q=nd(t,'ShaderNodeSeparateColor');t.links.new(v.outputs['Color'],q.inputs[0]);t.links.new(ramp(t,q.outputs[0],0,1,.28,.46),b0.inputs['Roughness'])
loy=bpy.data.materials.new('loy');loy.use_nodes=True;inp(loy.node_tree.nodes['Principled BSDF'],Base_Color=(.2,.2,.2,1),Roughness=.55)
pol=bpy.data.materials.new('pol');pol.use_nodes=True;inp(pol.node_tree.nodes['Principled BSDF'],Base_Color=(.3,.3,.3,1),Roughness=.7)
bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,-.033));pl=bpy.context.object;pl.data.materials.append(pol)
W1=sc.world;W0=bpy.data.worlds.new('w0');W0.use_nodes=True;W0.node_tree.nodes['Background'].inputs[0].default_value=(.27,.27,.27,1);W0.node_tree.nodes['Background'].inputs[1].default_value=1
t=W1.node_tree;lp=nd(t,'ShaderNodeLightPath');osm=nd(t,'ShaderNodeBackground');osm.inputs[0].default_value=(.62,.72,.85,1);osm.inputs[1].default_value=1;mw=nd(t,'ShaderNodeMixShader');KQ=mth(t,'MULTIPLY',lp.outputs['Is Camera Ray'],1.)
bgn=t.nodes['Background'];ow=next(n for n in t.nodes if n.type=='OUTPUT_WORLD');t.links.new(KQ,mw.inputs[0]);t.links.new(bgn.outputs[0],mw.inputs[1]);t.links.new(osm.outputs[0],mw.inputs[2]);t.links.new(mw.outputs[0],ow.inputs[0])
ALL=CAR+[o for o in sc.objects if o.name.startswith(('raqam','Cube'))];OM={o:[m for m in o.data.materials] for o in ALL};RAQ=[o for o in ALL if o.name.startswith(('raqam','Cube'))]
eR=P('r_glass').inputs['Emission Strength']
bx=bpy.data.materials.new('soft');bx.use_nodes=True;inp(bx.node_tree.nodes['Principled BSDF'],Base_Color=(0,0,0,1),Emission_Color=(1,1,1,1),Emission_Strength=3.2)
BOX=[]
for p_,s_ in(((-1.2,-2.6,3.0),(5,.55,1)),((-3.6,-.3,3.2),(.5,3.2,1)),((.2,.7,3.4),(5,.35,1))):
    bpy.ops.mesh.primitive_plane_add(size=1,location=p_);o=bpy.context.object;o.scale=s_;o.rotation_euler=(Vector((-.4,0,.8))-Vector(p_)).to_track_quat('Z','Y').to_euler();o.data.materials.append(bx);o.visible_camera=False;o.visible_shadow=False;BOX.append(o)
RL=next(n for n in M['body'].node_tree.nodes if n.type=='MAP_RANGE' and abs(n.inputs[3].default_value-.28)<1e-4)
def holat(k):
    for o in BOX:o.hide_render=k>=3
    RL.inputs[3].default_value,RL.inputs[4].default_value=(.28,.46) if k>=2 else (.55,.72)
    for o in ALL:
        for i,m in enumerate(OM[o]):o.data.materials[i]=loy if k<1 else m
    for o in RAQ:o.hide_render=k<1
    b0.inputs['Coat Weight'].default_value=1. if k>=2 else 0.
    sc.world=W1 if k>=3 else W0;KQ.node.inputs[1].default_value=0. if k>=5 else 1.
    SUN.data.energy=7.5 if k>=3 else 1.3;SUN.data.color=(1,.83,.62) if k>=3 else (1,1,1)
    yer.hide_render=k<4;pl.hide_render=k>=4
    for o in TREE:o.hide_render=k<5
    for n in SNOW:n.inputs[1].default_value=1. if k>=6 else 0.
    for o in LAMP:o.hide_render=k<7
    eR.default_value=1.2 if k>=7 else 0.
    c.dof.use_dof=k>=9
for w_ in(W0,W1):w_.mist_settings.start=7;w_.mist_settings.depth=133;w_.mist_settings.falloff='LINEAR'
sc.view_layers[0].use_pass_mist=True;sc.view_layers[0].use_pass_z=False
y=sc.cycles;y.max_bounces=5;y.transparent_max_bounces=14;y.adaptive_threshold=.05;y.denoising_prefilter='FAST';y.adaptive_min_samples=8;r.use_persistent_data=True
def kam(p,q,L):co.location=p;co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=L
KT=[0,K[1],K[2]+.3,K[3]+.3,K[4]+.2,K[5]+.6];KP=[(-7.0,-1.0,1.35,-.2,0,1.0),(-5.0,-3.1,1.15,-.45,0,.95),(-4.35,-3.5,1.1,-.8,-.1,.95),(-4.9,-3.0,1.25,-.45,0,1.02),(-5.8,-2.6,1.45,-.2,0,1.1),(*P0,*Q)]
def yol(t):
    t=min(t,KT[-1]);i=max(j for j in range(5) if KT[j]<=t);X=np.array(KP);h=KT[i+1]-KT[i];u=(t-KT[i])/h;m=lambda j:(X[j+1]-X[j-1])/(KT[j+1]-KT[j-1]) if 0<j<5 else X[0]*0
    p=X[i]*(2*u**3-3*u*u+1)+m(i)*h*(u**3-2*u*u+u)+X[i+1]*(3*u*u-2*u**3)+m(i+1)*h*(u**3-u*u);return p[:3],p[3:]
def chiz(o,k,fog,f=0,saq=None):
    t0=time.time();x=E+'x/'+os.path.basename(o)[:-4]+'.exr';y.seed=f;r.filepath=x;bpy.ops.render.render(write_still=True)
    for oo,ff in [(o,fog)]+(saq or []):subprocess.run(['python3',Dq+'post3.py',x,oo,str(f),str(k),str(ff)],check=True)
    os.remove(x);print('KADR',os.path.basename(o),round(time.time()-t0,1),flush=True)
OCH=[K[i]+.62 for i in range(1,5)]  # so'zdan keyin o'zgarish
if AR[0]=='A':
    a,b=int(AR[1]),int(AR[2]);st=int(AR[3]) if len(AR)>3 else 1
    for n in range(a,b,st):
        t=n/24;k=sum(t>=o for o in OCH);L=[k]
        if k<4 and OCH[k]-t<=.01:L.append(k+1)
        for j,o in enumerate(OCH):
            if 0<=t-o<.5:L.append(j)      # erish uchun eski holat ham kerak
        for kk in sorted(set(L)):
            o=E+f'A/{n:04d}_{kk}.jpg'
            if os.path.exists(o):continue
            holat(kk);kam(*yol(t),42);chiz(o,kk,0,n)
if AR[0]=='G':   # yakuniy taqqoslash uchun kulrang kadrlar
    holat(0)
    for f in range(30,94):
        o=E+f'G/{f:04d}.jpg'
        if os.path.exists(o):continue
        u=f/143;u=u*u*(3-2*u)*.6+u*.4;kam(Vector(P0).lerp(Vector((-4.75,-2.95,.95)),u),Vector(Q).lerp(Vector((-.95,-.08,.98)),u),42);chiz(o,0,0,f)
CS={'Y':((-.3,-4.7,1.05),(.1,0,1.1),40),'Z':((3.1,-2.35,.72),(1.3,-.55,.66),40),'O':((6.3,-.15,1.2),(0,0,1.42),40),'W':(P0,Q,42),'D':((-4.6,-4.1,1.5),(-.35,0,1.3),36),'F':((-3.25,-1.35,.92),(-1.45,-.42,.7),50),'T':((-6.9,-.9,1.2),(0,.1,1.5),40),'M':((-4.1,-2.5,1.0),(-1.0,-.25,1.02),55)}
u=72/143;u=u*u*(3-2*u)*.6+u*.4;CS['R']=(Vector(P0).lerp(Vector((-4.75,-2.95,.95)),u),Vector(Q).lerp(Vector((-.95,-.08,.98)),u),42)
if AR[0]=='S':
    if NAM:pass
    else:r.resolution_x,r.resolution_y=1080,1920;y.samples=24
    for n in AR[1].split(','):    # masalan W5
        o=E+f'S/{n}.jpg';kk=int(n[1:])
        if os.path.exists(o):continue
        holat(kk);kam(*CS[n[0]])
        c.dof.focus_distance=(Vector((-1.65,-.5,.7))-co.location).length;c.dof.aperture_fstop=1.1 if n[0]=='M' else 4
        if n=='R1':
            holat(9);y.use_denoising=False;y.samples=1;y.use_adaptive_sampling=False;kk=9;chiz(o,9,1);continue
        chiz(o,kk,1 if kk>=8 else 0,0,[(E+'S/T8.jpg',1)] if n=='T7' else None)
