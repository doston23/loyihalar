import warnings;warnings.filterwarnings('ignore')
import bpy,numpy as np,json,math,sys,time,os
from mathutils import Matrix,Vector
D='../d/';t0=time.time();lg=lambda *a:print(round(time.time()-t0),*a,flush=True)
a=sys.argv;out=a[1];cam=[float(x) for x in a[2].split(',')];W=int(a[3]);SP=int(a[4]);SUNAZ=float(a[5]) if len(a)>5 else 283;SUNEL=float(a[6]) if len(a)>6 else 14
CX,CY=cam[0],-cam[2]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;L=lambda f,t:np.fromfile(D+f,t)
rng=np.random.default_rng(4)
def mesh(name,co,nv,tri=None,attrs={},mat=None,smooth=False,quads=None):
    m=bpy.data.meshes.new(name);F=tri if tri is not None else quads;k=F.shape[1]
    m.vertices.add(len(co));m.vertices.foreach_set('co',co.astype('f4').ravel());m.loops.add(F.size);m.loops.foreach_set('vertex_index',F.astype('i4').ravel());m.polygons.add(len(F));m.polygons.foreach_set('loop_start',np.arange(0,F.size,k,dtype='i4'))
    for n,v in attrs.items():q=m.attributes.new(n,'FLOAT_VECTOR','POINT');q.data.foreach_set('vector',v.astype('f4').ravel())
    if smooth:m.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
    m.update(calc_edges=True)
    if mat:m.materials.append(mat)
    o=bpy.data.objects.new(name,m);S.collection.objects.link(o);return o
# --- materiallar
def osl_up(s):
    import _cycles,re
    f=s.filepath;o=f[:-4]+f'.{os.getpid()}.oso'
    if not _cycles.osl_compile(f,o):raise SystemExit('OSL xato '+f)
    h=re.search(r'shader \w+\((.*?)\)\{',open(f).read(),re.S).group(1)
    for q in re.split(r',(?![^(]*\))',h):
        m=re.match(r'\s*(output )?(\w+) (\w+)',q);T={'float':'Float','color':'Color','vector':'Vector'}[m[2]];(s.outputs if m[1] else s.inputs).new(type='NodeSocket'+T,name=m[3],identifier=m[3])
    s.filepath=o
def oslm(name,file,attrs,img=None,trans=False):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;N=nt.nodes;p=next(n for n in N if n.type=='BSDF_PRINCIPLED')
    s=N.new('ShaderNodeScript');s.mode='EXTERNAL';s.filepath=os.path.abspath(file)
    osl_up(s)
    for at,i in attrs.items():
        q=N.new('ShaderNodeAttribute');q.attribute_name=at;nt.links.new(q.outputs['Vector'],s.inputs[i])
    if 'Nn' in s.inputs:g=N.new('ShaderNodeNewGeometry');nt.links.new(g.outputs['True Normal'],s.inputs['Nn'])
    nt.links.new(s.outputs['Col'],p.inputs['Base Color']);nt.links.new(s.outputs['Rough'],p.inputs['Roughness'])
    b=N.new('ShaderNodeBump');b.inputs['Distance'].default_value=1;b.inputs['Strength'].default_value=.8;nt.links.new(s.outputs['Hgt'],b.inputs['Height']);nt.links.new(b.outputs[0],p.inputs['Normal']);p.inputs['Specular IOR Level'].default_value=.35;return m,nt,s,p
