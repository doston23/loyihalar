# Kotyol yig'ilishi: 1000+ detalli 3D animatsiya (Blender / bpy).
# Ishlatish: python sahna.py CHIQISH_PAPKA BOSH OXIR [QADAM] [MASSHTAB%] [SAMPLES]
import bpy, bmesh, math, random, sys, os, json
from mathutils import Vector, Matrix, Euler
A = sys.argv[1:]
OUT = A[0]; F0, F1 = int(A[1]), int(A[2])
STEP = int(A[3]) if len(A) > 3 else 1
PCT = int(A[4]) if len(A) > 4 else 100
SPP = int(A[5]) if len(A) > 5 else 32
FPS = 30; T_END = 45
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
    l.new(g.outputs['Position'], sp.inputs[0]); l.new(sp.outputs['Z'], mr.inputs['Value'])
    mp = n.new('ShaderNodeMapping'); no = n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 14
    mp.inputs['Scale'].default_value = (1, 1, .35)
    l.new(g.outputs['Position'], mp.inputs[0]); l.new(mp.outputs[0], no.inputs['Vector'])
    for t, v in ((0, 0), (T_END, -speed*T_END)):
        mp.inputs['Location'].default_value = (0, 0, v); mp.inputs['Location'].keyframe_insert('default_value', frame=t*FPS)
    ad = n.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .55; 
    l.new(no.outputs['Fac'], ad.inputs[0]); 
    sb = n.new('ShaderNodeMath'); sb.operation = 'SUBTRACT'; sb.inputs[1].default_value = .27
    l.new(mr.outputs[0], ad.inputs[2]); l.new(ad.outputs[0], sb.inputs[0]); l.new(sb.outputs[0], cr.inputs[0])
    e = cr.color_ramp.elements
    while len(e) < len(stops): e.new(.5)
    for i, (p, c) in enumerate(stops): e[i].position = p; e[i].color = (*c, 1)
    l.new(cr.outputs[0], em.inputs[0]); em.inputs[1].default_value = strength; l.new(em.outputs[0], out.inputs[0])
    return m
WATER = flow_mat('water', [(0,(.004,.05,.55)),(.5,(.01,.10,.75)),(.78,(.30,.02,.22)),(1,(.70,.015,.01))], .2, 1.8, .8, .35)
GAS = flow_mat('gas', [(0,(1,.50,.07)),(.45,(1,.24,.02)),(1,(.30,.16,.10))], .95, 1.9, 1.3, .9)
FLAME = flow_mat('flame', [(0,(1,.50,.07)),(.4,(1,.18,.008)),(1,(.7,.02,.002))], .45, .95, 1.9, 1.2)
def soft(m):  # alanga chetlari shaffof
    n = m.node_tree.nodes; l = m.node_tree.links; o = next(x for x in n if x.type == 'OUTPUT_MATERIAL'); e = next(x for x in n if x.type == 'EMISSION')
    w = n.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .35; tr = n.new('ShaderNodeBsdfTransparent'); mx = n.new('ShaderNodeMixShader')
    mp = n.new('ShaderNodeMapRange'); mp.inputs['From Max'].default_value = .75; mp.inputs['To Min'].default_value = .25
    l.new(w.outputs['Facing'], mp.inputs['Value']); l.new(mp.outputs[0], mx.inputs[0]); l.new(e.outputs[0], mx.inputs[1]); l.new(tr.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], o.inputs[0])
soft(FLAME)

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
    if count: PARTS.append(o); SND.append((round(max(t, 0), 3), snd or 'klik'))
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

# 1) asos va kolosnik (0..3 s)
add(ring(.36,.75,.12,.17), CAST, (0,0,0), 0, (0,0,0), cut='bool')
for i in range(12): add(box(.21,.03,.045,.008), CAST, T(rad(tau*i/12,.60,.187)) @ R(tau*i/12,'Z'), 0, (0,0,0))
for i in range(4):
    a = pi/4+i*pi/2
    add(merge((box(.16,.16,.02),T((0,0,.01))),(cyl(.045,.12),T((0,0,0)))), DARK, rad(a,.62), .5+i*.1, (0,0,-.7), .6)
