# Gaz gorelkali yotiq suv isitish kotyoli yig'ilishi: 1000+ detal (Blender / bpy).
# Tashqi ko'rinishi mijoz rasmlaridan, ichki tuzilishi TT50 / ICI REX sxemalaridan (olov orqadan qaytadigan, ikki yo'lli).
# O'qlar: -X old (eshik, gorelka), +X orqa (mo'ri), -Y elektr shkafi tomoni, kesim tekisligi y=0.
# Ishlatish: python sahna.py CHIQISH_PAPKA BOSH OXIR [QADAM] [MASSHTAB%] [SAMPLES]
import bpy, bmesh, math, random, sys, os, json
from mathutils import Vector, Matrix, Euler
A = sys.argv[1:]
OUT = A[0]; F0, F1 = int(A[1]), int(A[2])
STEP = int(A[3]) if len(A) > 3 else 1
PCT = int(A[4]) if len(A) > 4 else 100
SPP = int(A[5]) if len(A) > 5 else 32
FPS = 30; T_END = 50
random.seed(7)
pi, tau = math.pi, 2*math.pi
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; S.render.fps = FPS; S.frame_start = 0; S.frame_end = T_END*FPS
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'

# ---------- materiallar ----------
def mat(name, col, metal=0., rough=.4, coat=0., emit=None, es=0., bump=0., bscale=40, alpha=1.):
    m = bpy.data.materials.new(name); m.use_nodes = True
    n = m.node_tree.nodes; l = m.node_tree.links; b = n['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough; b.inputs['Coat Weight'].default_value = coat
    b.inputs['Alpha'].default_value = alpha
    if emit: b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = es
    if bump:
        tc = n.new('ShaderNodeTexCoord'); no = n.new('ShaderNodeTexNoise'); bp = n.new('ShaderNodeBump')
        no.inputs['Scale'].default_value = bscale; no.inputs['Detail'].default_value = 3
        bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .01
        l.new(tc.outputs['Object'], no.inputs['Vector']); l.new(no.outputs['Fac'], bp.inputs['Height']); l.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m
CAST = mat('cast', (.50,.51,.52), .9, .38, bump=.12, bscale=60)
STEEL = mat('steel', (.72,.73,.75), 1, .17)
DARK = mat('dark', (.10,.095,.09), .85, .36, bump=.15, bscale=50)
BRASS = mat('brass', (.86,.55,.22), 1, .22)
COPPER = mat('copper', (.80,.40,.24), 1, .24)
BRICK = mat('brick', (.62,.36,.20), 0, .85, bump=.6, bscale=35)
WOOL = mat('foil', (.80,.80,.78), .85, .42, bump=.8, bscale=22)
RED = mat('red', (.58,.012,.010), .1, .26, coat=.8)
BLACK = mat('black', (.012,.012,.013), .3, .35, coat=.4)
WHITE = mat('white', (.85,.85,.83), 0, .4)
CUT = mat('cut', (.45,.01,.008), .0, .45, emit=(.6,.01,.005), es=.25)
GLOW = mat('glow', (.02,.01,.01), 0, .1, coat=1, emit=(1,.17,.012), es=0)
COAL = mat('coal', (.02,.018,.016), 0, .7, emit=(1,.07,.003), es=0, bump=.8, bscale=30)

def flow_mat(name, stops, z0, z1, strength, speed):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial'); em = n.new('ShaderNodeEmission'); g = n.new('ShaderNodeNewGeometry')
    sp = n.new('ShaderNodeSeparateXYZ'); mr = n.new('ShaderNodeMapRange'); cr = n.new('ShaderNodeValToRGB')
    mr.inputs['From Min'].default_value = z0; mr.inputs['From Max'].default_value = z1
    l.new(g.outputs['Position'], sp.inputs[0]); l.new(sp.outputs['X'], mr.inputs['Value'])
    mp = n.new('ShaderNodeMapping'); no = n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 14
    mp.inputs['Scale'].default_value = (.35, 1, 1)
    l.new(g.outputs['Position'], mp.inputs[0]); l.new(mp.outputs[0], no.inputs['Vector'])
    for t, v in ((0, 0), (T_END, -speed*T_END)):
        mp.inputs['Location'].default_value = (v, 0, 0); mp.inputs['Location'].keyframe_insert('default_value', frame=t*FPS)
    ad = n.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .55; 
    l.new(no.outputs['Fac'], ad.inputs[0]); 
    sb = n.new('ShaderNodeMath'); sb.operation = 'SUBTRACT'; sb.inputs[1].default_value = .27
    l.new(mr.outputs[0], ad.inputs[2]); l.new(ad.outputs[0], sb.inputs[0]); l.new(sb.outputs[0], cr.inputs[0])
    e = cr.color_ramp.elements
    while len(e) < len(stops): e.new(.5)
    for i, (p, c) in enumerate(stops): e[i].position = p; e[i].color = (*c, 1)
    l.new(cr.outputs[0], em.inputs[0]); em.inputs[1].default_value = strength; l.new(em.outputs[0], out.inputs[0])
    return m
WATER = flow_mat('water', [(0,(.004,.06,.62)),(.42,(.015,.09,.70)),(.72,(.34,.02,.20)),(1,(.72,.015,.01))], -.95, .95, .8, .30)
GAS = flow_mat('gas', [(0,(1,.42,.05)),(.45,(1,.20,.015)),(1,(.32,.13,.07))], -1.0, 1.0, .95, .9)
FLAME = flow_mat('flame', [(0,(.08,.22,1)),(.12,(1,.55,.12)),(.5,(1,.22,.012)),(1,(.8,.03,.002))], -1.0, .80, 1.35, 1.5)
def soft(m):  # alanga chetlari shaffof
    n = m.node_tree.nodes; l = m.node_tree.links; o = next(x for x in n if x.type == 'OUTPUT_MATERIAL'); e = next(x for x in n if x.type == 'EMISSION')
    w = n.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .35; tr = n.new('ShaderNodeBsdfTransparent'); mx = n.new('ShaderNodeMixShader')
    mp = n.new('ShaderNodeMapRange'); mp.inputs['From Max'].default_value = .75; mp.inputs['To Min'].default_value = .25
    l.new(w.outputs['Facing'], mp.inputs['Value']); g = n.new('ShaderNodeNewGeometry'); sp = n.new('ShaderNodeSeparateXYZ'); m2 = n.new('ShaderNodeMapRange'); ns = n.new('ShaderNodeTexNoise'); ma = n.new('ShaderNodeMath'); mb = n.new('ShaderNodeMath')
    l.new(g.outputs['Position'], sp.inputs[0]); l.new(sp.outputs['X'], m2.inputs['Value']); m2.inputs['From Min'].default_value = -.5; m2.inputs['From Max'].default_value = .62; m2.inputs['To Max'].default_value = .75
    mm = next(x for x in n if x.type == 'MAPPING'); l.new(mm.outputs[0], ns.inputs['Vector']); ns.inputs['Scale'].default_value = 22
    ma.operation = 'MULTIPLY_ADD'; ma.inputs[1].default_value = 1.5; ma.inputs[2].default_value = -.75; l.new(ns.outputs['Fac'], ma.inputs[0])   # shovqin: -0.75..0.75
    mb.operation = 'ADD'; l.new(ma.outputs[0], mb.inputs[0]); l.new(m2.outputs[0], mb.inputs[1])
    mc = n.new('ShaderNodeMath'); mc.operation = 'ADD'; mc.use_clamp = True; l.new(mb.outputs[0], mc.inputs[0]); l.new(mp.outputs[0], mc.inputs[1])
    l.new(mc.outputs[0], mx.inputs[0]); l.new(e.outputs[0], mx.inputs[1]); l.new(tr.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], o.inputs[0])
soft(FLAME)
ORANGE = mat('orange', (.90,.135,.003), 0, .40, coat=.22)
ANTH = mat('anthracite', (.022,.024,.028), .1, .52, bump=.04, bscale=120)
GREY = mat('greyalu', (.42,.43,.45), .75, .36)
PLASTIC = mat('ral7035', (.60,.62,.61), 0, .38)
CABLE = mat('cable', (.006,.10,.55), 0, .35, coat=.3)
YELLOW = mat('yellow', (.95,.62,.01), 0, .4)
FIBER = mat('fiber', (.78,.74,.66), 0, .9, bump=.7, bscale=30)
# ---------- geometriya ----------
def finish(bm, name, bevel=0, seg=2, sharp=35):
    if bevel:
        es = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(sharp)]
        bmesh.ops.bevel(bm, geom=es, offset=bevel, segments=seg, profile=.6, affect='EDGES', clamp_overlap=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(sharp)); return me
