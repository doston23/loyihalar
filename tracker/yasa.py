S='/tmp/claude-0/s/154332433481/scratchpad/';s=open(S+'qor/sahna.py').read()
def r(a,b):
    global s
    assert s.count(a)>=1,a;s=s.replace(a,b)
r("filepath=D+'../sk/u2013.glb');s=.001","filepath=D+'../tr/prem.glb');s=1.")
r("Matrix.Translation((-.0075,0,.7467-.035))@Matrix.Scale(s,4)@Matrix.Rotation(math.pi/2,4,'Z')@m","Matrix.Translation((0,0,-.035))@Matrix.Rotation(-math.pi/2,4,'Z')@Matrix.Translation((-10.17,-9.425,0))@m")
r("M={m.name:m for m in bpy.data.materials}","""
NM={'CP_Solid_Volcano_Grey':'body','2021_Chevrolet_Tracker_Black1':'black','2021_Chevrolet_Tracker_BlackTrims':'black_m','2021_Chevrolet_Tracker_ChromeTrims1':'chrome','2021_Chevrolet_Tracker_Rims1':'silver','2021_Chevrolet_Tracker_Tires':'material','2021_Chevrolet_Tracker_Interior':'material_15','2021_Chevrolet_Tracker_DarkRed':'r_glass','Glass_Object_Solid_Simple':'glass','Glass_Object_Thin_Surface':'linza','Glass_Object_Bottle_Light_Brown':'qlinza','Glass_Object_Bottle_Light_Brown_0':'qled','Chevrolet_Tracker_DRLs':'drl','2021_Chevrolet_Tracker_Mirrors':'oyna','2021_Chevrolet_Tracker_Rotors':'disk','2021_Chevrolet_Tracker_RedMain':'qizil','2021_Chevrolet_Tracker_Reflectors':'qaytar','2021_Chevrolet_Tracker_RedBadges':'nishon','Aluminium_Satin_1':'al1','Aluminium_Satin_1_0':'al2','CP_Solid_Imola_Red':'al3','Material_49':'al4'}
for a_,b_ in NM.items():bpy.data.materials[a_].name=b_
for a_ in('gold','plate','o_glass','stripes','dash','door','stwheel','d_glass'):
    m=bpy.data.materials.new(a_);m.use_nodes=True
DRLQ=bpy.data.materials['drl'].copy();DRLQ.name='drl_q'
BEL=[]
for o in CAR:    # belgi ramkasi chegarasi
    for i_,m in enumerate(o.data.materials):
        if m.name=='al1':
            V=[o.matrix_world@o.data.vertices[v].co for p_ in o.data.polygons if p_.material_index==i_ for v in p_.vertices]
            for sg in(-1,1):
                U=[v for v in V if v.x*sg>1.5 and abs(v.y)<.2]
                if U:BEL.append([f(v[k] for v in U)+d for k in range(3) for f,d in((min,-.004),(max,.004))])
print('BEL',BEL)
for o in CAR:    # oltin belgi va orqa chiziq rangi joyiga qarab ajratiladi
    o.data=o.data.copy();W_=o.matrix_world;ns=[m.name for m in o.data.materials]
    for k_,al in(('black_m','gold'),('drl','drl_q')):
        if k_ not in ns:continue
        i_=ns.index(k_);o.data.materials.append(bpy.data.materials[al]);j_=len(o.data.materials)-1;ns.append(al)
        import bmesh
        bm_=bmesh.new();bm_.from_mesh(o.data);seen=set()
        for f0 in bm_.faces:
            if f0 in seen or f0.material_index!=i_:continue
            isl=[];st=[f0];seen.add(f0)
            while st:
                f_=st.pop();isl.append(f_)
                for e_ in f_.edges:
                    for g_ in e_.link_faces:
                        if g_ not in seen and g_.material_index==i_:seen.add(g_);st.append(g_)
            V=[W_@v_.co for f_ in isl for v_ in f_.verts];x_=[v.x for v in V];y_=[v.y for v in V];z_=[v.z for v in V]
            if (al=='gold' and any(y0<=min(y_) and max(y_)<=y1 and z0<=min(z_) and max(z_)<=z1 and x0<=min(x_) and max(x_)<=x1 for x0,x1,y0,y1,z0,z1 in BEL)) or (al=='drl_q' and min(x_)>0):
                for f_ in isl:f_.material_index=j_
        bm_.to_mesh(o.data);bm_.free()
M={m.name:m for m in bpy.data.materials}""")
r("# ---------- davlat raqami","""if not GREY:
    for n_ in('al1','al2','al3','al4','nishon'):inp(P(n_),Base_Color=(.022,.023,.026,1),Metallic=.6,Roughness=.16)
    inp(P('gold'),Base_Color=(.004,.004,.005,1),Metallic=0,Roughness=.3);inp(P('chrome'),Base_Color=(.012,.012,.014,1),Metallic=.4,Roughness=.25);__import__('os').environ.get('DQ') and inp(P('silver'),Base_Color=(.012,.0125,.014,1),Metallic=.5,Roughness=.2)
    inp(P('oyna'),Base_Color=(.8,.82,.85,1),Metallic=1,Roughness=.02);inp(P('disk'),Base_Color=(.16,.16,.17,1),Metallic=1,Roughness=.4)
    for n_,c_,e_ in(('qled',(1,.03,.015,1),5.),('qizil',(.6,.01,.008,1),.9),('qaytar',(.5,.008,.006,1),.25),('drl_q',(1,.03,.015,1),2.5),('drl',(1,.97,.92,1),7.)):inp(P(n_),Base_Color=c_,Roughness=.15,Emission_Color=c_,Emission_Strength=e_)
    for n_,rg,qo in(('linza',(.86,.88,.9,1),.05),('qlinza',(.62,.05,.04,1),.05)):
        t=M[n_].node_tree;out=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL');tr=nd(t,'ShaderNodeBsdfTransparent');tr.inputs[0].default_value=rg;gl=nd(t,'ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.015;fr=nd(t,'ShaderNodeFresnel');fr.inputs[0].default_value=1.5;mx=nd(t,'ShaderNodeMixShader');t.links.new(mth(t,'ADD',fr.outputs[0],qo),mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(gl.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],out.inputs[0])
# ---------- davlat raqami""")
r("D+'raqam.png'","D+'../tr/raqam.png'");r("D+'raqam_b.png'","D+'../tr/raqam_b.png'")
r("((-1.835,.455,-1,-.06),(1.768,.752,1,.28))"," RQ");r("# ---------- davlat raqami","RQ=((-2.145,.50,-1,.0),(2.092,.60,1,.33))\n# ---------- davlat raqami")
r("in(.671,-.671)","in(.765,-.765)");r("sm(np.abs(gx),1.72,2.1)","sm(np.abs(gx),2.05,2.4)");r("sm(yd,.8,1.0)","sm(yd,.9,1.1)");r("sm(gx,-1.2,-1.1)","sm(gx,-1.35,-1.25)");r("sm(gx,-1.33,-1.08)","sm(gx,-1.48,-1.23)");r("py=a,1.75","py=a,1.95")
i=s.index("    em=bpy.data.materials.new('chiroq')");j=s.index("# ---------- kamera")
s=s[:i]+"""    em=bpy.data.materials.new('chiroq');em.use_nodes=True;inp(em.node_tree.nodes['Principled BSDF'],Emission_Color=(1,.95,.86,1),Emission_Strength=60)
    for y in(-1,1):
        for x,yy,z,R in FAR:
            bpy.ops.mesh.primitive_uv_sphere_add(radius=R,location=(x,y*yy,z));bpy.context.object.data.materials.append(em)
        l=bpy.data.lights.new('f','SPOT');l.energy=50;l.spot_size=1.3;l.spot_blend=.6;l.color=(1,.95,.86);l.shadow_soft_size=.05;o=bpy.data.objects.new('f',l);sc.collection.objects.link(o);o.location=(-2.25,y*.62,.8);o.rotation_euler=Vector((-1,0,-.12)).to_track_quat('-Z','Y').to_euler()
"""+s[j:]
s=s.replace("# ---------- qorli yer","FAR=()\n# ---------- qorli yer",1)
open('sahna_t.py','w').write(s)
b=open(S+'qor/uslub_kadr.py').read()
def q(a,c):
    global b
    assert a in b,a;b=b.replace(a,c)
q("open(Dq+'sahna.py')","open(Dq+'../tr/sahna_t.py')");q("sp/';NAM","tr/';NAM");q("open(E+'sched.json')","open(E+'../sp/sched.json')")
q("inp(b0,Base_Color=(.05,.056,.066,1),Metallic=.85","inp(b0,Base_Color=(.003,.0033,.004,1),Metallic=0,Specular_IOR_Level=.15")
import re
b=re.sub(r"CS=\{.*?,'W':","CS={'C':((-6.35,-.6,1.2),(0,.03,1.5),42),'B':((-6.3,-3.1,1.15),(-.35,0,1.32),42),'Y':((-.3,-5.2,1.1),(.1,0,1.2),40),'H':((-3.65,-1.7,1.0),(-1.75,-.55,.82),48),'Z':((3.6,-2.6,.78),(1.5,-.6,.74),40),'G':((5.9,-3.1,1.25),(.35,0,1.25),40),'O':((7.0,-.2,1.25),(0,0,1.5),40),'W':",b,1)
open('kadr_t.py','w').write(b)