add(lathe([(.0,.10),(.38,.10),(.40,.30),(.385,.30),(.365,.115),(0,.115)]), DARK, (0,0,0), 0, (0,-.5,.8), .7, snd='kling', cut='bool')
add(ring(.385,.47,.38,.42), DARK, (0,0,0), .3, (.3,-.5,1), .7, snd='kling', cut='bool')
for i in range(8): add(box(.03,.03,.19,.004), STEEL, rad(tau*i/8,.44,.285), .12+i*.02, rad(tau*i/8,.5,.4), .5)
for i in range(17):
    x = -.36+.045*i; L = 2*math.sqrt(.405**2-x*x)
    add(box(.027,L,.035,.005), DARK if i % 2 else STEEL, (x,0,.437), .5+i*.115, ((x*1.5),-1.0,.7), .7, (1.6,0,.7), snd='kling', cut='bool')
# 2) olovbardosh g'isht (3..6.3 s)
NB = 20; brick = ring(.42,.497,.003,.097,6,-pi/NB+.008,pi/NB-.008,.006); k = 0
for row in range(5):
    for i in range(NB):
        a = tau*(i+.5*(row % 2))/NB; t = 3.0+3.1*(k/100)**.85; k += 1
        add(brick, BRICK, T((0,0,.46+row*.1)) @ R(a,'Z'), t, rad(a,.8,.9), .75, (1.2,.8,.5), snd='gisht', cut='hide')
# 3) ichki kamera, quvurlar panjarasi (6.5..13 s)
add(ring(.502,.517,.17,1.0,128), STEEL, (0,0,0), 7.2, (0,0,1.7), .9, snd='gup', cut='bool')
TUBES = []
for i in range(-4, 5):
    for j in range(-4, 5):
        if abs(i+j) <= 4: TUBES.append((.11*(i+j/2), .11*j*math.sqrt(3)/2))
TUBES.sort(key=lambda p: (round(math.hypot(*p),3), math.atan2(p[1],p[0])))
def sheet(R0, z, h):
    o_ = bpy.data.objects.new('tmp', cyl(R0,h,128,.004)); S.collection.objects.link(o_)
    bm = bmesh.new()
    for x, y in TUBES: bmesh.ops.create_cone(bm, cap_ends=True, segments=28, radius1=.0405, radius2=.0405, depth=.3, matrix=T((x,y,h/2)))
    me = bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free(); c = bpy.data.objects.new('c', me); S.collection.objects.link(c)
    md = o_.modifiers.new('b','BOOLEAN'); md.object = c; md.operation = 'DIFFERENCE'; md.solver = 'EXACT'
    dg = bpy.context.evaluated_depsgraph_get(); r = bpy.data.meshes.new_from_object(o_.evaluated_get(dg)); r.materials.clear()
    for x in (o_, c): bpy.data.objects.remove(x)
    r.shade_smooth(); r.set_sharp_from_angle(angle=math.radians(35)); return r
add(sheet(.517,0,.03), CAST, (0,0,1.0), 7.9, (0,-.4,1.4), .8, (.5,0,1), snd='gup', cut='bool')
tube = ring(.034,.040,0,.80,28,bevel=.0015); fer = ring(.040,.048,0,.012,28,bevel=.0015)
bm = bmesh.new(); vs = [[bm.verts.new((s*.026*math.cos(z*22), s*.026*math.sin(z*22), z)) for s in (-1,1)] for z in [i*.76/60 for i in range(61)]]
for a, b in zip(vs, vs[1:]): bm.faces.new((a[0],a[1],b[1],b[0]))
me = bpy.data.meshes.new('turb'); bm.to_mesh(me); bm.free(); me.shade_smooth(); turb = me
for i, (x, y) in enumerate(TUBES):
    mid = abs(y) < .01; t = 8.4+i*.045; c = 'bool' if mid else 'hide'; a = math.atan2(y, x)
    add(fer, BRASS, (x,y,1.03), t-.15, rad(a,.5,.6), .5, snd='tik', cut=c)
    add(tube, STEEL, (x,y,1.03), t, (x*.8,y*.8,1.5), .8, snd='truba', cut=c)