def lathe(prof, n=96, a0=0., a1=tau, bevel=0, name='lathe'):
    """prof: yopiq kontur (r,z); to'liq yoki yoy bo'ylab aylantirish"""
    bm = bmesh.new(); full = abs(a1-a0-tau) < 1e-6; k = n if full else n+1; rings = []
    for i in range(k):
        a = a0+(a1-a0)*i/n; rings.append([bm.verts.new((r*math.cos(a), r*math.sin(a), z)) for r, z in prof])
    m = len(prof)
    for i in range(n):
        p, q = rings[i], rings[(i+1) % k]
        for j in range(m): bm.faces.new((p[j], q[j], q[(j+1) % m], p[(j+1) % m]))
    if not full: bm.faces.new(rings[0]); bm.faces.new(rings[-1])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    return finish(bm, name, bevel)
def ring(r0, r1, z0, z1, n=96, a0=0., a1=tau, bevel=.004): return lathe([(r0,z0),(r1,z0),(r1,z1),(r0,z1)], n, a0, a1, bevel)
def cyl(r, h, n=24, bevel=.003, z0=0.):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r, depth=h, matrix=Matrix.Translation((0,0,z0+h/2)))
    return finish(bm, 'cyl', bevel, sharp=40 if n > 8 else 25)
def box(x, y, z, bevel=.006, c=(0,0,0)):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation(c) @ Matrix.Diagonal((x,y,z,1))); return finish(bm, 'box', bevel)
def merge(*parts):
    bm = bmesh.new()
    for me, M in parts:
        k = len(bm.verts); bm.from_mesh(me); bm.verts.ensure_lookup_table()
        bmesh.ops.transform(bm, matrix=M, verts=bm.verts[k:])
    return finish(bm, 'merge')
def sweep(pts, r, n=24, r_in=None):
    """nuqtalar bo'ylab quvur"""
    P = [Vector(p) for p in pts]; bm = bmesh.new(); rings = []; up = None
    for i, p in enumerate(P):
        d = (P[min(i+1, len(P)-1)]-P[max(i-1, 0)]).normalized()
        if up is None: up = d.orthogonal().normalized()
        up = (up-d*up.dot(d)).normalized(); s = d.cross(up)
        rings.append([bm.verts.new(p+(up*math.cos(tau*j/n)+s*math.sin(tau*j/n))*r) for j in range(n)])
    for a, b in zip(rings, rings[1:]):
        for j in range(n): bm.faces.new((a[j], a[(j+1) % n], b[(j+1) % n], b[j]))
    bm.faces.new(rings[0]); bm.faces.new(rings[-1]); return finish(bm, 'pipe')
def elbow(p0, p1, corner, r=.12, k=10):
    p0, p1, c = map(Vector, (p0, p1, corner)); a = c+(p0-c).normalized()*r; b = c+(p1-c).normalized()*r
    return [p0]+[(1-t)**2*a+2*t*(1-t)*c+t*t*b for t in [i/k for i in range(k+1)]]+[p1]
T = Matrix.Translation
def R(a, ax): return Matrix.Rotation(a, 4, ax)

# ---------- detal qo'shish va animatsiya ----------
PARTS = []; SND = []
def ease(x): return 1-(1-x)**3.4
def add(me, m, home, t, off, dur=.8, spin=(0,0,0), count=True, snd=None, cut=None):
    """home: yakuniy matritsa; off: uchib kelish vektori; t: joyiga tushish vaqti"""
    o = bpy.data.objects.new(me.name, me); S.collection.objects.link(o)
    if not me.materials: me.materials.append(m)
    elif me.materials[0] != m:
        me = me.copy(); me.materials.clear(); me.materials.append(m); o.data = me
    if not isinstance(home, Matrix): home = T(home)
    loc, q, _ = home.decompose(); e = q.to_euler(); off = Vector(off); t0 = t-dur
    if t > 0:
        for i in range(9):
            x = i/8; k = 1-ease(x); f = (t0+dur*x)*FPS
            o.location = loc+off*k; o.keyframe_insert('location', frame=f)
            if any(spin): o.rotation_euler = [e[j]+spin[j]*k for j in range(3)]; o.keyframe_insert('rotation_euler', frame=f)
        if not any(spin): o.rotation_euler = e
        vis(o, [(0, False), (max(t0, 0)*FPS, True)] if t0 > 0 else [(0, True)])
    else: o.location = loc; o.rotation_euler = e
    if count: PARTS.append(o); SND.append((round(max(t, 0), 3), snd or 'klik', dur))
    o['cut'] = cut or ''
    return o
def vis(o, ks):
    for f, v in ks: o.hide_render = not v; o.keyframe_insert('hide_render', frame=int(f))
def rad(a, r, z=0.): return Vector((r*math.cos(a), r*math.sin(a), z))

BOLT = merge((cyl(.013,.012,6,.0015), T((0,0,.0))), (cyl(.007,.05,12,.001), T((0,0,-.05))))
NUT = cyl(.013,.011,6,.0015); WASH = ring(.0075,.017,0,.003,24,bevel=.0006); RIVET = lathe([(0,0),(.009,0),(.008,.004),(.004,.0065),(0,.007)],16)
def boltring(n, r, zt, zb, t0, t1, m=STEEL):
    for i in range(n):
        a = tau*(i+.5)/n; t = t0+(t1-t0)*i/n; p = rad(a, r)
        add(WASH, BRASS, p+Vector((0,0,zt)), t, rad(a,.25,.5), .55, snd='bolt')
        add(BOLT, m, p+Vector((0,0,zt+.003)), t+.15, rad(a,.35,.8), .6, (0,0,9), snd='bolt')
        add(NUT, m, p+Vector((0,0,zb-.011)), t+.25, rad(a,.35,-.5), .6, (0,0,9), snd='bolt')


AX = .76                      # qozon o'qining balandligi
RX, RXN, FX = R(pi/2,'Y'), R(-pi/2,'Y'), R(pi/2,'X')
def prism(pts, h, bevel=.004, z0=0.):
    bm = bmesh.new(); a = [bm.verts.new((x, y, z0)) for x, y in pts]; b = [bm.verts.new((x, y, z0+h)) for x, y in pts]
    bm.faces.new(a); bm.faces.new(b)
    for i in range(len(pts)): j = (i+1) % len(pts); bm.faces.new((a[i], a[j], b[j], b[i]))
    return finish(bm, 'prism', bevel)
def boolean(base, cutbm):
    o_ = bpy.data.objects.new('tmp', base); S.collection.objects.link(o_)
    me = bpy.data.meshes.new('c'); cutbm.to_mesh(me); cutbm.free(); c = bpy.data.objects.new('c', me); S.collection.objects.link(c)
    md = o_.modifiers.new('b','BOOLEAN'); md.object = c; md.operation = 'DIFFERENCE'; md.solver = 'EXACT'
    dg = bpy.context.evaluated_depsgraph_get(); r = bpy.data.meshes.new_from_object(o_.evaluated_get(dg)); r.materials.clear()
    for x in (o_, c): bpy.data.objects.remove(x)
    r.shade_smooth(); r.set_sharp_from_angle(angle=math.radians(35)); return r
def holes(lst):   # lst: (matritsa, radius)
    bm = bmesh.new()
    for M, r in lst: bmesh.ops.create_cone(bm, cap_ends=True, segments=28 if r < .1 else 96, radius1=r, radius2=r, depth=.5, matrix=M)
    return bm
def yz(a, r): return (r*math.cos(a), AX+r*math.sin(a))     # (y, z)
TUBES = [(*yz(tau*i/32, .435), .435, tau*i/32) for i in range(32)]+[(*yz(tau*i/40, .525), .525, tau*i/40) for i in range(40)]
X0, X1 = -.97, .90            # old va orqa quvur panjarasi
def out(a, k): return Vector((0, k*math.cos(a), k*math.sin(a)))
mid = lambda y: 'bool' if abs(y) < .005 else ''

