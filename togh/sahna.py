# Tog' manzarasi: to'liq protsedural Blender (bpy) sahnasi.
# python sahna.py solid|render BOSH OXIRI QADAM PAPKA [samples] [scale%]
import bpy, sys, math, numpy as np
from numba import njit, prange
from mathutils import Euler, Matrix, Vector

MODE, F0, F1, STEP, OUT = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
SPP = int(sys.argv[6]) if len(sys.argv) > 6 else 32
SCALE = int(sys.argv[7]) if len(sys.argv) > 7 else 100
SOLID = MODE == 'solid'
W, H, F, HOR = 1280, 580, 1244.0, 380.0      # piksel -> dunyo: kamera (0,0,0), +Y ga qaraydi
rng = np.random.default_rng(7)
def P(u, v, y): return (u-640)/F*y, y, (HOR-v)/F*y

# ---------- shovqin ----------
@njit(cache=True)
def _h(i, j, k, s):
    n = (i*374761393 + j*668265263 + k*2147483647 + s*1274126177) & 0xffffffff
    n = ((n ^ (n >> 13))*1274126177) & 0xffffffff
    return ((n ^ (n >> 16)) & 0xffffff)/0xffffff*2-1
@njit(cache=True, parallel=True)
def _vn(x, y, z, s):
    o = np.empty(x.size)
    for q in prange(x.size):
        a, b, c = math.floor(x[q]), math.floor(y[q]), math.floor(z[q])
        fx, fy, fz = x[q]-a, y[q]-b, z[q]-c
        fx = fx*fx*fx*(fx*(fx*6-15)+10); fy = fy*fy*fy*(fy*(fy*6-15)+10); fz = fz*fz*fz*(fz*(fz*6-15)+10)
        r = 0.0
        for i in range(2):
            for j in range(2):
                for k in range(2):
                    r += (fx if i else 1-fx)*(fy if j else 1-fy)*(fz if k else 1-fz)*_h(int(a)+i, int(b)+j, int(c)+k, s)
        o[q] = r
    return o
def fbm(x, y, z=0., f=1., oc=5, s=0, ridged=False, gain=.5):
    x, y, z = np.broadcast_arrays(np.asarray(x, float), y, z); sh = x.shape
    x, y, z = x.ravel()*f, y.ravel()*f, z.ravel()*f
    o = np.zeros(x.size); a = 1.; t = 0
    for i in range(oc):
        n = _vn(x, y, z, s+i*17); n = (1-np.abs(n)*2.2) if ridged else n
        o += a*n; t += a; a *= gain
        x, y, z = x*1.62+y*1.2+3.1, y*1.62-x*1.2+7.7, z*2.02+1.3
    return (o/t).reshape(sh)
def sst(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)

# ---------- Blender yordamchilari ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def mesh(name, v, f, mat, smooth=True, attrs=None, matidx=None):
    v = np.asarray(v, np.float32); f = np.asarray(f, np.int32); k = f.shape[1]
    m = bpy.data.meshes.new(name)
    m.vertices.add(len(v)); m.vertices.foreach_set('co', v.ravel())
    m.loops.add(f.size); m.loops.foreach_set('vertex_index', f.ravel())
    m.polygons.add(len(f)); m.polygons.foreach_set('loop_start', np.arange(0, f.size, k, dtype=np.int32))
    for a in (mat if isinstance(mat, list) else [mat]): m.materials.append(a)
    if matidx is not None: m.polygons.foreach_set('material_index', np.asarray(matidx, np.int32))
    m.update(calc_edges=True); m.polygons.foreach_set('use_smooth', np.full(len(f), smooth))
    for n, d in (attrs or {}).items(): m.attributes.new(n, 'FLOAT', 'POINT').data.foreach_set('value', np.asarray(d, np.float32).ravel())
    return m
def obj(m, loc=(0, 0, 0), rot=(0, 0, 0), s=1.):
    o = bpy.data.objects.new(m.name, m); o.location = loc; o.rotation_euler = rot
    o.scale = (s, s, s) if np.isscalar(s) else s; sc.collection.objects.link(o); return o
def grid(name, X, Y, Z, mat, attrs=None):
    r, c = X.shape; i = np.arange(r*c).reshape(r, c)
    f = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4)
    return obj(mesh(name, np.stack([X, Y, Z], -1).reshape(-1, 3), f, mat, True, attrs))