add(sheet(.75,0,.03), CAST, (0,0,1.80), 11.9, (0,-.3,1.3), .8, (.4,0,1), snd='gup', cut='bool')
for i, (x, y) in enumerate(TUBES):
    c = 'bool' if abs(y) < .01 else 'hide'
    add(fer, BRASS, (x,y,1.83), 12.2+i*.018, (x,y,.9), .5, snd='tik', cut=c)
    add(turb, COPPER, (x,y,1.06), 13.0+i*.018, (x*.3,y*.3,1.2), .6, (0,0,6), snd='tik', cut='hide' if abs(y)<.01 else c)
# 4) suv ko'ylagi va tortqichlar (14..18 s)
add(ring(.603,.618,.17,1.80,128), CAST, (0,0,0), 14.9, (0,0,-1.9), .9, snd='gup', cut='bool')
stay = merge((cyl(.011,.13,12),T((0,0,-.12))),(cyl(.02,.012,6,.002),T((0,0,0))))
for r_ in range(6):
    for i in range(16):
        a = tau*(i+.5*(r_ % 2))/16; t = 15.2+(r_*16+i)*.017
        M = T(rad(a,.622,.36+r_*.25)) @ R(a,'Z') @ R(pi/2,'Y')
        add(stay, STEEL, M, t, rad(a,.7), .55, (0,0,0), snd='bolt', cut='hide')
        add(WASH, BRASS, T(rad(a,.6195,.36+r_*.25)) @ R(a,'Z') @ R(pi/2,'Y') @ Matrix.Scale(1.0,4), t-.06, rad(a,.5), .5, snd='tik', cut='hide')
# 5) issiqlik izolyatsiyasi (17.3..19)
ins = ring(.636,.682,.004,.376,10,-pi/12+.006,pi/12-.006,.012)
for r_ in range(4):
    for i in range(12):
        a = tau*i/12+r_*.13; add(ins, WOOL, T((0,0,.19+r_*.385)) @ R(a,'Z'), 17.4+(r_*12+i)*.03, rad(a,.8,.1), .6, (0,0,.4), snd='yumshoq', cut='bool')
for z in (.38,.76,1.15,1.54): add(ring(.683,.688,z,z+.03,96,bevel=.001), STEEL, (0,0,0), 19.0+z*.2, (0,0,1.2), .6, snd='kling', cut='bool')
# 6) qizil korpus va parchinlar (19.6..23)
pan = ring(.692,.702,.004,.524,14,-pi/8+.004,pi/8-.004,.003); k = 0
for r_ in range(3):
    for i in range(8):
        a = -pi/2+tau*i/8; t = 19.8+k*.06; k += 1
        add(pan, RED, T((0,0,.185+r_*.53)) @ R(a,'Z'), t, rad(a,1.0,.2), .7, (0,0,.5), snd='gup', cut='bool')
        for s in (-1, 1):
            for j in range(4):
                b = a+s*(pi/8-.035); z = .235+r_*.53+j*.14
                add(RIVET, STEEL, T(rad(b,.702,z)) @ R(b,'Z') @ R(pi/2,'Y'), t+.45+j*.035, rad(b,.5), .4, snd='tik', cut='hide')
# 7) eshik (23..26.5) - old tomon -Y
def fr(x, y, z): return Vector((x, -.70-y, z))
add(box(.40,.10,.40,.014,(0,.03,0)), BLACK, fr(0,.0,.70), 23.4, (0,-1.2,0), .7, snd='gup', cut='hide')
add(box(.33,.05,.33,.02), BRICK, fr(0,.045,.70), 23.8, (.3,-1,.3), .7, (0,1,0), snd='gisht', cut='hide')
add(box(.36,.035,.36,.016), DARK, fr(0,.09,.70), 24.3, (-.6,-.9,0), .8, (0,0,-1.6), snd='gup', cut='hide')
FX = R(pi/2,'X')
add(ring(.075,.105,0,.02,48), BRASS, T(fr(0,.105,.72)) @ FX, 24.7, (0,-.9,.3), .6, (0,0,5), snd='kling', cut='hide')
add(cyl(.078,.008,48), GLOW, T(fr(0,.108,.72)) @ FX, 24.85, (0,-.8,0), .5, snd='tik', cut='hide')
for i in range(8):
    a = tau*i/8; add(BOLT, STEEL, T(fr(.09*math.cos(a),.125,.72+.09*math.sin(a))) @ FX @ Matrix.Scale(.6,4), 24.95+i*.05, (math.cos(a)*.3,-.6,math.sin(a)*.3), .45, (0,0,8), snd='bolt', cut='hide').scale = (.6,.6,.6)
