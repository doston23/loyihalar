# Tungi yo'lda Spark. yo.py S|Q  (S=rangli ish ko'rinishi, Q=haqiqiy) KADRLAR(a-b yoki a,b) W H SPP
import bpy,sys,os,math,random,subprocess,time
from mathutils import Matrix,Vector
MODE,FR_,W,H,SPP=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]);BASE='/tmp/claude-0/s/154332433481/scratchpad/';ME_=BASE+'yl/';OUT=ME_+os.environ.get('CH','v')+'/'
os.makedirs(OUT,exist_ok=True);src=open(BASE+'qor/sahna.py').read();src=src[:src.index("# ---------- qorli yer")]
i=src.index("# ---------- mashina");src=src[:i]+"def qorla(*a,**k):pass\n"+src[i:]
sys.argv=['s','old',str(W),str(H),str(SPP)];exec(src)
inp(P('body'),Base_Color=(.05,.056,.066,1),Metallic=.85,Roughness=.36,Coat_Weight=1,Coat_Roughness=.03,Coat_IOR=1.5)
# ---------- mashina ota-obyekti va g'ildiraklar
V=25.;FPS=24;root=bpy.data.objects.new('root',None);sc.collection.objects.link(root);bpy.context.view_layer.update()
LY=-1.75;GZ=.035;AX=[bpy.data.objects.new('ax%d'%k,None) for k in range(2)]
for e,x in zip(AX,(1.3087,-1.0534)):sc.collection.objects.link(e);e.parent=root;e.location=(x,0,.264)
bpy.context.view_layer.update()
def ota(o,p):
    w=o.matrix_world.copy();o.parent=p;o.matrix_parent_inverse=p.matrix_world.inverted();o.matrix_world=w
for o in [o for o in sc.objects if o.type=='MESH']:
    B=[o.matrix_world@Vector(c) for c in o.bound_box];x0,x1=min(b.x for b in B),max(b.x for b in B);y0=min(abs(b.y) for b in B);cx=(x0+x1)/2;g=None
    if y0>.5 and x1-x0<.63:
        for k,x in enumerate((1.305,-1.055)):
            if x0>x-.31 and x1<x+.32 and max(b.z for b in B)<.6 and abs(cx-x)<.05:g=AX[k]
    ota(o,g or root)
em=bpy.data.materials.new('chiroq');em.use_nodes=True;inp(em.node_tree.nodes['Principled BSDF'],Emission_Color=(.93,.96,1,1),Emission_Strength=90)
inp(P('r_glass'),Emission_Strength=3.5)
for y in(-1,1):
    for x,yy,z,R in((-1.47,.605,.745,.03),(-1.525,.555,.305,.022)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=R,location=(x,y*yy,z));o=bpy.context.object;o.data.materials.append(em);ota(o,root)
    l=bpy.data.lights.new('f','SPOT');l.energy=420;l.spot_size=1.1;l.spot_blend=.8;l.color=(.93,.96,1);l.shadow_soft_size=.06;o=bpy.data.objects.new('f',l);sc.collection.objects.link(o);o.location=(-1.9,y*.6,.7);o.rotation_euler=Vector((-1,y*.05,-.06)).to_track_quat('-Z','Y').to_euler();bpy.context.view_layer.update();ota(o,root)
    l=bpy.data.lights.new('q','AREA');l.energy=14;l.size=.25;l.color=(1,.03,.01);o=bpy.data.objects.new('q',l);sc.collection.objects.link(o);o.location=(1.85,y*.6,.95);o.rotation_euler=Vector((1,0,-.35)).to_track_quat('-Z','Y').to_euler();bpy.context.view_layer.update();ota(o,root)
l=bpy.data.lights.new('yon','AREA');l.energy=170;l.size=1.6;l.color=(.8,.88,1);YL=bpy.data.objects.new('yon',l);sc.collection.objects.link(YL);YL.location=(-1.9,-3.2,1.3);YL.rotation_euler=Vector((.8,2.4,-1.0)).to_track_quat('-Z','Y').to_euler();YL.visible_camera=False;bpy.context.view_layer.update();ota(YL,root)
# ---------- yo'l (mashina -x tomonga yuradi)
def mat(n,**a):
    m=bpy.data.materials.new(n);m.use_nodes=True;inp(m.node_tree.nodes['Principled BSDF'],**a);return m