# 1) old panjara + halqalar (0..2.6 s) - "hook"
def tubesheet(front):
    h = [(T((0,y,z)) @ RX, .0262) for y, z, *_ in TUBES]
    if front: h.append((T((0,0,AX)) @ RX, .352))
    return boolean(box(.02,1.32,1.38,.004,(0,0,.81)), holes(h))
add(tubesheet(True), CAST, (X0,0,0), 0, (0,0,0), cut='bool')
fer = ring(.0262,.0325,0,.010,28,bevel=.0015)
seq = sorted(range(72), key=lambda i: (TUBES[i][3]+pi/2) % tau)
for k, i in enumerate(seq):
    y, z, r_, a = TUBES[i]; add(fer, BRASS, T((X0-.010,y,z)) @ RXN, .12+k*.034, Vector((-.55,0,0))+out(a,.25), .5, (0,2.5,0), snd='tik', cut=mid(y))
# 2) olov trubasi, orqa tubi, ankerlar (2.8..5)
for k in range(3):
    x = -.98+k*.57; add(ring(.342,.352,x,x+.565,128,bevel=.003), STEEL, T((0,0,AX)) @ RX, 3.0+k*.35, (2.6,0,0), .8, snd='obechayka', cut='bool')
    if k: add(ring(.351,.357,x-.006,x+.006,96,bevel=.002), DARK, T((0,0,AX)) @ RX, 3.2+k*.35, (2.0,0,0), .6, snd='kling', cut='bool')
add(lathe([(0,.73),(.355,.73),(.355,.745),(0,.745)],128,bevel=.003), CAST, T((0,0,AX)) @ RX, 4.0, (1.8,0,0), .7, (0,0,2), snd='plita', cut='bool')
stay = cyl(.012,.165,16); ST = [(0,0)]+[(.13*math.cos(tau*i/6+pi/6),.13*math.sin(tau*i/6+pi/6)) for i in range(6)]+[(.26*math.cos(tau*i/12+pi/12),.26*math.sin(tau*i/12+pi/12)) for i in range(12)]
NUTB = cyl(.022,.014,6,.002)
for i, (y, z) in enumerate(ST):
    add(stay, STEEL, T((.740,y,AX+z)) @ RX, 4.3+i*.035, (1.1,y,z), .55, snd='bolt')
    add(NUTB, BRASS, T((X1+.021,y,AX+z)) @ RX, 9.5+i*.02, (.7,y,z), .5, (0,0,0), snd='bolt')
# 3) 72 ta tutun trubasi (5..8)
tube = ring(.0225,.0255,0,X1-X0+.02,24,bevel=.001)
for k, i in enumerate(seq):
    y, z, r_, a = TUBES[i]; add(tube, STEEL, T((X0-.005,y,z)) @ RX, 5.2+k*.04, Vector((2.5,0,0))+out(a,.35), .85, snd='truba', cut=mid(y))
add(tubesheet(False), CAST, (X1,0,0), 8.6, (1.6,0,.3), .8, (0,.5,0), snd='plita', cut='bool')
for k, i in enumerate(seq):
    y, z, r_, a = TUBES[i]; add(fer, BRASS, T((X1+.010,y,z)) @ RX, 8.9+k*.012, Vector((.7,0,0))+out(a,.2), .5, snd='tik', cut=mid(y))
# 4) suv ko'ylagi: 3 ta bochka, payvand halqalari, suv yo'naltirgich (10.2..11.8)
for k in range(3):
    x = -.96+k*.62; add(ring(.592,.604,x+.001,x+.618,128,bevel=.002), CAST, T((0,0,AX)) @ RX, 10.4+k*.35, (0,0,1.9), .8, snd='obechayka', cut='bool')
    add(ring(.603,.609,x-.004+.008,x+.012,96,bevel=.002), DARK, T((0,0,AX)) @ RX, 10.65+k*.35, (0,0,1.3), .6, snd='kling', cut='bool')
def nozzle(x, r, top, m, t, fr_):
    add(ring(r-.008,r,0,top-1.355,48,bevel=.002), m, (x,0,1.355), t, (0,0,1.1), .7, snd='truba', cut='bool')
    add(boolean(ring(r-.008,fr_,0,.022,64,bevel=.003), holes([(T((*(rad(tau*(i+.5)/8,(r+fr_)/2+.004)),0)[:3]),.008) for i in range(8)])), m, (x,0,top-.018), t+.2, (0,0,1.0), .7, (0,0,2), snd='kling', cut='bool')
nozzle(-.68, .085, 1.78, GREY, 11.6, .155); nozzle(.41, .062, 1.71, RED, 11.8, .122)
# 5) turbulizatorlar (12.4..14)
bm = bmesh.new(); vs = [[bm.verts.new((s_*.019*math.cos(z*34), s_*.019*math.sin(z*34), z)) for s_ in (-1,1)] for z in [i*1.6/110 for i in range(111)]]
for a, b in zip(vs, vs[1:]): bm.faces.new((a[0],a[1],b[1],b[0]))
turb = bpy.data.meshes.new('turb'); bm.to_mesh(turb); bm.free(); turb.shade_smooth()
for k, i in enumerate(seq):
    y, z, r_, a = TUBES[i]; add(turb, COPPER, T((X0+.02,y,z)) @ RX, 12.7+k*.017, Vector((-1.9,0,0))+out(a,.12), .7, snd='tik', cut='turb')
# 6) rama va oyoqlar (14..15.2)
def cham(L):  # shveller
    return prism([(-.05,0),(.05,0),(.05,.012),(-.038,.012),(-.038,.088),(.05,.088),(.05,.10),(-.05,.10)], L, .002)
for s_ in (-1, 1): add(cham(2.0), ANTH, T((-1.0,s_*.60,0)) @ R(pi/2,'Y') @ R(pi/2,'Z') @ (R(pi,'Y') @ T((0,0,-2.0)) if s_ > 0 else Matrix.Identity(4)), 14.2, (0,s_*.4,-1.0), .7, snd='profil', cut='keep')
for i, x in enumerate((-.93,-.3,.3,.89)): add(box(.08,1.12,.08,.004,(0,0,.05)), ANTH, (x,0,0), 14.45+i*.08, (0,0,-.9), .6, snd='profil', cut='bool')
for x in (-1.03,.90):
    for s_ in (-1,1):
        add(merge((box(.15,.16,.012),T((0,0,-.046))),(box(.15,.012,.09),T((0,-.074*-s_,0))),(box(.012,.15,.09),T((-.069,0,0))),(box(.012,.15,.09),T((.069,0,0)))), ANTH, (x,s_*.60,.052), 14.6, (0,s_*.3,-.8), .6, snd='profil', cut='keep')
        for d in (-.045,.045): add(BOLT, STEEL, (x+d,s_*.63,.018), 14.85, (0,s_*.3,-.5), .45, (0,0,8), snd='bolt', cut='keep')
# egar (saddle) plitalari
for i, x in enumerate((-.6,0,.6)):
    pts = [(-.40,0),(.40,0)]+[(.606*math.sin(b),AX-.10-.606*math.cos(b)) for b in [.62-1.24*q/14 for q in range(15)]]
    add(prism(pts,.016,.002), DARK, T((x,0,.10)) @ R(pi/2,'Z') @ FX, 14.7+i*.08, (0,0,-.9), .6, snd='profil', cut='bool')
# 7) shpilkalar, mineral paxta, bandaj (15.2..18)
pin = cyl(.004,.085,8,0); wsh = ring(.004,.020,0,.002,16,bevel=0)
for r_ in range(5):
    for i in range(16):
        a = tau*(i+.5*(r_%2))/16; M = T((-.80+r_*.38,*yz(a,.603))) @ R(a,'X') @ FX @ R(pi,'X')
        add(pin, STEEL, M, 15.3+(r_*16+i)*.009, out(a,.7), .45, snd='tik')
        add(wsh, STEEL, T((-.80+r_*.38,*yz(a,.6735))) @ R(a,'X') @ FX @ R(pi,'X'), 17.3+(r_*16+i)*.006, out(a,.6), .45, snd='tik')