for z in (.58,.82): add(merge((cyl(.018,.07),T((0,0,-.035))),(box(.09,.02,.04,.004),T((.05,0,0)))), BRASS, fr(-.20,.09,z), 25.0, (-.7,-.3,0), .5, snd='kling', cut='hide')
add(merge((cyl(.014,.16),T((0,0,-.08))),(cyl(.01,.05),T((0,0,.05)) @ R(pi/2,'X') @ T((0,0,-.05))),(cyl(.01,.05),T((0,0,-.05)) @ R(pi/2,'X') @ T((0,0,-.05)))), STEEL, fr(.145,.155,.70), 25.2, (.7,-.3,0), .5, (2,0,0), snd='kling', cut='hide')
for x in (-.18,.18):
    for z in (-.18,-.06,.06,.18): add(BOLT, STEEL, T(fr(x,.022,.70+z)) @ FX, 25.3+abs(z)*.6, (x*2,-.7,z), .5, (0,0,8), snd='bolt', cut='hide')
add(box(.30,.07,.16,.012,(0,.02,0)), BLACK, fr(0,0,.33), 25.5, (0,-1,-.3), .6, snd='gup', cut='hide')
add(box(.26,.03,.12,.01), DARK, fr(0,.03,.33), 25.8, (0,-1,0), .6, (1,0,0), snd='kling', cut='hide')
for i in range(5): add(box(.18,.012,.008,.002), STEEL, fr(0,.047,.29+i*.02), 25.9+i*.06, (.4*(-1)**i,-.5,0), .4, snd='tik', cut='hide')
# 8) tutun gumbazi va mo'ri (26.3..29.5)
boltring(32, .725, 1.875, 1.80, 27.2, 28.1)
add(ring(.60,.745,1.83,1.838,96,bevel=.001), COPPER, (0,0,0), 26.5, (0,0,.9), .6, snd='yumshoq', cut='bool')
add(lathe([(.62,1.84),(.75,1.84),(.75,1.875),(.655,1.875),(.62,1.97),(.50,2.06),(.30,2.12),(.165,2.14),(.165,2.20),(.15,2.20),(.15,2.125),(.29,2.105),(.49,2.045),(.605,1.96),(.62,1.88)],bevel=.003), RED, (0,0,0), 27.0, (0,0,1.4), .8, (0,0,1.5), snd='gup', cut='bool')
boltring(32, .725, .173, .12, 16.9, 17.6)
for i in range(3):
    z = 2.20+i*.27
    add(lathe([(.15,z),(.20,z),(.20,z+.015),(.165,z+.015),(.165,z+.255),(.20,z+.255),(.20,z+.268),(.15,z+.268)]), BLACK, (0,0,0), 28.0+i*.35, (0,0,1.4), .7, (0,0,2), snd='kling', cut='bool')
    for j in range(8): add(NUT, STEEL, rad(tau*j/8,.183,z+.015), 28.3+i*.35+j*.02, rad(tau*j/8,.4,.3), .4, (0,0,7), snd='bolt', cut='hide')
# 9) quvurlar, nasos, armatura (29..32.5) - yon tomonlar +X (issiq) / -X (qaytish)
fl = ring(.045,.095,0,.02,48,bevel=.003)
def flange(p, ax, t, m=CAST):
    M = T(p) @ (R(pi/2,'Y') if ax == 'x' else Matrix.Identity(4))
    add(fl, m, M, t, Vector((.8 if p[0]>0 else -.8,-.2,.2)), .6, snd='kling')
    for j in range(6):
        q = M @ Vector((.072*math.cos(tau*j/6), .072*math.sin(tau*j/6), .02))
        add(BOLT, STEEL, T(q) @ M.to_3x3().to_4x4(), t+.2+j*.03, Vector((.5 if p[0]>0 else -.5,0,.3)), .4, (3,0,0), snd='bolt')