class N:   # node yozish uchun qisqa o'ram
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear()
        s.out = s.t.nodes.new('ShaderNodeOutputMaterial')
    def n(s, typ, ins=None, **kw):
        q = s.t.nodes.new('ShaderNode'+typ)
        for k, v in kw.items(): setattr(q, k, v)
        for k, v in (ins or {}).items():
            if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, q.inputs[k])
            else: q.inputs[k].default_value = v
        return q
    def pos(s): return s.n('NewGeometry').outputs['Position']
    def noise(s, scale, det=6, dist=0., vec=None, rough=.55):
        return s.n('TexNoise', {'Vector': vec or s.pos(), 'Scale': scale, 'Detail': det, 'Distortion': dist, 'Roughness': rough}).outputs[0]
    def ma(s, op, a, b=0., c=0., clamp=False): return s.n('Math', {0: a, 1: b, 2: c}, operation=op, use_clamp=clamp).outputs[0]
    def ss(s, x, a, b): return s.n('MapRange', {'Value': x, 'From Min': a, 'From Max': b}, interpolation_type='SMOOTHSTEP').outputs[0]
    def mix(s, f, a, b):
        q = s.n('Mix', data_type='RGBA'); I = [i for i in q.inputs if i.type == 'RGBA']
        for k, v in ((q.inputs[0], f), (I[0], a), (I[1], b)):
            if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, k)
            else: k.default_value = v if np.isscalar(v) else (*v, 1)
        return [o for o in q.outputs if o.type == 'RGBA'][0]
    def attr(s, n): return s.n('Attribute', attribute_name=n).outputs['Fac']
    def rnd(s): return s.n('ObjectInfo').outputs['Random']
    def bump(s, h, st, d): return s.n('Bump', {'Height': h, 'Strength': st, 'Distance': d}).outputs[0]
    def done(s, col, rough=.85, nor=None, trans=0., spec=.3):
        ins = {'Base Color': col if isinstance(col, bpy.types.NodeSocket) else (*col, 1), 'Roughness': rough, 'Specular IOR Level': spec}
        if nor: ins['Normal'] = nor
        sh = s.n('BsdfPrincipled', ins).outputs[0]
        if trans:
            t = s.n('BsdfTranslucent', {'Color': ins['Base Color']}).outputs[0]
            sh = s.n('MixShader', {0: trans, 1: sh, 2: t}).outputs[0]
        s.t.links.new(sh, s.out.inputs[0]); return s.m
def solidmat(name, c, amb=.5):
    # Blender "Solid" ko'rinishidagi studio yorug'ligi
    s = N(name); g = s.n('NewGeometry').outputs['Normal']
    d = lambda v: s.n('VectorMath', {0: g, 1: Vector(v).normalized()}, operation='DOT_PRODUCT').outputs['Value']
    a = s.ma('MAXIMUM', d((-.5, -.55, .65)), 0); b = s.ma('MAXIMUM', d((.75, -.6, .1)), 0)
    k = s.ma('ADD', s.ma('MULTIPLY_ADD', a, .62, amb*.36), s.ma('MULTIPLY', b, .2))
    col = s.n('VectorMath', {0: c, 'Scale': k}, operation='SCALE').outputs[0]
    s.t.links.new(s.n('Emission', {'Color': col}).outputs[0], s.out.inputs[0]); return s.m

# ---------- materiallar ----------
def M_rock_mtn():
    s = N('mtn'); p = s.pos()
    big = s.noise(.006, 8, .6); fine = s.noise(.05, 10, .3, rough=.68)
    mp = s.n('Mapping', {'Vector': p, 'Scale': (.004, .004, .042), 'Rotation': (0, .09, 0)}).outputs[0]
    strata = s.noise(1., 9, .8, mp, .7)
    streak = s.noise(1., 8, .5, s.n('Mapping', {'Vector': p, 'Scale': (.022, .022, .010)}).outputs[0], .65)
    c = s.mix(s.ss(fine, .35, .68), (.10, .10, .11), (.27, .25, .24))
    c = s.mix(s.ma('MULTIPLY', s.ss(strata, .45, .62), .55), c, (.05, .052, .062))
    c = s.mix(s.ma('MULTIPLY', s.ss(streak, .5, .68), .5), c, (.36, .33, .31))
    c = s.mix(s.ma('MULTIPLY', s.ss(big, .45, .6), .4), c, (.13, .12, .115))
    veg = s.ss(s.ma('ADD', s.attr('veg'), s.ma('MULTIPLY', s.ma('SUBTRACT', fine, .5), .8)), .45, .6)
    c = s.mix(veg, c, (.055, .075, .02))
    snow = s.ss(s.ma('ADD', s.attr('snow'), s.ma('MULTIPLY', s.ma('SUBTRACT', s.noise(.03, 7), .5), .9)), .47, .55)
    c = s.mix(snow, c, (.8, .85, .93))
    h = s.ma('ADD', s.ma('MULTIPLY', fine, 1.), s.ma('ADD', s.ma('MULTIPLY', strata, .7), s.ma('MULTIPLY', streak, .8)))
    h = s.ma('MULTIPLY', h, s.ma('SUBTRACT', 1., s.ma('MULTIPLY', snow, .8)))
    return s.done(c, .85, s.bump(h, .8, 14.))
def M_mid():
    s = N('mid'); a = s.noise(.03, 8); b = s.noise(.25, 8)
    c = s.mix(s.ss(a, .4, .6), (.05, .07, .018), (.13, .115, .045))
    c = s.mix(s.ma('MULTIPLY', s.ss(b, .4, .7), .5), c, (.03, .045, .012))
    r = s.ss(s.ma('ADD', s.attr('rock'), s.ma('MULTIPLY', s.ma('SUBTRACT', a, .5), 1.4)), .45, .55)
    c = s.mix(r, c, s.mix(s.ss(b, .35, .65), (.10, .10, .10), (.22, .21, .20)))
    return s.done(c, .9, s.bump(s.ma('ADD', a, b), .8, 1.2))