ins = ring(.607,.670,.003,.367,10,-pi/12+.004,pi/12-.004,.010)
for r_ in range(5):
    for i in range(12):
        a = tau*i/12+(.13 if r_%2 else 0); add(ins, WOOL, T((-.96+r_*.37,0,AX)) @ RX @ R(a,'Z'), 16.0+(r_*12+i)*.024, out(0,0)+Vector((0,.8*math.sin(a),-.8*math.cos(a)))*0+(RX @ R(a,'Z')).to_3x3() @ Vector((.8,0,.05)), .6, snd='yumshoq', cut='bool')
for i in range(6): add(ring(.671,.675,0,.03,96,bevel=.001), STEEL, T((-.87+i*.34,0,AX)) @ RX, 17.8+i*.05, (0,0,1.3), .5, snd='kling', cut='bool')
# 8) karkas va to'q sariq panellar (18.2..20.4)
for x in (-.94,0,.94):
    for s_ in (-1,1): add(box(.03,.012,1.40,.002), GREY, (x,s_*.684,.81), 18.3+abs(x)*.1, (0,s_*.9,0), .5, snd='kling')
for z in (.13,1.49):
    for s_ in (-1,1): add(box(1.90,.012,.03,.002), GREY, (0,s_*.684,z), 18.55, (0,s_*.9,.2), .5, snd='kling')
add(box(1.944,.010,1.36,.003), ORANGE, (0,.70,.78), 19.0, (0,1.6,.2), .7, snd='list')
add(box(1.944,.010,1.36,.003), ORANGE, (0,-.70,.78), 19.3, (0,-1.9,.2), .8, snd='list')
lid = prism([(-.713,1.466),(-.703,1.466),(-.703,1.522),(.703,1.522),(.703,1.466),(.713,1.466),(.713,1.532),(-.713,1.532)],1.95,.003,-.975); lid.transform(R(pi/2,'Z') @ FX)
lid = boolean(lid, holes([(T((-.68,0,1.527)),.092),(T((.41,0,1.527)),.068)]))
add(lid, ORANGE, (0,0,0), 19.75, (0,0,1.4), .8, snd='list', cut='bool')
SCR = merge((lathe([(0,0),(.013,0),(.012,.004),(.006,.007),(0,.0075)],20),Matrix.Identity(4)),(ring(.011,.018,-.001,.0015,20,bevel=.0005),Matrix.Identity(4)))
for s_ in (-1,1):
    M = FX if s_ < 0 else R(-pi/2,'X')
    for i, (x, z) in enumerate([(-.905,.125),(.035,.125),(.92,.125),(-.905,1.497),(.035,1.497),(.92,1.497)]):
        add(SCR, STEEL, T((x,s_*(.713 if z > 1 else .705),z)) @ M, 20.0+i*.05, (0,s_*.6,0), .45, (0,8,0), snd='bolt')
# 9) orqa: tutun qutisi, mo'ri, drenaj (20.8..23.4)
add(ring(.585,.60,0,.10,96), DARK, T((.91,0,AX)) @ RX, 20.9, (1.3,0,0), .7, snd='profil', cut='bool')
add(box(.03,1.40,.30,.004), ANTH, (.985,0,.25), 21.0, (1.2,0,-.2), .6, snd='profil', cut='bool')
for i in range(4):
    for j in range(3): add(box(.05,.29,.36,.012), FIBER, (1.025,-.45+i*.30,.55+j*.37), 21.1+(i*3+j)*.035, (1.1,(i-1.5)*.3,(j-1)*.3), .55, (0,0,1), snd='yumshoq', cut='bool')
add(boolean(box(.09,1.30,1.21,.006), holes([(T((0,.36,.29)) @ RX,.125)])), ANTH, (1.055,0,.905), 21.8, (1.7,0,0), .8, snd='plita', cut='bool')
for y in (-.62,.62):
    for j in range(5): add(SCR, STEEL, T((1.101,y,.34+j*.28)) @ RX, 22.1+j*.05, (.6,0,0), .45, (8,0,0), snd='bolt')
add(ring(.117,.125,0,.16,64,bevel=.002), ANTH, T((1.06,.36,1.195)) @ RX, 22.3, (1.3,0,0), .7, snd='truba')
add(boolean(ring(.118,.19,0,.022,72,bevel=.003), holes([(T(rad(tau*(i+.5)/8,.165)),.011) for i in range(8)])), ANTH, T((1.215,.36,1.195)) @ RX, 22.6, (1.2,0,0), .7, (2,0,0), snd='kling')
VB = merge((cyl(.028,.10,24),T((0,0,-.03))),(cyl(.036,.05,8),T((0,0,.0))),(cyl(.034,.022,6),T((0,0,.06))),(cyl(.014,.06,16),T((0,0,.025)) @ R(-pi/2,'Y')))
add(cyl(.026,.12,24), BRASS, T((.97,.05,.17)) @ RX, 22.7, (.8,0,0), .5, snd='truba')
add(VB, STEEL, T((1.12,.05,.17)) @ RX, 22.9, (.9,0,0), .5, (6,0,0), snd='kling')
add(box(.015,.13,.02,.004,(0,-.045,0)), CABLE, (1.145,.05,.235), 23.1, (.5,0,.5), .5, snd='tik')
# 10) old: burilish kamerasi, eshik (23.6..27)
add(ring(.60,.63,0,.20,128), ANTH, T((-1.18,0,AX)) @ RX, 23.8, (-1.5,0,0), .7, snd='profil', cut='bool')
add(ring(.60,.625,0,.022,96,bevel=.008), WOOL, T((-1.20,0,AX)) @ RX, 24.0, (-1.3,0,0), .6, snd='yumshoq', cut='bool')
for z in (.31,1.38):
    for s_ in (-1,1):
        add(merge((box(.20,.016,.22),T((0,.07,0))),(box(.20,.16,.014),T((0,0,.103))),(box(.20,.16,.014),T((0,0,-.103)))) , ANTH, (-1.08,s_*.60,z), 24.1, (-.8,s_*.7,0), .6, snd='profil', cut='keep')
        add(cyl(.016,.24,20), DARK, T((-1.12,s_*.60,z-.12)), 24.35, (0,s_*.4,.7), .5, snd='truba', cut='keep')
        add(merge((cyl(.013,.30,16),T((0,0,-.15))),(cyl(.026,.05,24),T((0,0,.13))),(cyl(.022,.03,6),T((0,0,0)))), STEEL if s_<0 else DARK, T((-1.17,s_*.60,z)) @ RXN, 24.45, (-.8,s_*.4,0), .55, (8,0,0), snd='bolt', cut='keep')
        for d in (-.055,.055): add(merge((box(.05,.05,.03),T((0,0,0))),(cyl(.018,.05,16),T((0,0,-.025)))), DARK, (-1.12,s_*.60,z+d), 24.5, (0,s_*.6,0), .45, snd='bolt', cut='keep')
n = 0
for i in range(6):
    for j in range(6):
        y, z = -.5+i*.2, -.5+j*.2
        if .16 < math.hypot(y, z) < .62: add(box(.11,.192,.192,.012), FIBER, (-1.285,y,AX+z), 24.6+n*.028, (-1.1,y*.8,z*.8), .55, (0,1,.6), snd='yumshoq', cut='bool'); n += 1
add(ring(.12,.19,0,.13,64,bevel=.01), BRICK, T((-1.35,0,AX)) @ RX, 25.6, (-1.1,0,0), .6, snd='gisht', cut='bool')
door = boolean(box(.26,1.34,1.29,.008), holes([(T((0,0,AX-.865)) @ RX,.128)])); bm = bmesh.new()
bmesh.ops.create_cone(bm, cap_ends=True, segments=96, radius1=.625, radius2=.625, depth=.28, matrix=T((.13,0,AX-.865)) @ RX @ T((0,0,-.0)))
door = boolean(door, bm); add(door, ANTH, (-1.37,0,.865), 26.3, (-1.8,0,0), .9, (0,0,.7), snd='plita', cut='bool')
for y in (-.60,.60):
    for z in (.33,1.42): add(merge((cyl(.030,.05,28),T((0,0,.0))),(cyl(.016,.03,20),T((0,0,.045)))), BLACK, T((-1.50,y,z)) @ RXN, 26.5, (-.8,y*.5,0), .5, (6,0,0), snd='bolt', cut='keep')