wheel = merge((lathe([(.065+.009*math.cos(tau*i/10),.009*math.sin(tau*i/10)) for i in range(10)],40),T((0,0,.06))),(cyl(.008,.07),T((0,0,0))),*[(box(.13,.012,.008,.002),T((0,0,.06)) @ R(i*pi/3,'Z')) for i in range(3)])
body = merge((lathe([(0,-.07),(.045,-.07),(.075,-.02),(.075,.02),(.045,.07),(0,.07)],40),Matrix.Identity(4)),(cyl(.032,.10),T((0,0,.05)) @ Matrix.Identity(4)))
def valve(p, face, t):
    add(body, BRASS, p, t, Vector((p[0]*1.2,-.5,0)), .6, snd='kling')
    M = T(p) @ R(face,'Z') @ R(pi/2,'Y') @ T((0,0,.07)); add(wheel, RED, M, t+.3, M.to_3x3() @ Vector((0,0,.7)), .6, (6,0,0), snd='kling')
add(sweep([(.68,0,1.62),(.80,0,1.62)],.048), CAST, (0,0,0), 29.1, (.9,0,0), .6, snd='truba', cut='')
flange(Vector((.80,0,1.62)),'x',29.3); flange(Vector((.822,0,1.62)),'x',29.4)
add(sweep(elbow((.84,0,1.62),(1.0,0,1.20),(1.0,0,1.62)),.046), RED, (0,0,0), 29.6, (1,0,.3), .7, snd='truba')
valve(Vector((1.0,0,1.13)),-pi/2,29.9)
add(sweep(elbow((1.0,0,1.07),(1.35,0,.55),(1.0,0,.55)),.046), RED, (0,0,0), 30.2, (.9,0,-.4), .7, snd='truba')
flange(Vector((1.35,0,.55)),'x',30.4)
BLUE = mat('blue',(.015,.08,.36),.1,.28,coat=.7)
add(sweep([(-.68,0,.42),(-.80,0,.42)],.048), CAST, (0,0,0), 29.2, (-.9,0,0), .6, snd='truba')
flange(Vector((-.822,0,.42)),'x',29.4); flange(Vector((-.844,0,.42)),'x',29.5)
add(sweep(elbow((-.84,0,.42),(-1.0,0,.72),(-1.0,0,.42)),.046), BLUE, (0,0,0), 29.7, (-1,0,-.3), .7, snd='truba')
# nasos
add(merge((cyl(.10,.10,48),T((0,.05,0)) @ R(pi/2,'X')),(cyl(.055,.24),T((0,0,-.12)))), DARK, (-1.0,0,.84), 30.1, (-1,-.4,0), .7, snd='gup')
add(cyl(.075,.20,40), BLUE, T((-1.0,-.05,.84)) @ R(pi/2,'X'), 30.4, (0,-1,0), .6, (0,3,0), snd='gup')
for i in range(8): add(ring(.074,.092,0,.007,40,bevel=.001), BLUE, T((-1.0,-.075-i*.021,.84)) @ R(pi/2,'X'), 30.5+i*.05, (0,-.9,0), .5, snd='tik')
add(cyl(.05,.012,32), BRASS, T((-1.0,-.25,.84)) @ R(pi/2,'X'), 31.0, (0,-.7,0), .5, snd='kling')
valve(Vector((-1.0,0,1.03)),-pi/2,30.6)
add(sweep(elbow((-1.0,0,1.09),(-1.35,0,1.40),(-1.0,0,1.40)),.046), BLUE, (0,0,0), 30.8, (-.8,0,.5), .7, snd='truba')
flange(Vector((-1.37,0,1.40)),'x',31.0)
# manometr, termometr, saqlagich klapan, boshqaruv qutisi
def gauge(x, z, t):
    add(lathe([(0,0),(.07,0),(.075,.01),(.075,.035),(.066,.04),(.066,.03),(0,.03)],48), BRASS, T(fr(x,-.02,z)) @ FX, t, (x,-.8,.2), .6, (0,0,4), snd='kling')
    add(cyl(.064,.002,48,0), WHITE, T(fr(x,.011,z)) @ FX, t+.1, (x,-.7,0), .5, snd='tik')
    for j in range(9):
        a = pi*1.25-j*pi*1.5/8; add(box(.012,.003,.001,0), BLACK, T(fr(x+.05*math.cos(a),.014,z+.05*math.sin(a))) @ FX @ R(a,'Z'), t+.2+j*.02, (0,-.4,0), .3, snd='tik')
    n_ = add(box(.05,.005,.002,0,(.02,0,0)), RED, T(fr(x,.016,z)) @ FX @ R(2.6,'Z'), t+.4, (0,-.5,0), .4, snd='tik'); return n_