def M_lake():
    s = N('lake'); p = s.pos()
    n = s.noise(1., 7, 1., s.n('Mapping', {'Vector': p, 'Scale': (.02, .055, 1)}).outputs[0])
    r = s.noise(1., 5, .3, s.n('Mapping', {'Vector': p, 'Scale': (.25, .9, 1)}).outputs[0])
    c = s.mix(s.ss(n, .25, .75), (.12, .09, .045), (.24, .17, .08))
    c = s.mix(s.ma('MULTIPLY', s.ss(r, .5, .7), .35), c, (.05, .045, .035))
    return s.done(c, .33, s.bump(r, .5, .5), spec=.5)
def M_ground():
    s = N('ground'); a = s.noise(.7, 8); b = s.noise(6, 8)
    c = s.mix(s.ss(a, .42, .6), (.035, .045, .012), (.11, .075, .04))
    return s.done(s.mix(s.ma('MULTIPLY', s.ss(b, .45, .65), .6), c, (.15, .12, .07)), .95, s.bump(b, .8, .06))
def M_stone():
    s = N('stone'); a = s.noise(1.3, 10, .5, rough=.62); b = s.noise(9, 10, .2, rough=.7)
    c = s.mix(s.ss(a, .36, .64), (.075, .07, .064), (.20, .175, .145))
    c = s.mix(s.ma('MULTIPLY', s.ss(b, .52, .66), .75), c, (.06, .058, .055))
    c = s.mix(s.ma('MULTIPLY', s.ss(s.noise(2.4, 8), .56, .66), .5), c, (.10, .115, .05))
    return s.done(c, .85, s.bump(s.ma('ADD', a, s.ma('MULTIPLY', b, .5)), .9, .14))
def M_foliage(name, a, b, trans=.3, odd=None, rough=.55):
    s = N(name); c = s.mix(s.rnd(), a, b)
    if odd: c = s.mix(s.ss(s.ma('FRACT', s.ma('MULTIPLY', s.rnd(), 7.31)), .88, .97), c, odd)
    return s.done(c, rough, None, trans)
if SOLID:
    wh = (.56, .56, .56)
    mtn = mid = ground = solidmat('w', wh); lake = solidmat('wl', (.42, .42, .42)); stone = solidmat('st', (.66, .66, .66))
    pine = solidmat('pine', (.085, .14, .035), .75); leafm = solidmat('leaf', (.035, .065, .016), .65); bushm = solidmat('bush', (.018, .028, .012), .8)
    grassm = solidmat('grass', (.30, .38, .06), .8); dry = solidmat('dry', (.48, .44, .2), .8)
    litter = solidmat('lit', (.42, .06, .02), .8); bark = solidmat('bark', (.10, .055, .045), .7); twig = solidmat('twig', (.03, .02, .02), .8)
else:
    mtn, mid, lake, ground, stone = M_rock_mtn(), M_mid(), M_lake(), M_ground(), M_stone()
    pine = M_foliage('pine', (.05, .10, .022), (.16, .20, .04), .35, (.34, .19, .03))
    leafm = M_foliage('leaf', (.07, .13, .025), (.13, .20, .045), .4, rough=.35); bushm = M_foliage('bush', (.05, .085, .03), (.08, .12, .04), .3)
    grassm = M_foliage('grass', (.09, .14, .025), (.22, .25, .07), .45); dry = M_foliage('dry', (.30, .24, .11), (.22, .20, .08), .4)
    litter = M_foliage('lit', (.30, .13, .09), (.42, .24, .19), .2); bark = N('bark').done((.045, .035, .03)); twig = N('twig').done((.06, .042, .032))