# 11) gorelka (27..31)
def bx(x, r=0, a=0): return Vector((x, r*math.cos(a), AX+r*math.sin(a)))
add(boolean(box(.018,.46,.50,.004), holes([(RX,.122)])), ANTH, bx(-1.51), 27.1, (-1.2,0,0), .6, snd='kling', cut='bool')
for y in (-.20,.20):
    for z in (-.22,.22): add(BOLT, DARK, T((-1.521,y,AX+z)) @ RXN, 27.3, (-.6,y,z), .45, (8,0,0), snd='bolt', cut='keep')
add(merge((cyl(.025,.07,24),Matrix.Identity(4)),(cyl(.032,.03,24),T((0,0,.06)))), BLACK, T((-1.52,.17,AX+.22)) @ RXN, 27.4, (-.7,0,.3), .5, snd='kling', cut='keep')
add(ring(.095,.106,0,.52,64,bevel=.002), STEEL, T((-1.52,0,AX)) @ RX, 27.5, (-1.8,0,0), .8, snd='truba', cut='keep')           # olov kallagi
add(ring(.030,.090,0,.006,48,bevel=.001), DARK, T((-1.04,0,AX)) @ RX, 27.7, (-1.6,0,0), .6, (4,0,0), snd='kling', cut='keep')
for i in range(12): add(box(.004,.055,.016,.001,(0,.06,0)), COPPER, T((-1.048,0,AX)) @ R(tau*i/12,'X') @ R(.5,'Y'), 27.75+i*.02, (-1.3,0,0), .5, snd='tik', cut='keep')
for y in (-.03,.03): add(cyl(.005,.35,10,.0005), WHITE, T((-1.40,y,AX+.035)) @ RX, 28.0, (-1.2,y,0), .5, snd='tik', cut='keep')
sq = [(-.19,-.15),(-.15,-.19),(.15,-.19),(.19,-.15),(.19,.15),(.15,.19),(-.15,.19),(-.19,.15)]
add(boolean(prism(sq,.022,.004), holes([(Matrix.Identity(4),.108)])), GREY, T(bx(-1.52)) @ RXN, 28.2, (-1.4,0,0), .7, (3,0,0), snd='gup', cut='keep')
fin = prism([(0,0),(.105,0),(.105,.012),(.012,.085),(0,.085)], .010, .002, -.005)
add(merge((ring(.108,.135,.018,.085,64,bevel=.004),Matrix.Identity(4)),*[(fin, R(pi/4+k*pi/2+q,'Z') @ T((.128,0,.020)) @ FX) for k in range(4) for q in (-.2,.2)]), GREY, T(bx(-1.52)) @ RXN, 28.3, (-1.5,0,0), .7, (-3,0,0), snd='kling', cut='keep')
for i in range(4):
    p = bx(-1.545,.215,pi/4+i*pi/2); add(WASH, BRASS, T(p) @ RXN @ Matrix.Scale(1,4), 28.35+i*.05, (-.6,0,0), .4, snd='tik', cut='keep'); add(BOLT, STEEL, T(p-Vector((.003,0,0))) @ RXN, 28.45+i*.05, (-.8,0,0), .45, (9,0,0), snd='bolt', cut='keep')
add(ring(.100,.112,0,.27,64,bevel=.003), GREY, T((-1.86,0,AX)) @ RX, 28.6, (-1.4,0,0), .7, snd='truba', cut='keep')
add(ring(.110,.122,0,.13,64,bevel=.003), STEEL, T((-1.80,0,AX)) @ RX, 28.75, (-1.2,0,0), .6, (3,0,0), snd='kling', cut='keep')
add(merge((cyl(.008,.03,16),T((0,0,0))),(cyl(.012,.014,6),T((0,0,.02)))), BRASS, (-1.74,0,AX+.12), 28.9, (0,0,.6), .4, (0,0,8), snd='bolt', cut='keep')
VC = (-2.03, .56)
def ang(c, r, a0, a1, k): return [(c[0]+r*math.cos(a0+(a1-a0)*i/k), c[1]+r*math.sin(a0+(a1-a0)*i/k)) for i in range(k+1)]
vol = [(-1.83,.87),(-1.98,.865)]+ang(VC,.285,pi*.62,pi*1.62,26)+[(-1.83,.36),(-1.80,.50),(-1.83,.64)]
VOL = lambda y: T((0,y,0)) @ FX
add(prism(vol,.012,.003), GREY, VOL(.13), 29.0, (-.4,1.2,0), .6, snd='quti', cut='keep')
rim = boolean(prism(vol,.15,.004), (lambda b: (bmesh.ops.transform(b, matrix=Matrix.Identity(4), verts=b.verts), b)[1])(holes([(T((*VC,.07)),.262)])))
add(rim, GREY, VOL(.118), 29.15, (-.9,.6,0), .7, snd='quti', cut='keep')
add(cyl(.20,.008,64), STEEL, VOL(.10) @ T((*VC,0)), 29.3, (-.5,-1,0), .5, snd='kling', cut='keep')
for i in range(28): add(box(.045,.003,.09,.0005,(.18,0,.05)), STEEL, VOL(.092) @ T((*VC,0)) @ R(tau*i/28,'Z') @ T((.18,0,0)) @ R(.6,'Z') @ T((-.18,0,0)), 29.35+i*.018, (.5*math.cos(tau*i/28),-.7,.5*math.sin(tau*i/28)), .45, snd='tik', cut='keep')
add(ring(.145,.21,0,.006,64,bevel=.001), STEEL, VOL(-.0) @ T((*VC,0)), 29.95, (0,-.9,0), .5, snd='kling', cut='keep')
add(prism(vol,.010,.003), GREY, VOL(-.032), 30.1, (0,-1.1,.2), .6, snd='quti', cut='keep')
MC = (-1.905,.44)
add(cyl(.095,.21,48), GREY, VOL(-.045) @ T((*MC,0)), 30.25, (0,-1.2,-.2), .6, (0,3,0), snd='gup', cut='keep')
for i in range(20): add(box(.018,.004,.17,.001,(.101,0,.10)), GREY, VOL(-.05) @ T((*MC,0)) @ R(tau*i/20,'Z'), 30.35+i*.015, (.3*math.cos(tau*i/20),-.6,.3*math.sin(tau*i/20)), .4, snd='tik', cut='keep')
gr = [(T((.028*(i+(j%2)*.5),.025*j,0)),.009) for i in range(-4,5) for j in range(-3,4) if math.hypot(.028*(i+(j%2)*.5),.025*j) < .083]
add(boolean(cyl(.112,.045,56,.008), holes(gr)), GREY, VOL(-.24) @ T((*MC,0)), 30.65, (0,-.8,0), .5, (0,4,0), snd='kling', cut='keep')
add(cyl(.09,.01,40,0), BLACK, VOL(-.235) @ T((*MC,0)), 30.5, (0,-.8,0), .5, snd='tik', cut='keep')
cov = [(-1.82,.86),(-1.98,.855)]+ang(VC,.300,pi*.62,pi*1.18,16)+[(-2.285,.325),(-2.18,.315),(-2.10,.47),(-1.99,.60),(-1.82,.645)]
add(prism(cov,.17,.022), ORANGE, VOL(-.046), 30.95, (-.5,-1.4,.3), .7, (0,1.2,0), snd='quti', cut='keep')
add(prism([(-2.12,.62),(-1.96,.73),(-1.92,.66),(-2.08,.55)],.002,0), WHITE, VOL(-.2165), 31.15, (0,-.5,0), .4, snd='tik', cut='keep')
for x, z in ((-1.85,.83),(-1.85,.67),(-2.24,.36),(-2.10,.80)): add(SCR, STEEL, VOL(-.217) @ T((x,z,0)), 31.2, (0,-.5,0), .4, (0,8,0), snd='bolt', cut='keep')
add(merge((box(.09,.05,.07,.006),Matrix.Identity(4)),(cyl(.014,.05,16),T((-.03,0,-.07)))), BLACK, (-2.25,.16,.80), 31.1, (-.6,.3,.2), .5, snd='tik', cut='keep')
add(sweep([(-1.84,.05,.88),(-1.80,-.02,.90),(-1.72,-.06,.885),(-1.63,-.08,.86),(-1.56,-.12,.84)],.009,12), BLACK, (0,0,0), 31.2, (0,0,.6), .5, snd='tik', cut='keep')
# 12) tepa armaturasi (31.4..34)
def fbolts(x, zt, r, t, m=STEEL):
    for i in range(8):
        p = Vector((x,0,zt+.004))+rad(tau*(i+.5)/8, r); add(WASH, BRASS, p, t+i*.02, (0,0,.5), .4, snd='tik', cut='keep'); add(BOLT, m, p+Vector((0,0,.003)), t+.1+i*.02, (0,0,.7), .45, (0,0,9), snd='bolt', cut='keep')
        add(NUT, m, p-Vector((0,0,.042)), t+.18+i*.02, rad(tau*(i+.5)/8,.4), .45, (0,0,9), snd='bolt', cut='keep')
