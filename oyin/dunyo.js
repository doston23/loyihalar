// Toshkent dunyosi: haqiqiy xarita (OpenStreetMap) asosida binolar, yo'llar, daraxtlar, osmon
import * as T from 'three';
export const CH = 270;                       // bo'lak (chunk) o'lchami, metr
export const SUN = new T.Vector3(-.955, .245, -.16).normalize();
const V = (x, y, z) => new T.Vector3(x, y, z);
let sd = 7; export const rnd = () => { sd = (sd * 1664525 + 1013904223) >>> 0; return sd / 4294967296; };

// --- tuman: ufq rangiga mos (quyosh tomonda iliq)
T.ShaderChunk.fog_pars_vertex = '#ifdef USE_FOG\nvarying vec3 vFW;\n#endif';
T.ShaderChunk.fog_vertex = '#ifdef USE_FOG\nvFW=mvPosition.xyz*mat3(viewMatrix);\n#endif';
T.ShaderChunk.fog_pars_fragment = '#ifdef USE_FOG\nvarying vec3 vFW;uniform float fogNear;\n#endif';
T.ShaderChunk.fog_fragment = `#ifdef USE_FOG
{float r=length(vFW);float s=.5+.5*dot(normalize(vFW.xz+1e-4),vec2(-.986,-.165));vec3 fc=mix(vec3(.66,.575,.58),vec3(.90,.76,.60),s*s);float f=1.-exp(-pow(r*.00031,1.25));gl_FragColor.rgb=mix(gl_FragColor.rgb,fc*fogNear,f);}
#endif`;