# ---------- tog'lar ----------
def mountain(name, kn, D, vbot, seed, uvr, uc, amp, ss=2., jag=9.):
    # sirt ekran fazosida quriladi: siluet aniq, relyef = chuqurlik xaritasi
    kn = np.array(kn, float); u = np.linspace(*uvr, int((uvr[1]-uvr[0])*ss)); sil = np.interp(u, kn[:, 0], kn[:, 1])+jag*fbm(u, 0*u, 0, .045, 5, seed+50, True)-jag*.45
    nv = int((vbot-sil.min())*ss); q = np.linspace(0, 1, nv)[:, None]; V = sil+(vbot-sil)*q; U = np.broadcast_to(u, V.shape); d = V-sil; m = D/F
    fan = (U-uc)/(1+(V-60)/300*.75)                                                         # qobirg'alar cho'qqidan yoyiladi
    w1, w2 = fbm(U, V, 0, .012, 4, seed)*34, fbm(U, V, 0, .012, 4, seed+1)*34
    a, b = fan+w1, V*.30+w2*.6
    R = 1.0*fbm(a, b, 0, .0105, 3, seed+2, True, .5)+.42*fbm(a, b*1.5, 0, .034, 4, seed+3, True, .52)+.09*fbm(U+w1, V*.8+w2, 0, .10, 4, seed+4, True, .55)
    env = .25+.75*sst(0, 50, d); Y = D-d*m*1.35-(R-.6)*amp*env
    st = fbm(U*.22+w1*.3, V+U*.07, 0, .16, 4, seed+6); Y += st*amp*.028*env                          # qatlamlar (tokchalar)
    X, Z = (U-640)/F*Y, (HOR-V)/F*Y
    dv = np.gradient(Y, axis=0)/np.maximum(np.gradient(V, axis=0), .05)/m; hi = 1-(V-kn[:, 1].min())/(vbot-kn[:, 1].min())
    snow = .20+.42*sst(.35, 1., hi)+.05*np.clip(dv, -3, 3)+1.05*fbm(U+w1*.4, V*.8, 0, .030, 4, seed+21)+.25*fbm(U, V, 0, .009, 2, seed+22)-.45*sst(.30, .05, hi)
    veg = 1.0*sst(.22, .0, hi)+.5*fbm(U, V, 0, .03, 4, 5)-.1
    return grid(name, X, Y, Z, mtn, {'snow': snow, 'veg': veg})
main = [(200,345),(290,282),(312,262),(330,246),(360,212),(400,172),(430,135),(460,100),(490,84),(515,72),(535,62),(545,54),(552,46),(560,56),(575,66),(600,88),(620,118),(640,135),
 (655,130),(680,122),(700,112),(712,102),(720,97),(730,110),(745,116),(762,104),(775,100),(800,112),(822,115),(832,99),(838,95),(848,115),(870,124),(900,157),(920,179),
 (940,199),(960,213),(980,233),(1000,244),(1040,264),(1080,288),(1120,312),(1200,350)]
mountain('main', main, 3000, 365, 11, (285, 1150), 650, 330)
left = [(-160,330),(-60,300),(0,318),(30,275),(62,262),(85,262),(110,238),(130,226),(150,236),(172,221),(186,226),(205,250),(230,246),(262,242),(285,250),(320,252),(350,262),(420,300),(520,350)]
mountain('left', left, 4600, 350, 23, (-160, 420), 160, 330, jag=12)
right = [(960,350),(1040,290),(1070,266),(1100,262),(1125,256),(1148,246),(1170,258),(1195,248),(1212,234),(1224,230),(1240,244),(1262,258),(1290,266),(1340,250),(1420,300)]
mountain('right', right, 4600, 350, 37, (990, 1420), 1220, 330, jag=12)

# ---------- o'rta plan: tepaliklar, ko'l, o'rmon ----------
def zmid(x, y):
    u = x/y*F+640
    z = -19+np.zeros_like(x)
    z += 60*np.exp(-((x+215)/135)**2-((y-790)/170)**2)                              # chap tepalik
    z += 44*np.exp(-((x+80)/130)**2-((y-900)/170)**2)
    z += 13*sst(-25, -120, x)*sst(190, 330, y)*sst(900, 500, y)                         # chap o'rmon yelkasi
    z += 24*sst(-4, 160, x)*sst(75, 340, y)*sst(900, 480, y)                            # o'ng tepalik
    z += (58+34*fbm(x, y, 0, .003, 4, 47))*sst(560, 2300, y)
    return z+fbm(x, y, 0, .012, 5, 41)*13*sst(-16, 5, z)+.6*fbm(x, y, 0, .06, 4, 43)
yy = np.geomspace(60, 2500, 620); uu = np.linspace(-120, 1400, 760); Um, Ym = np.meshgrid(uu, yy); Xm = (Um-640)/F*Ym
Zm = zmid(Xm, Ym)
rk = .9*fbm(Xm, Ym, 0, .014, 5, 88)+np.exp(-((Um-300)/85)**2-((Ym-650)/75)**2)*1.25
grid('mid', Xm, Ym, Zm, mid, {'rock': rk})
obj(mesh('lake', [(-900, 40, -15.2), (900, 40, -15.2), (900, 1500, -15.2), (-900, 1500, -15.2)], [(0, 1, 2, 3)], lake))

def leafquads(p, d, up, L, Wd):
    # p asos, d yo'nalish, up normal tomoni -> har biri 2 ta quad (o'rtasi kengroq barg)
    sd = np.cross(d, up); sd /= np.linalg.norm(sd, axis=1, keepdims=True)+1e-9
    L = np.asarray(L).reshape(-1, 1); Wd = np.asarray(Wd).reshape(-1, 1); n = np.cross(sd, d)
    a = p; m = p+d*L*.5; e = p+d*L-n*L*.12
    v = np.stack([a, m-sd*Wd, e, m+sd*Wd], 1).reshape(-1, 3); return v, np.arange(len(v)).reshape(-1, 4)