def quti(x0,x1,y0,y1,z0,z1,m):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.scale=(x1-x0,y1-y0,z1-z0);o.data.materials.append(m);return o
X0,X1=-500,340
a=mat('asfalt',Roughness=.5);t=a.node_tree;b=t.nodes['Principled BSDF'];g=nd(t,'ShaderNodeNewGeometry');mp=nd(t,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(.45,.45,.45);t.links.new(g.outputs['Position'],mp.inputs[0])
def rasm(f,nc=True):
    i=nd(t,'ShaderNodeTexImage');i.image=bpy.data.images.load(ME_+f)
    if nc:i.image.colorspace_settings.name='Non-Color'
    t.links.new(mp.outputs[0],i.inputs[0]);return i.outputs[0]
mx=nd(t,'ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');mx.inputs[0].default_value=1;t.links.new(rasm('as_diff.jpg',False),mx.inputs[6]);mx.inputs[7].default_value=(.34,.36,.40,1);t.links.new(mx.outputs[2],b.inputs['Base Color'])
nm=nd(t,'ShaderNodeNormalMap');nm.inputs[0].default_value=.3;t.links.new(rasm('as_nor_gl.jpg'),nm.inputs[1]);t.links.new(nm.outputs[0],b.inputs['Normal']);t.links.new(ramp(t,noise(t,g.outputs['Position'],.35,5),.35,.65,.22,.55),b.inputs['Roughness'])
quti(X0,X1,-4.2,4.2,-.2,0,a)
er=mat('yer',Base_Color=(.012,.016,.012,1),Roughness=.95);quti(X0,X1,-80,-4.2,-.25,-.04,er);quti(X0,X1,4.2,80,-.25,-.04,er)
ch=mat('chiziq',Base_Color=(.55,.56,.58,1),Roughness=.6)
for y in(-3.75,3.75):quti(X0,X1,y-.07,y+.07,-.01,.004,ch)
x=X0
me=None
while x<X1:
    if me is None:o=quti(x,x+3,-.07,.07,-.01,.004,ch);me=o
    else:o=me.copy();sc.collection.objects.link(o);o.location.x=x+1.5
    x+=9
tem=mat('temir',Base_Color=(.35,.36,.38,1),Metallic=1,Roughness=.45)
quti(X0,X1,5.0,5.06,.48,.78,tem);quti(X0,X1,4.97,5.0,.58,.68,tem);x=X0;me=None
while x<X1:
    if me is None:me=quti(x,x+.1,5.06,5.16,-.2,.74,tem)
    else:o=me.copy();sc.collection.objects.link(o);o.location.x=x+.05
    x+=4
D2=BASE+'qor/fir_tree_01/fir_tree_01.blend'
with bpy.data.libraries.load(D2) as(A_,B_):B_.objects=[n for n in A_.objects if n in('fir_tree_01_a_LOD1','fir_tree_01_b_LOD1','fir_tree_01_c_LOD1')]
TR=list(B_.objects);random.seed(11)
for i in range(1000):
    x=random.uniform(X0,X1);s=random.choice((-1,1));y=s*(random.uniform(7.5,14) if i%3 else random.uniform(14,40));o=random.choice(TR).copy();sc.collection.objects.link(o);o.matrix_world=Matrix.Translation((x,y,-.3))@Matrix.Rotation(random.random()*6.28,4,'Z')@Matrix.Scale(random.uniform(.45,.95)*(1 if i%3 else 1.25),4)
# ---------- osmon
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;t=w.node_tree;bg=t.nodes['Background'];e=nd(t,'ShaderNodeTexEnvironment');e.image=bpy.data.images.load(ME_+'kloofendal_overcast_puresky.hdr');mp=nd(t,'ShaderNodeMapping');mp.inputs['Rotation'].default_value[2]=math.radians(60);tc=nd(t,'ShaderNodeTexCoord');t.links.new(tc.outputs['Generated'],mp.inputs[0]);t.links.new(mp.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.55
w.mist_settings.start=4;w.mist_settings.depth=496;w.mist_settings.falloff='LINEAR';pass
if MODE=='Q':   # kameraga ko'rinadigan osmon: kontrastli bulut + ufq tumani
    import numpy as np
    px=np.array(e.image.pixels[:],dtype='f4').reshape(e.image.size[1],e.image.size[0],-1)[...,:3].mean(-1);hh=px.shape[0];md=float(np.median(px[int(hh*.54):int(hh*.78)]))
    def M(op,a,b=None,cl=False):
        m=nd(t,'ShaderNodeMath',operation=op,use_clamp=cl)
        for i,v in enumerate((a,b)):
            if v is None:continue
            if isinstance(v,(int,float)):m.inputs[i].default_value=v
            else:t.links.new(v,m.inputs[i])
        return m.outputs[0]
    bw=nd(t,'ShaderNodeRGBToBW');t.links.new(e.outputs[0],bw.inputs[0]);L_=M('MINIMUM',M('POWER',M('DIVIDE',bw.outputs[0],md),2.6),2.6)
    sx=nd(t,'ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Generated'],sx.inputs[0]);hz=M('MULTIPLY',M('EXPONENT',M('MULTIPLY',M('MAXIMUM',sx.outputs[2],0.),-9.)),.8)
    def rang(v,c):
        m=nd(t,'ShaderNodeVectorMath',operation='SCALE');m.inputs[0].default_value=c;t.links.new(v,m.inputs['Scale']);return m.outputs[0]
    ad=nd(t,'ShaderNodeVectorMath',operation='ADD');t.links.new(rang(M('MULTIPLY',L_,M('SUBTRACT',1.,hz)),(.66,.70,.78)),ad.inputs[0]);t.links.new(rang(hz,(.19,.24,.34)),ad.inputs[1])
    b2=nd(t,'ShaderNodeBackground');t.links.new(ad.outputs[0],b2.inputs[0]);lp=nd(t,'ShaderNodeLightPath');ms=nd(t,'ShaderNodeMixShader');t.links.new(lp.outputs['Is Camera Ray'],ms.inputs[0]);t.links.new(bg.outputs[0],ms.inputs[1]);t.links.new(b2.outputs[0],ms.inputs[2]);t.links.new(ms.outputs[0],[n for n in t.nodes if n.type=='OUTPUT_WORLD'][0].inputs[0])
GXS=[]
if MODE=='Q':   # tuman: materiallarning ichida (kamera nuri uchun), ekrandagi nur markazi bilan
    def nur(t):
        global M
        def M(op,a,b=None):
            m=nd(t,'ShaderNodeMath',operation=op)
            for i,v in enumerate((a,b)):
                if v is None:continue
                if isinstance(v,(int,float)):m.inputs[i].default_value=v
                else:t.links.new(v,m.inputs[i])
            return m.outputs[0]
        tc=nd(t,'ShaderNodeTexCoord');sx=nd(t,'ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Window'],sx.inputs[0]);gv=nd(t,'ShaderNodeValue');GXS.append(gv)
        a=M('POWER',M('ABSOLUTE',M('DIVIDE',M('SUBTRACT',sx.outputs[0],gv.outputs[0]),.34)),2.);b=M('POWER',M('ABSOLUTE',M('DIVIDE',M('SUBTRACT',sx.outputs[1],.55),.13)),2.)
        return M,sx,M('EXPONENT',M('MULTIPLY',M('ADD',a,b),-1.))
    def rg(t,g,c0,c1):
        v=nd(t,'ShaderNodeVectorMath',operation='SCALE');v.inputs[0].default_value=c1;t.links.new(g,v.inputs['Scale']);w_=nd(t,'ShaderNodeVectorMath',operation='ADD');t.links.new(v.outputs[0],w_.inputs[0]);w_.inputs[1].default_value=c0;return w_.outputs[0]
    for m in bpy.data.materials:
        if not(m.name in('asfalt','yer','chiziq','temir') or m.name.startswith('fir_tree')) or not m.node_tree:continue
        t=m.node_tree;M,sx,g=nur(t);cd=nd(t,'ShaderNodeCameraData');lp=nd(t,'ShaderNodeLightPath')
        k=M('MULTIPLY',M('MULTIPLY',M('SUBTRACT',1.,M('EXPONENT',M('DIVIDE',M('MAXIMUM',M('SUBTRACT',cd.outputs['View Distance'],10.),0.),-75.))),.86),lp.outputs['Is Camera Ray'])
        em2=nd(t,'ShaderNodeEmission');t.links.new(rg(t,g,(.15,.19,.27),(1.,1.02,1.06)),em2.inputs[0]);mx=nd(t,'ShaderNodeMixShader');t.links.new(k,mx.inputs[0]);t.links.new(em2.outputs[0],mx.inputs[2])
        dst=t.nodes['Mix Shader.001'].inputs[2] if 'twig' in m.name else [n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0].inputs[0]
        src=dst.links[0].from_socket;t.links.new(src,mx.inputs[1]);t.links.new(mx.outputs[0],dst)
        if 'twig' in m.name:assert src.node.name=='Add Shader',src.node.name
    t=w.node_tree;M,sx,g=nur(t);h=M('EXPONENT',M('DIVIDE',M('MAXIMUM',M('SUBTRACT',sx.outputs[1],.53),0.),-.07));v=nd(t,'ShaderNodeVectorMath',operation='SCALE');v.inputs[0].default_value=(.9,.92,.95);t.links.new(M('MULTIPLY',h,g),v.inputs['Scale']);A2=nd(t,'ShaderNodeVectorMath',operation='ADD');t.links.new(ad.outputs[0],A2.inputs[0]);t.links.new(v.outputs[0],A2.inputs[1]);t.links.new(A2.outputs[0],b2.inputs[0])