fbolts(-.68,1.782,.124,31.5); fbolts(.41,1.712,.096,31.7)
EYE = merge((lathe([(.052+.022*math.cos(tau*i/14),.022*math.sin(tau*i/14)) for i in range(14)],48),T((0,0,.085)) @ FX),(box(.12,.045,.024,.004),T((0,0,.010))))
for i, x in enumerate((-.90,.10)):
    for j, s_ in enumerate((-1,1)): add(EYE, ANTH, T((x,s_*.52,1.532)), 31.9+i*.1+j*.05, (0,0,.9), .5, (0,0,4), snd='kling', cut='keep')
pb = boolean(box(.34,.30,.05,.003), holes([(T((-.155+i*.0207,-.15,0)) @ FX,.0065) for i in range(16)]))
add(pb, GREY, (-.14,0,1.558), 32.1, (0,0,1), .5, snd='kling', cut='keep')
def sv(x, y, t):  # saqlagich klapan
    z = 1.583
    L_ = [(cyl(.020,.07,24),DARK,0),(cyl(.028,.03,6),BRASS,.065),(lathe([(0,0),(.026,0),(.034,.02),(.034,.06),(.026,.075),(0,.075)],32),BRASS,.09),(cyl(.030,.045,8),RED,.155),
          (merge(*[(ring(.010,.021,0,.004,20,bevel=.0005),T((0,0,k*.0085))) for k in range(7)]),BRASS,.20),(cyl(.012,.10,16),BRASS,.20),(cyl(.019,.016,8),BRASS,.262),(cyl(.011,.02,16),BRASS,.278)]
    for k, (me, m, dz) in enumerate(L_): add(me, m, (x,y,z+dz), t+k*.05, (0,0,1.0), .45, (0,0,5), snd='kling' if k%3 else 'bolt', cut='keep')
    add(cyl(.018,.05,20), BRASS, T((x,y,z+.125)) @ RXN, t+.4, (-.6,0,0), .4, snd='tik', cut='keep')
sv(-.19,0,32.3); sv(-.055,0,32.5)
add(sweep(elbow((.465,0,1.60),(.67,0,1.72),(.67,0,1.60),.05),.018,20), RED, (0,0,0), 32.6, (.7,0,.3), .6, snd='truba', cut='keep')
add(merge((cyl(.020,.03,6),T((0,0,0))),(cyl(.012,.09,16),T((0,0,0))),(cyl(.018,.02,6),T((0,0,.06))),(box(.05,.012,.012,.003),T((0,-.025,.045)))), BRASS, (.67,0,1.71), 32.8, (0,0,.8), .5, (0,0,6), snd='bolt', cut='keep')
GM = T((.67,-.01,1.865)) @ FX
add(lathe([(0,-.015),(.074,-.015),(.078,-.01),(.078,.026),(.070,.030),(.068,.022),(0,.022)],56), BLACK, GM, 33.0, (0,-.9,.3), .5, (0,4,0), snd='kling', cut='keep')
add(cyl(.068,.002,48,0), WHITE, GM @ T((0,0,.0225)), 33.1, (0,-.7,0), .4, snd='tik', cut='keep')
for j in range(13): a = pi*1.25-j*pi*1.5/12; add(box(.012,.0028,.001,0), BLACK if j < 10 else RED, GM @ T((.054*math.cos(a),.054*math.sin(a),.025)) @ R(a,'Z'), 33.15+j*.012, (0,-.4,0), .3, snd='tik', cut='keep')
ND = add(box(.052,.004,.0016,0,(.018,0,0)), BLACK, GM @ T((0,0,.027)) @ R(3.9,'Z'), 33.4, (0,-.4,0), .35, snd='tik', cut='keep')
add(merge((cyl(.030,.035,24),T((0,0,0))),(cyl(.020,.03,20),T((0,0,.05)))), ORANGE, (.77,0,1.535), 33.2, (0,0,.7), .45, (0,0,5), snd='kling', cut='keep')
add(cyl(.024,.018,20), BLACK, (.77,0,1.615), 33.35, (0,0,.6), .4, snd='tik', cut='keep')
add(sweep([(.69,-.01,1.80),(.70,-.02,1.68),(.715,-.02,1.58),(.75,-.02,1.55)],.006,10), CABLE, (0,0,0), 33.4, (0,0,.6), .4, snd='tik', cut='keep')
add(merge((cyl(.010,.07,16),T((0,0,0))),(cyl(.017,.02,6),T((0,0,.02))),(box(.035,.010,.010,.002),T((0,0,.075)))), STEEL, (-.40,-.10,1.532), 33.3, (0,0,.7), .45, (0,0,6), snd='bolt', cut='keep')
# 13) elektr shkafi (34..37.6)
EX, EZ, EY = -.4475, 1.2075, -.706
W_, H_ = .505, .505
def e(x, y, z): return (EX+x, EY-y, EZ+z)
add(merge((box(W_,.006,H_,.002),T((0,-.003,0))),(box(W_,.15,.005,.001),T((0,-.075,H_/2))),(box(W_,.15,.005,.001),T((0,-.075,-H_/2))),(box(.005,.15,H_,.001),T((W_/2,-.075,0))),(box(.005,.15,H_,.001),T((-W_/2,-.075,0)))), PLASTIC, e(0,0,0), 34.1, (0,-1.5,0), .6, snd='quti')
add(box(.45,.004,.45,.001), STEEL, e(0,.012,0), 34.35, (0,-1.1,0), .5, snd='kling')
for j in range(3): add(box(.40,.010,.034,.001), STEEL, e(0,.022,.13-j*.13), 34.5+j*.05, (.8,-.4,0), .45, snd='kling')
brk = merge((box(.0165,.055,.080,.002),Matrix.Identity(4)),(box(.0165,.02,.042,.002),T((0,-.034,0)))); lev = box(.010,.016,.013,.002)
for i in range(20): add(brk, WHITE, e(-.18+i*.0178,.055,.13), 34.6+i*.022, (0,-.8,.3), .4, snd='tik'); add(lev, BLACK if i%4 else RED, e(-.18+i*.0178,.106,.135), 34.75+i*.022, (0,-.5,0), .35, snd='tik')
for i in range(5):
    x = -.15+i*.070; add(box(.055,.075,.082,.004), BLACK if i%2 else PLASTIC, e(x,.065,0), 34.9+i*.05, (0,-.8,0), .4, snd='bolt')
    for k in range(3): add(SCR, BRASS, T(e(x-.017+k*.017,.103,.027)) @ FX @ Matrix.Scale(.99,4), 35.05+i*.05, (0,-.4,0), .35, snd='tik').scale = (.45,)*3
for i in range(24): add(box(.0125,.045,.045,.001), [PLASTIC,CABLE,YELLOW,PLASTIC][i%4], e(-.17+i*.0135,.05,-.13), 35.0+i*.018, (0,-.7,-.3), .4, snd='tik')
for i in range(14):
    x = -.165+i*.0245; add(sweep([Vector(e(x,.05,.088)),Vector(e(x,.075,.072)),Vector(e(x+.004,.080,.060)),Vector(e(x+.006,.06,.043))],.003,8), [RED,CABLE,BLACK][i%3], (0,0,0), 35.3+i*.02, (0,-.5,0), .35, snd='tik')
    add(sweep([Vector(e(x,.06,-.043)),Vector(e(x,.085,-.065)),Vector(e(x+.003,.080,-.09)),Vector(e(x+.004,.06,-.108))],.003,8), [BLACK,RED,CABLE][i%3], (0,0,0), 35.4+i*.02, (0,-.5,0), .35, snd='tik')