def flat(name,c,r=.7,mt=0,noise=.25,tr=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;p=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=mt;p.inputs['Base Color'].default_value=(*c,1)
    if noise:
        t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=.6;t.inputs['Detail'].default_value=6;g=nt.nodes.new('ShaderNodeNewGeometry');nt.links.new(g.outputs['Position'],t.inputs['Vector']);mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.3;mr.inputs[2].default_value=.7;mr.inputs[3].default_value=1-noise;mr.inputs[4].default_value=1+noise*.4;nt.links.new(t.outputs[0],mr.inputs[0]);v=nt.nodes.new('ShaderNodeVectorMath');v.operation='SCALE';v.inputs[0].default_value=c;nt.links.new(mr.outputs[0],v.inputs['Scale']);nt.links.new(v.outputs[0],p.inputs['Base Color'])
    return m
Mf,_,_,_=oslm('fasad','fas.osl',{'A1':'A1','A2':'A2'});Mr,_,_,_=oslm('yol','yol.osl',{'U':'U','B':'B'});Mt,_,_,_=oslm('tom','tom.osl',{'A1':'A1'})
fl=lambda c:np.c_[c[:,0],-c[:,2],c[:,1]]
# --- binolar
P=L('p.bin','f4').reshape(-1,3);u=L('u.bin','f4').reshape(-1,2);c=L('c.bin','u1').reshape(-1,2);ix=L('i.bin','u4').reshape(-1,3).astype(int)
mx=P[ix][:,:,1].max(1);ht=np.zeros(len(P));[np.maximum.at(ht,ix[:,k],mx) for k in range(3)]
mesh('bino',fl(P),0,tri=ix[:,::-1],attrs={'A1':np.c_[u,c[:,0]],'A2':np.c_[c[:,1],ht,ht*0]},mat=Mf)
f=L('far.bin','f4').reshape(-1,7);x,z,A,B,h,r,idv=f.T;n=len(f);ax=np.c_[np.cos(r),np.sin(r)];ay=np.c_[-np.sin(r),np.cos(r)];C=np.c_[x,-z]
def corners(C,ax,ay,A,B):return np.stack([C+ax*(sx*A/2)[:,None]+ay*(sy*B/2)[:,None] for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))],1)
q=corners(C,ax,ay,A,B);V=[];A1=[];A2=[]
for k in range(4):
    p0,p1=q[:,k],q[:,(k+1)%4];l=A if k%2==0 else B;o=np.zeros(n)
    V.append(np.stack([np.c_[p0,o],np.c_[p1,o],np.c_[p1,h],np.c_[p0,h]],1));A1.append(np.stack([np.c_[o,l,idv],np.c_[l,l,idv],np.c_[l,l,idv],np.c_[o,l,idv]],1))
V.append(np.concatenate([q,np.repeat(h[:,None,None],4,1)],2));A1.append(np.repeat(np.c_[h*0,h*0,idv][:,None],4,1))
V=np.concatenate(V).reshape(-1,3);A1=np.concatenate(A1).reshape(-1,3);A2=np.tile(np.repeat(np.c_[h*0,h,h*0],4,0),(5,1))
mesh('uzoq',V,0,quads=np.arange(len(V)).reshape(-1,4),attrs={'A1':A1,'A2':A2},mat=Mf);lg('bino')
# --- nishab tomlar
f=L('roof.bin','f4').reshape(-1,7);x,z,A,B,r,h,idv=f.T;sw=A<B;r=np.where(sw,r+np.pi/2,r);A,B=np.where(sw,B,A)+.9,np.where(sw,A,B)+.9;ax=np.c_[np.cos(r),np.sin(r)];ay=np.c_[-np.sin(r),np.cos(r)];C=np.c_[x,-z]
q=corners(C,ax,ay,A,B);rh=np.minimum(B*.30,3.6);ins=np.minimum(A/2-.05,B*.45);hp=(idv.astype(int)%3==0);ins=np.where(hp,.0,ins);R0=C-ax*(A/2-ins)[:,None];R1=C+ax*(A/2-ins)[:,None];zc=lambda p,h:np.c_[p,h];e=h-.12;tp=h+rh
fs=[(q[:,0],q[:,1],R1,R0,A,B),(q[:,2],q[:,3],R0,R1,A,B)];V=[];A1=[]
for p0,p1,p2,p3,l,b in fs:V.append(np.stack([zc(p0,e),zc(p1,e),zc(p2,tp),zc(p3,tp)],1));o=l*0;A1.append(np.stack([np.c_[o,o,idv],np.c_[l,o,idv],np.c_[l-ins,b/2,idv],np.c_[ins,b/2,idv]],1))
for p0,p1,p2,l in((q[:,1],q[:,2],R1,B),(q[:,3],q[:,0],R0,B)):V.append(np.stack([zc(p0,e),zc(p1,e),zc(p2,tp),zc(p2+1e-3,tp)],1));o=l*0;A1.append(np.stack([np.c_[o,o,idv],np.c_[l,o,idv],np.c_[l/2,ins,idv],np.c_[l/2,ins,idv]],1))
V=np.concatenate(V).reshape(-1,3);A1=np.concatenate(A1).reshape(-1,3);mesh('tom',V,0,quads=np.arange(len(V)).reshape(-1,4),attrs={'A1':A1},mat=Mt)
def boxes(name,C,zb,A,B,H,r,mat):
    ax=np.c_[np.cos(r),np.sin(r)];ay=np.c_[-np.sin(r),np.cos(r)];q=corners(C,ax,ay,A,B);n=len(C);v=np.concatenate([np.concatenate([q,np.repeat(zb[:,None,None],4,1)],2),np.concatenate([q,np.repeat((zb+H)[:,None,None],4,1)],2)],1).reshape(-1,3);F=np.array([[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,6,7]]);return mesh(name,v,0,quads=(F[None]+np.arange(n)[:,None,None]*8).reshape(-1,4),mat=mat)