def join(parts):
    V, Fc, I, o = [], [], [], 0
    for v, f, i in parts: V.append(v); Fc.append(f+o); I.append(np.full(len(f), i)); o += len(v)
    return np.concatenate(V), np.concatenate(Fc), np.concatenate(I)
def tube(pts, r, k=6):
    pts = np.asarray(pts, float); n = len(pts); r = np.broadcast_to(r, n); d = np.gradient(pts, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True)+1e-9
    ref = np.array([0, 0, 1.]) if abs(d[:, 2].mean()) < .8 else np.array([1., 0, 0]); a = np.cross(d, ref); a /= np.linalg.norm(a, axis=1, keepdims=True); b = np.cross(d, a)
    t = np.arange(k)*2*np.pi/k; v = pts[:, None]+(a[:, None]*np.cos(t)[None, :, None]+b[:, None]*np.sin(t)[None, :, None])*r[:, None, None]
    i = np.arange(n*k).reshape(n, k); j = np.roll(i, -1, 1); return v.reshape(-1, 3), np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4)
def unit(a): return a/(np.linalg.norm(a, axis=-1, keepdims=True)+1e-9)

def conifer(seed):     # balandligi 1
    g = np.random.default_rng(seed); parts = [(*tube([(0, 0, 0), (0, 0, .5), (0, 0, 1)], [.014, .009, .001], 5), 1)]
    lean = g.uniform(.17, .25); base, dr, up, L, Wd = [], [], [], [], []
    for z in np.linspace(.08, .97, 26):
        for a in g.uniform(0, 2*np.pi, int(5+7*(1-z))):
            l = lean*(1-z)**.8*g.uniform(.65, 1.15)+.012; d = np.array([math.cos(a), math.sin(a), g.uniform(-.35, .15)+z*.5]); d /= np.linalg.norm(d)
            for q in np.linspace(.15, 1, 7):
                for sg in (-1, 1):
                    s = np.array([-math.sin(a), math.cos(a), 0])*sg; base.append(np.array([0, 0, z])+d*l*q); dr.append(d*.7+s*g.uniform(.4, .9)+g.normal(0, .2, 3)); up.append((0, 0, 1)); L.append(.05*(1.25-z*.7)); Wd.append(.009)
    v, f = leafquads(np.array(base), unit(np.array(dr)), np.array(up, float), L, Wd); parts.append((v, f, 0))
    v, f, i = join(parts); return mesh('pine%d' % seed, v, f, [pine, bark], False, None, i)
pines = [conifer(i) for i in range(6)]
def scatter(n, urange, yrange, cond):
    u = rng.uniform(*urange, n); y = np.sqrt(rng.uniform(yrange[0]**2, yrange[1]**2, n)); x = (u-640)/F*y; z = zmid(x, y)
    k = cond(u, x, y, z); return x[k], y[k], z[k]
def rockat(u, y): return np.exp(-((u-300)/85)**2-((y-650)/75)**2)*1.25
def cond(u, x, y, z):
    d = fbm(x, y, 0, .02, 3, 77)
    ok = (z > -15.) & (rockat(u, y)+d*.5 < .42) & (y > 165+60*(u < 500)) & (d+rng.uniform(-.35, .6, len(u)) > -.18)
    return ok & ((y < 1000) | (d > .02))
nT = 0
for n, ur, yr in ((5200, (-60, 480), (230, 620)), (6500, (200, 800), (560, 1250)), (9500, (700, 1360), (175, 560)), (5200, (330, 1080), (700, 2300))):
    for x, y, z in zip(*scatter(n, ur, yr, cond)):
        obj(pines[rng.integers(6)], (x, y, z-.3), (rng.normal(0, .03), rng.normal(0, .03), rng.uniform(0, 6.28)), rng.uniform(6., 13.)*(1+.35*(y > 600))); nT += 1
print('daraxtlar', nT)

# ---------- oldingi plan ----------
def zf(x, y):
    u = x/np.maximum(y, 1)*F+640
    crest = 31+7*sst(560, 150, u)-4*np.exp(-((u-760)/130)**2)
    z = -2.12-.30*sst(430, 560, u)*sst(1040, 880, u)*sst(12, 22, y)+.75*sst(420, 60, u)*sst(17, 34, y)+.30*sst(850, 1150, u)*sst(12, 24, y)-.22*np.exp(-((u-700)/150)**2)*sst(16, 28, y)
    z -= .52*np.maximum(y-crest, 0)+.006*np.maximum(y-crest, 0)**2
    return z+.46*fbm(x, y, 0, .2, 4, 61)+.05*fbm(x, y, 0, 1.1, 4, 62)
yy = np.geomspace(3, 80, 420); uu = np.linspace(-250, 1530, 640); Uf, Yf = np.meshgrid(uu, yy); Xf = (Uf-640)/F*Yf
grid('fg', Xf, Yf, np.maximum(zf(Xf, Yf), -17.), ground)
zf1 = lambda x, y: float(zf(np.array([x]), np.array([y]))[0])