NEEDLES = [gauge(-.22,1.50,31.0), gauge(.22,1.50,31.2)]
add(box(.26,.06,.17,.012,(0,.01,0)), DARK, fr(0,.02,1.50), 31.4, (0,-1,.2), .6, snd='gup')
add(box(.12,.006,.06,.003), mat('lcd',(.01,.02,.02),0,.1,emit=(.1,.9,.5),es=.8), fr(-.045,.043,1.515), 31.7, (0,-.5,0), .4, snd='tik')
for i in range(3): add(cyl(.013,.012,20,.002), [RED,BRASS,STEEL][i], T(fr(.05+i*.03,.04,1.515)) @ FX, 31.8+i*.07, (0,-.5,0), .4, snd='tik')
for i in range(6): add(ring(.018,.032,0,.01,24,bevel=.001), BRASS, (.45*math.cos(-1.9),.45*math.sin(-1.9),2.10+i*.013), 31.4+i*.05, (0,0,.8), .4, snd='tik')
add(merge((cyl(.018,.16),T((0,0,0))),(cyl(.03,.05,6),T((0,0,.02)))), BRASS, (.45*math.cos(-1.9),.45*math.sin(-1.9),2.06), 31.3, (0,0,.9), .5, (0,0,6), snd='kling')
add(box(.44,.012,.075,.004), BRASS, fr(0,.012,1.28), 32.0, (0,-1,0), .5, snd='kling')
N = len(PARTS); print('DETALLAR:', N)

# ---------- kesim (33..38.2) ----------
C0, C1, C2, C3 = 33.0, 33.9, 37.6, 38.3
cu = bpy.data.objects.new('cutter', box(3,2,4,0)); cu.data.materials.append(CUT); S.collection.objects.link(cu)
cu.hide_render = True; cu.display_type = 'WIRE'
def cy(t):  # kesuvchi tekislikning y koordinatasi
    s = lambda x: x*x*(3-2*x)
    if t <= C0 or t >= C3: return -1.0
    if t < C1: return -1+s((t-C0)/(C1-C0))
    if t > C2: return -s((t-C2)/(C3-C2))
    return 0.
for f in range(int(C0*FPS)-1, int(C3*FPS)+2): cu.location = (0, cy(f/FPS)-1+.0005, 1.5); cu.keyframe_insert('location', frame=f)
for o in PARTS:
    if o['cut'] == 'bool':
        md = o.modifiers.new('kesim','BOOLEAN'); md.object = cu; md.operation = 'DIFFERENCE'; md.solver = 'EXACT'; md.material_mode = 'TRANSFER'
        for f, v in ((0,False),(int(C0*FPS)-1,False),(int(C0*FPS),True),(int(C3*FPS)+1,True),(int(C3*FPS)+2,False)):
            md.show_render = v; md.keyframe_insert('show_render', frame=f); md.show_viewport = v; md.keyframe_insert('show_viewport', frame=f)
        for fc in [] : pass
    elif o['cut'] == 'hide' or abs(o.matrix_basis.translation.x) < .77:
        L_ = o.matrix_basis.translation
        c = sum((Vector(v) for v in o.bound_box), Vector())/8; y = (o.matrix_basis @ c).y
        if y < -.02 or (o.data == turb and abs(y) < .02):
            on = next(f for f in range(int(C0*FPS), int(C1*FPS)+2) if cy(f/FPS) >= min(y,-.002)-.001)
            of = next(f for f in range(int(C2*FPS), int(C3*FPS)+3) if cy(f/FPS) < y)
            vis(o, [(on, False), (of, True)])