k=L('clut.bin','f4').reshape(-1,7);boxes('jihoz',np.c_[k[:,0],-k[:,1]],k[:,6],k[:,2],k[:,3],k[:,4],k[:,5],flat('jih',(.42,.41,.39),.7))
# --- yer
ov=0
def ground(img,x0,z0,size,zl,name):
    M,nt,s,p=oslm(name,'yer.osl',{});im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(os.path.abspath(D+img));im.image.colorspace_settings.name='Non-Color';im.extension='CLIP';im.interpolation='Cubic'
    g=nt.nodes.new('ShaderNodeNewGeometry');m=nt.nodes.new('ShaderNodeMapping');m.inputs['Location'].default_value=(-x0/size,(z0+size)/size,0);m.inputs['Scale'].default_value=(1/size,1/size,1);nt.links.new(g.outputs['Position'],m.inputs[0]);nt.links.new(m.outputs[0],im.inputs[0]);nt.links.new(im.outputs[0],s.inputs['G'])
    if size>1e4:v=np.array([[-24000,-24000],[24000,-24000],[24000,24000],[-24000,24000]],float)
    else:v=np.array([[x0+2,-z0-size+2],[x0+size-2,-z0-size+2],[x0+size-2,-z0-2],[x0+2,-z0-2]],float)
    mesh(name,np.c_[v,np.full(4,zl)],0,quads=np.array([[0,1,2,3]]),mat=M)
ground('g1.png',-9216,-10700,18432,0,'yer');ground('g2.png',-1024,-1024,2048,.03,'yer2');ground('g3.png',428-1024,-3821-1024,2048,.03,'yer3')
# --- yo'llar + piyodalar yo'lkasi
RD=json.load(open(D+'r.json'));V=[];U=[];BB=[];F=[];cars=[];n0=0;SV=[];SF=[];s0=0
for i,(cl,w,ow,v) in enumerate(RD):
    v=np.array(v).reshape(-1,2)*[1,-1];d=np.diff(v,axis=0);l=np.hypot(*d.T);ok=np.r_[True,l>.05];v=v[ok]
    if len(v)<2:continue
    d=np.diff(v,axis=0);l=np.hypot(*d.T);d/=l[:,None];s=np.r_[0,np.cumsum(l)];TT=s[-1]
    if TT<1:continue
    t=np.r_[d[:1],d[:-1]+d[1:],d[-1:]];t/=np.maximum(np.hypot(*t.T),.01)[:,None];nr=np.c_[-t[:,1],t[:,0]];k=1/np.maximum(.6,np.r_[1,(d*t[1:]).sum(1)])[:,None];m=len(v)
    zl=.14-.02*cl+(i%23)*.0008
    for sd in(-1,1):V.append(np.c_[v+nr*sd*w/2*k,np.full(m,zl)]);U.append(np.c_[np.full(m,-sd*w/2),s,np.full(m,w)]);BB.append(np.c_[np.full(m,TT*(1 if ow else -1)),np.full(m,cl),np.zeros(m)])
    q=np.arange(m-1)+n0;F.append(np.c_[q,q+1,q+m+1,q+m]);n0+=2*m
    den=[24,32,55,110][cl];st=rng.uniform(0,den)
    if min(np.hypot(*(v[0]-[CX,CY])),np.hypot(*(v[-1]-[CX,CY])))<4500:
        ln=max(1,round((w if ow else w/2)/3.4))
        while st<TT:
            j=np.searchsorted(s,st)-1;j=min(max(j,0),m-2);p=v[j]+d[j]*(st-s[j]);b=int(rng.integers(ln));of=-w/2+(b+.5)*w/ln if ow else (b+.5)*w/2/ln;dr=1
            if not ow and rng.random()<.5:dr=-1;of=-of
            cars.append((*(p+np.array([d[j][1],-d[j][0]])*of),zl,math.atan2(d[j][1]*dr,d[j][0]*dr)));st+=den*rng.uniform(.3,1.7)