def rock(name, seed, dims, u, y, sink=.15, rot=0., cuts=16, pl=None):
    import bmesh
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=6, radius=1); m = bpy.data.meshes.new('t'); b.to_mesh(m); b.free()
    v = np.empty(len(m.vertices)*3); m.vertices.foreach_get('co', v); v = v.reshape(-1, 3); f = np.empty(len(m.polygons)*3, np.int32); m.polygons.foreach_get('vertices', f)
    g = np.random.default_rng(seed); v = np.sign(v)*np.abs(v)**.62; v[:, :2] *= (1-.20*(v[:, 2:]+1))
    v[:, 0] += .16*v[:, 2]
    if pl: v = np.sign(v)*np.abs(v)**.8*1.1
    for n, d in pl or []: n = unit(np.array(n, float)); v = v-np.outer(np.maximum(v@n-d, 0)*.97, n)
    for _ in range(0 if pl else cuts):                                                            # tekisliklar bilan kesib qirrali tosh
        n = unit(g.normal(size=3)*[1, 1, .7]); d = g.uniform(.62, .92); e = np.maximum(v@n-d, 0); v = v-np.outer(e*.97, n)
    v *= (1+.13*fbm(v[:, 0], v[:, 1], v[:, 2], 1.1, 3, seed)+.022*fbm(v[:, 0], v[:, 1], v[:, 2], 3.5, 5, seed+1, True))[:, None]
    v = v*np.array(dims)/2/.85; x = (u-640)/F*y
    return obj(mesh(name, v, f.reshape(-1, 3), stone), (x, y, zf1(x, y)+dims[2]*(.5-sink)), (0, 0, rot))
rocks = [rock('r1', 5, (3.3, 2.6, 1.95), 352, 24, .10, 0, pl=[((.80, -.2, .58), .50), ((-.42, -.15, .9), .66), ((.15, -.95, .3), .66), ((-.95, -.1, -.25), .82), ((.1, .2, 1), .72)]), rock('r0a', 8, (1.9, 1.6, 1.05), 162, 14.6, .24), rock('r0b', 9, (2.0, 1.5, .95), 30, 14.2, .25, 1.),
         rock('r2', 12, (1.6, 1.2, .7), 255, 19, .3), rock('r3', 15, (2.0, 1.5, 1.1), 945, 20, .18, .5), rock('r4', 16, (2.6, 2, 1.4), 1330, 24, .1)]
for u, y, d in ((165, 330, 13), (330, 300, 14), (352, 290, 10), (95, 360, 9)):
    x = (u-640)/F*y; o = rock('rm', int(u), (d*1.5, d, d*.95), u, 20, 0, u); o.location = (x, y, float(zmid(np.array([x]), np.array([float(y)]))[0])+d*.2)

def patch(seed, n=420, r=.55, h=(.06, .27), dryp=.22):
    g = np.random.default_rng(seed); a = g.uniform(0, 6.28, n); q = r*np.sqrt(g.random(n)); p = np.stack([q*np.cos(a), q*np.sin(a), np.zeros(n)], 1)
    b = g.uniform(0, 6.28, n); ln = g.uniform(.1, .6, n); hh = g.uniform(*h, n)*(1-.4*q/r); d = np.stack([np.cos(b)*ln, np.sin(b)*ln, np.zeros(n)], 1); s = np.stack([-np.sin(b), np.cos(b), 0*b], 1)*.0075
    m = p+d*hh[:, None]*.4+np.stack([0*b, 0*b, hh*.6], 1); t = p+d*hh[:, None]*1.2+np.stack([0*b, 0*b, hh], 1)
    v = np.stack([p-s, p+s, m+s*.8, m-s*.8, t], 1).reshape(-1, 3); i = np.arange(n)[:, None]*5
    f = np.concatenate([i+[0, 1, 2], i+[0, 2, 3], i+[3, 2, 4]]); mi = np.tile(g.random(n) < dryp, 3)
    return mesh('grass%d' % seed, v, f, [grassm, dry], False, None, mi)
gp = [patch(i) for i in range(5)]+[patch(9, 260, .5, (.05, .16), .6)]
n = 15000; y = np.sqrt(rng.uniform(5**2, 40**2, n)); u = rng.uniform(-60, 1340, n); x = (u-640)/F*y; z = zf(x, y); bare = fbm(x, y, 0, .35, 4, 90)
for i in np.where(bare+rng.uniform(-.14, .14, n) < .06)[0]:
    obj(gp[5 if bare[i] > -.04 else rng.integers(5)], (x[i], y[i], z[i]-.02), (rng.normal(0, .08), rng.normal(0, .08), rng.uniform(0, 6.28)), rng.uniform(.6, 1.2)*(1.45 if rng.random() < .12 else 1))