def only(o, a, b): vis(o, [(0, False), (int(a*FPS), True), (int(b*FPS), False)])
def extra(me, m, home=(0,0,0)): return add(me, m, home, 0, (0,0,0), count=False)
# suv kesimi: y=0 dagi tekis bo'laklar
CW0, CW1 = C1-.12, C2+.12
def quad(x0, x1, z0, z1, m, y=.003):
    o = extra(box(x1-x0,.002,z1-z0,0,((x0+x1)/2,y,(z0+z1)/2)), m); only(o, CW0, CW1)
quad(-.603,-.517,.18,1.8,WATER); quad(.517,.603,.18,1.8,WATER)
xs = sorted(x for x, y in TUBES if abs(y) < .01); e = [-.517]+[v for x in xs for v in (x-.040, x+.040)]+[.517]
for a, b in zip(e[::2], e[1::2]): quad(a, b, 1.03, 1.80, WATER)
for x in xs: quad(x-.034, x+.034, .99, 1.84, GAS, .012)
# ko'mir va olov
for i in range(110):
    r, a = .37*math.sqrt(random.random()), random.random()*tau; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=random.uniform(.025,.045))
    for v in bm.verts: v.co *= random.uniform(.8,1.15)
    o = extra(finish(bm,'coal',sharp=20), COAL, rad(a,r,.475+.03*random.random()))
    vis(o, [(0,False),(int(32.6*FPS),True)])
    if o.location.y < -.02: vis(o, [(int((C1-.4)*FPS),False),(int((C3-.3)*FPS),True)])
for i in range(26):
    r, a = .30*math.sqrt(random.random()), random.random()*pi; h = random.uniform(.22,.46)*(1.15-r)
    fm = lathe([(0.0001,0),(.045,.05),(.058,.15),(.045,.38),(.02,.75),(.0001,1)],20); o = extra(fm, FLAME, rad(a,r,.47)); o.location.y = max(o.location.y,.05)
    only(o, CW0-.3, CW1+.3); ph = random.random()*9
    for f in range(int((CW0-.4)*FPS), int((CW1+.4)*FPS), 3):
        t = f/FPS; o.scale = (1+.2*math.sin(t*13+ph), 1+.2*math.sin(t*11+ph*2), h*(1+.28*math.sin(t*9+ph*3)+.12*math.sin(t*23+ph))); o.keyframe_insert('scale', frame=f)
        o.rotation_euler = (.12*math.sin(t*8+ph), .16*math.sin(t*7+ph*2), t); o.keyframe_insert('rotation_euler', frame=f)
def ek(m, ks):
    i = m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    for t, v in ks: i.default_value = v; i.keyframe_insert('default_value', frame=t*FPS)
ek(COAL, [(32.6,0),(33.8,1.1),(T_END,1.1)]); ek(GLOW, [(32.4,0),(33.4,2),(C3,2.5),(39.2,4),(40.2,3),(T_END,4)])
def light(kind, loc, ks, size=1, col=(1,1,1), target=None):
    d = bpy.data.lights.new('l', kind); d.color = col
    if kind == 'AREA': d.shape = 'RECTANGLE'; d.size, d.size_y = size
    else: d.shadow_soft_size = size
    o = bpy.data.objects.new('l', d); S.collection.objects.link(o); o.location = loc; o.visible_camera = False
    if target is not None: o.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    for t, v in ks: d.energy = v; d.keyframe_insert('energy', frame=t*FPS)
    return o
light('POINT', (0,.05,.72), [(32.6,0),(33.8,26),(T_END,26)], .15, (1,.38,.10))
light('POINT', (0,-1.15,.72), [(32.4,0),(33.0,0),(C3,0),(39.2,9),(T_END,9)], .1, (1,.35,.08))
for nd, b in zip(NEEDLES, (.9,.3)):
    for i in range(61):
        x = i/60; v = 2.6+(b-2.6)*x*x*(3-2*x)+.05*math.sin(x*60)*x*(1-x)*4
        nd.rotation_euler = (FX @ R(v,'Z')).to_euler(); nd.keyframe_insert('rotation_euler', frame=int(38.8*FPS)+i)