add(merge((box(W_+.004,.022,H_+.004,.006),Matrix.Identity(4))), PLASTIC, e(0,.162,0), 36.3, (-1.0,-.9,0), .7, (0,0,-1.8), snd='quti')
add(prism([(-.045,-.026),(.045,-.026),(0,.052)],.002,.0004), YELLOW, T(e(.015,.1735,-.01)) @ FX, 36.5, (0,-.5,0), .35, snd='tik')
add(prism([(.006,.032),(-.012,.0),(-.001,.002),(-.006,-.018),(.013,.010),(.002,.008)],.002,0), BLACK, T(e(.015,.1755,-.008)) @ FX, 36.6, (0,-.5,0), .35, snd='tik')
add(merge((cyl(.017,.012,28),Matrix.Identity(4)),(box(.036,.007,.012,.002),T((0,0,.014)))), STEEL, T(e(.19,.173,-.01)) @ FX, 36.6, (0,-.6,0), .4, (0,6,0), snd='bolt')
tray = boolean(merge((box(.065,.003,.86,.001),T((0,-.028,0))),(box(.003,.03,.86,.001),T((-.031,-.015,0))),(box(.003,.03,.86,.001),T((.031,-.015,0)))), holes([(T((sx*.016,-.028,-.41+k*.0265)) @ FX,.0055) for k in range(32) for sx in (-1,1)]))
add(tray, GREY, (-.562,-.706,.515), 36.75, (0,-1.0,-.4), .6, snd='kling')
loop = [(-1.135-.10*math.cos(q),-.725-.012*q/6,1.20+.155*math.sin(q)) for q in [pi*.5+tau*1.75*k/44 for k in range(45)]]
cab = [(-1.02,-.72,1.30)]+loop[:]+[(-1.02,-.735,1.12),(-.99,-.735,.90),(-.965,-.735,.65),(-.90,-.735,.42),(-.78,-.735,.24),(-.65,-.735,.13),(-.58,-.735,.115)]
add(sweep([(-1.03,-.725,1.33),(-1.10,-.73,1.365)]+[(-1.135-.105*math.cos(q),-.73-.006*q,1.215+.15*math.sin(q)) for q in [pi*.45+tau*2.0*k/60 for k in range(50)]]+[(-1.03,-.80,1.17),(-1.02,-.79,1.0),(-1.0,-.76,.80),(-.965,-.74,.60),(-.90,-.735,.42),(-.79,-.735,.25),(-.67,-.735,.14),(-.57,-.735,.115)],.013,14), CABLE, (0,0,0), 37.0, (-.7,-.9,0), .6, snd='truba')
add(sweep([(-.50,-.80,1.462),(-.505,-.80,1.52),(-.53,-.76,1.575),(-.58,-.62,1.585),(-.60,-.45,1.56),(-.62,-.30,1.54)],.014,14), CABLE, (0,0,0), 37.1, (0,-.5,.8), .55, snd='truba')
NP = T((-.84,-.7055,1.375)) @ FX
add(box(.17,.145,.003,.001), GREY, NP, 37.1, (0,-.9,0), .5, snd='kling')
for i in range(5): add(box(.13,.004,.001,0), DARK, NP @ T((0,.02-i*.018,.002)), 37.2+i*.02, (0,-.4,0), .3, snd='tik')
add(box(.06,.018,.001,0), RED, NP @ T((-.04,.05,.002)), 37.25, (0,-.4,0), .3, snd='tik')
for x in (-.077,.077):
    for y in (-.064,.064): add(RIVET, STEEL, NP @ T((x,y,.0015)) @ Matrix.Scale(.999,4), 37.3, (0,-.5,0), .35, snd='tik').scale = (.6,)*3
N = len(PARTS); print('DETALLAR:', N)

# ---------- kesim ----------
C0, C1, C2, C3 = 38.0, 39.1, 44.2, 45.0
CY0 = -1.25
cu = bpy.data.objects.new('cutter', box(8,2,5,0)); cu.data.materials.append(CUT); S.collection.objects.link(cu); cu.hide_render = True; cu.display_type = 'WIRE'
def cy(t):
    s_ = lambda x: x*x*(3-2*x)
    if t <= C0 or t >= C3: return CY0
    if t < C1: return CY0*(1-s_((t-C0)/(C1-C0)))
    if t > C2: return CY0*s_((t-C2)/(C3-C2))
    return 0.
for f in range(int(C0*FPS)-1, int(C3*FPS)+2): cu.location = (0, cy(f/FPS)-1+.0005, 1.5); cu.keyframe_insert('location', frame=f)
for o in PARTS:
    c = o.matrix_basis @ (sum((Vector(v) for v in o.bound_box), Vector())/8); y = c.y
    ymin = min((o.matrix_basis @ Vector(v)).y for v in o.bound_box); ymax = max((o.matrix_basis @ Vector(v)).y for v in o.bound_box)
    if o['cut'] == 'keep' or ymin > 0: continue
    if o['cut'] == 'bool' and ymax > .003:
        md = o.modifiers.new('kesim','BOOLEAN'); md.object = cu; md.operation = 'DIFFERENCE'; md.solver = 'EXACT'; md.material_mode = 'TRANSFER'
        for f, v in ((0,False),(int(C0*FPS)-1,False),(int(C0*FPS),True),(int(C3*FPS)+1,True),(int(C3*FPS)+2,False)):
            md.show_render = v; md.keyframe_insert('show_render', frame=f); md.show_viewport = v; md.keyframe_insert('show_viewport', frame=f)
    elif y < -.02 or o['cut'] == 'turb' and y < .02:
        y = min(y, -.002)
        on = next(f for f in range(int(C0*FPS), int(C1*FPS)+2) if cy(f/FPS) >= y-.001); of = next(f for f in range(int(C2*FPS), int(C3*FPS)+3) if cy(f/FPS) < y)
        vis(o, [(on, False), (of, True)])
def only(o, a, b): vis(o, [(0, False), (int(a*FPS), True), (int(b*FPS), False)])
def extra(me, m, home=(0,0,0)): return add(me, m, home, 0, (0,0,0), count=False)
CW0, CW1 = C1-.12, C2+.12
def quad(x0, x1, z0, z1, m, y=.004): only(extra(box(x1-x0,.002,z1-z0,0,((x0+x1)/2,y,AX+(z0+z1)/2)), m), CW0, CW1)
for s_ in (-1, 1):
    for r0, r1 in ((.353,.4090),(.4610,.4990),(.5510,.592)): quad(-.958,.888,min(s_*r0,s_*r1),max(s_*r0,s_*r1),WATER)
    for r0 in (.435,.525): quad(-.985,.905,s_*r0-.0222,s_*r0+.0222,GAS,.008)
quad(.747,.888,-.352,.352,WATER,.016)
# gaz: burilish kamerasi va tutun qutisi
for z0, z1 in ((.20,.595),(-.595,-.20)): quad(-1.215,-.985,z0,z1,GAS,.05)
quad(.913,.995,-.55,.58,GAS,.05)
for i in range(34):   # alanga tillari
    r, a = .075*math.sqrt(random.random()), random.random()*tau; L_ = random.uniform(.55,1.50); w_ = random.uniform(.7,1.25)
    fm = lathe([(.0001,0),(.035,.03),(.062,.16),(.082,.42),(.060,.72),(.022,.93),(.0001,1)],20); o = extra(fm, FLAME, T((-1.0,r*math.cos(a)+.02,AX+r*math.sin(a))) @ RX)
    b0 = o.rotation_euler.copy(); only(o, CW0-.5, CW1+.3); ph = random.random()*9; tilt = (r*math.sin(a)*2.2, r*math.cos(a)*1.0)
    for f in range(int((CW0-.6)*FPS), int((CW1+.4)*FPS), 2):
        t = f/FPS; o.scale = (w_*(1+.2*math.sin(t*13+ph)), w_*(1+.2*math.sin(t*11+ph*2)), L_*(1+.13*math.sin(t*9+ph*3)+.06*math.sin(t*23+ph))); o.keyframe_insert('scale', frame=f)
        o.rotation_euler = (b0[0]+.03*math.sin(t*8+ph)+tilt[1], b0[1]-tilt[0]+.05*math.sin(t*7+ph*2), b0[2]); o.keyframe_insert('rotation_euler', frame=f)
