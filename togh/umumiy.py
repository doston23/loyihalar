# Umumiy yordamchilar: shovqin, mesh, material, barg/shox geometriyasi
import bpy, math, numpy as np
from numba import njit, prange
from mathutils import Vector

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


def solidmat(name, c, amb=.5):
    # Blender "Solid" ko'rinishidagi studio yorug'ligi
    s = N(name); g = s.n('NewGeometry').outputs['Normal']
    d = lambda v: s.n('VectorMath', {0: g, 1: Vector(v).normalized()}, operation='DOT_PRODUCT').outputs['Value']
    a = s.ma('MAXIMUM', d((-.5, -.55, .65)), 0); b = s.ma('MAXIMUM', d((.75, -.6, .1)), 0)
    k = s.ma('ADD', s.ma('MULTIPLY_ADD', a, .62, amb*.36), s.ma('MULTIPLY', b, .2))
    col = s.n('VectorMath', {0: c, 'Scale': k}, operation='SCALE').outputs[0]
    s.t.links.new(s.n('Emission', {'Color': col}).outputs[0], s.out.inputs[0]); return s.m