# ---------- harakat: A 0-71 yaqinlashib o'tadi, B 72-119 o'zib ketadi, C 120-183 g'ildirak
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;c.sensor_fit='VERTICAL';c.sensor_height=36;c.clip_end=900
TT=184
def joy(n):   # mashina x, kamera joyi, nishon, linza
    t=n/FPS;cx=-V*t-0;q=lambda f:.012*math.sin(n*f)
    if n<72:
        u=n/71;d=15*(1-u)**1.0-3.2*u+2.2*math.sin(math.pi*u)*.9      # kamera mashinadan qancha oldinda
        p=Vector((cx-1.8-d,-.15+.0*u,.95));yaw=.10+.16*u;tg=p+Vector((math.cos(yaw)*10,-math.sin(yaw)*10*.62,-.10*10*.3));L=30
    elif n<120:
        u=(n-72)/47;d=-1.2+ (u**1.25)*17;p=Vector((cx+1.9+d,.25,1.0));tg=p+Vector((-10,-1.9*(1-u)-.9*u,-.35));L=28
    else:
        u=(n-120)/63;p=Vector((cx+.08-.10*u,-3.02,.42));tg=p+Vector((-10,1.9,.35));L=24
    p+=Vector((0,q(1.3)+q(.47),q(1.9)+q(.71)));return cx,p,tg,L