def light(kind, loc, ks, size=1, col=(1,1,1), target=None):
    d = bpy.data.lights.new('l', kind); d.color = col
    if kind == 'AREA': d.shape = 'RECTANGLE'; d.size, d.size_y = size
    else: d.shadow_soft_size = size
    o = bpy.data.objects.new('l', d); S.collection.objects.link(o); o.location = loc; o.visible_camera = False
    if target is not None: o.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    for t, v in ks: d.energy = v; d.keyframe_insert('energy', frame=t*FPS)
    return o
for x, e_ in ((-.75,16),(-.2,22),(.4,16)): light('POINT', (x,.0,AX), [(C1-.8,0),(C1+.1,e_),(T_END,e_)], .12, (1,.36,.09)).visible_glossy = False
for i in range(61):
    x = i/60; v = 3.9+(1.6-3.9)*x*x*(3-2*x); ND.rotation_euler = (GM @ R(v,'Z')).to_euler(); ND.keyframe_insert('rotation_euler', frame=int(45.6*FPS)+i)

# ---------- yorug'lik ----------
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.006,.0075,.009,1)
C = (-.2,0,.8)
light('AREA', (-4.2,-4.0,4.6), [(0,430)], (2.4,3.6), (1,.98,.95), C)
light('AREA', (4.6,-2.8,2.4), [(0,260)], (1.1,4.6), (.90,.95,1), C)
light('AREA', (1.2,4.8,4.2), [(0,400)], (4.4,1.4), (.88,.94,1), C)
light('AREA', (-5.0,2.4,1.8), [(0,220)], (.9,4.6), (1,.95,.9), C)
light('AREA', (-.2,-.6,6.6), [(0,215)], (4.0,2.6), (1,1,1), C)
light('AREA', (0,-6.0,.3), [(0,95)], (4.5,1.4), (1,1,1), C)

# ---------- kamera: bitta uzluksiz kadr ----------
K = [(0,(-.97,.10,1.05),196,14,1.55),(1.3,(-.97,0,.80),186,10,2.35),(2.6,(-.97,0,.76),200,12,3.3),(3.4,(-.3,0,.80),232,16,6.4),(4.4,(.4,0,.78),312,16,5.4),(5.2,(.3,0,.80),326,20,6.2),
 (7.9,(.2,0,.80),300,20,6.0),(8.7,(.5,0,.80),336,14,5.0),(9.7,(.75,0,.78),346,12,3.7),(10.6,(0,0,1.0),302,20,6.2),(11.9,(-.1,0,1.1),262,26,5.8),(12.7,(-.9,0,.85),214,14,4.3),(13.9,(-.9,0,.80),202,10,3.6),
 (14.6,(0,0,.65),240,6,6.2),(15.6,(-.2,0,.78),262,14,6.0),(17.6,(0,0,.85),290,18,6.0),(18.5,(0,0,.85),300,14,6.0),(20.2,(0,0,.85),318,18,6.1),(21.2,(.75,0,.80),326,12,5.0),(22.9,(1.0,.10,.75),334,10,4.4),
 (23.7,(-.5,0,.80),246,16,6.2),(24.5,(-1.1,0,.85),214,12,4.4),(26.4,(-1.2,0,.85),222,10,5.0),(27.3,(-1.5,0,.78),216,10,3.7),(28.9,(-1.75,0,.72),232,12,3.0),(30.4,(-1.95,0,.60),246,10,2.4),(31.2,(-1.95,0,.62),236,12,2.7),
 (31.9,(-.1,0,1.55),236,26,4.9),(33.4,(.15,0,1.68),252,15,3.3),(34.2,(-.45,-.7,1.20),268,6,2.7),(35.6,(-.45,-.7,1.20),274,3,2.05),(36.5,(-.45,-.7,1.10),266,6,2.7),(37.3,(-.55,-.5,.95),258,8,4.4),
 (38.2,(-.55,0,.85),250,8,8.8),(39.2,(-.9,0,.80),262,5,6.0),(40.2,(-.75,0,.78),268,4,3.9),(41.6,(.55,0,.80),271,4,3.6),(42.6,(.45,0,.85),274,5,3.9),(44.0,(-.5,0,.82),268,5,8.8),
 (45.2,(-.65,0,.88),236,9,8.3),(47.6,(-.45,0,.88),400,13,7.9),(T_END,(-.55,0,.86),573,11,7.1)]
KK = []
prev = None
for t, p, az, el, d in K:   # azimutni uzluksiz qilish
    if prev is not None:
        while az-prev < -180: az += 360
    prev = az; KK.append((t, (*p, az, el, math.log(d))))
def cam_at(t):
    """monoton kubik (Fritsch-Carlson soddalashtirilgan): silliq, sakrashsiz"""
    i = max(0, min(len(KK)-2, next((j for j in range(len(KK)-1) if KK[j+1][0] >= t), len(KK)-2)))
    def slope(j, c):
        if j <= 0 or j >= len(KK)-1: return 0.
        a = (KK[j][1][c]-KK[j-1][1][c])/(KK[j][0]-KK[j-1][0]); b = (KK[j+1][1][c]-KK[j][1][c])/(KK[j+1][0]-KK[j][0])
        return 0. if a*b <= 0 else 2*a*b/(a+b)
    (t0, a), (t1, b) = KK[i], KK[i+1]; h = t1-t0; x = min(max((t-t0)/h, 0), 1); r = []
    for c in range(6):
        m0, m1 = slope(i, c), slope(i+1, c)
        r.append((2*x**3-3*x**2+1)*a[c]+(x**3-2*x**2+x)*h*m0+(-2*x**3+3*x**2)*b[c]+(x**3-x**2)*h*m1)
    return r
cd = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cd); S.collection.objects.link(cam); S.camera = cam
cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36; cd.lens = 50; cd.dof.use_dof = True; cd.dof.aperture_fstop = 1.6; cam.rotation_mode = 'QUATERNION'; pq = None
for f in range(0, T_END*FPS+1):
    x, y, z, az, el, ld = cam_at(f/FPS); d = math.exp(ld); az, el = math.radians(az), math.radians(el)
    v = Vector((math.cos(az)*math.cos(el), math.sin(az)*math.cos(el), math.sin(el)))*d; q = (-v).to_track_quat('-Z','Y')
    if pq and q.dot(pq) < 0: q.negate()
    pq = q.copy(); cam.location = Vector((x,y,z))+v; cam.rotation_quaternion = q; cd.dof.focus_distance = max(d-.35, .5)
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_quaternion', frame=f); cd.dof.keyframe_insert('focus_distance', frame=f)

# ---------- render ----------
r = S.render; r.engine = 'CYCLES'; c = S.cycles; c.device = 'CPU'; c.samples = SPP; c.use_adaptive_sampling = True; c.adaptive_threshold = .05
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 5; c.diffuse_bounces = 1; c.glossy_bounces = 4; c.transparent_max_bounces = 24
c.sample_clamp_indirect = 3; c.caustics_reflective = c.caustics_refractive = False; r.use_persistent_data = True
r.use_motion_blur = True; r.motion_blur_shutter = .45; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, PCT
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = -.05
r.image_settings.file_format = 'PNG'
os.makedirs(OUT, exist_ok=True); json.dump({'n': N, 'tovush': sorted(SND), 'T': T_END, 'olov': [C1-.6, C1+.4, C2, C3], 'shuv': [3.0,8.3,10.2,12.3,14.2,18.2,20.8,23.4,26.9,31.5,34.0,37.7,38.4,44.6]}, open(OUT+'/voqealar.json', 'w'))
import time
for f in range(F0, F1+1, STEP):
    p = f'{OUT}/{f:05d}.png'
    if os.path.exists(p): continue
    a = time.time(); S.frame_set(f); r.filepath = p; bpy.ops.render.render(write_still=True); print('KADR', f, round(time.time()-a, 1), flush=True)
