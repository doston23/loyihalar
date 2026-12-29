import cv2,glob,os,re,numpy as np
PH='/tmp/claude-0/s/154332433481/scratchpad/ph/'
SZ=dict(aerial_asphalt_01=30,asphalt_02=3,leafy_grass=2,sparse_grass=2,dirt_aerial_02=20,concrete_pavement=1.8,white_rough_plaster=1,concrete_wall_008=2.71,painted_plaster_wall=2,brick_wall_10=1.9,grey_roof_tiles=3,corrugated_iron_02=2.7,clay_roof_tiles_02=2.5,bitumen=20,precast_concrete_wall=1.59)
M={}
for n in SZ:
    a=(cv2.imread(PH+f'tx/{n}_diff.jpg')[::8,::8,::-1]/255.)**2.2;M[n]=a.reshape(-1,3).mean(0);print(n,M[n].round(3))
FN='''color tx(string f,float a,float b,float sz){color c=texture(f,a/sz-floor(a/sz),b/sz-floor(b/sz));return color(pow(max(c[0],0),2.2),pow(max(c[1],0),2.2),pow(max(c[2],0),2.2));}
'''
D=lambda n:f'"{PH}tx/{n}_diff.jpg"'
C=lambda n,u,v,k=1:f'tx({D(n)},{u},{v},{SZ[n]*k})'
def Nr(n,u,v,k=1):m=M[n];return f'({C(n,u,v,k)}/color({m[0]:.4f},{m[1]:.4f},{m[2]:.4f}))'
def sub(f,L):
    s=open('../cy/'+f).read()
    for x,y in L:assert s.count(x)==1,(f,s.count(x),x);s=s.replace(x,y)
    open(f,'w').write(FN+s)
sub('fas.osl',[('Col=c*(.65+.5*n+.25*n3)*(1-.2*nr);',f'Col=c*mix(color(1),{Nr("bitumen","p[0]","p[1]")},.9)*(.8+.35*n)*(1-.2*nr);'),
 (' w*=.86+.22*r2;w*=(.80+.28*n)*(.9+.2*n3);',f' {{color t1={Nr("white_rough_plaster","s+id*3.1","z",2.3)};color t2={Nr("concrete_wall_008","s*.9+id*1.7","z+id",3.1)};color t3={Nr("painted_plaster_wall","s+id*5.3","z",3.7)};w*=.88+.22*r2;w*=mix(color(1),t1,.8)*mix(color(1),t2,.75)*mix(color(1),t3,.5)*(.86+.2*n);if(r1>=.82&&r1<.91)w=color(.36,.20,.14)*{Nr("brick_wall_10","s","z")}*(.75+.3*n)*mix(color(1),t2,.5);}}')])
sub('yol.osl',[('Col=color(.082,.080,.078)*(.72+.42*n+.12*n2+.25*n3);',f'color ta={Nr("aerial_asphalt_01","p[0]","p[1]")};color tb={Nr("asphalt_02","p[0]*.8+p[1]*.6","p[1]*.8-p[0]*.6",1.3)};Col=color(.105,.103,.100)*mix(color(1),ta,.85)*mix(color(1),tb,.6)*(.8+.4*n);')])
sub('yer.osl',[('color soil=mix(color(.27,.215,.155),color(.20,.17,.125),a)*(.72+.35*b+.25*d);',f'color soil=mix(color(.30,.245,.18),color(.22,.19,.145),a)*{Nr("dirt_aerial_02","p[0]*.9+p[1]*.44","p[1]*.9-p[0]*.44")};'),
 ("*(.55+.5*c+.5*d);",f'*mix({Nr("leafy_grass","p[0]","p[1]",1.7)},{Nr("sparse_grass","p[0]*.7+p[1]*.7","p[1]*.7-p[0]*.7",2.9)},smoothstep(.4,.6,b))*(.75+.5*a);'),
 ("color asp=color(.13,.126,.12)*(.75+.35*a+.25*d);",f'color asp=color(.135,.131,.125)*{Nr("aerial_asphalt_01","p[1]","p[0]")}*(.85+.3*a);'),
 ("*(.8+.25*a+.12*d)*mix(.72,1,smoothstep(0,.05,t));",f'*{Nr("concrete_pavement","p[0]","p[1]",1.5)}*(.85+.25*a);')])
s=open('../cy/tom.osl').read();i=s.index('Col=c*(.68');j=s.index('if(r<.42)Col=mix');s=s[:i]+f'color tt;if(r<.42)tt={Nr("grey_roof_tiles","uu","vv",1.3)};else if(r<.60)tt={Nr("clay_roof_tiles_02","uu","vv")};else tt={Nr("corrugated_iron_02","uu","vv")};Col=c*tt*(.8+.3*n)*(.94+.06*w);'+s[j:];open('tom.osl','w').write(FN+s)
open('osm.osl','w').write(f'''shader osm(color Sky=0,vector Dir=0,float Az=0,output color C=0){{vector d=normalize(Dir);float az=atan2(d[0],d[1]);float el=asin(clamp(d[2],-.01,1));float uq=(az-Az)/6.2831853+214./360.;color c=texture("{PH}hd/kloofendal_48d_partly_cloudy_puresky.hdr",uq-floor(uq),.5+el/3.14159265);C=min(c,color(9));}}''')
s=open('../cy/sc.py').read()
def r(x,y):
    global s;assert s.count(x)==1,(s.count(x),x[:80]);s=s.replace(x,y)