from mathutils import Euler
def joy(n):
    import os
    cx=-V*n/FPS;mx,my,mz,tz,L=map(float,os.environ['KAM'].split(','));p=Vector((cx-mx,LY+my,mz));return cx,p,Vector((cx-1.2,LY,tz)),L
def silkin(m):   # referensdan o'lchangan qo'l kamerasi tebranishi: ~2 Hz, 0.2/0.34/0.35 daraja, mashina o'tganda kuchayadi
    t=m/FPS;k=1+2.6*math.exp(-((m-63)/5)**2)+2.2*math.exp(-max(m-72,0)/7)*(72<=m<120)+(.35 if m>=120 else 0)
    w=lambda fs,ph:sum(a*math.sin(6.2832*f*t+ph*(i+1)*1.7) for i,(f,a) in enumerate(fs))
    yaw=w(((.9,.15),(2.2,.20),(4.1,.08)),1.1);pit=w(((1.1,.20),(2.0,.38),(4.6,.12)),2.3);rol=w(((1.0,.30),(2.5,.34),(5.2,.08)),.7)
    return Euler((math.radians(pit*k),math.radians(yaw*k),math.radians(rol*k))).to_quaternion()
def quy(o,path,f,i=-1):o.keyframe_insert(path,frame=f,index=i)
# kesim joylarida harakat xiraligi aralashmasin: har bir kadr uchun uch nuqta
def holat(n):
    for o in(root,co,*AX):o.animation_data_clear()
    a=0 if n<72 else 72 if n<120 else 120;z=71 if n<72 else 119 if n<120 else 183
    for k in(-1,0,1):
        m=n+k*(MODE=='Q');cx,p,tg,L=joy(m if a<=m<=z else n)
        if not a<=m<=z:cx0,p0,_,_=joy(n);r1,r2=joy(n-k)[0:2];cx=2*cx0-r1;p=2*p0-r2
        root.location=(cx,LY,GZ+.006*math.sin(m*2.1));quy(root,'location',n+k)
        co.location=p;co.rotation_mode='QUATERNION';co.rotation_quaternion=(tg-joy(m if a<=m<=z else n)[1]).to_track_quat('-Z','Y');c.lens=L;quy(co,'location',n+k);quy(co,'rotation_quaternion',n+k)
        for e in AX:e.rotation_euler=(0,-math.radians(14*n+(14 if MODE=='S' else 36)*k),0);quy(e,'rotation_euler',n+k)
    for o in(root,co,*AX):
        ac=o.animation_data.action
        for fc in (ac.fcurves if hasattr(ac,'fcurves') else [f for l in ac.layers for s in l.strips for b in s.channelbags for f in b.fcurves]):
            for kp in fc.keyframe_points:kp.interpolation='LINEAR'
    YL.hide_render=n<120
    for v in GXS:v.outputs[0].default_value=.78 if n<72 else .74 if n<120 else .30
    sc.frame_set(n)