mesh('yol',np.concatenate(V),0,quads=np.concatenate(F),attrs={'U':np.concatenate(U),'B':np.concatenate(BB)},mat=Mr);lg('yol',len(cars))
# --- nusxalash (geometry nodes)
def scatter(name,P,scale,rot,idx,objs):
    c=bpy.data.collections.new(name+'_c');[c.objects.link(o) for o in objs]
    m=bpy.data.meshes.new(name);m.vertices.add(len(P));m.vertices.foreach_set('co',np.asarray(P,'f4').ravel())
    for n,t,v,k in(('sc','FLOAT_VECTOR',scale,'vector'),('ro','FLOAT_VECTOR',rot,'vector'),('ix','INT',idx,'value')):q=m.attributes.new(n,t,'POINT');q.data.foreach_set(k,np.asarray(v,'i4' if t=='INT' else 'f4').ravel())
    o=bpy.data.objects.new(name,m);S.collection.objects.link(o);g=bpy.data.node_groups.new(name,'GeometryNodeTree');g.interface.new_socket('G',in_out='INPUT',socket_type='NodeSocketGeometry');g.interface.new_socket('G',in_out='OUTPUT',socket_type='NodeSocketGeometry');N=g.nodes;K=g.links.new
    i,ot=N.new('NodeGroupInput'),N.new('NodeGroupOutput');pp=N.new('GeometryNodeMeshToPoints');I=N.new('GeometryNodeInstanceOnPoints');ci=N.new('GeometryNodeCollectionInfo');ci.inputs[0].default_value=c;ci.inputs['Separate Children'].default_value=True;ci.inputs['Reset Children'].default_value=True;I.inputs['Pick Instance'].default_value=True
    def at(n,t):q=N.new('GeometryNodeInputNamedAttribute');q.data_type=t;q.inputs[0].default_value=n;return q.outputs[0]
    K(i.outputs[0],pp.inputs[0]);K(pp.outputs[0],I.inputs['Points']);K(ci.outputs[0],I.inputs['Instance']);K(at('ix','INT'),I.inputs['Instance Index']);e=N.new('FunctionNodeEulerToRotation');K(at('ro','FLOAT_VECTOR'),e.inputs[0]);K(e.outputs[0],I.inputs['Rotation']);K(at('sc','FLOAT_VECTOR'),I.inputs['Scale']);K(I.outputs[0],ot.inputs[0]);md=o.modifiers.new('g','NODES');md.node_group=g;return o