r("fas.osl'","fas.osl'");r("'bulut.osl'","'osm.osl'");r("bg.inputs[1].default_value=.105","cl.inputs['Az'].default_value=math.radians(SUNAZ);bg.inputs[1].default_value=2.3");r("sl.energy=6.2","sl.energy=7.2")
r("(1,.90,.76)","(1,.93,.82)")
s=s.replace("'float':'Float'","'float':'Float'")
r("TO=[tree(1,'b'),tree(2,'b'),tree(3,'b'),tree(4,'b'),tree(5,'p'),tree(6,'c')]","""PH='"""+PH+"""mo/'
def leafy(m,vl,sat):
    nt=m.node_tree;N=nt.nodes;K=nt.links.new;p=next(n for n in N if n.type=='BSDF_PRINCIPLED');b=p.inputs['Base Color'];src=b.links[0].from_socket;al=p.inputs['Alpha'].links[0].from_socket if p.inputs['Alpha'].links else None
    oi=N.new('ShaderNodeObjectInfo');mr=N.new('ShaderNodeMapRange');mr.inputs[3].default_value=vl*.78;mr.inputs[4].default_value=vl*1.2;K(oi.outputs['Random'],mr.inputs[0]);wn=N.new('ShaderNodeTexWhiteNoise');wn.noise_dimensions='1D';K(oi.outputs['Random'],wn.inputs['W']);mh=N.new('ShaderNodeMapRange');mh.inputs[3].default_value=.515;mh.inputs[4].default_value=.550;K(wn.outputs['Value'],mh.inputs[0]);h=N.new('ShaderNodeHueSaturation');K(mh.outputs[0],h.inputs['Hue']);h.inputs['Saturation'].default_value=sat;K(mr.outputs[0],h.inputs['Value']);K(src,h.inputs['Color']);K(h.outputs[0],b)
    p.inputs['Roughness'].default_value=.6
    for l in list(p.inputs['Roughness'].links):nt.links.remove(l)
    ou=next(n for n in N if n.type=='OUTPUT_MATERIAL');t=N.new('ShaderNodeBsdfTranslucent');K(h.outputs[0],t.inputs[0]);e=t.outputs[0]
    if al:tr=N.new('ShaderNodeBsdfTransparent');mx_=N.new('ShaderNodeMixShader');K(al,mx_.inputs[0]);K(tr.outputs[0],mx_.inputs[1]);K(e,mx_.inputs[2]);e=mx_.outputs[0]
    ms=N.new('ShaderNodeMixShader');ms.inputs[0].default_value=.36;K(p.outputs[0],ms.inputs[1]);K(e,ms.inputs[2]);K(ms.outputs[0],ou.inputs[0])
def model(n,vl,sat):
    b0=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=PH+f'{n}/{n}.gltf');bpy.context.view_layer.update();O=[]
    for o in [o for o in bpy.data.objects if o not in b0]:
        if o.type!='MESH':continue
        M_=o.matrix_world.copy();o.parent=None;o.data.transform(M_);o.matrix_world=Matrix();c_=np.zeros(len(o.data.vertices)*3,'f4');o.data.vertices.foreach_get('co',c_);c_=c_.reshape(-1,3);lo=c_.min(0);hi=c_.max(0);low=c_[c_[:,2]<lo[2]+.06*(hi[2]-lo[2])].mean(0);c_=(c_-[low[0],low[1],lo[2]+.01*(hi[2]-lo[2])])/(hi[2]-lo[2]);o.data.vertices.foreach_set('co',c_.astype('f4').ravel());o.data.update()
        for cc in list(o.users_collection):cc.objects.unlink(o)
        O.append(o)
    for o in O:
        for m in o.data.materials:
            if ('lea' in m.name or 'twig' in m.name) and not m.get('ok'):leafy(m,vl,sat);m['ok']=1
    lg('model',n,len(O));return O
TO=model('jacaranda_tree',2.0,.92)+model('island_tree_01',1.3,1.0)+model('island_tree_02',1.3,1.0)+model('tree_small_02',1.0,.75)+model('fir_sapling_medium',1.3,1.0)
for i_,o_ in enumerate(TO):o_.name=f'{i_:02d}_dar'
""")
i=s.index("ty=np.where(e<.86");j=s.index("scatter('daraxt'")
s=s[:i]+"""ty=np.where(e<.52,0,np.where(e<.70,1,np.where(e<.78,2,np.where(e<.90,3,4+rng.integers(0,3,n)))));ty=np.where(yd&(ty>3),1,ty);H=np.where(yd,rng.uniform(4.2,8.5,n),rng.uniform(8.5,14,n))*np.where(ty==3,1.12,1);H=np.where(ty>3,H*1.05,H);ww=rng.uniform(.9,1.15,n)*np.where(ty==3,1.25,1);ro=rng.random(n)*6.28
k2=np.where(ty<4)[0];t=np.r_[t,t[k2]+np.c_[rng.normal(0,.35,(len(k2),2)),np.zeros((len(k2),t.shape[1]-2))]];ty=np.r_[ty,ty[k2]];H=np.r_[H,H[k2]*.90];ww=np.r_[ww,ww[k2]*1.08];ro=np.r_[ro,ro[k2]+2.1];n=len(t)
"""+s[j:]
r("np.c_[np.zeros((n,2)),rng.random(n)*6.28],ty,TO)","np.c_[np.zeros((n,2)),ro],ty,TO)")
r("cy.max_bounces=5","cy.max_bounces=5;cy.transparent_max_bounces=6;R.use_persistent_data=False")
open('sc.py','w').write(s)
b=open('../cy/bin.py').read();x="Translation((241.5,4,Y0+FLR*FH+2.5))";assert x in b;open('bin.py','w').write(b.replace(x,"Translation((239,4,Y0+FLR*FH+3.9))"))
