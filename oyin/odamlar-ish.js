// Piyodalar "miyasi": Recast navigatsiya to'ri + olomon (alohida oqimda ishlaydi, o'yinni sekinlashtirmaydi)
import { init, NavMeshQuery, Crowd } from './vendor/recast-core.js';
import { generateSoloNavMesh } from './vendor/recast-gen.js';
let nm, q, cr, A = [], K = [], busy = false, cx = 0, cz = 0, ready = init(), RAD = 120, N = 36;
const P = (x, z) => ({ x, y: 0, z });
const rp = (x, z, r) => { const a = Math.random() * 6.283, d = Math.sqrt(Math.random()) * r; const s = q.findClosestPoint(P(x + Math.cos(a) * d, z + Math.sin(a) * d), { halfExtents: { x: 12, y: 2, z: 12 } }); return s.success && Math.hypot(s.point.x - x, s.point.z - z) < r * 1.3 ? s.point : null; };
onmessage = async e => { await ready; try { ish(e.data); } catch (x) { postMessage({ t: 'qulab', e: String(x) }); } };
function ish(m) {
  if (m.t == 'tor') {
    if (busy) return; busy = true; const t0 = performance.now();
    const r = generateSoloNavMesh(m.p, m.i, { cs: .5, ch: .25, walkableSlopeAngle: 50, walkableHeight: 7, walkableClimb: 2, walkableRadius: 1, maxEdgeLen: 24, maxSimplificationError: 1.2, minRegionArea: 20, mergeRegionArea: 40, maxVertsPerPoly: 6, detailSampleDist: 12, detailSampleMaxError: 1 });
    busy = false; if (!r.success) { postMessage({ t: 'xato', e: r.error }); return; }
    const old = K.map((k, i) => A[i] ? { p: A[i].position(), k } : null); if (cr) cr.destroy(); if (nm) nm.destroy(); nm = r.navMesh; q = new NavMeshQuery(nm); cr = new Crowd(nm, { maxAgents: 64, maxAgentRadius: .6 }); cx = m.x; cz = m.z; RAD = m.r; N = m.n; A = []; K = [];
    for (let i = 0; i < N; i++) { const o = old[i]; let p = null; if (o && Math.hypot(o.p.x - cx, o.p.z - cz) < RAD) { const s = q.findClosestPoint(o.p, { halfExtents: { x: 6, y: 2, z: 6 } }); if (s.success) p = s.point; } for (let t = 0; !p && t < 6; t++) p = rp(cx, cz, RAD); if (!p) { const s = q.findClosestPoint(P(cx, cz), { halfExtents: { x: 60, y: 2, z: 60 } }); if (s.success) p = s.point; } if (!p) continue; add(K.length, p, o && o.k); }
    postMessage({ t: 'tayyor', n: K.length, ms: Math.round(performance.now() - t0) });
  }
  if (m.t == 'q') {
    if (!cr) return; const dt = Math.min(.1, m.dt);
    for (const h of m.urt || []) if (K[h] && !(K[h].down > 0)) { K[h].fear = 7; go(h, m, true); }
    for (const [h, X, Zz] of m.hit || []) { const k = K[h]; if (k) { k.down = 6.6; const s = q.findClosestPoint(P(X, Zz), { halfExtents: { x: 3, y: 2, z: 3 } }); if (s.success) A[h].teleport(s.point); A[h].resetMoveTarget && A[h].resetMoveTarget(); } }
    K.forEach((k, i) => {
      const a = A[i], p = a.position(); if (k.down > 0) { k.down -= dt; a.maxSpeed = 0.01; if (k.down <= 0) { k.fear = 6; go(i, m, true); } return; }
      const d = Math.hypot(p.x - m.x, p.z - m.z); if (d > RAD * 1.25 && m.x !== undefined) { const s = rp(m.x, m.z, RAD * .95); if (s && Math.hypot(s.x - m.x, s.z - m.z) > 45) { a.teleport(s); k.t = 0; k.nw = 1; } }
      const danger = (m.sp > 6 && d < 15) || (m.horn && d < 24) || (m.jan && d < 11); if (danger && k.fear <= 0) { k.fear = 3 + Math.random() * 3; go(i, m, true); }
      k.fear -= dt; k.t -= dt; a.maxSpeed = k.fear > 0 ? 4.6 : k.v; if (k.t <= 0) go(i, m, false);
    });
    cr.update(dt); const o = new Float32Array(K.length * 5); K.forEach((k, i) => { const p = A[i].position(), v = A[i].velocity(); o.set([p.x, p.z, v.x, v.z, k.down > 0 ? -k.down : (k.nw ? 2 : 1)], i * 5); k.nw = 0; }); postMessage({ t: 'p', o }, [o.buffer]);
  }
}
function add(i, p, k) { A[i] = cr.addAgent(p, { radius: .35, height: 1.8, maxAcceleration: 9, maxSpeed: 1.3, collisionQueryRange: 3, pathOptimizationRange: 12, separationWeight: 1.2 }); K[i] = k || { v: 1.05 + Math.random() * .55, t: 0, fear: 0, down: 0 }; K[i].t = Math.random() * .5; }
function go(i, m, flee) { const a = A[i], p = a.position(); let g; if (flee && m.x !== undefined) { const dx = p.x - m.x, dz = p.z - m.z, l = Math.hypot(dx, dz) || 1; g = rp(p.x + dx / l * 24, p.z + dz / l * 24, 9); } g = g || rp(p.x, p.z, 55); if (g) a.requestMoveTarget(g); K[i].t = 14 + Math.random() * 16; }