def leafmat(name,cs):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;N=nt.nodes;K=nt.links.new;ou=next(n for n in N if n.type=='OUTPUT_MATERIAL');oi=N.new('ShaderNodeObjectInfo');g=N.new('ShaderNodeNewGeometry');ad=N.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';K(g.outputs['Random Per Island'],ad.inputs[0]);ad.inputs[1].default_value=.35;mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=.65;K(oi.outputs['Random'],mu.inputs[0]);K(mu.outputs[0],ad.inputs[2]);cr=N.new('ShaderNodeValToRGB');K(ad.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements;e[0].color=(*cs[0],1);e[1].color=(*cs[-1],1)
    for i,c in enumerate(cs[1:-1]):e.new((i+1)/(len(cs)-1)).color=(*c,1)
    d,t,gl,a1,a2=[N.new('ShaderNode'+k) for k in('BsdfDiffuse','BsdfTranslucent','BsdfGlossy','MixShader','MixShader')];K(cr.outputs[0],d.inputs[0]);K(cr.outputs[0],t.inputs[0]);a1.inputs[0].default_value=.38;K(d.outputs[0],a1.inputs[1]);K(t.outputs[0],a1.inputs[2]);gl.inputs['Roughness'].default_value=.45;a2.inputs[0].default_value=.05;K(a1.outputs[0],a2.inputs[1]);K(gl.outputs[0],a2.inputs[2]);K(a2.outputs[0],ou.inputs[0]);return m