r=sc.render;r.engine='CYCLES';y=sc.cycles;r.resolution_x=W;r.resolution_y=H;y.samples=SPP;y.use_denoising=True;y.use_adaptive_sampling=True;y.adaptive_threshold=.04;y.max_bounces=5;y.transparent_max_bounces=12;y.sample_clamp_indirect=5;y.caustics_reflective=y.caustics_refractive=False;y.denoising_prefilter='FAST'
if MODE=='Q':
    r.use_motion_blur=True;r.motion_blur_shutter=.55;r.image_settings.media_type='MULTI_LAYER_IMAGE';r.image_settings.file_format='OPEN_EXR_MULTILAYER';r.image_settings.color_depth='16'
else:
    m=bpy.data.materials.new('tasodif');m.use_nodes=True;t=m.node_tree;t.nodes.clear();oi=nd(t,'ShaderNodeObjectInfo');wn=nd(t,'ShaderNodeTexWhiteNoise',noise_dimensions='1D');t.links.new(oi.outputs['Random'],wn.inputs['W']);hs=nd(t,'ShaderNodeCombineColor',mode='HSV');t.links.new(wn.outputs[0],hs.inputs[0]);hs.inputs[1].default_value=.42
    lw=nd(t,'ShaderNodeNewGeometry');vt=nd(t,'ShaderNodeVectorTransform',vector_type='NORMAL',convert_from='WORLD',convert_to='CAMERA');t.links.new(lw.outputs['Normal'],vt.inputs[0]);dp=nd(t,'ShaderNodeVectorMath',operation='DOT_PRODUCT');dp.inputs[1].default_value=(-.35,.6,-.72);t.links.new(vt.outputs[0],dp.inputs[0]);t.links.new(ramp(t,dp.outputs['Value'],-.5,1.,.12,.62),hs.inputs[2])
    em_=nd(t,'ShaderNodeEmission');t.links.new(hs.outputs[0],em_.inputs[0]);ou=nd(t,'ShaderNodeOutputMaterial');t.links.new(em_.outputs[0],ou.inputs[0]);sc.view_layers[0].material_override=m
    for l in list(t.links):pass
    w.node_tree.links.remove(bg.inputs[0].links[0]);bg.inputs[0].default_value=(.045,.043,.045,1);bg.inputs[1].default_value=1;sc.view_settings.view_transform='Standard';r.image_settings.file_format='JPEG';r.image_settings.quality=95;y.use_denoising=False;y.samples=16;r.use_motion_blur=True;r.motion_blur_shutter=.5;y.use_adaptive_sampling=False;y.max_bounces=0
r.use_persistent_data=True
N=[int(v) for v in FR_.split(',')] if ',' in FR_ or '-' not in FR_ else list(range(int(FR_.split('-')[0]),int(FR_.split('-')[1])+1))
for n in N:
    o=f'{OUT}{MODE}{n:04d}.jpg'
    if os.path.exists(o):continue
    t0=time.time();holat(n);y.samples=SPP*(2 if n>=120 else 1) if MODE=='Q' else 16
    if MODE=='S':r.filepath=o;bpy.ops.render.render(write_still=True)
    else:
        x_=o[:-4]+'.exr';r.filepath=x_;y.seed=n;bpy.ops.render.render(write_still=True);subprocess.run(['python3',ME_+'post.py',x_,o,str(n)],check=True);os.environ.get('SAQ') or os.remove(x_)
    print('KADR',o[-9:],round(time.time()-t0,1),flush=True)