# to'kilgan barglar va shoxlar
n = 2000; y = np.sqrt(rng.uniform(6**2, 32**2, n)); u = rng.uniform(-40, 1320, n); x = (u-640)/F*y; k = fbm(x, y, 0, .3, 3, 95)+rng.uniform(-.3, .3, n) > .08
t = np.linspace(0, 2*np.pi, 9)[:-1]; lf = [mesh('lf%d' % i, np.concatenate([[(0, 0, 0)], np.stack([np.cos(t), .62*np.sin(t), .22*np.cos(t*2+i)+.1*np.sin(t+i)], 1)]), [(0, j+1, (j+1) % 8+1) for j in range(8)], litter) for i in range(4)]
zz = zf(x, y)
for i in np.where(k)[0]: obj(lf[rng.integers(4)], (x[i], y[i], zz[i]+rng.uniform(.05, .17)), (rng.normal(0, .35), rng.normal(0, .35), rng.uniform(0, 6.28)), rng.uniform(.045, .115))
parts = []
def stick(u, y, L, a, lift, r):
    x = (u-640)/F*y; q = np.linspace(0, 1, 9); w = np.cumsum(rng.normal(0, .035, (9, 3)), 0)*L
    p = np.stack([x+math.cos(a)*L*q, y+math.sin(a)*L*q, zf(x+math.cos(a)*L*q, y+math.sin(a)*L*q)+.1+lift*np.sin(q*2.2)*L], 1)+w; parts.append((*tube(p, r*(1-q*.75)), 0)); return p
for u, y in [(700, 17), (770, 15), (660, 22), (640, 25), (520, 22), (1040, 11), (1080, 10.5), (1200, 15), (980, 20), (1010, 20), (380, 20), (400, 21), (690, 24), (820, 12)]+[(rng.uniform(100, 1250), rng.uniform(13, 27)) for _ in range(20)]:
    p = stick(u, y, rng.uniform(.5, 1.5), rng.uniform(-.7, .7)+(rng.random() < .5)*math.pi, rng.uniform(.0, .4), rng.uniform(.015, .04))
    for _ in range(3):
        c = p[rng.integers(2, 8)]; d = unit(rng.normal(size=3)+[0, 0, .5]); q = np.linspace(0, 1, 5)[:, None]; parts.append((*tube(c+d*q*rng.uniform(.2, .6), .012*(1-q[:, 0]*.7)), 0))
v, f, i = join(parts); obj(mesh('shox', v, f, twig))

# butalar va chapdagi daraxt
def rosette(name, mat, n=11, L=.30, Wd=.034, seed=0):
    g = np.random.default_rng(seed); a = np.arange(n)*2.4; el = np.linspace(-.35, 1.1, n); d = np.stack([np.cos(a)*np.cos(el), np.sin(a)*np.cos(el), np.sin(el)], 1)+g.normal(0, .12, (n, 3))
    return mesh(name, *leafquads(d*.02, unit(d), np.tile([0, 0, 1.], (n, 1)), L*g.uniform(.7, 1.15, n), np.full(n, Wd)), mat, False)
rl = [rosette('rl%d' % i, leafm, seed=i) for i in range(4)]; rb = [rosette('rb%d' % i, bushm, 12, .20, .022, seed=i) for i in range(4)]
def blobs(cen, rad, n, ms, s, seed):
    g = np.random.default_rng(seed); cen, rad = np.array(cen, float), np.array(rad, float); k = g.choice(len(cen), n, p=rad**2/np.sum(rad**2)); d = unit(g.normal(size=(n, 3)))
    p = cen[k]+d*rad[k][:, None]*(g.random(n)**.4*(1+.5*(g.random(n) < .16)*g.random(n)))[:, None]
    for q, e in zip(p, d):
        o = obj(ms[g.integers(4)], q, (0, 0, 0), s*g.uniform(.75, 1.2)); o.rotation_euler = Vector(e+np.array([0, 0, .25])+g.normal(0, .3, 3)).to_track_quat('Z', 'Y').to_euler()
    return p
def bush(u0, u1, vtop, y, n, seed):
    g = np.random.default_rng(seed); c, r = [], []
    for u in np.linspace(u0, u1, 9):
        x = (u-640)/F*y+g.normal(0, .1); zt = (HOR-vtop)/F*y*1.0-abs(u-(u0+u1)/2)/(u1-u0)*.7; zb = zf1(x, y); 
        for q in (.25, .7): h = (zt-zb)*g.uniform(.6, 1.12); c.append((x+g.normal(0, .2), y+g.uniform(-.6, .6), zb+h*q)); r.append(max(.25, h*g.uniform(.22, .42)))
    blobs(c, r, n, rb, .85, seed)
