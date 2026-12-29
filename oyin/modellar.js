// Modellarni ochish (meshoptimizer) va chizish: mashinalar, g'ildiraklar, animatsiyali odamlar
import * as T from 'three';
import { MeshoptDecoder as MD } from './vendor/meshopt.js';
import { mat, NIGHT } from './dunyo.js';
const b64 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
export const CARS = {
  spark: { w: 1.6, h: 1.5, l: 3.62, kg: 980, r: .292, g: [[.739, .292, 1.11], [-.739, .292, 1.11], [.739, .292, -1.387], [-.739, .292, -1.387]], tq: 235, fd: 4.1, grip: 1.25, fr: 1.8, nom: 'Spark', vmax: 175 },
  matiz: { w: 1.55, h: 1.5, l: 3.58, kg: 880, r: .289, g: [[.731, .289, 1.098], [-.731, .289, 1.098], [.731, .289, -1.372], [-.731, .289, -1.372]], tq: 190, fd: 4.2, grip: 1.2, fr: 1.7, nom: 'Matiz', vmax: 150 },
  sport: { w: 1.95, h: 1.15, l: 4.35, kg: 1400, r: .384, g: [[.976, .384, 1.247], [-.976, .384, 1.247], [.985, .384, -1.553], [-.985, .384, -1.553]], tq: 760, rpm: 7600, fd: 3.7, awd: 1, grip: 1.55, fr: 2.3, br: 4200, nom: 'Sport kupe', vmax: 260 }
};
export async function modellar(scene, lite) {
  await MD.ready; const [J, H] = await Promise.all(['modellar.json', 'harakat.json'].map(async u => (await fetch(u)).json()));
  const dec = D => { const A = {}; for (const k in D.a) { const [t, w, m, s, st] = D.a[k], b = new Uint8Array(D.n * st); MD.decodeVertexBuffer(b, D.n, st, b64(s)); const o = t == 'u1' ? new Uint8Array(D.n * w) : new Float32Array(D.n * w), v = t == 'u1' ? b : new Int16Array(b.buffer); const q = t == 'u1' ? st : st / 2; for (let i = 0; i < D.n; i++) for (let j = 0; j < w; j++) o[i * w + j] = t == 'u1' ? v[i * q + j] : v[i * q + j] / 32767 * m; A[k] = o; } const ib = new Uint8Array(D.ic * 4); MD.decodeIndexSequence(ib, D.ic, 4, b64(D.i)); const ix = new Uint32Array(ib.buffer); return { A, lod: D.l.map(([a, n]) => ix.slice(a, a + n)), jp: D.jp, rb: D.rb }; };
  const geo = (d, l) => { const g = new T.BufferGeometry(), A = d.A; g.setAttribute('position', new T.BufferAttribute(A.p, 3)); g.setAttribute('normal', new T.BufferAttribute(A.n, 3)); if (A.u) g.setAttribute('uv', new T.BufferAttribute(A.u, 2)); if (A.c) g.setAttribute('aC', new T.BufferAttribute(A.c, 4)); if (A.j) { g.setAttribute('aJ', new T.BufferAttribute(A.j, 4)); g.setAttribute('aW', new T.BufferAttribute(A.w, 4)); } g.setIndex(new T.BufferAttribute(d.lod[l], 1)); return g; };
  const IM = (g, m, n, sh = true) => { const q = new T.InstancedMesh(g, m, n); q.instanceMatrix.setUsage(T.DynamicDrawUsage); q.frustumCulled = false; q.castShadow = sh; q.receiveShadow = true; q.count = 0; scene.add(q); return q; };
  // --- mashinalar
  const N = { uni: { nt: NIGHT }, fd: 'uniform float nt;' };
  const bodyM = sport => mat({ color: 0xffffff, roughness: .5, side: 2 }, `float t=vC.a;C=vC.rgb;float fl=floor(vP.w),bk=fract(vP.w)*2.;RG=.7;if(t>.5&&t<1.5){C=vP.rgb;RG=.2;MT=.15;
if(fl>.5&&fl<1.5){float st=step(.60,vL.y)*step(vL.y,.80);C=mix(vec3(.78,.79,.8),vec3(.015,.07,.42),st);C=mix(C,vec3(.80),st*step(abs(vL.y-.70),.012));}
if(fl>1.5&&fl<2.5){float q=step(.66,vL.y)*step(vL.y,.80);float ck=mod(floor(vL.z*14.)+floor(vL.y*14.3),2.);C=mix(vec3(.95,.58,.02),mix(vec3(.02),vec3(.95),ck),q*step(.55,abs(vL.x)));}}
else if(t<2.5&&t>1.5){C=vec3(.012,.016,.02);RG=.05;MT=.3;}else if(t>4.5){RG=.28;MT=.9;}
${sport ? '' : `else{C*=.5;} if(t<.5&&vC.r>.6&&vC.g<.3){t=4.;}`}
if(t>2.5&&t<3.5){C=vec3(.8,.8,.75);RG=.1;EM=vec3(1.,.93,.8)*mix(.5,5.,nt);}if(t>3.5&&t<4.5){C=vec3(.4,.01,.01);RG=.15;EM=vec3(1.,.03,.02)*(mix(.10,.8,nt)+bk*3.5);}`,
    { ...N, vd: 'attribute vec4 aC;attribute vec4 aP;varying vec4 vC;varying vec4 vP;', vm: 'vC=aC;vP=aP;' });
  const whM = mat({ color: 0xffffff, side: 2 }, 'C=vC.rgb;RG=.6;if(vC.a>4.5){C=vec3(.5);RG=.3;MT=.9;}else if(length(vL.yz)<.2&&vC.r>.3){C=vec3(.42);RG=.35;MT=.7;}', { vd: 'attribute vec4 aC;varying vec4 vC;', vm: 'vC=aC;' });
  const CR = {}, bs = bodyM(false), bp = bodyM(true); for (const k of ['spark', 'matiz', 'sport']) { const d = dec(J[k]), g = dec(J[k + '_g']); CR[k] = [0, 1].map(l => { const n = l ? 48 : 16, G = geo(d, l), P = new T.InstancedBufferAttribute(new Float32Array(n * 4), 4); P.setUsage(T.DynamicDrawUsage); G.setAttribute('aP', P); return { b: IM(G, k == 'sport' ? bp : bs, n), g: IM(geo(g, l), whM, n * 4, !l), P, n: 0, max: n }; }); }
  const m4 = new T.Matrix4(), mw = new T.Matrix4(), q = new T.Quaternion(), p = new T.Vector3(), one = new T.Vector3(1, 1, 1), e = new T.Euler(), v = new T.Vector3();
  const out = {
    H, carBegin() { for (const k in CR) for (const l of CR[k]) l.n = 0; },
    /** c: {k,x,y,z,qx..qw,col,fl,bk,w:[{y,a,s}×4]} */
    car(c, y0, lod) { let L = CR[c.k][lod]; if (L.n >= L.max) { L = CR[c.k][1 - lod]; if (L.n >= L.max) return; } const i = L.n++, S = CARS[c.k]; q.set(c.qx, c.qy, c.qz, c.qw); p.set(0, -y0, 0).applyQuaternion(q); p.x += c.x; p.y += c.y; p.z += c.z; m4.compose(p, q, one); L.b.setMatrixAt(i, m4); L.P.setXYZW(i, c.col[0], c.col[1], c.col[2], c.fl + Math.min(.49, c.bk * .49)); for (let j = 0; j < 4; j++) { const w = c.w[j], g = S.g[j], left = g[0] < 0; e.set(w.a * (left ? -1 : 1), (left ? Math.PI : 0) + w.s, 0, 'YXZ'); q.setFromEuler(e); v.set(g[0], w.y, g[2]); mw.compose(v, q, one).premultiply(m4); L.g.setMatrixAt(i * 4 + j, mw); } },
    carEnd() { for (const k in CR) for (const l of CR[k]) { l.b.count = l.n; l.g.count = l.n * 4; l.b.instanceMatrix.needsUpdate = l.g.instanceMatrix.needsUpdate = l.P.needsUpdate = true; } }
  };
  // --- odamlar: suyak matritsalari teksturada, GPU'da jonlantiriladi
  const PAR = H.bones.map(b => b[1]), NBO = PAR.length, AN = {}; let fr = 0; for (const k of ['idle', 'walk', 'run']) { AN[k] = { f: fr, n: H.an[k].n, d: H.an[k].d }; fr += H.an[k].n; }
  out.AN = AN; const ld = u => new Promise(ok => new T.TextureLoader().load(u, t => { t.colorSpace = T.SRGBColorSpace; t.flipY = false; t.anisotropy = 4; ok(t); }, undefined, () => ok(null)));
  const PP = {}; await Promise.all([...'abcdem'].map(async c => {
    const d = dec(J['odam_' + c]), tx = await ld(`odam_${c}.webp`), jp = [...Array(NBO)].map((_, i) => new T.Vector3(...d.jp.slice(i * 3, i * 3 + 3))), rb = [...Array(NBO)].map((_, i) => new T.Quaternion(...d.rb.slice(i * 4, i * 4 + 4))), F = new Float32Array(NBO * 3 * fr * 4); let lo = 9; for (let i = 1; i < d.A.p.length; i += 3) lo = Math.min(lo, d.A.p[i]);
    const off = jp.map((j, i) => PAR[i] < 0 ? j.clone() : j.clone().sub(jp[PAR[i]]).applyQuaternion(rb[PAR[i]].clone().invert())), G = jp.map(() => new T.Quaternion()), P = jp.map(() => new T.Vector3()), t = new T.Vector3(), R = new T.Quaternion(), M = new T.Matrix4();
    for (const k in AN) { const a = H.an[k], Q = a.q, h = a.h.flat ? a.h.flat() : a.h; for (let f = 0; f < a.n; f++) for (let i = 0; i < NBO; i++) { const o = (f * NBO + i) * 4; R.set(Q[o] / 32767, Q[o + 1] / 32767, Q[o + 2] / 32767, Q[o + 3] / 32767).normalize(); if (PAR[i] < 0) { G[i].copy(R); P[i].set(h[f * 3], h[f * 3 + 1], h[f * 3 + 2]).multiplyScalar(jp[0].y - lo); P[i].z += 0; } else { G[i].copy(G[PAR[i]]).multiply(R); P[i].copy(off[i]).applyQuaternion(G[PAR[i]]).add(P[PAR[i]]); } const r = G[i].clone().multiply(rb[i].clone().invert()); t.copy(jp[i]).applyQuaternion(r); M.compose(v.copy(P[i]).sub(t), r, one); const e = M.elements, z = ((AN[k].f + f) * NBO + i) * 12; for (let y = 0; y < 3; y++) for (let x = 0; x < 4; x++) F[z + y * 4 + x] = e[x * 4 + y]; } }
    const bt = new T.DataTexture(F, NBO * 3, fr, T.RGBAFormat, T.FloatType); bt.needsUpdate = true; const U = { bt: { value: bt } };
    const vh = 'attribute vec4 aJ;attribute vec4 aW;attribute vec3 aF;uniform sampler2D bt;mat4 bm(float i,float f){ivec2 p=ivec2(int(i+.5)*3,int(f+.5));return transpose(mat4(texelFetch(bt,p,0),texelFetch(bt,p+ivec2(1,0),0),texelFetch(bt,p+ivec2(2,0),0),vec4(0,0,0,1)));}mat4 sk(float f){return bm(aJ.x,f)*aW.x+bm(aJ.y,f)*aW.y+bm(aJ.z,f)*aW.z+bm(aJ.w,f)*aW.w;}\n';
    const hook = m => { m.onBeforeCompile = s => { Object.assign(s.uniforms, U); s.vertexShader = vh + s.vertexShader.replace('#include <beginnormal_vertex>', 'mat4 SK=sk(aF.x)*(1.-aF.z)+sk(aF.y)*aF.z;SK/=max(SK[3][3],.01);vec3 objectNormal=mat3(SK)*normal;').replace('#include <begin_vertex>', (m.isMeshDepthMaterial ? 'mat4 SK=sk(aF.x)*(1.-aF.z)+sk(aF.y)*aF.z;SK/=max(SK[3][3],.01);' : '') + 'vec3 transformed=(SK*vec4(position,1.)).xyz;'); }; m.customProgramCacheKey = () => 'odam' + m.type; return m; };
    const mt = hook(new T.MeshStandardMaterial({ map: tx, alphaTest: .45, roughness: .85, side: 2 })), dm = hook(new T.MeshDepthMaterial({ depthPacking: T.RGBADepthPacking }));
    PP[c] = [0, 1].map(l => { const n = 24, G = geo(d, l), A = new T.InstancedBufferAttribute(new Float32Array(n * 3), 3); A.setUsage(T.DynamicDrawUsage); G.setAttribute('aF', A); const m = IM(G, mt, n, !l || !lite); m.customDepthMaterial = dm; return { m, A, n: 0, max: n }; });
  }));
  out.manBegin = () => { for (const k in PP) for (const l of PP[k]) l.n = 0; }; out.manEnd = () => { for (const k in PP) for (const l of PP[k]) { l.m.count = l.n; l.m.instanceMatrix.needsUpdate = l.A.needsUpdate = true; } };
  /** odam chizish: ph - faza (0..1), sp - tezlik m/s, lie - yotish 0..1 */
  out.man = (k, x, y, z, ry, ph, sp, lod, lie = 0) => { const L = PP[k][lod]; if (L.n >= L.max) return; const i = L.n++; e.set(-lie * 1.5, ry, 0, 'YXZ'); q.setFromEuler(e); p.set(x, y + lie * .14, z); m4.compose(p, q, one); L.m.setMatrixAt(i, m4); const f = (a, u) => a.f + Math.floor((((u % 1) + 1) % 1) * a.n) % a.n; let A, B, m; if (sp < 1.4) { A = f(AN.idle, performance.now() / 2500 + x); B = f(AN.walk, ph); m = Math.min(1, sp / 1.0); } else { A = f(AN.walk, ph); B = f(AN.run, ph); m = Math.min(1, (sp - 1.4) / 2.2); } L.A.setXYZ(i, A, B, m); };
  return out;
}