Lb=leafmat('barg',[(.045,.085,.016),(.075,.135,.022),(.11,.165,.032),(.15,.175,.04)]);Lc=leafmat('igna',[(.018,.045,.020),(.030,.065,.030),(.05,.09,.055)]);Bk=flat('poya',(.12,.09,.065),.9)
def tree(seed,kind):
    g=np.random.default_rng(seed);Q=[]
    if kind=='c': # archa: balandligi 1
        nb=1500;h=g.random(nb)**1.25;ra=(1-h)*.20+.008;an=g.random(nb)*6.283;rr_=ra*np.sqrt(g.uniform(.25,1,nb))*(.8+.35*np.sin(h*60));c=np.c_[np.cos(an)*rr_,np.sin(an)*rr_,.08+h*.92-rr_*.35];sz=.022;nq=5
    else:
        nc=g.integers(20,30);w=.36 if kind=='b' else .13;C=[]
        for _ in range(nc):
            zz=g.uniform(.30,.90);rm=w*math.sin(min(1,(zz-.18)/.75)*math.pi)**.55;an=g.random()*6.283;q=rm*math.sqrt(g.random())*.95;C.append((math.cos(an)*q,math.sin(an)*q,zz,g.uniform(.09,.165)*(1 if kind=='b' else .75)))
        c=[]
        for x,y,z,s in C:k=int(3000*s*s/.0169*.13)+20;d=g.normal(size=(k,3));d/=np.linalg.norm(d,axis=1)[:,None];c.append(np.array([x,y,z])+d*(s*g.uniform(.72,1.12,(k,1)))*[1,1,.78])
        c=np.concatenate(c);sz=.0165;nq=2
    c=np.repeat(c,nq,0)+g.normal(size=(len(c)*nq,3))*sz*1.1;m=len(c);a_=g.normal(size=(m,3));a_/=np.linalg.norm(a_,axis=1)[:,None];b_=np.cross(a_,g.normal(size=(m,3)));b_/=np.linalg.norm(b_,axis=1)[:,None];s=sz*g.uniform(.6,1.25,(m,1));v=np.stack([c-a_*s,c+b_*s*.55,c+a_*s,c-b_*s*.55],1).reshape(-1,3)
    # tana va shoxlar
    T=[];TF=[]
    def cy(p,q,r0,r1):
        p,q=np.array(p,float),np.array(q,float);d=(q-p)/np.linalg.norm(q-p);x=np.cross(d,[.3,.9,.1]);x/=np.linalg.norm(x);y=np.cross(d,x);b0=sum(len(t) for t in T);an=np.arange(6)/6*6.283;T.append(np.r_[p+np.outer(np.cos(an),x)*r0+np.outer(np.sin(an),y)*r0,q+np.outer(np.cos(an),x)*r1+np.outer(np.sin(an),y)*r1]);TF.extend([[b0+i,b0+(i+1)%6,b0+6+(i+1)%6,b0+6+i] for i in range(6)])
    cy((0,0,-.02),(0,0,.36 if kind!='c' else .9),.019,.013 if kind!='c' else .003)
    if kind!='c':
        for x,y,z,s in C[:14]:cy((0,0,g.uniform(.2,.36)),(x,y,z),.008,.003)
    T=np.concatenate(T);n=len(v);me=np.r_[v,T];F=np.r_[np.arange(n).reshape(-1,4),np.array(TF)+n];o=mesh('d'+str(seed),me,0,quads=F);o.data.materials.append(Lc if kind=='c' else Lb);o.data.materials.append(Bk);mi=np.zeros(len(F),'i4');mi[n//4:]=1;o.data.polygons.foreach_set('material_index',mi);S.collection.objects.unlink(o);return o
PH='/tmp/claude-0/s/154332433481/scratchpad/ph/mo/'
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

t=L('t.bin','f4').reshape(-1,3);y=L('y.bin','f4').reshape(-1,2);t=np.r_[np.c_[t,np.zeros(len(t))],np.c_[y,y[:,:1]*0,np.ones(len(y))]];t=t[np.hypot(t[:,0]-CX,-t[:,1]-CY)<9000];n=len(t);e=rng.random(n);yd=t[:,3]>0
ty=np.where(e<.52,0,np.where(e<.70,1,np.where(e<.78,2,np.where(e<.90,3,4+rng.integers(0,3,n)))));ty=np.where(yd&(ty>3),1,ty);H=np.where(yd,rng.uniform(4.2,8.5,n),rng.uniform(8.5,14,n))*np.where(ty==3,1.12,1);H=np.where(ty>3,H*1.05,H);ww=rng.uniform(.9,1.15,n)*np.where(ty==3,1.25,1);ro=rng.random(n)*6.28
k2=np.where(ty<4)[0];t=np.r_[t,t[k2]+np.c_[rng.normal(0,.35,(len(k2),2)),np.zeros((len(k2),t.shape[1]-2))]];ty=np.r_[ty,ty[k2]];H=np.r_[H,H[k2]*.90];ww=np.r_[ww,ww[k2]*1.08];ro=np.r_[ro,ro[k2]+2.1];n=len(t)
scatter('daraxt',np.c_[t[:,0],-t[:,1],np.full(n,.05)],np.c_[H*ww,H*ww,H],np.c_[np.zeros((n,2)),ro],ty,TO);lg('daraxt',n)
# --- mashinalar
def car(col,suv):
    m=[flat('k'+str(col),col,.25,.0,0),flat('oy',(.012,.014,.017),.05,0,0),flat('g',(.015,.015,.015),.8,0,0),flat('fr',(.7,.7,.65),.1,0,0),flat('rr',(.35,.01,.01),.2,0,0)];m[0].node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.7
    l=[(-2.2,.42),(-2.25,.75),(-2.12,1.0),(-1.55,1.05),(1.0,1.0),(1.95,.86),(2.2,.66),(2.2,.38)] if not suv else [(-2.1,.45),(-2.15,.9),(-2.1,1.1),(1.05,1.12),(2.0,.98),(2.15,.75),(2.15,.42)]
    r=[(-1.55,1.03),(-.95,1.44),(.25,1.46),(1.05,.99)] if not suv else [(-2.05,1.08),(-1.8,1.62),(.2,1.64),(1.0,1.1)]
    V=[];F=[];M=[]
    def ex(pr,w0,w1,mt,cap):
        b=len(V);k=len(pr);zm=max(p[1] for p in pr);zn=min(p[1] for p in pr);wd=lambda z:(w0+(w1-w0)*(z-zn)/(zm-zn))/2
        for s in(-1,1):V.extend([(x,s*wd(z),z) for x,z in pr])
        F.append([b+i for i in range(k)]);M.append(mt);F.append([b+k+i for i in range(k)][::-1]);M.append(mt)
        for i in range(k):F.append([b+i,b+k+i,b+k+(i+1)%k,b+(i+1)%k]);M.append(cap[i] if cap else mt)
    ex(l,1.80,1.66,0,None);ex(r,1.62,1.28,1,[1,0,1,1])
    for x in(-1.38,1.38):
        for s in(-.80,.80):
            b=len(V);an=np.arange(12)/12*6.283
            for q in(-.1,.1):V.extend([(x+math.cos(a_)*.32,s+q,.32+math.sin(a_)*.32) for a_ in an])
            F.append(list(range(b,b+12)));F.append(list(range(b+12,b+24))[::-1]);M+=[2,2]
            for i in range(12):F.append([b+i,b+12+i,b+12+(i+1)%12,b+(i+1)%12]);M.append(2)
    for x,mt in((2.19,3),(-2.24,4)):
        for s in(-.6,.6):b=len(V);V.extend([(x+(.03 if x>0 else -.03),s+dy,z) for dy,z in((-.2,.64),(.2,.64),(.2,.80),(-.2,.80))]);F.append([b,b+1,b+2,b+3]);M.append(mt)
    me=bpy.data.meshes.new('car');me.from_pydata(V,[],F);[me.materials.append(q) for q in m];me.polygons.foreach_set('material_index',M);o=bpy.data.objects.new('car',me);return o
CO=[car((.72,.72,.70),0),car((.70,.70,.68),1),car((.72,.72,.71),0),car((.035,.037,.04),0),car((.30,.31,.32),1),car((.12,.13,.15),0),car((.32,.03,.025),0),car((.05,.09,.18),1)]
c=np.array(cars);n=len(c);scatter('mash',c[:,:3]+[0,0,.01],np.ones((n,3)),np.c_[np.zeros((n,2)),c[:,3]],rng.choice(8,n,p=[.27,.18,.13,.12,.12,.09,.05,.04]),CO)
# --- panjara/minora uchun yordamchi
def beams(name,B,mat,seg=6):
    p=np.array([b[0] for b in B],float);q=np.array([b[1] for b in B],float);r=np.array([b[2] if hasattr(b[2],'__len__') else (b[2],b[2]) for b in B],float);d=q-p;d/=np.linalg.norm(d,axis=1)[:,None];x=np.cross(d,np.where(abs(d[:,2:])>.9,[[1,0,0]],[[0,0,1]]));x/=np.linalg.norm(x,axis=1)[:,None];y=np.cross(d,x);an=np.arange(seg)/seg*6.28319;ri=(np.cos(an)[None,:,None]*x[:,None]+np.sin(an)[None,:,None]*y[:,None]);v=np.concatenate([p[:,None]+ri*r[:,:1,None],q[:,None]+ri*r[:,1:,None]],1).reshape(-1,3);F=np.array([[i,(i+1)%seg,seg+(i+1)%seg,seg+i] for i in range(seg)]);return mesh(name,v,0,quads=(F[None]+np.arange(len(B))[:,None,None]*2*seg).reshape(-1,4),mat=mat,smooth=True)
def lathe(name,pr,cx,cy,mat,seg=64):
    pr=np.array(pr,float);an=np.arange(seg)/seg*6.28319;v=np.concatenate([np.c_[cx+np.cos(an)*r,cy+np.sin(an)*r,np.full(seg,z)] for r,z in pr]);F=[[k*seg+i,k*seg+(i+1)%seg,(k+1)*seg+(i+1)%seg,(k+1)*seg+i] for k in range(len(pr)-1) for i in range(seg)];return mesh(name,v,0,quads=np.array(F),mat=mat)
exec(open('bin.py').read())
# --- tog'lar
MJ=json.load(open(D+'m.json'));hh=L('m.bin','f4').reshape(MJ['nd'],MJ['na']);di=np.array(MJ['dist'])[:,None];az=(MJ['a0']+MJ['da']*np.arange(MJ['na']))[None]
v=np.stack([np.sin(az)*di,np.cos(az)*di,np.maximum(hh-450-di**2/(2*6371000*1.15),-4)],2).reshape(-1,3);i,j=np.meshgrid(np.arange(MJ['nd']-1),np.arange(MJ['na']-1),indexing='ij');k=(i*MJ['na']+j).ravel();hz=np.repeat(hh.ravel()[:,None],3,1)
M=bpy.data.materials.new('tog');M.use_nodes=True;nt=M.node_tree;N=nt.nodes;K=nt.links.new;p=N['Principled BSDF'];p.inputs['Roughness'].default_value=.95;at=N.new('ShaderNodeAttribute');at.attribute_name='hz';g=N.new('ShaderNodeNewGeometry');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.0009;no.inputs['Detail'].default_value=9;no.inputs['Roughness'].default_value=.65;K(g.outputs['Position'],no.inputs['Vector']);ma=N.new('ShaderNodeMath');ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=1500;K(no.outputs[0],ma.inputs[0]);K(at.outputs['Fac'],ma.inputs[2]);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=700;mr.inputs[2].default_value=4600;K(ma.outputs[0],mr.inputs[0]);cr=N.new('ShaderNodeValToRGB');K(mr.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements;e[0].color=(.16,.17,.07,1);e[1].color=(.82,.84,.88,1);e[1].position=.70
for q,c_ in((.28,(.12,.14,.06,1)),(.45,(.19,.155,.115,1)),(.56,(.20,.18,.16,1))):e.new(q).color=c_
K(cr.outputs[0],p.inputs['Base Color']);bu=N.new('ShaderNodeBump');bu.inputs['Distance'].default_value=260;bu.inputs['Strength'].default_value=.9;K(no.outputs[0],bu.inputs['Height']);K(bu.outputs[0],p.inputs['Normal'])
mesh('tog',v,0,quads=np.c_[k,k+1,k+MJ['na']+1,k+MJ['na']],attrs={'hz':hz},mat=M,smooth=True)
# --- osmon
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;nt=w.node_tree;N=nt.nodes;sk=N.new('ShaderNodeTexSky');sk.sky_type='MULTIPLE_SCATTERING';sk.sun_disc=False;sk.sun_elevation=math.radians(SUNEL);sk.sun_rotation=math.radians(SUNAZ);sk.altitude=450
for k_,v_ in(('aerosol_density',1.3),('dust_density',1.3),('air_density',1.0),('ozone_density',1.6)):
    if hasattr(sk,k_):setattr(sk,k_,v_)
bg=N['Background'];cl=N.new('ShaderNodeScript');cl.mode='EXTERNAL';cl.filepath=os.path.abspath('osm.osl');osl_up(cl);nt.links.new(sk.outputs[0],cl.inputs['Sky']);tc=N.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Generated'],cl.inputs['Dir']);nt.links.new(cl.outputs[0],bg.inputs[0]);cl.inputs['Az'].default_value=math.radians(SUNAZ);bg.inputs[1].default_value=2.3
sl=bpy.data.lights.new('q','SUN');sl.energy=7.2;sl.angle=math.radians(.6);sl.color=(1,.70,.44) if SUNEL<18 else (1,.93,.82);so=bpy.data.objects.new('q',sl);S.collection.objects.link(so);a_=math.radians(SUNAZ);el=math.radians(SUNEL);sd=Vector((math.sin(a_)*math.cos(el),math.cos(a_)*math.cos(el),math.sin(el)));so.rotation_euler=sd.to_track_quat('Z','Y').to_euler()
# --- kamera
cd=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cd);S.collection.objects.link(co);S.camera=co;pt=lambda q:Vector((q[0],-q[2],q[1]));co.location=pt(cam[:3]);co.rotation_euler=(pt(cam[3:6])-co.location).to_track_quat('-Z','Y').to_euler();cd.sensor_fit='VERTICAL';cd.angle=math.radians(cam[6]);cd.clip_end=300000;cd.clip_start=2
R=S.render;R.engine='CYCLES';R.resolution_x=W;R.resolution_y=W*16//9;R.film_transparent=False;cy=S.cycles;cy.device='CPU';cy.shading_system=True;cy.samples=SP;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.02;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=5;cy.transparent_max_bounces=6;R.use_persistent_data=False;cy.diffuse_bounces=3;cy.glossy_bounces=3;cy.transmission_bounces=2;cy.sample_clamp_indirect=6;None
if hasattr(cy,'use_light_tree'):cy.use_light_tree=False
VL=S.view_layers[0];VL.use_pass_z=True;R.threads_mode='AUTO';I=R.image_settings
if hasattr(I,'media_type'):I.media_type='MULTI_LAYER_IMAGE'
I.file_format='OPEN_EXR_MULTILAYER';I.color_depth='16';R.filepath=os.path.abspath(out);lg('render');bpy.ops.render.render(write_still=True);lg('tayyor')