const NOISE = `float h1(vec2 p){p=mod(p,2039.);vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
`;
/** Standart materialga o'z GLSL kodimizni qo'shish: C - rang, RG - g'adir-budurlik, EM - nur, MT - metall */
export function mat(par, glsl, { uni = {}, vd = '', vm = '', fd = '', nf = 0 } = {}) {
  const m = new T.MeshStandardMaterial(par);
  m.onBeforeCompile = q => {
    Object.assign(q.uniforms, uni);
    q.vertexShader = q.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vW,vNW,vL;\n' + vd)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
vec4 w_=vec4(transformed,1.);vec3 n_=normal;
#ifdef USE_INSTANCING
w_=instanceMatrix*w_;n_=mat3(instanceMatrix)*n_;
#endif
vL=position;vW=(modelMatrix*w_).xyz;vNW=normalize(mat3(modelMatrix)*n_);
` + vm);
    q.fragmentShader = q.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vW,vNW,vL;\n' + NOISE + vd.replace(/attribute[^;]*;/g, '') + fd)
      .replace('#include <color_fragment>', '#include <color_fragment>\nvec3 C=diffuseColor.rgb,EM=vec3(0.);vec2 NB=vec2(0.);float RG=roughness,MT=metalness;{' + glsl + '}diffuseColor.rgb=C;')
      .replace('#include <normal_fragment_begin>', nf ? 'float faceDirection=1.;vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;' : '#include <normal_fragment_begin>')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\nnormal=normalize(normal+mat3(viewMatrix)*vec3(NB.x,0.,NB.y));')
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=RG;')
      .replace('#include <metalnessmap_fragment>', 'float metalnessFactor=MT;')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance+=EM;');
  };
  m.customProgramCacheKey = () => glsl + vm + vd + nf;
  return m;
}
const tex = (u, srgb = true) => new Promise(ok => new T.TextureLoader().load(u, t => { t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = 4; if (srgb) t.colorSpace = T.SRGBColorSpace; ok(t); }, undefined, () => ok(new T.Texture())));
const json = async u => (await fetch(u)).json();
export const NIGHT = { value: 0 };           // 0 - oqshom, 1 - tun

export async function dunyo(scene, R, onp, past, lite) {
  const D = {};
  onp('Xarita yuklanmoqda', .05);
  const [M, tog, ground, asf, maysa, yolka, suvoq, gisht, barg, sky, asn, yln, yl2] = await Promise.all([json('shahar.json'), json('tog.json'), tex('yer.jpg', false), tex('asfalt.jpg'), tex('maysa.jpg'), tex('yolka.jpg'), tex('suvoq.jpg'), tex('gisht.jpg'), tex('barg.webp'), tex('osmon.jpg', false), tex('asfalt_n.jpg', false), tex('yolka_n.jpg', false), tex('yolka2.jpg')]); for (const t of [asf, asn, yln, yl2]) t.anisotropy = lite ? 4 : 12;
  const [X0, X1, Z0, Z1] = M.bx; D.M = M; ground.wrapS = ground.wrapT = T.ClampToEdgeWrapping;
  const RC = M.rs / CH, NX = M.ni * RC, NZ = M.nj * RC;
  const ck = (x, z) => Math.min(NX - 1, Math.max(0, Math.floor((x - X0) / CH))) + NX * Math.min(NZ - 1, Math.max(0, Math.floor((z - Z0) / CH)));
  Object.assign(D, { X0, X1, Z0, Z1, NX, NZ, ck });
  // --- butun shahar yo'llari: [sinf, eni, bir tomonlama, nuqtalar, nomi]
  const und = (r, i, ox, oz) => { const v = new Array(r.length - i); let x = 0, z = 0; for (let j = i, q = 0; j < r.length; j += 2) { x += r[j]; z += r[j + 1]; v[q++] = ox + x / 10; v[q++] = oz + z / 10; } return v; };
  M.R = M.R.map(r => [r[0], r[1] / 10, r[2], und(r, 4, X0, Z0), M.names[r[3]]]);
  const RB = D.RB = {}, PC = D.PC = {}; // RB: bo'lakka tegib o'tgan yo'llar; PC: chizish uchun 200 m li parchalar
  M.R.forEach((r, i) => {
    const v = r[3], n = v.length; let L = 0; for (let j = 2; j < n; j += 2) L += Math.hypot(v[j] - v[j - 2], v[j + 1] - v[j - 1]);
    let P = [v[0], v[1]], s0 = 0, l = 0, s = 0; const put = e => { const m = (P.length >> 2) * 2, x = P.length > 4 ? P[m] : (P[0] + P[2]) / 2, z = P.length > 4 ? P[m + 1] : (P[1] + P[3]) / 2, k = ck(x, z); (PC[k] || (PC[k] = [])).push([r, P, s0, L, s0 == 0, e]); };
    for (let j = 2; j < n; j += 2) {
      const ax = v[j - 2], az = v[j - 1], bx = v[j], bz = v[j + 1], d = Math.hypot(bx - ax, bz - az), m = Math.max(1, Math.ceil(d / 200));
      for (let a = Math.floor((Math.min(ax, bx) - X0) / CH); a <= Math.floor((Math.max(ax, bx) - X0) / CH); a++) for (let b = Math.floor((Math.min(az, bz) - Z0) / CH); b <= Math.floor((Math.max(az, bz) - Z0) / CH); b++) { if (a < 0 || b < 0 || a >= NX || b >= NZ) continue; const q = RB[a + NX * b] || (RB[a + NX * b] = []); if (q[q.length - 1] != i) q.push(i); }
      for (let t = 1; t <= m; t++) { P.push(ax + (bx - ax) * t / m, az + (bz - az) * t / m); s += d / m; l += d / m; const e = j == n - 2 && t == m; if (l > 150 || e) { put(e); P = [bx * t / m + ax * (1 - t / m), bz * t / m + az * (1 - t / m)]; s0 = s; l = 0; } }
    }
  });
  const near9 = (k, f) => { const a = k % NX, b = (k - a) / NX; for (let i = Math.max(0, a - 1); i <= Math.min(NX - 1, a + 1); i++) for (let j = Math.max(0, b - 1); j <= Math.min(NZ - 1, b + 1); j++) f(i + NX * j); };
  // bo'lak atrofidagi yo'l kesmalari (tez tekshirish uchun)
  const SGm = {}; const segs = k => { if (SGm[k]) return SGm[k]; const S = new Set(), o = [], x0 = X0 + (k % NX) * CH - 40, z0 = Z0 + Math.floor(k / NX) * CH - 40, x1 = x0 + CH + 80, z1 = z0 + CH + 80; near9(k, q => (RB[q] || []).forEach(i => S.add(i))); for (const i of S) { const r = M.R[i], v = r[3]; for (let j = 0; j < v.length - 2; j += 2) if (Math.min(v[j], v[j + 2]) < x1 && Math.max(v[j], v[j + 2]) > x0 && Math.min(v[j + 1], v[j + 3]) < z1 && Math.max(v[j + 1], v[j + 3]) > z0) o.push(v[j], v[j + 1], v[j + 2], v[j + 3], r[1] / 2, r[0]); } return SGm[k] = o; };
  D.onRoad = (x, z, pad = 0, cm = 7) => { const g = segs(ck(x, z)); for (let i = 0; i < g.length; i += 6) { if (g[i + 5] > cm) continue; const a = g[i], b = g[i + 1], ex = g[i + 2] - a, ez = g[i + 3] - b, t = Math.max(0, Math.min(1, ((x - a) * ex + (z - b) * ez) / (ex * ex + ez * ez || 1))), w = g[i + 4] + pad, p = x - a - ex * t, q = z - b - ez * t; if (p * p + q * q < w * w) return true; } return false; };
  scene.fog = new T.Fog(0xffffff, 1, 9000);

  // ===== osmon va atrof nuri =====
  onp('Osmon', .12); await past();
  sky.wrapS = T.RepeatWrapping; sky.wrapT = T.ClampToEdgeWrapping; sky.minFilter = T.LinearFilter; sky.generateMipmaps = false;
  const skyM = lin => new T.ShaderMaterial({
    side: T.BackSide, depthWrite: false, depthTest: !lin, fog: false, uniforms: { t: { value: sky }, nt: NIGHT }, vertexShader: 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);' + (lin ? '' : 'gl_Position.z=gl_Position.w*.99999;') + '}',
    fragmentShader: `uniform sampler2D t;uniform float nt;varying vec3 d;${NOISE}void main(){vec3 n=normalize(d);float el=asin(clamp(n.y,0.,1.))/1.5708;vec2 u=vec2(atan(n.x,-n.z)/6.2831853,max(el,.004));vec3 c=textureLod(t,vec2(fract(u.x),u.y),0.).rgb;
${lin ? 'c=pow(c,vec3(2.2));c=c/(1.02-c);c=min(c,vec3(12.));if(n.y<0.)c=mix(c,vec3(.16,.13,.115),smoothstep(0.,-.12,n.y));' : 'c=pow(c,vec3(1.10))*1.04;'}
vec3 ng=c*vec3(.045,.06,.12)${lin ? '' : '*2.4+vec3(.012,.018,.045)'};${lin ? '' : 'vec2 g=vec2(atan(n.x,-n.z)*cos(n.y),n.y)*260.;vec2 i=floor(g);ng+=vec3(.8,.9,1.)*smoothstep(.22,0.,length(fract(g)-.5))*step(.988,h1(i))*smoothstep(.1,.4,n.y)*h1(i+3.);'}c=mix(c,ng,nt);gl_FragColor=vec4(c,1.);}`
  });
  const dome = new T.Mesh(new T.SphereGeometry(8000, 40, 24), skyM(false)); dome.renderOrder = -10; dome.frustumCulled = false; scene.add(dome); D.dome = dome;
  const pm = new T.PMREMGenerator(R), es = new T.Scene(); es.add(new T.Mesh(new T.SphereGeometry(50, 32, 20), skyM(true)));
  D.env = () => { const e = pm.fromScene(es, 0, .1, 100).texture; const o = scene.environment; scene.environment = e; o && o.dispose(); }; D.env();
  // tog'lar (haqiqiy balandlik)
  {
    const p = [], c = [], ix = [], RR = 7600; tog.forEach(([a, e, h], i) => {
      const z = a * Math.PI / 180, x = Math.sin(z), y = -Math.cos(z), s = T.MathUtils.smoothstep(h, 1700, 3000), j = Math.sin(i * 12.9) * .5 + Math.sin(i * 4.1) * .5;
      const H = Math.max(8, e * RR * 1.25); p.push(x * RR, -30, y * RR, x * RR, H * .55, y * RR, x * RR, H, y * RR);
      const w = .5 + .5 * (x * -.986 + y * -.165), b = [.60 + .24 * w, .52 + .19 * w, .57 + .02 * w]; c.push(b[0] * 1.05, b[1] * 1.06, b[2] * 1.03, b[0] * .86, b[1] * .87, b[2] * .97, b[0] * (.80 + .16 * s + .03 * j), b[1] * (.81 + .19 * s + .03 * j), b[2] * (.93 + .12 * s));
      if (i) { const q = i * 3 - 3; for (const k of [0, 1]) ix.push(q + k, q + k + 3, q + k + 1, q + k + 1, q + k + 3, q + k + 4); }
    });
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('color', new T.Float32BufferAttribute(c, 3)); g.setIndex(ix);
    const m = new T.Mesh(g, new T.ShaderMaterial({ side: 2, uniforms: { nt: NIGHT }, vertexShader: 'attribute vec3 color;varying vec3 c;void main(){c=color;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'varying vec3 c;uniform float nt;void main(){gl_FragColor=vec4(mix(c,c*vec3(.07,.08,.14),nt),1.);}' })); m.frustumCulled = false; m.renderOrder = -9; D.dome.add(m);
  }

  // ===== yer =====
  let yerM;
  const TX = { asf: { value: asf }, ms: { value: maysa }, an: { value: asn }, yn: { value: yln }, y2: { value: yl2 }, yl: { value: yolka }, sv: { value: suvoq }, gs: { value: gisht }, gm: { value: ground }, nt: NIGHT };
  const L = (m, o) => { m.renderOrder = o; m.receiveShadow = true; scene.add(m); return m; };
  {
    const g = new T.PlaneGeometry(56000, 56000, 60, 60).rotateX(-Math.PI / 2).translate((X0 + X1) / 2, 0, (Z0 + Z1) / 2); const GL = `vec2 u=(vW.xz-gb.xy)/gb.zw;vec3 k=texture2D(gm,vec2(u.x,1.-u.y)).rgb;if(u.x<0.||u.x>1.||u.y<0.||u.y>1.)k=vec3(0.);
float n=vn(vW.xz*.09)*.6+vn(vW.xz*.41)*.4;vec3 g=texture2D(ms,vW.xz/5.3).rgb*texture2D(ms,vW.xz/37.).g*2.6;g*=vec3(.42,.72,.30)*(.7+.6*n);vec3 a=texture2D(asf,vW.xz/7.).rgb*mix(vec3(1.05,.95,.80),vec3(.72,.70,.66),smoothstep(.35,.65,n))*.95;vec3 y=mix(texture2D(yl,vW.xz/4.).rgb*.92,texture2D(y2,vW.xz/2.2).rgb*1.55,.55);float q1=vn(vW.xz*.021+7.),q2=vn(vW.xz*.017+31.),e0=(texture2D(ms,vW.xz/2.3).r-.5)*.22;vec3 so=vec3(.52,.41,.29)*(.6+2.2*texture2D(ms,vW.xz/2.9).g)*(.75+.5*n);a=mix(a*1.15,so,smoothstep(.44,.52,q1+e0));a=mix(a,g*vec3(1.25,1.1,1.05),smoothstep(.47,.55,q2+e0));
float e=(texture2D(ms,vW.xz/1.7).r-.5)*.5;C=mix(a,g,smoothstep(.45,.55,k.g+e*step(.1,k.g)));C=mix(C,y,smoothstep(.45,.55,k.r));float w=smoothstep(.45,.55,k.b);C=mix(C,vec3(.015,.045,.05),w);RG=mix(.95,.06,w);`;
    yerM = (t, x, z, w, h, k) => { const m = mat({ color: 0xffffff, roughness: .95 }, GL, { uni: { ...TX, gm: { value: t }, gb: { value: new T.Vector4(x, z, w, h) } }, fd: 'uniform sampler2D asf,ms,yl,y2,gm;uniform vec4 gb;' }); m.polygonOffset = true; m.polygonOffsetFactor = k; m.polygonOffsetUnits = k * 8; return m; };
    L(new T.Mesh(g, yerM(ground, X0, Z0, X1 - X0, Z1 - Z0, 3)), 0);
  }
  // lenta (yo'l, yo'lka)
  const lenta = () => ({ p: [], u: [], x: [] });
  function ribbon(o, v, w, ow, c0, c1, s0 = 0, LL = 0) {
    const n = v.length / 2, S = [0]; let len = 0; for (let i = 1; i < n; i++) { len += Math.hypot(v[2 * i] - v[2 * i - 2], v[2 * i + 1] - v[2 * i - 1]); S.push(len); } if (len < .5) return 0; LL = LL || len;
    const b0 = o.p.length / 3; for (let i = 0; i < n; i++) {
      const a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1); let dx = v[2 * b] - v[2 * a], dz = v[2 * b + 1] - v[2 * a + 1]; const l = Math.hypot(dx, dz) || 1; dx /= l; dz /= l; let k = 1; if (i && i < n - 1) { const ex = v[2 * i] - v[2 * i - 2], ez = v[2 * i + 1] - v[2 * i - 1], e = Math.hypot(ex, ez) || 1; k = 1 / Math.max(.6, (ex * dx + ez * dz) / e); }
      for (const s of [-1, 1]) { o.p.push(v[2 * i] - dz * s * w / 2 * k, 0, v[2 * i + 1] + dx * s * w / 2 * k); o.u.push(s * w / 2, s0 + S[i], w, LL * (ow ? 1 : -1)); } if (i < n - 1) { const q = b0 + i * 2; o.x.push(q, q + 1, q + 2, q + 1, q + 3, q + 2); }
    }
    for (const i of [c0 ? 0 : -1, c1 ? n - 1 : -1]) { if (i < 0) continue; const c = o.p.length / 3; o.p.push(v[2 * i], 0, v[2 * i + 1]); o.u.push(0, 0, 0, 0); for (let j = 0; j <= 12; j++) { const a = j / 12 * 6.2832; o.p.push(v[2 * i] + Math.cos(a) * w / 2, 0, v[2 * i + 1] + Math.sin(a) * w / 2); o.u.push(0, 0, 0, 0); if (j) o.x.push(c, c + j + 1, c + j); } }
    return len;
  }
  const geo = o => { const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(o.p, 3)); const n = new Float32Array(o.p.length); for (let i = 1; i < n.length; i += 3) n[i] = 1; g.setAttribute('normal', new T.BufferAttribute(n, 3)); g.setAttribute('uw', new T.Float32BufferAttribute(o.u, 4)); g.setIndex(o.x); return g; };
  onp("Yo'llar", .2); await past();
  const flat = (glsl, k) => { const m = mat({ color: 0xffffff, roughness: .9, side: 2 }, glsl, { uni: TX, vd: 'attribute vec4 uw;varying vec4 uL;', vm: 'uL=uw;', fd: 'uniform sampler2D asf,yl,ms,an,yn,y2;uniform float nt;' }); m.polygonOffset = true; m.polygonOffsetFactor = -k; m.polygonOffsetUnits = -k * 2; m.depthWrite = false; return m; };
  const SW = 3; D.SW = SW;
  const mYol = flat(`float n=vn(vW.xz*.35),n2=vn(vW.xz*.05+9.),z=uL.z,d=z>8.?abs(uL.x)-(z*.5-3.):9.,s=uL.y,kat=step(12.6,z),fa=clamp(length(vW-cameraPosition)/90.,0.,1.);
vec2 pu=z>0.?uL.xy:vW.xz;vec3 k=texture2D(yn,pu/1.9).rgb;vec3 p=texture2D(y2,pu/1.9).rgb*1.75*mix(vec3(1.06,.98,.90),vec3(1.,.80,.70),smoothstep(.55,.62,n2));p*=(.78+.42*n);float gr=smoothstep(.60,.80,vn(vW.xz*1.3)*.55+vn(vW.xz*.23)*.55)*smoothstep(.42,.24,k.b);
vec3 gz=texture2D(ms,vW.xz/2.1).rgb*texture2D(ms,vW.xz/17.).g*3.1*vec3(.50,.74,.33);p=mix(p,gz*.7,gr*.8);C=p;NB=(k.rg-.5)*vec2(1.5,-1.5)*(1.-fa);RG=.9;
vec3 tu=vec3(.46,.37,.27)*(.55+2.0*texture2D(ms,vW.xz/1.3).g)*(.8+.4*n);
if(kat>.5&&d<8.){float bd=step(d,1.42)*step(1.26,d);C=mix(C,vec3(.50,.47,.43)*(.75+.5*n)*(1.-.5*smoothstep(.46,.5,abs(fract(s)-.5))),bd);
float ot=smoothstep(.35,.62,vn(vW.xz*.9)*.6+n*.5);vec3 st=mix(tu,gz,ot);float a0=abs(d-.62);st=mix(st,vec3(.47,.45,.42)*(.7+.5*vn(vW.xz*5.))*(1.-.55*smoothstep(.47,.5,abs(fract(s/3.)-.5))),smoothstep(.31,.28,a0));float iw=smoothstep(.20,.17,a0);float wv=vn(vec2(s*1.6,d*7.));st=mix(st,mix(vec3(.035,.032,.028),vec3(.10,.085,.06),smoothstep(-.17,.17,d-.62)),iw);float sv=iw*smoothstep(.13,.10,a0);RG=mix(RG,.08,sv*step(d,1.26));NB=mix(NB,vec2(0.),step(d,1.42));if(d<1.26)C=st;C=mix(C,tu*.8,smoothstep(2.75,3.,d+.25*n-.1));}
else if(z>8.){float m=smoothstep(.30,.60,n*.6+vn(vW.xz*.11)*.55);C=mix(tu*1.05,gz,m*smoothstep(.2,.7,d));C=mix(C,vec3(.30,.285,.27)*(.8+.4*n),smoothstep(.55,.15,d+.35*n)*.8);NB=vec2(0.);}`, 2);
  const mRoad = flat(`float x=uL.x,s=uL.y,w=uL.z,L=abs(uL.w),ow=step(0.,uL.w);float aa=fwidth(x)*.7+.01;float n=vn(vW.xz*.7)*.5+vn(vW.xz*.06)*.5;float fa=clamp(length(vW-cameraPosition)/70.,0.,1.);vec3 a=texture2D(asf,vW.xz/5.).rgb;vec3 q1=texture2D(an,vW.xz/2.3).rgb,q2=texture2D(an,vW.zx/7.9).rgb;C=mix(a,vec3(.33),.35)*mix(vec3(.36,.355,.37),vec3(.50,.485,.47),n);C*=mix(.62+.76*q1.b,1.,fa)*(.80+.40*q2.b);NB=((q1.rg-.5)*1.5*(1.-fa)+(q2.rg-.5)*.7*(1.-.6*fa))*vec2(1.,-1.);RG=.84-.16*n;
if(w>0.){float ex=w*.5-abs(x);C=mix(C,vec3(.40,.34,.27)*(.7+.6*q1.b),smoothstep(.75,0.,ex+.5*vn(vW.xz*1.1)-.12)*.55);C*=1.-.30*smoothstep(.05,.0,abs(abs(x)-w*.25-.08*vn(vec2(s*.4,3.))-.02))*step(9.,w)*step(.35,vn(vec2(s*.09,w)));float ty=vn(vec2(x*5.,s*.045));C*=1.-.10*smoothstep(.45,.75,ty);}
if(w>7.4){float nl=max(1.,floor((ow>.5?w:w*.5)/3.3+.45)),lw=(ow>.5?w:w*.5)/nl;float xx=ow>.5?x+w*.5:abs(x);float gl=smoothstep(.55,.1,abs(abs(fract(xx/lw)-.5)*lw-.82));C*=1.-.17*gl;RG-=.13*gl;C*=1.-.13*smoothstep(.5,.0,abs(fract(xx/lw)-.5)*lw)*smoothstep(.3,.7,vn(vec2(s*.13,x)));float en=smoothstep(9.,10.,min(s,L-s));float la=abs(fract(xx/lw+.5)-.5)*lw;float inn=step(lw*.5,xx)*step(xx,lw*(nl-.5));
float ds=smoothstep(.09+aa,.09-aa*.3,la)*inn*step(.6,fract(s/8.));float ed=smoothstep(.09+aa,.09-aa*.3,abs(abs(x)-w*.5+.35));float ce=(1.-ow)*smoothstep(.08+aa,.08-aa*.3,abs(abs(x)-.16));
float mk=max(max(ds,ed*.8),ce)*en*(.55+.45*smoothstep(.25,.5,n+vn(vW.xz*9.)*.4));C=mix(C,vec3(.72,.71,.67),mk*min(1.,.16/aa+.25));}`, 4);
  // ===== binolar =====
  onp('Binolar', .3); await past();
  const WALL = `float id=floor(aB.x*255.+.5)/255.,kd=step(39.,aB.y),hh=aB.y,bs=aB.z,wl=step(-.5,aU.y)*step(abs(vNW.y),.5);float s=aU.x,L=aU.y,z=vW.y-bs;float r1=h1(vec2(floor(id*255.+.5),1.)),r2=h1(vec2(floor(id*255.+.5),2.));vec2 tu=vec2(s,vW.y);
float n=vn(tu*.35+id*90.),far=clamp(length(vW-cameraPosition)/260.,0.,1.);
if(wl<.5){vec3 b=r1<.45?vec3(.40,.385,.37):(r1<.7?vec3(.36,.20,.14):(r1<.85?vec3(.22,.30,.40):vec3(.30,.36,.30)));if(hh>9.)b=vec3(.34,.33,.32);if(aU.y<-.5){float q=h1(vec2(floor(id*255.+.5),5.));b=q<.34?vec3(.42,.41,.40):q<.55?vec3(.44,.17,.11):q<.70?vec3(.16,.30,.46):q<.82?vec3(.16,.34,.24):vec3(.45,.36,.27);if(id>.999)b=vec3(.07,.42,.50);float rb=abs(fract(aU.x*2.2)-.5);b*=mix(.72,1.08,smoothstep(.02,.16,rb))*(.86+.2*step(.5,fract(length(vW.xz)*.31+id*9.)));RG=.6;}else RG=.85;C=b*(.75+.5*vn(vW.xz*.5))*(.8+.35*vn(vW.xz*.08));}
else{vec3 w;if(r1<.30)w=vec3(.78,.70,.57);else if(r1<.52)w=vec3(.80,.78,.73);else if(r1<.70)w=vec3(.72,.58,.43);else if(r1<.80)w=vec3(.62,.61,.60);else w=vec3(.80,.70,.50);vec3 pl=texture2D(sv,tu/5.).rgb/.40;w*=pl*(.82+.3*n);if(hh<7.){float q=h1(vec2(floor(id*255.+.5),8.));vec3 z2=q<.24?vec3(.86,.85,.81):q<.40?vec3(.80,.66,.46):q<.52?vec3(.62,.72,.76):q<.62?vec3(.68,.74,.60):q<.74?vec3(.76,.56,.44):vec3(.78,.72,.62);w=z2*pl*(.82+.3*n);w=mix(w,z2*vec3(.45,.42,.42),step(z,.55));}if((r1>.80&&r1<.92)||(hh<7.&&r2>.72))w=texture2D(gs,vec2(s,vW.y)/2.4).rgb*vec3(2.3,1.9,1.7);
if(vW.x>-3062.&&vW.x<-2790.&&vW.z>735.&&vW.z<968.){float q=h1(vec2(floor(id*255.+.5),21.));w=(q<.2?vec3(.80,.36,.34):q<.4?vec3(.88,.70,.36):q<.6?vec3(.36,.58,.72):q<.8?vec3(.84,.80,.74):vec3(.44,.64,.50))*pl*(.85+.3*n);w=mix(w,vec3(.90,.88,.84),step(.86,fract(z/3.1))*.9);}
w*=mix(.74,1.,smoothstep(0.,1.4,z+.5*n));w*=1.-.22*smoothstep(.5,.8,vn(vec2(s*2.2,vW.y*.25)))*smoothstep(-5.,2.,z-hh+4.);
float fh=kd>.5?3.6:(hh<7.?3.1:3.),cw=kd>.5?1.7:(hh<7.?3.4:3.05),nf=max(1.,floor((L-.4)/cw)),qx=s/max(L,.1)*nf,qy=(z-(hh<7.?.2:.7))/fh;vec2 c=floor(vec2(qx,qy)),f=fract(vec2(qx,qy));float W=L/nf;vec2 aa=clamp(fwidth(vec2(qx,qy))*.8,0.,.5);
float rr=h1(c+id*311.),r3=h1(c+id*173.+7.),bal=step(h1(vec2(c.x+id*77.,3.)),.34)*step(9.,hh)*(1.-kd);float x0=mix(mix(.24,.05,bal),.03,kd),y0=mix(mix(.30,.34,bal),.10,kd),y1=mix(mix(.80,.90,bal),.995,kd);
float ok=step(1.9,L)*step(0.,qy)*step((c.y+1.)*fh+.3,hh+.5*kd)*max(step(7.,hh),step(rr,.62));
float shop=step(9.,hh)*step(h1(vec2(floor(id*255.),floor(s/9.))),.55)*step(z,3.5)*(1.-kd)*step(5.,L);
float in_=smoothstep(x0-aa.x,x0+aa.x,f.x)*smoothstep(1.-x0+aa.x,1.-x0-aa.x,f.x)*smoothstep(y0-aa.y,y0+aa.y,f.y)*smoothstep(y1+aa.y,y1-aa.y,f.y)*ok;
float wx=(f.x-x0)/(1.-2.*x0),wy=(f.y-y0)/(y1-y0),np=mix(2.,4.,bal);float fr=max(smoothstep(.46-aa.x*3.,.5,abs(fract(wx*np)-.5)),max(smoothstep(.05+aa.y*2.,.02,wy),smoothstep(.95-aa.y*2.,.98,wy)))*(1.-kd);
vec3 pn=mix(vec3(.72,.70,.64),vec3(.50,.55,.58),step(.5,r2));w=mix(w,pn*(.85+.3*n),bal*ok*step(f.y,y0)*step(.03,f.y)*.8);w*=1.-.35*ok*step(.5,1.-kd)*smoothstep(y0-.10,y0-.02,f.y)*step(f.y,y0)*step(x0,f.x)*step(f.x,1.-x0)*(1.-far);
float ac=step(.62,r3)*(1.-bal)*(1.-kd)*ok*step(abs((f.x-.88)*W),.36)*step(abs((f.y-.16)*fh),.25);w=mix(w,vec3(.72)*(.7+.3*step(.18,length(vec2((f.x-.90)*W,(f.y-.16)*fh)))),ac);
float lit=step(1.-mix(.10,.62,nt)*(kd>.5?.5:1.),rr);vec3 lc=mix(vec3(1.,.60,.26),vec3(1.,.82,.58),h1(c+3.));float cu=step(.45,h1(c+id*31.));vec3 gl=mix(vec3(.030,.040,.050),vec3(.34,.30,.25)*(.7+.4*sin(wx*40.)),cu*.55*(1.-kd));
vec3 wc=mix(gl,vec3(.74,.74,.72),fr);if(shop>.5){float sf=fract(s/3.);in_=step(.35,z)*step(z,2.75)*smoothstep(.02,.03,sf)*smoothstep(.98,.97,sf);fr=0.;lit=step(.35-.3*nt,h1(vec2(floor(s/9.),id*77.)));wc=vec3(.04);lc=vec3(1.,.80,.55);w=mix(w,vec3(.20,.19,.19),step(z,3.3)*step(z,3.4));}
C=mix(w,wc,in_);float g=in_*(1.-fr);RG=mix(.88,kd>.5?.06:.12,g);MT=g*mix(0.,.55,kd);if(kd>.5)C=mix(mix(vec3(.55,.56,.57),vec3(.16),step(.5,r2)),mix(vec3(.10,.15,.20),vec3(.16,.19,.21),r3),in_);
EM=lc*g*lit*mix(.55,1.5,nt)*(.35+.9*h1(c+9.))*(shop>.5?1.:mix(1.,.4,cu));C*=mix(.62,1.,smoothstep(0.,2.5,vW.y));}`;
  const bopt = { uni: TX, fd: 'uniform sampler2D sv,gs;uniform float nt;' };
  const mB = mat({ color: 0xffffff, roughness: .85, side: 2 }, WALL, { ...bopt, vd: 'attribute vec3 aB;attribute vec2 aU;varying vec3 vB;varying vec2 vU;', vm: 'vB=aB;vU=aU;' }); // varying nomlari pastda almashtiriladi
  { const o = mB.onBeforeCompile; mB.onBeforeCompile = q => { o(q); q.fragmentShader = q.fragmentShader.replace(/\baB\b/g, 'vB').replace(/\baU\b/g, 'vU'); }; }
  D.solid = {};
  // to'rt burchakli past uylarga nishab tom
  function nishab(o, e, h, id, m) {
    const P = [0, 1, 2, 3].map(i => [e[2 * i], e[2 * i + 1]]), d = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]); let A = d(P[0], P[1]), B = d(P[1], P[2]); if (B > A) { P.push(P.shift());[A, B] = [B, A]; } if (B > 15 || B < 3 || A > 45 || Math.abs(d(P[2], P[3]) - A) > A * .3 || Math.abs(d(P[3], P[0]) - B) > B * .3) return false;
    const c = [(P[0][0] + P[1][0] + P[2][0] + P[3][0]) / 4, (P[0][1] + P[1][1] + P[2][1] + P[3][1]) / 4], q = P.map(p => { const l = d(p, c) || 1, k = 1 + .5 / l; return [c[0] + (p[0] - c[0]) * k, h - .12, c[1] + (p[1] - c[1]) * k]; }), t = h + Math.min(2.6, B * (.2 + (id % 7) * .018)), mid = (a, b) => [(a[0] + b[0]) / 2, (a[2] + b[2]) / 2], u = mid(q[3], q[0]), v = mid(q[1], q[2]), hip = id % 3 ? Math.min(.42, B * .45 / A) : .02, R1 = [u[0] + (v[0] - u[0]) * hip, t, u[1] + (v[1] - u[1]) * hip], R2 = [v[0] + (u[0] - v[0]) * hip, t, v[1] + (u[1] - v[1]) * hip];
    for (const F of [[q[0], q[1], R2, R1], [q[1], q[2], R2], [q[2], q[3], R1, R2], [q[3], q[0], R1]]) { const a = F[0], b = F[1], w = F[2], ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = w[0] - a[0], vy = w[1] - a[1], vz = w[2] - a[2]; let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; const l = Math.hypot(nx, ny, nz) * (ny < 0 ? -1 : 1) || 1, s = o.p.length / 3, L = Math.hypot(ux, uz); F.forEach((p, i) => { o.p.push(...p); o.n.push(nx / l, ny / l, nz / l); o.b.push(id / 255, h - m, m); o.u.push(i == 0 ? 0 : i == 1 ? L : i == 2 && F.length == 4 ? L * (1 - hip) : L * hip, -1); }); o.x.push(s, s + 1, s + 2); if (F.length == 4) o.x.push(s, s + 2, s + 3); }
    return true;
  }
  function gumbaz(o, e, h, m) { const n = e.length / 2; let cx = 0, cz = 0, R = 0; for (let i = 0; i < n; i++) { cx += e[2 * i] / n; cz += e[2 * i + 1] / n; } for (let i = 0; i < n; i++) R += Math.hypot(e[2 * i] - cx, e[2 * i + 1] - cz) / n; const H = Math.min(R * .62, 22), s0 = o.p.length / 3, S = 8; for (let t = 0; t <= S; t++) { const a = t / S * Math.PI / 2, k = Math.cos(a), y = h + Math.sin(a) * H; for (let i = 0; i < n; i++) { const dx = e[2 * i] - cx, dz = e[2 * i + 1] - cz, l = Math.hypot(dx, dz) || 1; o.p.push(cx + dx * k, y, cz + dz * k); const ny = Math.max(.52, Math.sin(a)); const q = Math.sqrt(1 - ny * ny); o.n.push(dx / l * q, ny, dz / l * q); o.b.push(1, h - m, m); o.u.push(i / n * 40, -1); } } for (let t = 0; t < S; t++) for (let i = 0; i < n; i++) { const j = (i + 1) % n, a = s0 + t * n + i, b = s0 + t * n + j; o.x.push(a, b, b + n, a, b + n, a + n); } }
  // bo'lakdagi binolar
  function binolar(k, list, G) {
    const o = { p: [], n: [], b: [], u: [], x: [] }, sol = [], signs = [];
    for (const b of list) {
      const m = b[0], h = b[1], id = b[2], e = b[3];
      for (let r = 3; r < b.length; r++) { const v = b[r], n = v.length / 2; for (let i = 0; i < n; i++) { const j = (i + 1) % n, ax = v[2 * i], az = v[2 * i + 1], bx = v[2 * j], bz = v[2 * j + 1], l = Math.hypot(bx - ax, bz - az); if (l < .1) continue; const nx = (bz - az) / l, nz = -(bx - ax) / l, q = o.p.length / 3; o.p.push(ax, m, az, bx, m, bz, bx, h, bz, ax, h, az); for (let t = 0; t < 4; t++) { o.n.push(nx, 0, nz); o.b.push(id / 255, h - m, m); } o.u.push(0, l, l, l, l, l, 0, l); o.x.push(q, q + 2, q + 1, q, q + 3, q + 2); if (m < 2.5) sol.push(ax, az, bx, bz, h); if (r == 3 && h > 5 && l > 11 && m < 1) signs.push([ax, az, bx, bz, nx, nz, l, h]); } }
      const P2 = v => { const a = []; for (let i = 0; i < v.length; i += 2) a.push(new T.Vector2(v[i], v[i + 1])); return a; }, con = P2(e), hol = b.slice(4).map(P2), all = con.concat(...hol), q = o.p.length / 3;
      if (id == 255) gumbaz(o, e, h, m); else if (e.length == 8 && h < 8.5 && m < 1 && b.length == 4 && nishab(o, e, h, id, m)) continue; const tri = T.ShapeUtils.triangulateShape(con, hol); for (const a of all) { o.p.push(a.x, h, a.y); o.n.push(0, 1, 0); o.b.push(id / 255, h - m, m); o.u.push(0, 0); } for (const t of tri) o.x.push(q + t[0], q + t[1], q + t[2]);
    }
    D.solid[k] = sol; if (!o.x.length) return signs; const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(o.p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(o.n, 3)); g.setAttribute('aB', new T.Float32BufferAttribute(o.b, 3)); g.setAttribute('aU', new T.Float32BufferAttribute(o.u, 2)); g.setIndex(o.x); const m = new T.Mesh(g, mB); m.castShadow = m.receiveShadow = true; G.add(m); return signs;
  }
  // uzoqdagi binolar
  {
    const U = M.U, n = U.length, CAP = lite ? 9000 : 26000, FR = lite ? 2600 : 5200, g = new T.BoxGeometry(1, 1, 1), A = new T.InstancedBufferAttribute(new Float32Array(CAP * 4), 4).setUsage(T.DynamicDrawUsage), mt = mat({ color: 0xffffff, roughness: .85 }, WALL, { ...bopt, vd: 'attribute vec4 aC;varying vec3 vB;varying vec2 vU;', vm: 'vB=vec3(aC.x,aC.y,0.);{float zz=step(.5,abs(normal.z));float l=mix(aC.w,aC.z,zz);vU=vec2(uv.x*l,l);}' });
    { const f = mt.onBeforeCompile; mt.onBeforeCompile = q => { f(q); q.fragmentShader = q.fragmentShader.replace(/\baB\b/g, 'vB').replace(/\baU\b/g, 'vU'); }; mt.customProgramCacheKey = () => 'uzoq'; }
    const m = new T.InstancedMesh(g, mt, CAP), a = m.instanceMatrix.array; m.instanceMatrix.setUsage(T.DynamicDrawUsage); g.setAttribute('aC', A); m.frustumCulled = false; m.count = 0; scene.add(m);
    const X = new Float32Array(n), Z = new Float32Array(n), KK = new Uint32Array(n); U.forEach((u, i) => { X[i] = X0 + u[0] / 2; Z[i] = Z0 + u[1] / 2; KK[i] = ck(X[i], Z[i]); });
    D.farUpd = (x, z) => { let c = 0; for (let i = 0; i < n && c < CAP; i++) { const dx = X[i] - x, dz = Z[i] - z; if (dx > FR || dx < -FR || dz > FR || dz < -FR || D.built[KK[i]]) continue; const u = U[i], h = u[4] / 2; if (dx * dx + dz * dz > FR * FR * (h > 25 ? 1 : .3)) continue; const w = u[2] / 2, l = u[3] / 2, r = u[5] / 100, co = Math.cos(r), si = Math.sin(r), o = c * 16; a[o] = co * w; a[o + 2] = -si * w; a[o + 5] = h; a[o + 8] = si * l; a[o + 10] = co * l; a[o + 12] = X[i]; a[o + 13] = h / 2; a[o + 14] = Z[i]; a[o + 15] = 1; A.array.set([(i * 37 % 255) / 255, h, w, l], c * 4); c++; } m.count = c; m.instanceMatrix.needsUpdate = A.needsUpdate = true; };
  }

  // ===== do'kon yozuvlari =====
  onp("Do'konlar va chiroqlar", .5); await past(); let yozuv;
  {
    const W = [['NON · SOMSA', '#b3261e', '#fff'], ['DORIXONA', '#0f7a43', '#fff'], ['CHOYXONA', '#7a4a12', '#ffe9b0'], ['OSH MARKAZI', '#d97a00', '#fff'], ['SARTAROSHXONA', '#1d3f8a', '#fff'], ['GULLAR', '#b02a6b', '#fff'], ['KITOBLAR', '#274b3a', '#f4e7c3'], ['SUPERMARKET', '#e33b2e', '#fff'], ['MEBEL', '#3a3a3a', '#ffd98a'], ['KAFE', '#5b3423', '#fff'], ['TELEFONLAR', '#0c6fb8', '#fff'], ['OPTIKA', '#ffffff', '#1a57a5'], ['SHASHLIK', '#8c1c13', '#ffd54a'], ['KIYIMLAR', '#222', '#fff'], ['MUZQAYMOQ', '#38b6d8', '#fff'], ['AVTO QISMLAR', '#f2c200', '#222']];
    const c = document.createElement('canvas'); c.width = c.height = 1024; const x = c.getContext('2d'); x.textAlign = 'center'; x.textBaseline = 'middle'; W.forEach(([t, b, f], i) => { const X = (i % 2) * 512, Y = (i >> 1) * 128; x.fillStyle = b; x.fillRect(X, Y, 512, 128); x.fillStyle = f; let s = 74; do x.font = `700 ${s--}px "Golos Text",Arial,sans-serif`; while (x.measureText(t).width > 460); x.fillText(t, X + 256, Y + 68); });
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8;
    const m = new T.MeshStandardMaterial({ map: t, emissiveMap: t, emissive: 0xffffff, emissiveIntensity: .38, roughness: .5, side: 2 }); D.signM = m;
    // faqat katta yo'lga qaragan devorlar
    yozuv = (signs, G) => { const g = { p: [], n: [], u: [], x: [] }; for (const [ax, az, bx, bz, nx, nz, l, h] of signs) { const mx = (ax + bx) / 2, mz = (az + bz) / 2; let ok = 0; for (const d of [9, 17, 25]) if (!ok) ok = D.onRoad(mx + nx * d, mz + nz * d, 4, 6); if (!ok) continue; const N = Math.min(4, Math.floor(l / 14) || 1); for (let i = 0; i < N; i++) { if (rnd() < .3) continue; const u = (i + .5) / N, w = 5.2, H = 1.3, y = h > 9 ? 3.95 : Math.min(3.4, h - 1), dx = (bx - ax) / l, dz = (bz - az) / l, cx = ax + (bx - ax) * u + nx * .14, cz = az + (bz - az) * u + nz * .14, b = g.p.length / 3, s = Math.floor(rnd() * 16), U = (s % 2) * .5, Y = 1 - ((s >> 1) + 1) / 8; for (const [a, e] of [[-1, 0], [1, 0], [1, 1], [-1, 1]]) { g.p.push(cx + dx * a * w / 2, y + e * H - H / 2, cz + dz * a * w / 2); g.n.push(nx, 0, nz); g.u.push(U + (a < 0 ? .498 : .002), Y + e * .125); } g.x.push(b, b + 1, b + 2, b, b + 2, b + 3); } } if (!g.x.length) return; const q = new T.BufferGeometry(); q.setAttribute('position', new T.Float32BufferAttribute(g.p, 3)); q.setAttribute('normal', new T.Float32BufferAttribute(g.n, 3)); q.setAttribute('uv', new T.Float32BufferAttribute(g.u, 2)); q.setIndex(g.x); G.add(new T.Mesh(q, m)); };
  }

  // ===== chiroq ustunlari =====
  D.lamps = [];
  {
    const LB = {}, CAP = lite ? 1100 : 2600; let lid = 0; D.lampBy = LB;
    D.lampMk = k => { if (LB[k]) return; const o = LB[k] = [], occ = []; near9(k, q => { if (q != k && LB[q]) occ.push(...LB[q]); }); for (const [r, v] of PC[k] || []) { if (r[0] > 5) continue; const w = r[1], ow = r[2]; let need = 14; for (let i = 0; i < v.length - 2; i += 2) { const ax = v[i], az = v[i + 1], dx = v[i + 2] - ax, dz = v[i + 3] - az, l = Math.hypot(dx, dz); if (l < .1) continue; let s = need; for (; s < l; s += 32) for (const sd of ow ? [1] : [1, -1]) { const e = w / 2 + .9, x = ax + dx / l * s - dz / l * e * sd, z = az + dz / l * s + dx / l * e * sd; if (occ.some(q => Math.abs(q.x - x) < 12 && Math.abs(q.z - z) < 12) || D.onRoad(x, z, .4)) continue; const q = { id: lid++, x, z, dx: dz / l * sd, dz: -dx / l * sd, f: 0 }; occ.push(q); o.push(q); } need = s - l; } } };
    const G = []; const add = (g, m) => { g.applyMatrix4(m); G.push(g); }; add(new T.CylinderGeometry(.06, .11, 8.6, 7), new T.Matrix4().makeTranslation(0, 4.3, 0)); add(new T.CylinderGeometry(.045, .05, 2.3, 6), new T.Matrix4().makeRotationZ(1.35).setPosition(1.05, 8.75, 0)); add(new T.BoxGeometry(.75, .12, .3), new T.Matrix4().makeTranslation(2.3, 8.98, 0)); add(new T.CylinderGeometry(.17, .2, .9, 8), new T.Matrix4().makeTranslation(0, .45, 0));
    const g = birlash(G); const mt = mat({ color: 0x4a4d50, roughness: .5, metalness: .5 }, 'float t=step(8.85,vL.y)*step(1.9,vL.x)*step(vNW.y,-.5);EM=t*vec3(1.,.72,.40)*mix(2.,7.,nt);', { uni: TX, fd: 'uniform float nt;' });
    const m = new T.InstancedMesh(g, mt, CAP), o = new T.Object3D(); D.lampM = m; D.lampSet = l => { if (l.ix < 0) return; const i = l.ix; o.position.set(l.x, 0, l.z); o.rotation.set(0, Math.atan2(-l.dz, l.dx), 0); if (l.f) { o.rotation.order = 'YZX'; o.rotation.set(0, l.fa, -Math.min(1.5, l.f)); } else o.rotation.order = 'XYZ'; o.updateMatrix(); m.setMatrixAt(i, o.matrix); }; m.count = 0; m.frustumCulled = false; m.castShadow = true; scene.add(m);
    // nur dog'lari
    const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), q = x.createRadialGradient(32, 32, 0, 32, 32, 32); q.addColorStop(0, '#fff'); q.addColorStop(.15, 'rgba(255,255,255,.55)'); q.addColorStop(.45, 'rgba(255,255,255,.12)'); q.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = q; x.fillRect(0, 0, 64, 64); D.glow = new T.CanvasTexture(c);
    const pg = new T.BufferGeometry(); pg.setAttribute('position', new T.BufferAttribute(new Float32Array(CAP * 3), 3)); D.lampG = new T.Points(pg, new T.PointsMaterial({ map: D.glow, color: 0xffb060, size: 3.4, transparent: true, opacity: .5, depthWrite: false, blending: T.AdditiveBlending, fog: false })); D.lampG.frustumCulled = false; scene.add(D.lampG);
    // tunda yerga tushgan yorug'lik
    const lg = new T.PlaneGeometry(17, 17).rotateX(-Math.PI / 2), lm = new T.MeshBasicMaterial({ map: D.glow, color: 0xff9c4a, transparent: true, opacity: 0, depthWrite: false, blending: T.AdditiveBlending, fog: false, polygonOffset: true, polygonOffsetFactor: -8, polygonOffsetUnits: -16 }); const li = new T.InstancedMesh(lg, lm, CAP); li.count = 0;
    D.lampUpd = (x, z) => { for (const l of D.lamps) l.ix = -1; const c = []; for (const k in D.built) for (const l of LB[k] || []) { l.d = Math.hypot(l.x - x, l.z - z); if (l.d < 800) c.push(l); } if (c.length > CAP) { c.sort((a, b) => a.d - b.d); c.length = CAP; } D.lamps = c; const p = pg.attributes.position; c.forEach((l, i) => { l.ix = i; D.lampSet(l); p.setXYZ(i, l.x + l.dx * 2.3, l.f ? -50 : 8.9, l.z + l.dz * 2.3); o.rotation.set(0, 0, 0); o.position.set(l.x + l.dx * 2.6, l.f ? -5 : .03, l.z + l.dz * 2.6); o.updateMatrix(); li.setMatrixAt(i, o.matrix); }); m.count = li.count = c.length; pg.setDrawRange(0, c.length); p.needsUpdate = m.instanceMatrix.needsUpdate = li.instanceMatrix.needsUpdate = true; }; li.renderOrder = 7; li.frustumCulled = false; li.visible = false; scene.add(li); D.lampL = li;
  }

  // ===== daraxtlar =====
  onp('Daraxtlar', .6); await past(); let daraxt;
  {
    const by = {}, inf = new Float32Array(M.nt * 4); D.trees = inf; D.treeBy = by;
    // bitta daraxt modeli (balandligi 1 ga teng)
    const G = [], cards = []; const br = (a, b, r0, r1, sg = 5) => { const d = b.clone().sub(a), g = new T.CylinderGeometry(r1, r0, d.length(), sg, 1, true); g.applyMatrix4(new T.Matrix4().makeRotationFromQuaternion(new T.Quaternion().setFromUnitVectors(V(0, 1, 0), d.normalize())).setPosition(a.clone().add(b).multiplyScalar(.5))); G.push(g); };
    br(V(0, 0, 0), V(.01, .34, 0), .026, .018, 7); for (let i = 0; i < 5; i++) { const a = i * 1.257 + .4; br(V(.01, .30 + .02 * i, 0), V(Math.cos(a) * .2, .62, Math.sin(a) * .2), .013, .004); }
    const cen = V(0, .66, 0); const cp = [], cn = [], cu = [], cx = []; let N = 84; for (let i = 0; i < N; i++) { const y = 1 - 2 * (i + .5) / N, r = Math.sqrt(1 - y * y), a = i * 2.39996, k = i % 4 ? .92 : .5, p = V(Math.cos(a) * r * .31 * k * (1 + .22 * Math.sin(a * 3 + y * 4)), .66 + y * .29 * k, Math.sin(a) * r * .31 * k * (1 + .22 * Math.cos(a * 2 + y * 5))), q = new T.Quaternion().setFromEuler(new T.Euler((rnd() - .5) * 1.4, rnd() * 6.28, (rnd() - .5) * 1.2)), s = .105 + .045 * rnd(), b = cp.length / 3; for (const [u, v] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const c = V(u * s, v * s, 0).applyQuaternion(q).add(p), nn = c.clone().sub(V(0, .56, 0)).normalize(); cp.push(...c); cn.push(...nn); cu.push(u * .5 + .5, v * .5 + .5); } cx.push(b, b + 1, b + 2, b, b + 2, b + 3); }
    const lg = new T.BufferGeometry(); lg.setAttribute('position', new T.Float32BufferAttribute(cp, 3)); lg.setAttribute('normal', new T.Float32BufferAttribute(cn, 3)); lg.setAttribute('uv', new T.Float32BufferAttribute(cu, 2)); lg.setIndex(cx); const tg = birlash(G);
    barg.wrapS = barg.wrapT = T.ClampToEdgeWrapping;
    const LF = `{float id=h1(floor(vI*3.));C*=mix(vec3(1.0,1.12,.75),vec3(1.3,1.12,.62),id)*1.35;C*=mix(.5,1.12,smoothstep(.36,.92,vL.y));RG=.75;float bk=pow(max(0.,dot(normalize(vW-cameraPosition),sunD)),3.);EM=C*vec3(1.,.72,.30)*(.16+.65*bk)*(1.-nt)*smoothstep(.45,.9,vL.y);}`;
    const TM = D.time = { value: 0 }, wind = 'vI=(instanceMatrix*vec4(0.,0.,0.,1.)).xz;transformed.xz+=vec2(sin(tm*1.7+vI.x+position.y*7.),cos(tm*1.3+vI.y+position.x*9.))*.0035*step(.3,position.y);';
    const opt = { uni: { ...TX, tm: TM, sunD: { value: SUN } }, nf: 1, vd: 'uniform float tm;varying vec2 vI;', vm: wind, fd: 'uniform float nt;uniform vec3 sunD;' };
    const leafM = mat({ map: barg, alphaTest: .42, side: 2, roughness: .8 }, LF, opt); leafM.shadowSide = 2; const barkM = mat({ color: 0x57503f, roughness: .95 }, 'C*=.7+.6*vn(vec2(vW.x*9.+vW.z*9.,vW.y*2.));', opt);
    const NEAR = D.treeN = 420, near = [new T.InstancedMesh(tg, barkM, NEAR), new T.InstancedMesh(lg, leafM, NEAR)]; near.forEach(m => { m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.count = 0; scene.add(m); });
    // uzoqdan ko'rinish: shu daraxtning o'zi rasmga tushiriladi
    const rt = new T.WebGLRenderTarget(256, 256, { generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter }); { const s2 = new T.Scene(), cam = new T.OrthographicCamera(-.5, .5, 1, 0, -2, 2); const a = new T.Mesh(tg, new T.MeshBasicMaterial({ color: 0x5b4c3c })), b = new T.Mesh(lg, new T.MeshBasicMaterial({ map: barg, alphaTest: .4, side: 2 })); s2.add(a, b); const c0 = new T.Color(); R.getClearColor(c0); const al = R.getClearAlpha(); R.setClearColor(0x3b4a1c, 0); R.setRenderTarget(rt); R.clear(); R.render(s2, cam); R.setRenderTarget(null); R.setClearColor(c0, al); }
    const fp = [], fn = [], fu = [], fx = []; for (let k = 0; k < 2; k++) { const a = k * Math.PI / 2, b = fp.length / 3; for (const [u, v] of [[-.5, 0], [.5, 0], [.5, 1], [-.5, 1]]) { fp.push(Math.cos(a) * u, v, Math.sin(a) * u); const nn = V(Math.cos(a) * u * 1.6, v - .45, Math.sin(a) * u * 1.6).normalize(); fn.push(...nn); fu.push(u + .5, v); } fx.push(b, b + 1, b + 2, b, b + 2, b + 3); }
    const fg = new T.BufferGeometry(); fg.setAttribute('position', new T.Float32BufferAttribute(fp, 3)); fg.setAttribute('normal', new T.Float32BufferAttribute(fn, 3)); fg.setAttribute('uv', new T.Float32BufferAttribute(fu, 2)); fg.setIndex(fx);
    const NR = { value: V(0, 0, 0) }; const farM = mat({ map: rt.texture, alphaTest: .32, side: 2, roughness: .9 }, LF, { ...opt, uni: { ...opt.uni, nr: NR }, vd: opt.vd + 'uniform vec3 nr;', vm: 'vI=(instanceMatrix*vec4(0.,0.,0.,1.)).xz;if(distance(vI,nr.xy)<nr.z)transformed*=0.;' });
    const o = new T.Object3D(); daraxt = (k, G) => { const l = by[k]; if (!l || !l.length) return; const m = new T.InstancedMesh(fg, farM, l.length); l.forEach((i, j) => { o.position.set(inf[i * 4], 0, inf[i * 4 + 1]); o.scale.setScalar(inf[i * 4 + 2]); o.rotation.y = inf[i * 4 + 3]; o.updateMatrix(); m.setMatrixAt(j, o.matrix); }); m.receiveShadow = true; m.computeBoundingSphere(); G.add(m); };
    let lx = 1e9, lz = 1e9; D.treeUpd = (x, z, rad, force) => {
      if (!force && !D.treeNew && Math.hypot(x - lx, z - lz) < 14) return; D.treeNew = 0; lx = x; lz = z; const c = []; const K = new Set(); for (const a of [-rad, 0, rad]) for (const b of [-rad, 0, rad]) K.add(ck(x + a, z + b)); for (const k of K) for (const i of by[k] || []) { const d = Math.hypot(inf[i * 4] - x, inf[i * 4 + 1] - z); if (d < rad) c.push([d, i]); } c.sort((a, b) => a[0] - b[0]); const r = c.length > NEAR ? c[NEAR][0] - .01 : rad; let q = 0; for (const [d, i] of c) { if (d >= r || q >= NEAR) break; o.position.set(inf[i * 4], 0, inf[i * 4 + 1]); o.scale.setScalar(inf[i * 4 + 2]); o.rotation.y = inf[i * 4 + 3]; o.updateMatrix(); near[0].setMatrixAt(q, o.matrix); near[1].setMatrixAt(q++, o.matrix); } near.forEach(m => { m.count = q; m.instanceMatrix.needsUpdate = true; }); NR.value.set(x, z, r);
    };
  }
  onp('Teleminora va mehmonxona', .7); await past(); belgilar(scene, TX);

  // ===== bo'laklab yuklash: faqat o'yinchi atrofidagi shahar xotirada turadi =====
  const HD = D.HD = {}, RAD = lite ? 620 : 1000; D.built = {}; D.ver = 0; let off = {}, acc = 0; for (const k in M.rg) { off[k] = acc; acc += M.rg[k]; }
  const hk = k => { const a = k % NX, b = (k - a) / NX; return Math.floor(a / RC) + '_' + Math.floor(b / RC); };
  async function hudud(q) {
    const H = HD[q] = { ok: 0, B: {}, S: {}, F: {} }, [i, j] = q.split('_').map(Number), ox = X0 + i * M.rs, oz = Z0 + j * M.rs; Object.assign(H, { ox, oz }); if (M.rg[q] === undefined) { H.ok = 1; return; }
    let d; for (let t = 0; t < 4 && !d; t++) try { const r = await fetch(`sh/h_${q}.json`); if (r.ok) d = await r.json(); } catch { } finally { if (!d) await new Promise(r => setTimeout(r, 900)); }
    if (HD[q] != H) return; if (!d) { delete HD[q]; return; }
    for (const b of d.B) (H.B[b[0]] || (H.B[b[0]] = [])).push(b); for (const n of 'SF') for (const r of d[n]) (H[n][r[0]] || (H[n][r[0]] = [])).push([r[1] / 10, und(r, 2, ox, oz)]);
    let x = 0, z = 0, e = off[q]; for (let t = 0; t < d.T.length; t += 2, e++) { x += d.T[t]; z += d.T[t + 1]; let X = ox + x / 5, Z = oz + z / 5; if (X < -2560 && X > -2980 && Z > -486 && Z < 945) { if (X < -2938 && Z > 924 && Z < 938) Z += 14; else if (X > -2762 && X < -2722 && Z > 816 && Z < 852) Z += Z < 834 ? -18 : 18; else if (X > -2620 && X < -2572 && Z < -436) X += X < -2596 ? -24 : 24; } const k = ck(X, Z), r = Math.abs(Math.sin(X * 12.9898 + Z * 78.233) * 43758.5453) % 1; D.trees.set([X, Z, 5.8 + 5.4 * r, r * 977 % 6.283], e * 4); (D.treeBy[k] || (D.treeBy[k] = [])).push(e); }
    H.ok = 1; const t = await tex(`sh/h_${q}.jpg`, false); if (HD[q] != H) { t.dispose(); return; } t.wrapS = t.wrapT = T.ClampToEdgeWrapping; H.t = t;
    const m = H.m = new T.Mesh(new T.PlaneGeometry(M.rs, M.rs, 3, 3).rotateX(-Math.PI / 2).translate(ox + M.rs / 2, 0, oz + M.rs / 2), yerM(t, ox, oz, M.rs, M.rs, 1)); L(m, 1);
    const c = document.createElement('canvas'); c.width = c.height = 640; const y = c.getContext('2d', { willReadFrequently: true }); if (t.image) { y.drawImage(t.image, 0, 0, 640, 640); const I = y.getImageData(0, 0, 640, 640); H.w = new Uint8Array(409600); for (let a = 0; a < 409600; a++) H.w[a] = I.data[a * 4 + 2] > 150 && I.data[a * 4 + 1] < 130 ? 1 : I.data[a * 4 + 1] > 128 && I.data[a * 4 + 2] < 100 ? 2 : 0; D.rang(I.data); y.putImageData(I, 0, 0); H.c = c; } D.ver++;
  }
  D.rang = q => { for (let j = 0; j < q.length; j += 4) { const o = q[j + 2] > 130 ? [58, 116, 158] : q[j + 1] > 120 ? [66, 92, 62] : q[j] > 120 ? [92, 84, 88] : [59, 52, 64]; q[j] = o[0]; q[j + 1] = o[1]; q[j + 2] = o[2]; } };
  D.ground = ground;
  const yu = (x, z) => { const H = HD[Math.floor((x - X0) / M.rs) + '_' + Math.floor((z - Z0) / M.rs)]; return H && H.w ? H.w[Math.floor((x - H.ox) / M.rs * 640) + 640 * Math.floor((z - H.oz) / M.rs * 640)] : 0; };
  D.water = (x, z) => yu(x, z) == 1; D.yashil = (x, z) => yu(x, z) == 2;
  const bdec = (H, b) => { if (!b.v) { const v = [b[1] / 10, b[2] / 10, b[3]]; for (let i = 4; i < b.length; i++) v.push(und(b[i], 0, H.ox, H.oz)); b.v = v; } return b.v; };
  D.bino = k => { const H = HD[hk(k)]; return H && H.ok ? (H.B[k] || []).map(b => bdec(H, b)) : []; }; D.kichik = (k, n) => { const H = HD[hk(k)]; return H && H.ok ? H[n][k] || [] : []; };
  function qur(k) {
    const G = new T.Group(); G.matrixAutoUpdate = false; const P = PC[k] || [], add = (o, m, r) => { if (o.x.length) { const q = new T.Mesh(geo(o), m); q.renderOrder = r; q.receiveShadow = true; G.add(q); } };
    let o = lenta(); for (const [r, v, s, l, a, b] of P) ribbon(o, v, r[1] + SW * 2, 0, a, b, s, l); add(o, mYol, 2);
    o = lenta(); for (const [w, v] of D.kichik(k, 'F')) ribbon(o, v, Math.max(2.4, w), 0, true, true); add(o, mYol, 3);
    o = lenta(); for (const [w, v] of D.kichik(k, 'S')) ribbon(o, v, w, 0, true, true); for (const [r, v, s, l, a, b] of P) if (r[0] > 4) ribbon(o, v, r[1], r[2], a, b, s, l); add(o, mRoad, 4);
    o = lenta(); for (const [r, v, s, l, a, b] of P) if (r[0] <= 4) ribbon(o, v, r[1], r[2], a, b, s, l); add(o, mRoad, 5);
    yozuv(binolar(k, D.bino(k), G), G); daraxt(k, G); D.lampMk(k); D.built[k] = G; scene.add(G);
  }
  const sok = k => { const G = D.built[k]; if (!G) return; scene.remove(G); G.traverse(m => { if (m.isInstancedMesh) m.dispose(); else if (m.geometry) m.geometry.dispose(); }); delete D.built[k]; delete D.solid[k]; delete SGm[k]; D.drop && D.drop(k); };
  let wx = 1e9, wz = 1e9, want = [], dirty = 0, dT = 0;
  const cd = (k, x, z) => Math.hypot(X0 + (k % NX + .5) * CH - x, Z0 + (Math.floor(k / NX) + .5) * CH - z);
  /** har kadrda: kerakli hududlarni so'rash, eng ko'pi n ta bo'lak qurish */
  D.stream = (x, z, n = 1, t = 0) => {
    if (Math.hypot(x - wx, z - wz) > 45) { wx = x; wz = z; want = []; const a = Math.floor((x - X0) / CH), b = Math.floor((z - Z0) / CH), r = Math.ceil(RAD / CH); for (let i = Math.max(0, a - r); i <= Math.min(NX - 1, a + r); i++) for (let j = Math.max(0, b - r); j <= Math.min(NZ - 1, b + r); j++) { const k = i + NX * j; if (cd(k, x, z) < RAD) want.push(k); } want.sort((p, q) => cd(p, x, z) - cd(q, x, z)); for (const k in D.built) if (cd(+k, x, z) > RAD + 300) { sok(+k); dirty = 1; } for (const q in HD) { const H = HD[q]; if (Math.hypot(H.ox + M.rs / 2 - x, H.oz + M.rs / 2 - z) > 4600) { if (H.m) { scene.remove(H.m); H.m.geometry.dispose(); H.m.material.dispose(); H.t.dispose(); } delete HD[q]; const [i, j] = q.split('_').map(Number); for (let u = 0; u < RC; u++) for (let v = 0; v < RC; v++) delete D.treeBy[i * RC + u + NX * (j * RC + v)]; } } }
    let c = 0; for (const k of want) { if (D.built[k]) continue; const q = hk(k); if (!HD[q]) hudud(q); if (!HD[q].ok) continue; if (c++ >= n) break; qur(k); dirty = 1; D.ver++; }
    if (dirty && t >= dT) { dirty = 0; dT = t + .6; D.farUpd(x, z); D.lampUpd(x, z); D.treeNew = 1; }
  };
  D.left = (x, z, r = 260) => want.filter(k => !D.built[k] && cd(k, x, z) < r).length + (Math.hypot(x - wx, z - wz) > 200 ? 1 : 0);
  return D;
}

/** Geometriyalarni bittaga yig'ish */
export function birlash(G) { const p = [], n = [], u = [], x = []; for (const g of G) { const b = p.length / 3; for (const v of g.attributes.position.array) p.push(v); for (const v of g.attributes.normal.array) n.push(v); for (const v of g.attributes.uv.array) u.push(v); for (const i of g.index.array) x.push(i + b); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(n, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(u, 2)); g.setIndex(x); return g; }

function belgilar(scene, TX) {
  const box = new T.BoxGeometry(1, 1, 1), cyl = new T.CylinderGeometry(1, 1, 1, 6);
  const inst = (g, mt, L, par) => { const m = new T.InstancedMesh(g, mt, L.length), o = new T.Object3D; L.forEach((b, i) => { o.position.set(b[0], b[1], b[2]); o.scale.set(b[3], b[4], b[5]); o.rotation.set(b[6] || 0, b[7] || 0, b[8] || 0); o.updateMatrix(); m.setMatrixAt(i, o.matrix); }); m.castShadow = m.receiveShadow = true; par.add(m); return m; };
  const beam = (a, b, r) => { const m = new T.Vector3().addVectors(a, b).multiplyScalar(.5), d = new T.Vector3().subVectors(b, a), e = new T.Euler().setFromQuaternion(new T.Quaternion().setFromUnitVectors(V(0, 1, 0), d.clone().normalize())); return [m.x, m.y, m.z, r, d.length(), r, e.x, e.y, e.z]; }, mix = (a, b, k) => a + (b - a) * k;
  const N = { uni: TX, fd: 'uniform float nt;' };
  /* TELEMINORA, 375 m */
  const TW = new T.Group; TW.position.set(428, 0, -3821); scene.add(TW); {
    const led = 'vec3 ld=mix(vec3(.10,.42,1.),vec3(.55,.18,1.),.5+.5*sin(vW.y*.022));', steel = mat({ color: 0xc9ccd2, metalness: .35, roughness: .5 }, led + 'EM=nt*ld*.7;', N), B = [], n = 9;
    inst(new T.CylinderGeometry(1, 1, 1, 24), mat({ color: 0x9aa0aa, metalness: .4, roughness: .4 }, led + 'float s=step(.5,fract(vW.y/3.4));C*=.6+.4*s;EM=nt*ld*.3*s;', N), [[0, 115, 0, 4.6, 230, 4.6]], TW);
    const tr = (y0, y1, r0, r1, m, st) => { for (let j = 0; j < st; j++) { const ya = y0 + (y1 - y0) * j / st, yb = y0 + (y1 - y0) * (j + 1) / st, ra = r0 + (r1 - r0) * j / st, rb = r0 + (r1 - r0) * (j + 1) / st; for (let i = 0; i < m; i++) { const a = i / m * 6.2832, b = (i + 1) / m * 6.2832, P = (q, r, y) => V(Math.sin(q) * r, y, Math.cos(q) * r); B.push(beam(P(a, ra, ya), P(a, rb, yb), .34), beam(P(a, ra, ya), P(b, rb, yb), .16), beam(P(b, ra, ya), P(a, rb, yb), .16), beam(P(a, ra, ya), P(b, ra, ya), .18)); } } }; tr(0, 94, 8.6, 7.2, n, 12); tr(118, 214, 7, 5.6, n, 13);
    for (let i = 0; i < 3; i++) { const a = i / 3 * 6.2832 - .26, F = V(Math.sin(a) * 44, 0, Math.cos(a) * 44), U = V(Math.sin(a) * 7, 96, Math.cos(a) * 7), d = U.clone().sub(F), sx = V(Math.cos(a), 0, -Math.sin(a)), up = d.clone().normalize().cross(sx); const pt = (k, j) => { const w = mix(5.4, 2.6, k), s = [[1, 1], [1, -1], [-1, -1], [-1, 1]][j % 4]; return F.clone().addScaledVector(d, k).addScaledVector(sx, s[0] * w).addScaledVector(up, s[1] * w * .7); }; for (let k = 0; k < 12; k++)for (let j = 0; j < 4; j++) { const p = k / 12, q = (k + 1) / 12; B.push(beam(pt(p, j), pt(q, j), .42), beam(pt(p, j), pt(q, j + 1), .17), beam(pt(p, j + 1), pt(q, j), .17), beam(pt(p, j), pt(p, j + 1), .18)); } inst(new T.CylinderGeometry(1, 1.12, 1, 24), mat({ color: 0xb8b2a6, roughness: .85 }, ''), [[F.x, 2.4, F.z, 8.5, 4.8, 8.5]], TW); }
    inst(cyl, steel, B, TW); const dk = mat({ color: 0xd3d6da, metalness: .3, roughness: .35 }, 'float s=smoothstep(.30,.34,fract(vW.y/4.2))*smoothstep(.86,.82,fract(vW.y/4.2))*step(abs(vNW.y),.5);C=mix(C,vec3(.06,.09,.12),s);RG=mix(.4,.08,s);MT=s*.5;EM=s*vec3(1.,.74,.42)*mix(.35,1.6,nt);', N);
    const LT = [[0, 2], [9.5, 2], [15.5, 6.5], [17, 9], [17, 13.4], [14.6, 14.4], [14.6, 18.4], [12.6, 19.4], [12.6, 23.4], [9, 25.5], [7, 27]].map(p => new T.Vector2(p[0], p[1] + 91)); TW.add(new T.Mesh(new T.LatheGeometry(LT, 48), dk)); TW.add(new T.Mesh(new T.LatheGeometry([[5.6, 212], [8.4, 215], [9.4, 217], [9.4, 224], [7, 227], [4.2, 230]].map(p => new T.Vector2(...p)), 36), dk));
    for (const [y, r] of [[42, 10.4], [66, 9.8], [146, 8.4], [172, 8]]) TW.add(new T.Mesh(new T.LatheGeometry([[r - 2.4, y - 1.5], [r, y - .7], [r, y + .7], [r - 2.4, y + 1.5]].map(p => new T.Vector2(...p)), 36), steel));
    const an = mat({ color: 0xffffff, roughness: .5 }, 'float b=step(.5,fract((vW.y-230.)/19.));C=mix(vec3(.62,.05,.04),vec3(.85),b);EM=nt*C*.3;', N); inst(new T.CylinderGeometry(1, 1.12, 1, 16), an, [[0, 248, 0, 2.3, 40, 2.3], [0, 288, 0, 1.7, 42, 1.7], [0, 325, 0, 1.15, 36, 1.15], [0, 356, 0, .6, 36, .6]], TW); inst(cyl, an, [[0, 268, 0, 3.2, 1.4, 3.2], [0, 308, 0, 2.5, 1.2, 2.5]], TW);
  }
  /* MEHMONXONA "O'ZBEKISTON" */
  const HT = new T.Group; HT.position.set(249, 0, -4); HT.rotation.y = -Math.PI / 2; scene.add(HT); {
    const FL = 17, FH = 3.25, Y0 = 9.5, WG = 38.5, NB = 22, bw = WG / NB, an = [.42, .26]; const sh = new T.Shape([[-.5, 0], [.5, 0], [.5, 1], [-.5, 1]].map(p => new T.Vector2(...p))), ho = new T.Path(); ho.moveTo(-.34, .10); ho.lineTo(-.34, .56); ho.quadraticCurveTo(-.32, .78, 0, .93); ho.quadraticCurveTo(.32, .78, .34, .56); ho.lineTo(.34, .10); ho.closePath(); sh.holes.push(ho); const pan = new T.ExtrudeGeometry(sh, { depth: 1, bevelEnabled: false, curveSegments: 3 });
    const wall = mat({ color: 0xd8cbb4, roughness: .85 }, 'C*=.86+.2*vn(vW.yz*.6);EM=nt*C*vec3(1.,.62,.32)*(.12+.5*exp(-max(0.,vW.y-9.)*.05));', N), win = mat({ color: 0x141b22, metalness: .4, roughness: .1 }, `vec2 q=vec2(vW.z/${bw.toFixed(3)},(vW.y-${Y0})/${FH});vec2 c=floor(q);float on=step(mix(.88,.5,nt),h1(c+3.));EM=on*vec3(1.,.70,.40)*(.3+.6*h1(c))*mix(.6,1.4,nt);`, N);
    for (const s of [-1, 1]) { const G = new T.Group; G.rotation.y = -s * an[s > 0 ? 1 : 0]; HT.add(G); const cx = s * WG / 2; inst(box, win, [[cx, Y0 + FL * FH / 2, -.55, WG, FL * FH, .3]], G); const P = [], F = [], Rb = []; for (let f = 0; f < FL; f++) { for (let i = 0; i < NB; i++)P.push([s * (i + .5) * bw, Y0 + f * FH, 0, bw, FH, .62]); F.push([cx, Y0 + f * FH, .62, WG, .22, .5]); } for (let i = 0; i <= NB; i++)Rb.push([s * i * bw, Y0 + FL * FH / 2, .75, .20, FL * FH, .62]); inst(pan, wall, P, G); inst(box, wall, F, G); inst(box, wall, Rb, G); inst(box, wall, [[cx, Y0 + FL * FH / 2, -6.4, WG, FL * FH, 11.6], [s * (WG + .55), Y0 + FL * FH / 2 + 1, -5.4, 1.1, FL * FH + 3, 13.4], [cx, Y0 + FL * FH + 1.1, -5.3, WG + 1.6, 2.2, 13.6], [cx * .7, Y0 + FL * FH + 3.6, -11, WG * .45, 3.4, 7]], G);
      inst(box, mat({ color: 0xeae3d6, roughness: .6 }, 'float g=step(1.,vW.y)*step(vW.y,6.4)*smoothstep(.47,.43,abs(fract(vL.x*16.)-.5))*step(abs(vNW.y),.5);C=mix(C,vec3(.05,.07,.09),g);RG=mix(.7,.08,g);EM=g*vec3(1.,.72,.42)*mix(.4,1.4,nt);', N), [[cx, 4.2, -3, WG + 3, 8.4, 18]], G); inst(box, wall, [[cx, 8.9, 1.4, WG + 6, 1.1, 15]], G); }
    inst(box, wall, [[0, Y0 + FL * FH / 2 + .6, -.6, 2.2, FL * FH + 3.4, 3.4]], HT);
    const c = document.createElement('canvas'); c.width = 1024; c.height = 128; const x = c.getContext('2d'); x.font = '700 104px "Golos Text",Arial,sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#fff'; x.fillText('O‘ZBEKISTON', 512, 70); const t = new T.CanvasTexture(c); t.anisotropy = 8; const m = new T.Mesh(new T.PlaneGeometry(52, 6.5), new T.MeshBasicMaterial({ map: t, transparent: true, alphaTest: .35, color: 0xd8352a, side: 2 })); m.position.set(0, Y0 + FL * FH + 5.6, 4); HT.add(m);
  }
}
