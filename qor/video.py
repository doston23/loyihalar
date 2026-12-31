# video.py QISM W H SPP [kadrlar: a-b yoki a,b,c]   QISM: kul | bir | faraa | orqa. Tayyor kadrlarni o'tkazib yuboradi.
import sys,os,math,subprocess
Dq='/tmp/claude-0/s/154332433481/scratchpad/qor/'
QS,VW,VH,VS=sys.argv[1],*map(int,sys.argv[2:5]);KD=sys.argv[5] if len(sys.argv)>5 else None
s=open(Dq+'sahna.py').read().replace("bpy.ops.render.render(write_still=True)","").replace("N=1500;","N=1100;").replace("'b_LOD0'","'c_LOD0'")
KUL=QS=='kul';sys.argv=['s','old',str(VW),str(VH),str(VS)]+(['g'] if KUL else []);exec(s)
# (kadr oralig'i, fokus, linza, diafragma, [boshi (joy,nishon), oxiri])
S={'bir':((0,144),(-1.65,-.5,.7),42,4,[(P0,Q),((-4.75,-2.95,.95),(-.95,-.08,.98))]),
   'faraa':((144,192),(-1.6,-.6,.72),50,2.8,[((-3.25,-1.35,.92),(-1.45,-.42,.7)),((-2.85,-1.85,.8),(-1.38,-.42,.66))]),
   'orqa':((192,308),(1.75,-.5,.7),40,4,[((5.3,-1.7,1.3),(.3,.0,1.12)),((4.75,-2.95,1.1),(.25,.0,1.05))])}
S['kul']=((0,72),)+S['bir'][1:]
(a,b),fo,L,FS,T2=S[QS];A,B=S['bir' if KUL else QS][0]
c.lens=L;c.dof.aperture_fstop=FS
if KUL:
    bg.inputs[0].default_value=(.3,.3,.3,1);inp(bpy.data.materials['loy'].node_tree.nodes['Principled BSDF'],Base_Color=(.2,.2,.2,1))
    for o in sc.objects:
        if o.type=='MESH':
            for i in range(len(o.data.materials)):o.data.materials[i]=bpy.data.materials['loy']
else:
    # mokriy asfalt: to'q kulrang metallik, ustida qalin lak
    b0=P('body');inp(b0,Base_Color=(.05,.056,.066,1),Metallic=.85,Roughness=.36,Coat_Weight=1,Coat_Roughness=.025,Coat_IOR=1.5)
    t=M['body'].node_tree;g=nd(t,'ShaderNodeNewGeometry');v=nd(t,'ShaderNodeTexVoronoi');inp(v,Scale=900);t.links.new(g.outputs['Position'],v.inputs['Vector']);q=nd(t,'ShaderNodeSeparateColor');t.links.new(v.outputs['Color'],q.inputs[0]);t.links.new(ramp(t,q.outputs[0],0,1,.28,.46),b0.inputs['Roughness'])
sc.view_layers[0].use_pass_mist=True;sc.world.mist_settings.start=7;sc.world.mist_settings.depth=133;sc.world.mist_settings.falloff='LINEAR';sc.view_layers[0].use_pass_z=False
sc.cycles.max_bounces=5;sc.cycles.transparent_max_bounces=10;r.use_persistent_data=True
Z=[(o,o.location.copy(),random.uniform(.5,1.1),random.uniform(0,6)) for o in sc.objects if o.data and o.data.name=='z']
F=range(a,b)
if KD:F=range(*map(int,KD.split('-'))) if '-' in KD else map(int,KD.split(','))
import time
VD=os.environ.get('VD',Dq+'v/')
if os.environ.get('TEZ'):sc.cycles.adaptive_threshold=.06;sc.cycles.denoising_prefilter='FAST';sc.cycles.denoising_quality='BALANCED';sc.cycles.max_bounces=4;sc.cycles.transparent_max_bounces=14;sc.cycles.adaptive_min_samples=8
for f in F:
    o=VD+f'{QS}_{f:04d}.jpg'
    if os.path.exists(o):continue
    t0=time.time();u=(f-A)/(B-1-A);u=u*u*(3-2*u)*.6+u*.4
    p=Vector(T2[0][0]).lerp(Vector(T2[1][0]),u);n=Vector(T2[0][1]).lerp(Vector(T2[1][1]),u);co.location=p;co.rotation_euler=(n-p).to_track_quat('-Z','Y').to_euler();c.dof.focus_distance=(Vector(fo)-p).length
    for z,l,w1,ph in Z:z.location=(l.x+.12*math.sin(f/24*1.3+ph)+.2*f/24-.8,l.y+.08*math.cos(f/24+ph),(l.z-w1*.55*f/24)%4)
    sc.cycles.seed=f;r.filepath=VD+f'{QS}_{f:04d}.exr';bpy.ops.render.render(write_still=True)
    subprocess.run(['python3',Dq+'post2.py',r.filepath,o,str(f)],check=True);os.environ.get('SAQ') or os.remove(r.filepath);print('KADR',f,round(time.time()-t0,1),flush=True)