# ---------- yorug'lik: katta softbokslar, qora fon ----------
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = (.006,.0075,.009,1); w.node_tree.nodes['Background'].inputs[1].default_value = 1
C = (0,0,1.1)
light('AREA', (-2.6,-2.6,3.6), [(0,190)], (1.6,2.6), (1,.98,.95), C)
light('AREA', (3.4,-1.2,1.8), [(0,95)], (.7,3.6), (.90,.95,1), C)
light('AREA', (.6,3.4,3.2), [(0,170)], (3.2,.9), (.88,.94,1), C)
light('AREA', (-3.4,1.6,1.2), [(0,80)], (.5,3.4), (1,.95,.9), C)
light('AREA', (0,-.4,5.2), [(0,130)], (2.2,2.2), (1,1,1), C)
light('AREA', (0,-4.5,.4), [(0,30)], (3,1.2), (1,1,1), C)

# ---------- kamera: bitta uzluksiz kadr ----------
#   t, nishon(x,y,z), azimut°, balandlik°, masofa
K = [(0,(0,-.02,.36),-78,38,1.55),(1.2,(0,-.02,.38),-84,40,1.75),(2.7,(0,0,.42),-92,46,2.05),(3.3,(0,0,.60),-70,34,3.0),(6.1,(0,0,.72),-20,30,3.2),
 (7.2,(0,0,.95),20,20,4.1),(8.0,(0,0,1.15),40,32,3.4),(9.6,(0,0,1.5),72,36,3.5),(11.4,(0,0,1.45),112,30,3.7),(12.3,(0,0,1.80),130,46,2.0),(14.0,(0,0,1.80),158,42,2.2),
 (14.7,(0,0,1.0),190,14,4.9),(15.5,(0,0,1.0),205,10,3.9),(16.9,(0,0,.75),232,12,3.0),(17.6,(0,0,.80),246,16,3.6),(19.0,(0,0,1.0),262,14,4.6),
 (19.9,(0,0,1.0),285,10,4.5),(22.4,(0,0,1.0),335,12,3.8),(23.2,(0,-.4,.75),244,9,2.7),(25.0,(0,-.6,.70),256,7,1.9),(26.0,(0,-.5,.60),286,10,2.2),
 (26.9,(0,0,1.65),310,20,4.0),(28.0,(0,0,2.0),330,27,2.7),(29.0,(0,0,1.6),310,8,5.6),(29.6,(.2,0,1.2),300,8,5.4),(30.6,(-.2,0,1.0),246,9,4.8),(31.3,(0,-.3,1.35),264,6,2.8),(32.3,(0,-.3,1.35),272,5,2.7),
 (33.1,(0,0,1.32),270,5,6.0),(34.0,(0,0,1.25),270,3,5.4),(35.4,(0,0,.98),270,4,3.3),(37.5,(0,0,1.10),270,5,3.9),(38.4,(0,0,1.32),274,6,6.9),(41.4,(0,0,1.36),430,12,6.7),(T_END,(0,0,1.36),630,5,7.3)]
cu_az = {0:0}; KK = []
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
c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 5; c.diffuse_bounces = 1; c.glossy_bounces = 4; c.transparent_max_bounces = 10
c.sample_clamp_indirect = 3; c.caustics_reflective = c.caustics_refractive = False; r.use_persistent_data = True
r.use_motion_blur = True; r.motion_blur_shutter = .45; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, PCT
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = -.15
r.image_settings.file_format = 'PNG'
os.makedirs(OUT, exist_ok=True); json.dump({'n': N, 'tovush': sorted(SND), 'T': T_END}, open(OUT+'/voqealar.json', 'w'))
import time
for f in range(F0, F1+1, STEP):
    p = f'{OUT}/{f:05d}.png'
    if os.path.exists(p): continue
    a = time.time(); S.frame_set(f); r.filepath = p; bpy.ops.render.render(write_still=True); print('KADR', f, round(time.time()-a, 1), flush=True)
