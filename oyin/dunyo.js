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
export function mat(par, glsl, { uni = {}, vd = '', vm = '', fd = '' } = {}) {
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
      .replace('#include <color_fragment>', '#include <color_fragment>\nvec3 C=diffuseColor.rgb,EM=vec3(0.);float RG=roughness,MT=metalness;{' + glsl + '}diffuseColor.rgb=C;')
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=RG;')
      .replace('#include <metalnessmap_fragment>', 'float metalnessFactor=MT;')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance+=EM;');
  };
  m.customProgramCacheKey = () => glsl + vm + vd;
  return m;
}
const tex = (u, srgb = true) => new Promise(ok => new T.TextureLoader().load(u, t => { t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = 4; if (srgb) t.colorSpace = T.SRGBColorSpace; ok(t); }, undefined, () => ok(new T.Texture())));
const json = async u => (await fetch(u)).json();
export const NIGHT = { value: 0 };           // 0 - oqshom, 1 - tun

export async function dunyo(scene, R, onp, past) {
  const D = {};
  onp('Xarita yuklanmoqda', .05);
  const [M, far, tog, ground, asf, maysa, yolka, suvoq, gisht, barg, sky] = await Promise.all([json('map.json'), json('uzoq.json'), json('tog.json'), tex('yer.jpg', false), tex('asfalt.jpg'), tex('maysa.jpg'), tex('yolka.jpg'), tex('suvoq.jpg'), tex('gisht.jpg'), tex('barg.webp'), tex('osmon.jpg', false)]);
  const [X0, X1, Z0, Z1] = M.bx; D.M = M; ground.wrapS = ground.wrapT = T.ClampToEdgeWrapping;
  const NX = Math.ceil((X1 - X0) / CH), NZ = Math.ceil((Z1 - Z0) / CH);
  const ck = (x, z) => Math.min(NX - 1, Math.max(0, Math.floor((x - X0) / CH))) + NX * Math.min(NZ - 1, Math.max(0, Math.floor((z - Z0) / CH)));
  Object.assign(D, { X0, X1, Z0, Z1, NX, NZ, ck });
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
  const TX = { asf: { value: asf }, ms: { value: maysa }, yl: { value: yolka }, sv: { value: suvoq }, gs: { value: gisht }, gm: { value: ground }, nt: NIGHT };
  const L = (m, o) => { m.renderOrder = o; m.receiveShadow = true; scene.add(m); return m; };
  {
    const g = new T.PlaneGeometry(16000, 16000, 40, 40).rotateX(-Math.PI / 2); const m = mat({ color: 0xffffff, roughness: .95 }, `vec2 u=(vW.xz-vec2(${X0}.,${Z0}.))/vec2(${X1 - X0}.,${Z1 - Z0}.);vec3 k=texture2D(gm,vec2(u.x,1.-u.y)).rgb;if(u.x<0.||u.x>1.||u.y<0.||u.y>1.)k=vec3(0.);
float n=vn(vW.xz*.09)*.6+vn(vW.xz*.41)*.4;vec3 g=texture2D(ms,vW.xz/5.3).rgb*texture2D(ms,vW.xz/37.).g*2.6;g*=vec3(.42,.72,.30)*(.7+.6*n);vec3 a=texture2D(asf,vW.xz/7.).rgb*mix(vec3(1.05,.95,.80),vec3(.72,.70,.66),smoothstep(.35,.65,n))*.95;vec3 y=texture2D(yl,vW.xz/4.).rgb*1.15;
float e=(texture2D(ms,vW.xz/1.7).r-.5)*.5;C=mix(a,g,smoothstep(.45,.55,k.g+e*step(.1,k.g)));C=mix(C,y,smoothstep(.45,.55,k.r));float w=smoothstep(.45,.55,k.b);C=mix(C,vec3(.015,.045,.05),w);RG=mix(.95,.06,w);`, { uni: TX, fd: 'uniform sampler2D asf,ms,yl,gm;' });
    m.polygonOffset = true; m.polygonOffsetFactor = 1; m.polygonOffsetUnits = 4; L(new T.Mesh(g, m), 1);
  }
  // lenta (yo'l, yo'lka)
  const lenta = () => ({ p: [], u: [], x: [] });
  function ribbon(o, v, w, ow, cap) {
    const n = v.length / 2, S = [0]; let len = 0; for (let i = 1; i < n; i++) { len += Math.hypot(v[2 * i] - v[2 * i - 2], v[2 * i + 1] - v[2 * i - 1]); S.push(len); } if (len < .5) return 0;
    const b0 = o.p.length / 3; for (let i = 0; i < n; i++) {
      const a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1); let dx = v[2 * b] - v[2 * a], dz = v[2 * b + 1] - v[2 * a + 1]; const l = Math.hypot(dx, dz) || 1; dx /= l; dz /= l; let k = 1; if (i && i < n - 1) { const ex = v[2 * i] - v[2 * i - 2], ez = v[2 * i + 1] - v[2 * i - 1], e = Math.hypot(ex, ez) || 1; k = 1 / Math.max(.6, (ex * dx + ez * dz) / e); }
      for (const s of [-1, 1]) { o.p.push(v[2 * i] - dz * s * w / 2 * k, 0, v[2 * i + 1] + dx * s * w / 2 * k); o.u.push(s * w / 2, S[i], w, len * (ow ? 1 : -1)); } if (i < n - 1) { const q = b0 + i * 2; o.x.push(q, q + 1, q + 2, q + 1, q + 3, q + 2); }
    }
    if (cap) for (const i of [0, n - 1]) { const c = o.p.length / 3; o.p.push(v[2 * i], 0, v[2 * i + 1]); o.u.push(0, 0, 0, 0); for (let j = 0; j <= 12; j++) { const a = j / 12 * 6.2832; o.p.push(v[2 * i] + Math.cos(a) * w / 2, 0, v[2 * i + 1] + Math.sin(a) * w / 2); o.u.push(0, 0, 0, 0); if (j) o.x.push(c, c + j + 1, c + j); } }
    return len;
  }
  const geo = o => { const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(o.p, 3)); const n = new Float32Array(o.p.length); for (let i = 1; i < n.length; i += 3) n[i] = 1; g.setAttribute('normal', new T.BufferAttribute(n, 3)); g.setAttribute('uw', new T.Float32BufferAttribute(o.u, 4)); g.setIndex(o.x); return g; };
  onp("Yo'llar", .2); await past();
  const flat = (glsl, k) => { const m = mat({ color: 0xffffff, roughness: .9, side: 2 }, glsl, { uni: TX, vd: 'attribute vec4 uw;varying vec4 uL;', vm: 'uL=uw;', fd: 'uniform sampler2D asf,yl;uniform float nt;' }); m.polygonOffset = true; m.polygonOffsetFactor = -k; m.polygonOffsetUnits = -k * 2; m.depthWrite = false; return m; };
  const BIG = r => r[0] <= 4, walk = r => r[0] <= 7;
  const chunks = fn => { const o = {}; fn((x, z) => { const k = ck(x, z); return o[k] || (o[k] = lenta()); }); return Object.values(o).filter(a => a.x.length); };
  const mid = v => { const i = (v.length >> 2) * 2; return [v[i], v[i + 1]]; };
  const SW = 3; D.SW = SW;
  const mYol = flat(`float n=vn(vW.xz*.35);C=texture2D(yl,vW.xz/3.2).rgb*(.95+.25*n);float e=uL.z*.5-abs(uL.x);if(uL.z>0.)C=mix(C,vec3(.55,.52,.48),smoothstep(.30,.24,e)*step(6.,uL.z));C*=mix(1.,.72,smoothstep(2.9,2.6,e)*smoothstep(2.4,2.62,e)*step(8.,uL.z));`, 2);
  for (const o of chunks(g => M.R.forEach(r => walk(r) && ribbon(g(...mid(r[3])), r[3], r[1] + SW * 2, 0, true)))) L(new T.Mesh(geo(o), mYol), 2);
  for (const o of chunks(g => M.F.forEach(([w, v]) => ribbon(g(...mid(v)), v, Math.max(2.4, w), 0, true)))) L(new T.Mesh(geo(o), mYol), 3);
  const mRoad = flat(`float x=uL.x,s=uL.y,w=uL.z,L=abs(uL.w),ow=step(0.,uL.w);float aa=fwidth(x)*.7+.01;float n=vn(vW.xz*.7)*.5+vn(vW.xz*.06)*.5;vec3 a=texture2D(asf,vW.xz/5.).rgb;C=mix(a,vec3(.33),.35)*mix(vec3(.36,.355,.37),vec3(.50,.485,.47),n);RG=.86-.16*n;
if(w>7.4){float nl=max(1.,floor((ow>.5?w:w*.5)/3.3+.45)),lw=(ow>.5?w:w*.5)/nl;float xx=ow>.5?x+w*.5:abs(x);C*=1.-.13*smoothstep(.9,.2,abs(abs(fract(xx/lw)-.5)*lw-.85));float en=smoothstep(9.,10.,min(s,L-s));float la=abs(fract(xx/lw+.5)-.5)*lw;float inn=step(lw*.5,xx)*step(xx,lw*(nl-.5));
float ds=smoothstep(.09+aa,.09-aa*.3,la)*inn*step(.6,fract(s/8.));float ed=smoothstep(.09+aa,.09-aa*.3,abs(abs(x)-w*.5+.35));float ce=(1.-ow)*smoothstep(.08+aa,.08-aa*.3,abs(abs(x)-.16));
float zb=step(10.5,w)*step(40.,L)*step(4.5,min(s,L-s))*step(min(s,L-s),8.)*step(.5,fract(x/1.1))*step(abs(x),w*.5-.5);float st=step(10.5,w)*step(40.,L)*step(8.9,min(s,L-s))*step(min(s,L-s),9.3);float mk=max(max(max(ds,ed*.8),ce)*en,max(zb,st*(1.-ow)*step(x*(L*.5-s),0.)))*(.55+.45*smoothstep(.25,.5,n+vn(vW.xz*9.)*.4));C=mix(C,vec3(.72,.71,.67),mk*min(1.,.16/aa+.25));}`, 4);
  for (const pass of [0, 1]) for (const o of chunks(g => M.R.forEach(r => BIG(r) == !!pass && ribbon(g(...mid(r[3])), r[3], r[1], r[2], true)))) L(new T.Mesh(geo(o), mRoad), 4 + pass);

  // ===== binolar =====
  onp('7 000 ta bino quriladi', .3); await past();
  const WALL = `float id=floor(aB.x*255.+.5)/255.,kd=step(39.,aB.y),hh=aB.y,bs=aB.z,wl=step(abs(vNW.y),.5);float s=aU.x,L=aU.y,z=vW.y-bs;float r1=h1(vec2(floor(id*255.+.5),1.)),r2=h1(vec2(floor(id*255.+.5),2.));vec2 tu=vec2(s,vW.y);
float n=vn(tu*.35+id*90.),far=clamp(length(vW-cameraPosition)/260.,0.,1.);
if(wl<.5){vec3 b=r1<.45?vec3(.40,.385,.37):(r1<.7?vec3(.36,.20,.14):(r1<.85?vec3(.22,.30,.40):vec3(.30,.36,.30)));if(hh>9.)b=vec3(.34,.33,.32);C=b*(.75+.5*vn(vW.xz*.5))*(.8+.35*vn(vW.xz*.08));RG=.85;}
else{vec3 w;if(r1<.30)w=vec3(.78,.70,.57);else if(r1<.52)w=vec3(.80,.78,.73);else if(r1<.70)w=vec3(.72,.58,.43);else if(r1<.80)w=vec3(.62,.61,.60);else w=vec3(.80,.70,.50);vec3 pl=texture2D(sv,tu/5.).rgb/.40;w*=pl*(.82+.3*n);if(r1>.80&&r1<.92)w=texture2D(gs,vec2(s,vW.y)/2.4).rgb*vec3(2.3,1.9,1.7);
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
  D.solid = {}; const BC = {}; const signs = [];
  // havoda osilib qolgan qismlar: tagida bino bo'lmasa, yergacha tushiriladi
  { const lowB = M.B.filter(b => b[0] <= 2.5), ins = (v, x, z) => { let c = false; for (let i = 0, j = v.length - 2; i < v.length; j = i, i += 2) if ((v[i + 1] > z) != (v[j + 1] > z) && x < (v[j] - v[i]) * (z - v[i + 1]) / (v[j + 1] - v[i + 1]) + v[i]) c = !c; return c; }; for (const b of M.B) if (b[0] > 2.5) { const v = b[3]; let cx = 0, cz = 0; const n = v.length / 2; for (let i = 0; i < v.length; i += 2) { cx += v[i] / n; cz += v[i + 1] / n; } let sup = 0; for (const o of lowB) { if (Math.abs(o[3][0] - cx) > 160 || Math.abs(o[3][1] - cz) > 160 || o[1] < b[0] - 2) continue; if (ins(o[3], cx, cz) || ins(o[3], v[0] * .98 + cx * .02, v[1] * .98 + cz * .02)) { sup = 1; break; } } if (!sup) b[0] = 0; } }
  M.B.forEach(b => {
    const [m, h, id] = b, e = b[3], x = e[0], z = e[1], k = ck(x, z), o = BC[k] || (BC[k] = { p: [], n: [], b: [], u: [], x: [] }), sol = m < 2.5 ? (D.solid[k] || (D.solid[k] = [])) : null;
    for (let r = 3; r < b.length; r++) { const v = b[r], n = v.length / 2; for (let i = 0; i < n; i++) { const j = (i + 1) % n, ax = v[2 * i], az = v[2 * i + 1], bx = v[2 * j], bz = v[2 * j + 1], l = Math.hypot(bx - ax, bz - az); if (l < .1) continue; const nx = (bz - az) / l, nz = -(bx - ax) / l, q = o.p.length / 3; o.p.push(ax, m, az, bx, m, bz, bx, h, bz, ax, h, az); for (let t = 0; t < 4; t++) { o.n.push(nx, 0, nz); o.b.push(id / 255, h - m, m); } o.u.push(0, l, l, l, l, l, 0, l); o.x.push(q, q + 2, q + 1, q, q + 3, q + 2); if (sol) sol.push(ax, az, bx, bz, h); if (r == 3 && h > 5 && l > 11 && m < 1) signs.push([ax, az, bx, bz, nx, nz, l, h]); } }
    const P2 = v => { const a = []; for (let i = 0; i < v.length; i += 2) a.push(new T.Vector2(v[i], v[i + 1])); return a; }; const con = P2(e), hol = b.slice(4).map(P2), tri = T.ShapeUtils.triangulateShape(con, hol), all = con.concat(...hol), q = o.p.length / 3; for (const a of all) { o.p.push(a.x, h, a.y); o.n.push(0, 1, 0); o.b.push(id / 255, h - m, m); o.u.push(0, 0); } for (const t of tri) o.x.push(q + t[0], q + t[1], q + t[2]);
  });
  for (const k in BC) { const o = BC[k], g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(o.p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(o.n, 3)); g.setAttribute('aB', new T.Float32BufferAttribute(o.b, 3)); g.setAttribute('aU', new T.Float32BufferAttribute(o.u, 2)); g.setIndex(o.x); const m = new T.Mesh(g, mB); m.castShadow = m.receiveShadow = true; scene.add(m); }
  // uzoqdagi binolar
  {
    const n = far.length / 6, g = new T.BoxGeometry(1, 1, 1), A = new Float32Array(n * 4), o = new T.Object3D(); const mt = mat({ color: 0xffffff, roughness: .85 }, WALL, { ...bopt, vd: 'attribute vec4 aC;varying vec3 vB;varying vec2 vU;', vm: 'vB=vec3(aC.x,aC.y,0.);{float zz=step(.5,abs(normal.z));float l=mix(aC.w,aC.z,zz);vU=vec2(uv.x*l,l);}' });
    { const f = mt.onBeforeCompile; mt.onBeforeCompile = q => { f(q); q.vertexShader = q.vertexShader; q.fragmentShader = q.fragmentShader.replace(/\baB\b/g, 'vB').replace(/\baU\b/g, 'vU'); }; mt.customProgramCacheKey = () => 'uzoq'; }
    const m = new T.InstancedMesh(g, mt, n); for (let i = 0; i < n; i++) { const [x, z, a, b, h, r] = far.slice(i * 6, i * 6 + 6); o.position.set(x, h / 2, z); o.scale.set(a, h, b); o.rotation.y = r; o.updateMatrix(); m.setMatrixAt(i, o.matrix); A.set([(i * 37 % 255) / 255, h, a, b], i * 4); } g.setAttribute('aC', new T.InstancedBufferAttribute(A, 4)); m.frustumCulled = false; scene.add(m);
  }

  // ===== do'kon yozuvlari =====
  onp("Do'konlar va chiroqlar", .5); await past();
  {
    const W = [['NON · SOMSA', '#b3261e', '#fff'], ['DORIXONA', '#0f7a43', '#fff'], ['CHOYXONA', '#7a4a12', '#ffe9b0'], ['OSH MARKAZI', '#d97a00', '#fff'], ['SARTAROSHXONA', '#1d3f8a', '#fff'], ['GULLAR', '#b02a6b', '#fff'], ['KITOBLAR', '#274b3a', '#f4e7c3'], ['SUPERMARKET', '#e33b2e', '#fff'], ['MEBEL', '#3a3a3a', '#ffd98a'], ['KAFE', '#5b3423', '#fff'], ['TELEFONLAR', '#0c6fb8', '#fff'], ['OPTIKA', '#ffffff', '#1a57a5'], ['SHASHLIK', '#8c1c13', '#ffd54a'], ['KIYIMLAR', '#222', '#fff'], ['MUZQAYMOQ', '#38b6d8', '#fff'], ['AVTO QISMLAR', '#f2c200', '#222']];
    const c = document.createElement('canvas'); c.width = c.height = 1024; const x = c.getContext('2d'); x.textAlign = 'center'; x.textBaseline = 'middle'; W.forEach(([t, b, f], i) => { const X = (i % 2) * 512, Y = (i >> 1) * 128; x.fillStyle = b; x.fillRect(X, Y, 512, 128); x.fillStyle = f; let s = 74; do x.font = `700 ${s--}px "Golos Text",Arial,sans-serif`; while (x.measureText(t).width > 460); x.fillText(t, X + 256, Y + 68); });
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8;
    // faqat katta yo'lga qaragan devorlar
    const grid = {}; M.R.forEach(r => { if (r[0] > 6) return; const v = r[3]; for (let i = 0; i < v.length - 2; i += 2) { const l = Math.hypot(v[i + 2] - v[i], v[i + 3] - v[i + 1]); for (let s = 0; s <= l; s += 8) { const X = v[i] + (v[i + 2] - v[i]) * s / (l || 1), Z = v[i + 1] + (v[i + 3] - v[i + 1]) * s / (l || 1); grid[Math.round(X / 9) + '_' + Math.round(Z / 9)] = 1; } } });
    const o = {}; signs.forEach(([ax, az, bx, bz, nx, nz, l, h], q) => { const mx = (ax + bx) / 2, mz = (az + bz) / 2; let ok = 0; for (const d of [9, 16, 23, 30]) for (const e of [0, 6, -6]) ok |= grid[Math.round((mx + nx * d - nz * e) / 9) + '_' + Math.round((mz + nz * d + nx * e) / 9)] ? 1 : 0; if (!ok) return; const N = Math.min(4, Math.floor(l / 14) || 1); for (let i = 0; i < N; i++) { if (rnd() < .3) continue; const u = (i + .5) / N, w = 5.2, H = 1.3, y = h > 9 ? 3.95 : Math.min(3.4, h - 1), dx = (bx - ax) / l, dz = (bz - az) / l, cx = ax + (bx - ax) * u + nx * .14, cz = az + (bz - az) * u + nz * .14, k = ck(cx, cz), g = o[k] || (o[k] = { p: [], n: [], u: [], x: [] }), b = g.p.length / 3, s = Math.floor(rnd() * 16), U = (s % 2) * .5, Y = 1 - ((s >> 1) + 1) / 8; for (const [a, e] of [[-1, 0], [1, 0], [1, 1], [-1, 1]]) { g.p.push(cx + dx * a * w / 2, y + e * H - H / 2, cz + dz * a * w / 2); g.n.push(nx, 0, nz); g.u.push(U + (a < 0 ? .498 : .002), Y + e * .125); } g.x.push(b, b + 1, b + 2, b, b + 2, b + 3); } });
    const m = new T.MeshStandardMaterial({ map: t, emissiveMap: t, emissive: 0xffffff, emissiveIntensity: .38, roughness: .5, side: 2 }); D.signM = m;
    for (const k in o) { const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(o[k].p, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(o[k].n, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(o[k].u, 2)); g.setIndex(o[k].x); scene.add(new T.Mesh(g, m)); }
  }

  // ===== chiroq ustunlari =====
  D.lamps = [];
  {
    const occ = {}; M.R.forEach(r => { if (r[0] > 5) return; const [c, w, ow, v] = r; let need = 14, n = v.length / 2; for (let i = 0; i < n - 1; i++) { const ax = v[2 * i], az = v[2 * i + 1], dx = v[2 * i + 2] - ax, dz = v[2 * i + 3] - az, l = Math.hypot(dx, dz); if (l < .1) continue; let s = need; for (; s < l; s += 32) for (const sd of ow ? [1] : [1, -1]) { const o = w / 2 + .9, x = ax + dx / l * s - dz / l * o * sd, z = az + dz / l * s + dx / l * o * sd; const q = Math.round(x / 13) + '_' + Math.round(z / 13); if (occ[q] || x < X0 || x > X1 || z < Z0 || z > Z1) continue; occ[q] = 1; D.lamps.push({ x, z, dx: dz / l * sd, dz: -dx / l * sd, f: 0 }); } need = s - l; } });
    const on = {}; M.R.forEach(r => { }); // ustun yo'l ustida turmasin
    const gr = {}; M.R.forEach(r => { if (r[0] > 7) return; const v = r[3]; for (let i = 0; i < v.length - 2; i += 2) { const k = []; const x0 = Math.min(v[i], v[i + 2]) - 12, x1 = Math.max(v[i], v[i + 2]) + 12, z0 = Math.min(v[i + 1], v[i + 3]) - 12, z1 = Math.max(v[i + 1], v[i + 3]) + 12; for (let a = Math.floor(x0 / 40); a <= Math.floor(x1 / 40); a++) for (let b = Math.floor(z0 / 40); b <= Math.floor(z1 / 40); b++) (gr[a + '_' + b] || (gr[a + '_' + b] = [])).push([v[i], v[i + 1], v[i + 2], v[i + 3], r[1] / 2]); } }); D.rg = gr;
    D.onRoad = (x, z, pad = 0) => { for (const [a, b, c, d, w] of gr[Math.floor(x / 40) + '_' + Math.floor(z / 40)] || []) { const ex = c - a, ez = d - b, t = Math.max(0, Math.min(1, ((x - a) * ex + (z - b) * ez) / (ex * ex + ez * ez || 1))); if (Math.hypot(x - a - ex * t, z - b - ez * t) < w + pad) return true; } return false; };
    D.lamps = D.lamps.filter(l => !D.onRoad(l.x, l.z, .4));
    const G = []; const add = (g, m) => { g.applyMatrix4(m); G.push(g); }; add(new T.CylinderGeometry(.06, .11, 8.6, 7), new T.Matrix4().makeTranslation(0, 4.3, 0)); add(new T.CylinderGeometry(.045, .05, 2.3, 6), new T.Matrix4().makeRotationZ(1.35).setPosition(1.05, 8.75, 0)); add(new T.BoxGeometry(.75, .12, .3), new T.Matrix4().makeTranslation(2.3, 8.98, 0)); add(new T.CylinderGeometry(.17, .2, .9, 8), new T.Matrix4().makeTranslation(0, .45, 0));
    const g = birlash(G); const mt = mat({ color: 0x4a4d50, roughness: .5, metalness: .5 }, 'float t=step(8.85,vL.y)*step(1.9,vL.x)*step(vNW.y,-.5);EM=t*vec3(1.,.72,.40)*mix(2.,7.,nt);', { uni: TX, fd: 'uniform float nt;' });
    const m = new T.InstancedMesh(g, mt, D.lamps.length), o = new T.Object3D(); D.lampM = m; D.lampSet = i => { const l = D.lamps[i]; o.position.set(l.x, 0, l.z); o.rotation.set(0, Math.atan2(-l.dz, l.dx), 0); if (l.f) { o.rotation.order = 'YZX'; o.rotation.set(0, l.fa, -Math.min(1.5, l.f)); } else o.rotation.order = 'XYZ'; o.updateMatrix(); m.setMatrixAt(i, o.matrix); }; D.lamps.forEach((_, i) => D.lampSet(i)); m.frustumCulled = false; m.castShadow = true; scene.add(m);
    // nur dog'lari
    const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), q = x.createRadialGradient(32, 32, 0, 32, 32, 32); q.addColorStop(0, '#fff'); q.addColorStop(.15, 'rgba(255,255,255,.55)'); q.addColorStop(.45, 'rgba(255,255,255,.12)'); q.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = q; x.fillRect(0, 0, 64, 64); D.glow = new T.CanvasTexture(c);
    const pg = new T.BufferGeometry(); pg.setAttribute('position', new T.Float32BufferAttribute(D.lamps.flatMap(l => [l.x + l.dx * 2.3, 8.9, l.z + l.dz * 2.3]), 3)); D.lampG = new T.Points(pg, new T.PointsMaterial({ map: D.glow, color: 0xffb060, size: 3.4, transparent: true, opacity: .5, depthWrite: false, blending: T.AdditiveBlending, fog: false })); D.lampG.frustumCulled = false; scene.add(D.lampG);
    // tunda yerga tushgan yorug'lik
    const lg = new T.PlaneGeometry(17, 17).rotateX(-Math.PI / 2), lm = new T.MeshBasicMaterial({ map: D.glow, color: 0xff9c4a, transparent: true, opacity: 0, depthWrite: false, blending: T.AdditiveBlending, fog: false, polygonOffset: true, polygonOffsetFactor: -8, polygonOffsetUnits: -16 }); const li = new T.InstancedMesh(lg, lm, D.lamps.length); D.lamps.forEach((l, i) => { o.rotation.set(0, 0, 0); o.position.set(l.x + l.dx * 2.6, .03, l.z + l.dz * 2.6); o.updateMatrix(); li.setMatrixAt(i, o.matrix); }); li.renderOrder = 7; li.frustumCulled = false; li.visible = false; scene.add(li); D.lampL = li;
  }

  // ===== daraxtlar =====
  onp('15 000 daraxt ekiladi', .6); await past();
  {
    const TR = M.T, n = TR.length / 2, by = {}; const inf = new Float32Array(n * 4); for (let i = 0; i < n; i++) { const x = TR[2 * i], z = TR[2 * i + 1], s = 6.2 + 5.2 * rnd(); inf.set([x, z, s, rnd() * 6.283], i * 4); (by[ck(x, z)] || (by[ck(x, z)] = [])).push(i); } D.trees = inf; D.treeBy = by;
    // bitta daraxt modeli (balandligi 1 ga teng)
    const G = [], cards = []; const br = (a, b, r0, r1, sg = 5) => { const d = b.clone().sub(a), g = new T.CylinderGeometry(r1, r0, d.length(), sg, 1, true); g.applyMatrix4(new T.Matrix4().makeRotationFromQuaternion(new T.Quaternion().setFromUnitVectors(V(0, 1, 0), d.normalize())).setPosition(a.clone().add(b).multiplyScalar(.5))); G.push(g); };
    br(V(0, 0, 0), V(.01, .34, 0), .026, .018, 7); for (let i = 0; i < 5; i++) { const a = i * 1.257 + .4; br(V(.01, .30 + .02 * i, 0), V(Math.cos(a) * .2, .62, Math.sin(a) * .2), .013, .004); }
    const cen = V(0, .66, 0); const cp = [], cn = [], cu = [], cx = []; let N = 84; for (let i = 0; i < N; i++) { const y = 1 - 2 * (i + .5) / N, r = Math.sqrt(1 - y * y), a = i * 2.39996, k = i % 4 ? .92 : .5, p = V(Math.cos(a) * r * .31 * k * (1 + .22 * Math.sin(a * 3 + y * 4)), .66 + y * .29 * k, Math.sin(a) * r * .31 * k * (1 + .22 * Math.cos(a * 2 + y * 5))), q = new T.Quaternion().setFromEuler(new T.Euler((rnd() - .5) * 1.4, rnd() * 6.28, (rnd() - .5) * 1.2)), s = .105 + .045 * rnd(), b = cp.length / 3; for (const [u, v] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const c = V(u * s, v * s, 0).applyQuaternion(q).add(p), nn = c.clone().sub(V(0, .56, 0)).normalize(); cp.push(...c); cn.push(...nn); cu.push(u * .5 + .5, v * .5 + .5); } cx.push(b, b + 1, b + 2, b, b + 2, b + 3); }
    const lg = new T.BufferGeometry(); lg.setAttribute('position', new T.Float32BufferAttribute(cp, 3)); lg.setAttribute('normal', new T.Float32BufferAttribute(cn, 3)); lg.setAttribute('uv', new T.Float32BufferAttribute(cu, 2)); lg.setIndex(cx); const tg = birlash(G);
    barg.wrapS = barg.wrapT = T.ClampToEdgeWrapping;
    const LF = `{float id=h1(floor(vI*3.));C*=mix(vec3(1.0,1.12,.75),vec3(1.3,1.12,.62),id)*1.35;C*=mix(.5,1.12,smoothstep(.36,.92,vL.y));RG=.75;float bk=pow(max(0.,dot(normalize(vW-cameraPosition),sunD)),3.);EM=C*vec3(1.,.72,.30)*(.16+.65*bk)*(1.-nt)*smoothstep(.45,.9,vL.y);}`;
    const TM = D.time = { value: 0 }, wind = 'vI=(instanceMatrix*vec4(0.,0.,0.,1.)).xz;transformed.xz+=vec2(sin(tm*1.7+vI.x+position.y*7.),cos(tm*1.3+vI.y+position.x*9.))*.0035*step(.3,position.y);';
    const opt = { uni: { ...TX, tm: TM, sunD: { value: SUN } }, vd: 'uniform float tm;varying vec2 vI;', vm: wind, fd: 'uniform float nt;uniform vec3 sunD;' };
    const leafM = mat({ map: barg, alphaTest: .42, side: 2, roughness: .8 }, LF, opt); leafM.shadowSide = 2; const barkM = mat({ color: 0x57503f, roughness: .95 }, 'C*=.7+.6*vn(vec2(vW.x*9.+vW.z*9.,vW.y*2.));', opt);
    const NEAR = D.treeN = 420, near = [new T.InstancedMesh(tg, barkM, NEAR), new T.InstancedMesh(lg, leafM, NEAR)]; near.forEach(m => { m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.count = 0; scene.add(m); });
    // uzoqdan ko'rinish: shu daraxtning o'zi rasmga tushiriladi
    const rt = new T.WebGLRenderTarget(256, 256, { generateMipmaps: true, minFilter: T.LinearMipmapLinearFilter }); { const s2 = new T.Scene(), cam = new T.OrthographicCamera(-.5, .5, 1, 0, -2, 2); const a = new T.Mesh(tg, new T.MeshBasicMaterial({ color: 0x5b4c3c })), b = new T.Mesh(lg, new T.MeshBasicMaterial({ map: barg, alphaTest: .4, side: 2 })); s2.add(a, b); const c0 = new T.Color(); R.getClearColor(c0); const al = R.getClearAlpha(); R.setClearColor(0x3b4a1c, 0); R.setRenderTarget(rt); R.clear(); R.render(s2, cam); R.setRenderTarget(null); R.setClearColor(c0, al); }
    const fp = [], fn = [], fu = [], fx = []; for (let k = 0; k < 2; k++) { const a = k * Math.PI / 2, b = fp.length / 3; for (const [u, v] of [[-.5, 0], [.5, 0], [.5, 1], [-.5, 1]]) { fp.push(Math.cos(a) * u, v, Math.sin(a) * u); const nn = V(Math.cos(a) * u * 1.6, v - .45, Math.sin(a) * u * 1.6).normalize(); fn.push(...nn); fu.push(u + .5, v); } fx.push(b, b + 1, b + 2, b, b + 2, b + 3); }
    const fg = new T.BufferGeometry(); fg.setAttribute('position', new T.Float32BufferAttribute(fp, 3)); fg.setAttribute('normal', new T.Float32BufferAttribute(fn, 3)); fg.setAttribute('uv', new T.Float32BufferAttribute(fu, 2)); fg.setIndex(fx);
    const NR = { value: V(0, 0, 0) }; const farM = mat({ map: rt.texture, alphaTest: .32, side: 2, roughness: .9 }, LF, { ...opt, uni: { ...opt.uni, nr: NR }, vd: opt.vd + 'uniform vec3 nr;', vm: 'vI=(instanceMatrix*vec4(0.,0.,0.,1.)).xz;if(distance(vI,nr.xy)<nr.z)transformed*=0.;' });
    const o = new T.Object3D(); for (const k in by) { const l = by[k], m = new T.InstancedMesh(fg, farM, l.length); l.forEach((i, j) => { o.position.set(inf[i * 4], 0, inf[i * 4 + 1]); o.scale.setScalar(inf[i * 4 + 2]); o.rotation.y = inf[i * 4 + 3]; o.updateMatrix(); m.setMatrixAt(j, o.matrix); }); m.receiveShadow = true; m.computeBoundingSphere(); scene.add(m); }
    let lx = 1e9, lz = 1e9; D.treeUpd = (x, z, rad, force) => {
      if (!force && Math.hypot(x - lx, z - lz) < 14) return; lx = x; lz = z; const c = []; const K = new Set(); for (const a of [-rad, 0, rad]) for (const b of [-rad, 0, rad]) K.add(ck(x + a, z + b)); for (const k of K) for (const i of by[k] || []) { const d = Math.hypot(inf[i * 4] - x, inf[i * 4 + 1] - z); if (d < rad) c.push([d, i]); } c.sort((a, b) => a[0] - b[0]); const r = c.length > NEAR ? c[NEAR][0] - .01 : rad; let q = 0; for (const [d, i] of c) { if (d >= r || q >= NEAR) break; o.position.set(inf[i * 4], 0, inf[i * 4 + 1]); o.scale.setScalar(inf[i * 4 + 2]); o.rotation.y = inf[i * 4 + 3]; o.updateMatrix(); near[0].setMatrixAt(q, o.matrix); near[1].setMatrixAt(q++, o.matrix); } near.forEach(m => { m.count = q; m.instanceMatrix.needsUpdate = true; }); NR.value.set(x, z, r);
    };
  }
  onp('Teleminora va mehmonxona', .7); await past(); belgilar(scene, TX);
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