bush(10, 175, 408, 25, 2700, 1); bush(1085, 1255, 385, 22, 4000, 2)
yT = 24.; cu = [(-40, 20, 90), (60, 10, 85), (150, 20, 70), (205, 62, 48), (228, 100, 30), (125, 90, 58), (50, 80, 42), (165, 140, 42), (150, 190, 28), (170, 222, 16), (222, 140, 18), (-70, 70, 60), (90, -60, 90), (190, -40, 50)]
cen = [np.array(P(u, v, yT))+[0, rng.uniform(-.9, .9), 0] for u, v, _ in cu]; rad = [r/F*yT for *_, r in cu]
tips = blobs(cen, rad, 5600, rl, .74, 5)
parts = []; root = np.array(P(-22, 300, yT)); fork = np.array(P(16, 196, yT)); q = np.linspace(0, 1, 10)[:, None]
tr = np.array([[root[0]-.25, yT, -3], [root[0]-.3, yT, 0], root+[-.12, 0, -.4], (root+fork)/2+[-.12, 0, .05], fork+[-.03, 0, -.25], fork]); qq = np.linspace(0, 5, 26)
parts.append((*tube(np.stack([np.interp(qq, range(6), tr[:, k]) for k in range(3)], 1), np.linspace(.24, .12, 26), 10), 0))
net = [np.array([fork])]
for c in sorted(cen, key=lambda c: np.linalg.norm(c-fork)):
    al = np.concatenate(net); L = np.linalg.norm(al-c, axis=1)+.55*np.linalg.norm(al-fork, axis=1)*(np.linalg.norm(al-fork, axis=1) > np.linalg.norm(c-fork)*.75); st = al[L.argmin()]
    n = np.linalg.norm(c-st); m = (st+c)/2+rng.normal(0, .12, 3)*n; b = (1-q)**2*st+2*q*(1-q)*m+q*q*c+np.sin(q*9)*rng.normal(0, .035, 3)*n
    net.append(b); r0 = .10/(1+.5*np.linalg.norm(st-fork)); parts.append((*tube(b, np.linspace(r0, .02, 10)), 0))
    for t in tips[np.argsort(np.linalg.norm(tips-c, axis=1))[:260:9]]: s0 = b[rng.integers(5, 10)]; parts.append((*tube(s0*(1-q)+t*q+np.sin(q*3.14)*rng.normal(0, .1, 3), np.linspace(.018, .005, 10), 4), 0))
v, f, i = join(parts); obj(mesh('daraxt', v, f, bark))

# ---------- yorug'lik, kamera, render ----------
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (.62, .74, 1, 1); bg.inputs[1].default_value = .55
w.mist_settings.start = 40; w.mist_settings.depth = 5000; w.mist_settings.falloff = 'LINEAR'
if not SOLID:
    l = bpy.data.lights.new('quyosh', 'SUN'); l.energy = 4.6; l.angle = .012; l.color = (1, .87, .70); o = bpy.data.objects.new('quyosh', l); sc.collection.objects.link(o)
    o.rotation_euler = Vector((-1, -.22, .50)).to_track_quat('Z', 'Y').to_euler()
if not SOLID:      # kadrdan tashqaridagi daraxtlar soyasi (kameraga ko'rinmaydi)
    sd = unit(np.array([-1, -.22, .50])); vs, fs, o = [], [], 0; g = np.random.default_rng(12)
    for _ in range(3000):
        x, y = g.uniform(-14, 16), g.uniform(5, 34)
        if fbm(np.array([x*.45]), np.array([y]), 0, .16, 3, 101)[0] < -.03: continue
        c = np.array([x, y, -2])+sd*42; a = unit(g.normal(size=3)); b = unit(np.cross(a, g.normal(size=3))); k = g.uniform(.12, .5); vs += [c-a*k-b*k, c+a*k-b*k, c+a*k+b*k, c-a*k+b*k]
    gb = obj(mesh('gobo', vs, np.arange(len(vs)).reshape(-1, 4), leafm, False)); gb.visible_camera = gb.visible_diffuse = gb.visible_glossy = False
cam = bpy.data.cameras.new('kamera'); cam.sensor_width = 36; cam.lens = F*36/W; cam.clip_end = 20000; cam.clip_start = .3
co = bpy.data.objects.new('kamera', cam); sc.collection.objects.link(co); sc.camera = co
for i in range(0, 253):          # originaldan o'lchangan: tekis tezlik, 0.124 px/kadr egilish, 4 m oldinga
    co.location = (0, 4.1*i/250, .16*i/250); co.rotation_euler = (math.pi/2+math.atan((90-.124*i)/F), 0, 0)
    co.keyframe_insert('location', frame=i); co.keyframe_insert('rotation_euler', frame=i)
r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, SCALE; r.fps = 30
r.film_transparent = True; r.use_persistent_data = True; c = sc.cycles; c.device = 'CPU'; c.samples = SPP
c.use_adaptive_sampling = not SOLID; c.adaptive_threshold = .03; c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 1; c.transmission_bounces = 1; c.transparent_max_bounces = 12
c.use_denoising = not SOLID; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4
sc.view_settings.view_transform = 'Standard'
vl = sc.view_layers[0]; vl.use_pass_mist = True; vl.use_pass_z = True
r.image_settings.media_type = 'MULTI_LAYER_IMAGE' if hasattr(r.image_settings, 'media_type') else r.image_settings.media_type
r.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; r.image_settings.color_depth = '16'; r.image_settings.exr_codec = 'ZIP'
if '--blend' in sys.argv: bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); sys.exit()
sc.frame_start, sc.frame_end, sc.frame_step = F0, F1, STEP; r.filepath = OUT+'/####'
bpy.ops.render.render(animation=True)
