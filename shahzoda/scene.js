import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||720),H=W*16/9;
const S=await(await fetch('sched.json')).json(),ST=S.stage,END=S.end;           // bosqich vaqtlari
const SUN=new T.Vector3(.39288,.25882,-.88242);
const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)},rnd=(s=>()=>((s=Math.imul(s^s>>>15,1|s))^(s+=Math.imul(s^s>>>7,61|s))^s>>>14)/2**32*1)(9);
const hash=n=>{const x=Math.sin(n*127.1+3.7)*43758.5453;return x-Math.floor(x)};
/* ---------- yugurish: masofa, qadam, sakrash ---------- */
const DT=1/240,N=Math.ceil((END+2)/DT),Dt=new Float32Array(N),Ph=new Float32Array(N);
const J=S.jumps;                                                                 // [boshlanish, davomiylik, balandlik]
const speed=t=>6.6+2.9*ss(ST.mblur-.1,ST.mblur+.8,t);
{let d=0,p=0;for(let i=0;i<N;i++){const t=i*DT;Dt[i]=d;Ph[i]=p;let k=1;for(const j of J)k*=1-.8*ss(j[0]-.02,j[0]+.1,t)*(1-ss(j[0]+j[1]-.12,j[0]+j[1],t));d+=speed(t)*DT;p+=DT*k*(speed(t)/6.6)**.6/.64}}
const lerpT=(A,t)=>{const x=Math.max(0,t)/DT,i=Math.min(N-2,x|0);return A[i]+(A[i+1]-A[i])*(x-i)},D=t=>t<0?t*6.6:lerpT(Dt,t);
const hop=t=>{for(const j of J){const u=(t-j[0])/j[1];if(u>0&&u<1)return j[2]*4*u*(1-u)}return 0};
const blades=S.blades.map((t,i)=>({t,z:-D(t),s:i%2?1:-1}));
const px=t=>{let x=.35*Math.sin(t*.5)+.2*Math.sin(t*.83+1);for(const b of blades)x+=-b.s*.75*Math.exp(-(((t-b.t)/.55)**2));return x};
/* ---------- renderer ---------- */
const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true,powerPreference:'high-performance'});R.setSize(W,H,false);document.body.append(R.domElement);
R.toneMapping=T.NoToneMapping;R.outputColorSpace=T.LinearSRGBColorSpace;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.shadowMap.autoUpdate=false;R.setClearColor(0,0);
const scene=new T.Scene(),cam=new T.PerspectiveCamera(60,W/H,.1,1600),mir=new T.PerspectiveCamera(60,W/H,.1,1600);
const sky=new T.DataTexture(new Uint16Array(await(await fetch('sky.bin')).arrayBuffer()),2048,1024,T.RGBAFormat,T.HalfFloatType);sky.mapping=T.EquirectangularReflectionMapping;sky.minFilter=sky.magFilter=T.LinearFilter;sky.wrapS=T.RepeatWrapping;sky.needsUpdate=true;
scene.environment=new T.PMREMGenerator(R).fromEquirectangular(sky).texture;
const hemi=new T.HemisphereLight(0xe6eef5,0xb9b2a6,2.2),sun=new T.DirectionalLight(0xffffff,2);scene.add(hemi,sun,sun.target);
sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-24,right:24,top:26,bottom:-20,near:1,far:130});sun.shadow.bias=-.0006;sun.shadow.normalBias=.04;sun.shadow.radius=3;
/* ---------- materiallar ---------- */
const G={uF:{value:new T.Vector3()},uZ:{value:0},uT:{value:0},uSSS:{value:0},uSun:{value:SUN},uSunC:{value:new T.Color()}};
const TL=new T.TextureLoader(),tex=async(f,c)=>{const t=await TL.loadAsync(f);t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;if(c)t.colorSpace=T.SRGBColorSpace;return t};
const TX={};for(const k of 'bfks')TX[k]={map:await tex(k+'_a.jpg',1),normalMap:await tex(k+'_n.jpg'),roughnessMap:await tex(k+'_r.jpg')};
const patch=(m,o={})=>{m.onBeforeCompile=s=>{Object.assign(s.uniforms,G);
 s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vW;varying float vCu;uniform float uT;').replace('#include <begin_vertex>','#include <begin_vertex>\n'+(o.vert||'')).replace('#include <project_vertex>',`#include <project_vertex>
 {vec4 q=vec4(transformed,1.);
 #ifdef USE_INSTANCING
 q=instanceMatrix*q;
 #endif
 vW=(modelMatrix*q).xyz;}`);
 let f=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vW;varying float vCu;uniform vec3 uF,uSun,uSunC;uniform float uZ,uSSS,uT;float fr(float F){return smoothstep(F,F-5.,uZ-vW.z);}');
 f=f.replace('#include <clipping_planes_fragment>','#include <clipping_planes_fragment>\n'+(o.lh==1?'if(uZ-vW.z>=uF.x-2.5)discard;':o.lh==2?'if(uZ-vW.z<uF.x-2.5)discard;':''));
 if(m.map)f=f.replace('#include <map_fragment>',`vec4 tx=texture2D(map,vMapUv);${o.flat?`vec3 fl=vec3(${o.flat});`:'vec3 fl=vec3(.72);'}
 ${o.far?`tx.rgb=mix(tx.rgb,fl,smoothstep(60.,200.,uZ-vW.z)*.7);`:''}
 diffuseColor.rgb*=mix(fl,tx.rgb,fr(uF.x));{float gl=abs(uZ-vW.z-uF.x+2.5);diffuseColor.rgb+=vec3(1.,.75,.35)*exp(-gl*gl*9.)*.35*step(.5,uF.x)*step(uF.x,160.);}`);
 if(m.normalMap)f=f.replace('#include <normal_fragment_maps>',T.ShaderChunk.normal_fragment_maps.replaceAll('normalScale','(normalScale*fr(uF.y))'));
 if(m.roughnessMap)f=f.replace('#include <roughnessmap_fragment>',`float roughnessFactor=mix(.92,clamp(roughness*texture2D(roughnessMap,vRoughnessMapUv).g,.04,1.),fr(uF.z));`);
 if(m.metalness>0)f=f.replace('#include <metalnessmap_fragment>','float metalnessFactor=metalness*fr(uF.z);roughnessFactor=mix(.9,roughnessFactor,fr(uF.z));');
 if(o.sss)f=f.replace('#include <emissivemap_fragment>',`{vec3 Nw=normalize(cross(dFdx(vW),dFdy(vW))),V=normalize(cameraPosition-vW);if(dot(Nw,V)<0.)Nw=-Nw;float b=smoothstep(.05,.75,-dot(Nw,uSun)),fw=pow(max(0.,dot(-V,uSun)),6.);
 float weave=.86+.14*sin(vW.y*160.)*sin((vW.x+vW.z)*160.);totalEmissiveRadiance+=uSSS*mix(diffuseColor.rgb,vec3(1.,.42,.10)*diffuseColor.r,.38)*uSunC*(.30*b+.75*b*fw+.07)*weave*1.25*(.55+.9*pow(.5+.5*sin(vCu*22.),1.5));}`);
 s.fragmentShader=f};m.customProgramCacheKey=()=>JSON.stringify(o)+!!m.map+(m.metalness>0);return m};
const M={},mk=(n,c,x,p={},o={})=>{const mm=(lh)=>patch(new T.MeshStandardMaterial({color:c,roughness:1,...(x?TX[x]:{}),...p}),{...o,lh});M[n]=[mm(0),mm(1),mm(2)]};
mk('brick',0xe0b684,'b');mk('stone',0xe9cfa6,'s');mk('dark',0x8a5f3f,'s');mk('floor',0xffffff,'f',{envMapIntensity:1.25},{flat:'.60,.56,.50'});mk('tile',0xffffff,'k',{roughness:4.5,envMapIntensity:.7},{flat:'.13,.36,.42'});mk('gold',0xe0a23c,'s',{metalness:.9,roughness:.42});
mk('wood',0x6b3f22,'s');mk('leaf',0x4f7a35,'s',{side:2});mk('dome',0x3fb0ae,'k',{},{flat:'.35,.55,.55'});mk('city',0xd9a878,'b',{},{far:1});mk('sand',0xc79a68,'s',{},{far:1});mk('mount',0x9a7468,'s');mk('iron',0x9aa0a6,'s',{metalness:.95,roughness:.35});
M.lamp=[0,1,2].map(()=>patch(new T.MeshStandardMaterial({color:0xffc878,emissive:0xff9a3c,emissiveIntensity:2.2})));
/* ---------- geometriya yig'uvchi ---------- */
const SZ={brick:4,stone:4,dark:4,floor:4,tile:2,gold:2,wood:2,leaf:2,dome:3,city:7,sand:30,mount:120,iron:1,lamp:1},bag={},m4=new T.Matrix4,CH=24;
function put(mat,g,x=0,y=0,z=0,o={}){g=g.index?g.toNonIndexed():g;if(o.flat||o.lh==1)g.computeVertexNormals();
 m4.compose(new T.Vector3(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(o.rx||0,o.ry||0,o.rz||0)),new T.Vector3(...(o.s||[1,1,1])));g.applyMatrix4(m4);
 if(!o.uv){const p=g.attributes.position,n=g.attributes.normal,u=g.attributes.uv,s=SZ[mat];for(let i=0;i<p.count;i++){const j=i-i%3,a=Math.abs(n.getX(j)),b=Math.abs(n.getY(j)),c=Math.abs(n.getZ(j));if(b>=a&&b>=c)u.setXY(i,p.getX(i)/s,p.getZ(i)/s);else if(a>c)u.setXY(i,p.getZ(i)/s,p.getY(i)/s);else u.setXY(i,p.getX(i)/s,p.getY(i)/s)}}
 for(const k in g.attributes)if(!['position','normal','uv'].includes(k))g.deleteAttribute(k);
 const c=o.far?'f'+Math.floor(z/90):Math.floor(z/CH),key=[mat,o.lh||0,c,o.ns?1:0].join('|');(bag[key]??=[]).push(g)}
const box=(mat,w,h,d,x,y,z,o)=>put(mat,new T.BoxGeometry(w,h,d),x,y,z,o);
function archShape(w,h,ow,oh,hi){const s=new T.Shape([[-w/2,-.06],[w/2,-.06],[w/2,h],[-w/2,h]].map(p=>new T.Vector2(...p))),a=ow/2,sp=oh*.56,q=new T.Path;q.moveTo(-a,-.05);q.lineTo(-a,sp);
 if(hi){q.bezierCurveTo(-a*1.02,sp+(oh-sp)*.62,-a*.42,sp+(oh-sp)*.80,0,oh);q.bezierCurveTo(a*.42,sp+(oh-sp)*.80,a*1.02,sp+(oh-sp)*.62,a,sp)}else{q.lineTo(-a*.6,sp+(oh-sp)*.62);q.lineTo(0,oh);q.lineTo(a*.6,sp+(oh-sp)*.62);q.lineTo(a,sp)}q.lineTo(a,-.05);q.closePath();s.holes=[q];return s}
function rim(ow,oh,t){const o=archShape(1,1,ow,oh,1).holes[0].getPoints(14),b=archShape(1,1,ow+t*2,oh+t*1.5,1).holes[0].getPoints(14),s=new T.Shape(b);s.holes=[new T.Path(o)];return s}
const ext=(s,d,c=10)=>{const g=new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:false,curveSegments:c});g.translate(0,0,-d/2);return g};
function arch(mat,w,h,ow,oh,d,x,y,z,ry){put(mat,ext(archShape(w,h,ow,oh,1),d,12),x,y,z,{ry,lh:1});put(mat,ext(archShape(w,h,ow,oh,0),d),x,y,z,{ry,lh:2});
 put('stone',ext(rim(ow,oh,.16),d+.14),x,y,z,{ry,lh:1});put('gold',ext(rim(ow+.32,oh+.24,.04),d+.16),x,y,z,{ry,lh:1})}
function column(x,z,h,r=.24){const pr=[[1.5,0],[1.5,.12],[1.35,.2],[1.42,.3],[1.05,.4],[1,.5],[.86,h-.62],[1.0,h-.56],[.95,h-.5],[1.25,h-.3],[1.6,h-.16],[1.6,h]].map(p=>new T.Vector2(p[0]*r,p[1]));
 const g=new T.LatheGeometry(pr,20),p=g.attributes.position;put('stone',g,x,0,z,{lh:1});put('stone',new T.CylinderGeometry(r,r*1.1,h,5),x,h/2,z,{lh:2});
 put('gold',new T.TorusGeometry(r*1.03,.025,6,20),x,h-.56,z,{rx:Math.PI/2,lh:1})}
const domeP=(r,h,n)=>{const c=new T.CubicBezierCurve(new T.Vector2(r*.9,0),new T.Vector2(r*1.35,h*.45),new T.Vector2(r*.55,h*.75),new T.Vector2(0.01,h));return c.getPoints(n)};
function dome(x,y,z,r,o){put('dome',new T.LatheGeometry(domeP(r,r*1.75,14),26),x,y,z,{...o,lh:1});put('gold',new T.ConeGeometry(r*.05,r*.7,6),x,y+r*2,z,{...o,lh:1});put('dome',new T.LatheGeometry(domeP(r,r*1.75,3),6),x,y,z,{...o,lh:2})}
function minaret(x,y,z,r,h,o){for(const lh of[1,2]){const n=lh==1?16:5;put('city',new T.CylinderGeometry(r*.72,r,h,n),x,y+h/2,z,{...o,lh});if(lh==1){for(const k of[.55,.8]){put('stone',new T.CylinderGeometry(r*1.5,r*.85,r*.9,n),x,y+h*k,z,{...o,lh});}put('tile',new T.CylinderGeometry(r*.79,r*.8,h*.07,n),x,y+h*.68,z,{...o,lh})}}dome(x,y+h,z,r*.95,o)}
function lamp(x,y,z){put('iron',new T.CylinderGeometry(.008,.008,1.1,4),x,y+.75,z,{ns:1});put('lamp',new T.SphereGeometry(.12,10,8),x,y,z,{s:[1,1.35,1],ns:1});put('gold',new T.ConeGeometry(.15,.16,8),x,y+.22,z,{lh:1})}
/* ---------- yo'l ---------- */
const zat=t=>-D(t),L=D(END)+170,slots=Math.ceil(L/6),zone=(z,a,b)=>z<zat(a)&&z>zat(b),gaps=J.map(j=>[zat(j[0]+.06),zat(j[0]+j[1]-.05)]);
const POOL=[S.pool[0],S.pool[1]].map(zat),inPool=z=>z<POOL[0]&&z>POOL[1],curt=[],inGap=(a,b)=>gaps.find(g=>a>g[1]&&b<g[0]);
// pol: bo'shliq va hovuzdan tashqari bo'laklar
{let cuts=[[POOL[0],POOL[1]],...gaps].sort((a,b)=>b[0]-a[0]),z=16;const seg=(a,b)=>{for(let p=a;p>b+.01;p-=6){const q=Math.max(b,p-6),l=p-q;box('floor',4.0,.3,l,0,-.15,(p+q)/2);box('stone',1.05,.36,l,-2.5,-.15,(p+q)/2);box('stone',1.05,.36,l,2.5,-.15,(p+q)/2);box('brick',6.6,16,l,0,-8.3,(p+q)/2);}};
 for(const c of cuts){seg(z,c[0]);z=c[1]}seg(z,-L);
 for(const g of gaps)for(const s of[0,1]){box('stone',6.4,.42,.4,0,-.16,g[s]+(s?-.17:.17));}
 for(let p=POOL[0];p>POOL[1];p-=6){const l=Math.min(6,p-POOL[1]);box('tile',15,.3,l,3.5,-.55,p-l/2);box('brick',15,14,l,3.5,-7.7,p-l/2)}for(const z of[POOL[0]-.02,POOL[1]+.02])box('stone',15,.5,.3,3.5,-.27,z)}
for(let k=-3;k<slots;k++){const z=-(k+.5)*6,gp=inGap(z+3,z-3),pool=inPool(z),r=hash(k),c=zone(z,ST.sss-1.0,ST.part+1.2),v=zone(z,ST.vol-.8,ST.mblur-.6),wide=J.length&&z-3<gaps.at(-1)[0]&&z+3>gaps.at(-1)[1];
 // chap: ravoqli devor
 if(!wide){arch('brick',6,5.2,3.3,4.1,.7,-3.45,0,z,Math.PI/2);box('tile',.74,.75,6,-3.45,5.55,z);box('stone',.95,.16,6,-3.45,5.98,z);box('stone',.9,.12,6,-3.45,5.14,z);column(-3.0,z-3,5.1,.22);
  box(k%2?'tile':'dark',.3,5.2,6,-5.3,2.6,z);box('stone',2,.3,6,-4.6,-.15,z);if(gp||pool)box('brick',2.4,16,6,-4.6,-8.3,z);box('stone',2.4,.2,6,-4.5,5.3,z);if(k%2==0)lamp(-3.9,2.9,z);
  for(let i=0;i<4;i++)put('brick',ext(new T.Shape([[-.42,0],[.42,0],[.42,.55],[0,.95],[-.42,.55]].map(p=>new T.Vector2(...p))),.3),-3.45,6.05,z-2.25+i*1.5,{ry:Math.PI/2})}
 // o'ng
 const ra=v||c||(!pool&&(k%7)<2);if(!wide){if(ra){arch('brick',6,4.9,3.5,4.0,.55,3.3,0,z,Math.PI/2);box('tile',.6,.5,6,3.3,5.15,z);box('stone',.8,.14,6,3.3,5.46,z);column(2.95,z-3,4.85,.2);if(gp)box('brick',.8,16,6,3.3,-8.1,z)}
  else if(!pool){if(!gp){box('stone',.3,.14,6,2.85,.95,z);box('stone',.36,.16,6,2.85,.08,z);for(let i=0;i<8;i++){put('stone',new T.LatheGeometry([[.05,0],[.1,.12],[.05,.3],[.045,.5],[.09,.7]].map(p=>new T.Vector2(...p)),8),2.85,.16,z-2.6+i*.75,{lh:1});box('stone',.1,.75,.1,2.85,.5,z-2.6+i*.75,{lh:2})}column(2.85,z-3,1.5,.2);put('gold',new T.SphereGeometry(.17,12,8),2.85,1.65,z-3,{lh:1})}
   if(k%7==5)palm(4.9,-2.2,z)}
  else if(k%2)column(9.5,z,4.2,.25)}
 if(v){box('wood',7,.22,.3,0,5.3,z);box('wood',7,.22,.3,0,5.3,z-3);if(k%2)box('wood',2.2,.08,6,-1.6,5.45,z)}
 // darvoza
 if((k%9==6||c&&k%2==0)&&!pool&&!wide&&!inGap(z+1,z-1)){arch('brick',7.4,7.2,4.6,5.6,.9,0,0,z,0);box('tile',7.4,.9,.94,0,7.6,z);box('stone',7.7,.18,1.15,0,8.1,z);for(let i=-3;i<=3;i++)put('brick',ext(new T.Shape([[-.4,0],[.4,0],[.4,.55],[0,1],[-.4,.55]].map(p=>new T.Vector2(...p))),.4),i*1.05,8.18,z);lamp(0,4.4,z+.1);
  if(c)for(const s of[-1,1])curt.push([s*1.62,4.35,z+.55,0,1.35,4.0,k])}
 if(c)curt.push([3.0,3.9,z,Math.PI/2,3.0,3.7,k+.3],[k%2?-1.1:1.0,5.2,z-3,0,.8,1.9,k+.6]);else if(!wide&&!pool&&k%3==0)curt.push([-3.02,4.2,z,Math.PI/2,1.0,2.4,k])}
function palm(x,y,z){let cx=x;for(let i=0;i<9;i++){put('wood',new T.CylinderGeometry(.13,.17,.75,7),cx,y+i*.7,z,{rz:-.05*i*.4});cx+=.012*i}const ty=y+6.2;for(let i=0;i<13;i++){const a=i*2.4,l=2.5+hash(i)*.7;for(const lh of[1,2]){const n=lh==1?9:2,g=new T.PlaneGeometry(l,lh==1?.55:.4,n*2,2),p=g.attributes.position;for(let j=0;j<p.count;j++){const u=(p.getX(j)+l/2)/l,v=p.getY(j);p.setXYZ(j,u*l*.9,.55*u-1.75*u*u-Math.abs(v)*.5,v*(1-u*.85)*(lh==1&&j%2?1.25:.7))}g.computeVertexNormals();put('leaf',g,cx,ty,z,{ry:a,lh})}}}
// sardobalar (pichoqlar)
const blade=blades.map(b=>{const g=new T.Group,s=new T.Shape;s.absarc(0,-.1,.95,Math.PI*1.08,Math.PI*1.92);s.absarc(0,.35,1.02,Math.PI*1.80,Math.PI*1.20,true);const m=new T.Mesh(ext(s,.05,24),M.iron[0]);m.position.y=-3.6;const p=new T.Mesh(new T.CylinderGeometry(.035,.035,4.1,8),M.iron[0]);p.position.y=-2.1;const h=new T.Mesh(new T.CylinderGeometry(.16,.16,.5,12),M.gold[0]);h.rotation.x=Math.PI/2;g.add(m,p,h);g.position.set(0,4.95,b.z);g.traverse(o=>{o.castShadow=true;if(o.geometry)for(let i=0,u=o.geometry.attributes.uv;i<u.count;i++)u.setXY(i,u.getX(i)*.5,u.getY(i)*.5)});scene.add(g);box('wood',7,.3,.4,0,5.1,b.z);return g});
// shahar
{box('sand',900,1,L+1400,0,-22,-L/2,{far:1,ns:1});for(let i=0;i<330;i++){const s=i%2?1:-1,q=hash(i+.3),x=s*(16+q*q*190+(s<0?6:0)),z=60-hash(i*1.7)*(L+420),w=6+hash(i*2.1)*11,h=6+hash(i*3.3)*13*(1-.3*q),d=6+hash(i*4.1)*11,o={far:1,ns:1};box('city',w,h,d,x,-22+h/2,z,o);box('stone',w+.5,.5,d+.5,x,-22+h,z,o);const t=hash(i*5.9);if(t<.36){put('city',new T.CylinderGeometry(w*.3,w*.32,2,12),x,-21+h,z,o);dome(x,-20+h,z,w*.31,o)}else if(t<.52)minaret(x,-22,z,1.2+hash(i)*.7,h+14+hash(i*7)*12,o);else if(t<.75)box('city',w*.5,4,d*.6,x+w*.1,-20+h,z,o);
 if(q<.4)for(let a=0;a<4;a++)box('dark',.1,1.6,1,x-s*w/2,-22+h-2.6,z-d*.36+a*d*.24,o)}
 for(const[x,z,r]of[[-46,-L*.28,11],[58,-L*.5,13],[-40,-L*.72,10],[31,-L+38,15],[-10,-L-150,26]]){const o={far:1,ns:1};box('city',r*2.4,24,r*2.4,x,-12,z,o);box('tile',r*2.5,2,r*2.5,x,-.5,z,o);put('tile',new T.CylinderGeometry(r*.86,r*.9,5,24),x,2.5,z,o);dome(x,5,z,r*.92,o);for(const a of[-1,1])for(const b of[-1,1])minaret(x+a*r*1.5,-22,z+b*r*1.5,1.7,22+r*2.4,o)}}
for(const key in bag){const[mat,lh,,ns]=key.split('|'),g=mergeGeometries(bag[key]),m=new T.Mesh(g,M[mat][+lh]);m.castShadow=ns=='0';m.receiveShadow=true;scene.add(m)}
const mount=new T.Group;for(const[d,h,s]of[[620,75,1],[840,140,5]]){const p=[],n=160;for(let i=0;i<n;i++){const f=j=>{const a=j/n*Math.PI*2;let y=0;for(let o=0;o<6;o++)y+=Math.abs(Math.sin(a*(3+s)*2**o*.5+s*o*1.7))*.55**o;return[Math.cos(a)*d,-25+h*y*.62,Math.sin(a)*d]};const a=f(i),b=f(i+1);p.push(a[0],-40,a[2],b[0],-40,b[2],...b,a[0],-40,a[2],...b,...a)}const g=new T.BufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(new Float32Array(p.length/3*2),2));g.computeVertexNormals();const m=new T.Mesh(g,new T.MeshStandardMaterial({color:0x8a6a66,side:2}));mount.add(m)}scene.add(mount);
// pardalar
const wave=`{float k=smoothstep(.0,1.,.5-uv.y+.5);float ph=modelMatrix[3].z*1.7+modelMatrix[3].x;transformed.z+=(sin(uv.x*22.+ph)*.05+sin(uv.x*9.-uT*2.4+ph+uv.y*3.)*.09*k+sin(uT*1.7+ph-uv.y*4.)*.16*k);transformed.x*=1.-.10*k*(1.-k);vCu=uv.x;}`;
const CM=[0xc0182a,0xd8781c,0x8a1650].map(c=>patch(new T.MeshStandardMaterial({color:c,roughness:.8,side:2}),{sss:1,vert:wave}));
for(const[x,y,z,ry,w,h,k]of curt){const m=new T.Mesh(new T.PlaneGeometry(w,h,24,24),CM[Math.floor(hash(k*1.3)*2.99)]);m.position.set(x,y-h/2,z);m.rotation.y=ry;m.castShadow=m.receiveShadow=true;scene.add(m)}
// suv
const refl=new T.WebGLRenderTarget(W/2,H/2,{type:T.HalfFloatType,samples:0});
const water=new T.Mesh(new T.PlaneGeometry(15,POOL[0]-POOL[1]).rotateX(-Math.PI/2),new T.ShaderMaterial({uniforms:{...G,tR:{value:refl.texture},tS:{value:sky},tK:{value:TX.k.map},uM:{value:new T.Matrix4},uR:{value:0},uSk:{value:0},uX:{value:0}},vertexShader:'varying vec3 vW;void main(){vec4 p=modelMatrix*vec4(position,1.);vW=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}',fragmentShader:`varying vec3 vW;uniform sampler2D tR,tS,tK;uniform mat4 uM;uniform float uR,uT,uZ,uSk,uX;uniform vec3 uSun,uSunC;
 vec3 sk(vec3 d){return texture2D(tS,vec2(atan(d.z,d.x)/6.28318+.5,asin(clamp(d.y,-1.,1.))/3.14159+.5)).rgb;}
 float hh(vec2 p){float h=0.;h+=sin(p.x*2.1+uT*1.3+sin(p.y*1.3))*.5+sin(p.y*2.7-uT*1.6+p.x)*.4+sin(dot(p,vec2(5.1,3.3))+uT*2.4)*.2;for(int i=0;i<5;i++){float a=float(i)*.32+fract(uT*3.1)*.32;vec2 c=vec2(uX+(mod(floor(uT*3.1)-float(i),2.)-.5)*.3,uZ+a*2.1+.1);float d=length(p-c);h+=sin(d*17.-a*24.)*exp(-pow((d-a*1.4)*2.6,2.))*1.7*exp(-a*1.5);}return h*.012;}
 void main(){vec2 p=vW.xz;float e=.03;vec3 n=normalize(vec3(hh(p)-hh(p+vec2(e,0)),e,hh(p)-hh(p+vec2(0,e))));vec3 V=normalize(cameraPosition-vW);n=normalize(mix(n,vec3(0,1,0),smoothstep(6.,40.,length(cameraPosition-vW))*.8));
 vec4 q=uM*vec4(vW+vec3(n.x,0,n.z)*1.4,1.);vec4 r=texture2D(tR,clamp(q.xy/q.w*.5+.5,.002,.998));vec3 d=reflect(-V,n);d.y=abs(d.y);vec3 rc=mix(sk(d),r.rgb,r.a);float F=.10+.90*pow(1.-max(dot(n,V),0.),3.2);
 vec3 bt=pow(texture2D(tK,(p-V.xz/V.y*.35+n.xz*1.2)*.5).rgb,vec3(1.))*mix(vec3(.6),vec3(.42,.30,.26),uSk)*vec3(.55,.9,.95);vec3 a=mix(vec3(.16,.42,.50),bt*.9+vec3(.0,.03,.04),uR);
 vec3 c=mix(a,mix(a,rc,clamp(F+.12,0.,1.)),uR)+uR*uSunC*pow(max(dot(d,uSun),0.),900.)*3.;gl_FragColor=vec4(c,1.);}`}));
water.position.set(3.5,0,(POOL[0]+POOL[1])/2);scene.add(water);
/* ---------- shahzoda ---------- */
const gl=await new GLTFLoader().loadAsync('Xbot.glb'),hero=new T.Group;hero.add(gl.scene);gl.scene.rotation.y=Math.PI;scene.add(hero);
const mix=new T.AnimationMixer(gl.scene),run=mix.clipAction(gl.animations.find(a=>a.name=='run'));run.play();const B={};gl.scene.traverse(o=>{if(o.isBone)B[o.name.replace(/mixamorig:?/,'')]=o});
const cm=(c,p={})=>patch(new T.MeshStandardMaterial({color:c,roughness:.8,...p}),{h:1});
const skin=cm(0xa8683f,{roughness:.6}),cream=cm(0xe6d6b4),blue=cm(0x14506a),redM=cm(0xb01c28,{side:2}),leath=cm(0x4a2716,{roughness:.55}),hair=cm(0x17100c,{roughness:.5}),gold=cm(0xe0a640,{metalness:.9,roughness:.35});
const body=[];gl.scene.traverse(o=>{if(o.isSkinnedMesh)body.push(o)});
const nz=(x,y,z)=>Math.sin(x*41+y*9)*Math.sin(y*37+z*23)*.5+Math.sin(z*51-y*29+x*13)*.5;
function shell(mat,pred,off){for(const b of body){const g=b.geometry,p=g.attributes.position,n=g.attributes.normal,ix=g.index,keep=[],q=p.clone();const v=new T.Vector3;
  for(let i=0;i<ix.count;i+=3){let ok=1;for(let j=0;j<3;j++){v.fromBufferAttribute(p,ix.getX(i+j));if(!pred(v.x,v.y,v.z))ok=0}if(ok)keep.push(ix.getX(i),ix.getX(i+1),ix.getX(i+2))}if(!keep.length)continue;
  for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);const o=off(v.x,v.y,v.z);q.setXYZ(i,v.x+n.getX(i)*o,v.y+n.getY(i)*o*.6,v.z+n.getZ(i)*o)}
  const h=g.clone();h.setAttribute('position',q);h.setIndex(keep);const nn=n.clone();h.computeVertexNormals();const cn=h.attributes.normal;for(let i=0;i<nn.count;i++){const a=new T.Vector3().fromBufferAttribute(cn,i),bb=new T.Vector3().fromBufferAttribute(nn,i);if(a.lengthSq()>.1){a.lerp(bb,.35).normalize();cn.setXYZ(i,a.x,a.y,a.z)}else cn.setXYZ(i,bb.x,bb.y,bb.z)}
  const m=new T.SkinnedMesh(h,mat);m.bind(b.skeleton,b.bindMatrix);m.castShadow=m.receiveShadow=true;m.frustumCulled=false;b.parent.add(m)}}
for(const b of body){b.material=skin;b.castShadow=b.receiveShadow=true;b.frustumCulled=false}
const ax=x=>Math.abs(x);
shell(cream,(x,y)=>ax(x)<.32&&y>.30&&y<1.07,(x,y,z)=>.022+.045*ss(.30,.42,y)*(1-ss(.62,.95,y))+.010*nz(x,y*1.6,z));
shell(leath,(x,y)=>ax(x)<.32&&y<.40,(x,y,z)=>.012+.02*ss(.33,.4,y));
shell(blue,(x,y)=>ax(x)<.235&&y>.98&&y<1.50,(x,y,z)=>.020+.004*nz(x,y,z)+.03*ss(.17,.23,ax(x)));
shell(redM,(x,y)=>ax(x)<.3&&y>.985&&y<1.115,(x,y,z)=>.045+.006*Math.sin(y*160+x*14));
shell(leath,(x,y)=>ax(x)>.50&&ax(x)<.725&&y>1.2,()=>.012);shell(gold,(x,y)=>(ax(x)>.505&&ax(x)<.535||ax(x)>.69&&ax(x)<.725)&&y>1.2,()=>.020);
shell(hair,(x,y,z)=>ax(x)<.15&&(y>1.70-.0*z||z<.035&&y>1.565),(x,y,z)=>.020+.016*nz(x*1.6,y*1.2,z*1.6));
{const cu=[];for(let i=0;i<230;i++){const a=i*2.39996,yy=1-(i/230)*1.28,rr=Math.sqrt(Math.max(0,1-yy*yy)),X=Math.cos(a)*rr,Z=Math.sin(a)*rr;if(yy<.42&&Z>.15||yy<.1&&Z>-.1)continue;const g=new T.IcosahedronGeometry(.020+.014*hash(i),1);g.scale(1,.8+.5*hash(i*2),1);g.translate(X*(.093+.012*hash(i*3)),yy*.118+.012*hash(i*4),Z*.108);cu.push(g)}
 const m=new T.Mesh(mergeGeometries(cu),hair);m.castShadow=true;m.scale.setScalar(100);m.position.set(0,10.2,1.6);B.Head.add(m);for(let i=0;i<3;i++){const t=new T.Mesh(new T.IcosahedronGeometry(3.4-i*.8,1),hair);t.position.set((i%2)*1.2,5.5-i*3.6,-10.5-i*1.8);t.castShadow=true;B.Head.add(t)}}
shell(redM,(x,y,z)=>ax(x)<.15&&y>1.665&&y<1.715,()=>.040);
shell(redM,(x,y,z)=>ax(x)<.13&&y>1.44&&y<1.545,(x,y,z)=>.045+.012*nz(x*.7,y*2,z));
{const sw=new T.Group,cv=new T.CubicBezierCurve3(new T.Vector3(0,.42,0),new T.Vector3(0,.1,0),new T.Vector3(.02,-.25,0),new T.Vector3(.17,-.55,0)),tube=new T.TubeGeometry(cv,20,.028,8);tube.scale(1,1,.55);sw.add(new T.Mesh(tube,leath));
 for(const u of[.02,.5,.98]){const p=cv.getPoint(u),m=new T.Mesh(new T.TorusGeometry(.03,.009,6,12),gold);m.rotation.x=Math.PI/2;m.position.copy(p);sw.add(m)}const gd=new T.Mesh(new T.BoxGeometry(.17,.022,.03),gold);gd.position.y=.44;const h=new T.Mesh(new T.CylinderGeometry(.015,.018,.16,8),redM);h.position.y=.53;const pm=new T.Mesh(new T.SphereGeometry(.026,10,8),gold);pm.position.y=.62;sw.add(gd,h,pm);sw.traverse(o=>o.castShadow=true);sw.scale.setScalar(100);sw.position.set(0,2,-17.5);sw.rotation.set(.05,0,.62);B.Spine2.add(sw)}
// sharf va belbog' uchlari
const RN=40,ribs=[[.075,1.35,-.02,.0],[.065,1.05,.05,1.9],[.06,.70,-.02,3.1],[.055,.56,.05,4.4]].map(([w,l,dx,ph],i)=>{const g=new T.BufferGeometry;g.setAttribute('position',new T.BufferAttribute(new Float32Array(RN*2*3),3));g.setAttribute('uv',new T.BufferAttribute(new Float32Array(RN*4),2));const ix=[];for(let k=0;k<RN-1;k++)ix.push(k*2,k*2+1,k*2+2,k*2+1,k*2+3,k*2+2);g.setIndex(ix);const m=new T.Mesh(g,redM);m.frustumCulled=false;m.castShadow=true;scene.add(m);return{m,w,l,dx,ph,i}});
/* ---------- zarralar ---------- */
const PN=900,pg=new T.BufferGeometry;for(const[a,n]of[['position',3],['col',4],['size',1]])pg.setAttribute(a,new T.BufferAttribute(new Float32Array(PN*n),n));
const pts=new T.Points(pg,new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,uniforms:{h:{value:H}},vertexShader:'attribute vec4 col;attribute float size;varying vec4 c;uniform float h;void main(){c=col;vec4 p=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*p;gl_PointSize=min(size*h*projectionMatrix[1][1]*.5/-p.z,260.);}',fragmentShader:'varying vec4 c;void main(){float d=length(gl_PointCoord-.5)*2.;float a=smoothstep(1.,.0,d);a*=a*c.a;gl_FragColor=vec4(c.rgb*a,a*step(0.,c.a));}'}));pts.frustumCulled=false;scene.add(pts);
const birds=[];for(let i=0;i<22;i++){const g=new T.BufferGeometry;g.setAttribute('position',new T.BufferAttribute(new Float32Array([0,0,-.25,0,0,.3,-1,0,.1,0,0,-.25,1,0,.1,0,0,.3]),3));const m=new T.Mesh(g,new T.MeshBasicMaterial({color:0x1c1418,side:2}));m.frustumCulled=false;scene.add(m);birds.push(m)}
/* ---------- post ---------- */
const rtM=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4});rtM.depthTexture=new T.DepthTexture(W,H,T.UnsignedIntType);
const rtMask=new T.WebGLRenderTarget(W/2,H/2),rtAO=new T.WebGLRenderTarget(W/2,H/2,{type:T.HalfFloatType}),rtA=new T.WebGLRenderTarget(W/4,H/4,{type:T.HalfFloatType}),rtB=rtA.clone(),rtC=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType}),rtL=new T.WebGLRenderTarget(1024,1024);rtL.depthTexture=new T.DepthTexture(1024,1024,T.UnsignedIntType);
const oc=new T.OrthographicCamera(-1,1,1,-1,0,1),qd=new T.Mesh(new T.PlaneGeometry(2,2)),qs=new T.Scene;qs.add(qd);qd.frustumCulled=false;
const U={tC:{value:rtM.texture},tD:{value:rtM.depthTexture},tMk:{value:rtMask.texture},tAO:{value:rtAO.texture},tS:{value:sky},tL:{value:rtL.depthTexture},tG:{value:rtC.texture},tBl:{value:rtA.texture},iVP:{value:new T.Matrix4},pVP:{value:new T.Matrix4},P:{value:new T.Matrix4},iP:{value:new T.Matrix4},LM:{value:new T.Matrix4},cp:{value:new T.Vector3},uSun:{value:SUN},px:{value:new T.Vector2(1/W,1/H)},uAO:{value:0},uSky:{value:0},uVol:{value:0},uMB:{value:0},uGr:{value:0},uT:G.uT,dir:{value:new T.Vector2}};
const HD=`precision highp float;varying vec2 u;uniform sampler2D tC,tD,tMk,tAO,tS,tL,tG,tBl;uniform mat4 iVP,pVP,P,iP,LM;uniform vec3 cp,uSun;uniform vec2 px,dir;uniform float uAO,uSky,uVol,uMB,uGr,uT;
float h1(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
vec3 wp(vec2 q,float d){vec4 p=iVP*vec4(vec3(q,d)*2.-1.,1.);return p.xyz/p.w;}
vec3 sk(vec3 d){return texture2D(tS,vec2(atan(d.z,d.x)/6.28318+.5,asin(clamp(d.y,-1.,1.))/3.14159+.5)).rgb;}`;
const mkP=f=>new T.ShaderMaterial({uniforms:U,depthTest:false,depthWrite:false,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:HD+f});
const pAO=mkP(`vec3 vp(vec2 q){vec4 p=iP*vec4(vec3(q,texture2D(tD,q).r)*2.-1.,1.);return p.xyz/p.w;}
void main(){float d=texture2D(tD,u).r;float ao=0.,vl=0.;float n=h1(gl_FragCoord.xy);
 if(uAO>0.&&d<1.){vec3 p=vp(u);vec3 a=vp(u+vec2(px.x*2.,0))-p,b=p-vp(u-vec2(px.x*2.,0)),c=vp(u+vec2(0,px.y*2.))-p,e=p-vp(u-vec2(0,px.y*2.));vec3 N=normalize(cross(abs(a.z)<abs(b.z)?a:b,abs(c.z)<abs(e.z)?c:e));
  float r=min(.75*P[1][1]*.5/-p.z,.16);for(int i=0;i<14;i++){float f=(float(i)+n)/14.,t=(float(i)*2.4+n*6.283);vec2 q=u+vec2(cos(t)*px.x/px.y,sin(t))*r*f*f;vec3 v=vp(q)-p;float l=dot(v,v);ao+=max(0.,dot(v,N)-.015-.002*-p.z)/(l+.02)*smoothstep(1.6,.3,l);}ao=clamp(ao/14.*1.5,0.,1.);}
 if(uVol>0.){vec3 w=wp(u,min(d,.99995)),r=w-cp;float L=min(length(r),42.);r=normalize(r);for(int i=0;i<18;i++){float s=(float(i)+n)/18.;s=s*s*L;vec4 q=LM*vec4(cp+r*s,1.);vec3 c=q.xyz*.5+.5;float v=(c.x<0.||c.x>1.||c.y<0.||c.y>1.)?.6:step(c.z-.0015,texture2D(tL,c.xy).r);vec3 y=cp+r*s;v*=.7+.3*sin(y.x*1.3+uT*.4+sin(y.z*.9))*sin(y.y*1.7-uT*.3);vl+=v*2.*sqrt((float(i)+n)/18.)*L/18.;}float m=max(dot(r,uSun),0.);vl*=.0022+.0095*pow(m,4.);}
 gl_FragColor=vec4(1.-ao,vl,0,1);}`);
const pC=mkP(`void main(){vec4 c=texture2D(tC,u);float d=texture2D(tD,u).r;vec3 w=wp(u,d),r=normalize(w-cp);vec2 av=vec2(0);for(int i=0;i<4;i++)for(int j=0;j<4;j++)av+=texture2D(tAO,u+(vec2(i,j)-1.5)*px*2.).rg;av/=16.;
 float hz=max(r.y,0.);vec3 fl=mix(vec3(.62,.70,.76),vec3(.20,.38,.52),smoothstep(0.,.55,hz)),s=mix(fl,min(sk(r),vec3(9.))*.62,uSky);
 if(d>=.99999)c.rgb=mix(s,c.rgb,clamp(c.a,0.,1.)*0.);else{c.rgb*=mix(1.,pow(av.x,1.6),uAO);float L=length(w-cp);float f=1.-exp(-pow(max(L-14.,0.)*mix(.0035,.0042,uSky),1.15));f*=mix(1.,.94,1.);vec3 fd=normalize(vec3(r.x,max(r.y,.0)*.35+.045,r.z));vec3 fc=mix(vec3(.60,.68,.74),min(sk(fd),vec3(1.3,.85,.6))*.58,uSky);c.rgb=mix(c.rgb,fc,f);}
 c.rgb+=uVol*(1.-.35*uGr)*mix(1.,.26,smoothstep(35.,170.,length(w-cp)))*av.y*vec3(1.,.66,.34)*5.;gl_FragColor=vec4(c.rgb,1.);}`);
const pBr=mkP(`void main(){vec3 c=vec3(0);for(int i=0;i<4;i++)for(int j=0;j<4;j++)c+=min(texture2D(tG,u+(vec2(i,j)-1.5)*px).rgb,vec3(6.));c/=16.;gl_FragColor=vec4(c*smoothstep(.7,1.8,max(c.r,max(c.g,c.b))),1.);}`);
const pBl=mkP(`void main(){vec3 c=vec3(0);float s=0.;for(int i=-9;i<=9;i++){float g=exp(-float(i*i)/32.);c+=texture2D(tBl,u+dir*float(i)).rgb*g;s+=g;}gl_FragColor=vec4(c/s,1.);}`);
const pF=mkP(`vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec3 c;float mk=texture2D(tMk,u).r;if(uMB>0.){float d=texture2D(tD,u).r;vec3 w=wp(u,d);vec4 q=pVP*vec4(w,1.);vec2 v=(u-(q.xy/q.w*.5+.5))*uMB;float l=length(v);v*=min(1.,.09/max(l,1e-5));v*=1.-smoothstep(.02,.35,mk);float n=h1(gl_FragCoord.xy);vec4 a=vec4(0);for(int i=0;i<16;i++){vec2 q2=u-v*((float(i)+n)/16.-.35);float m=texture2D(tMk,q2).r;float k=mk>.3?1.:1.-.97*smoothstep(.02,.3,m);a+=vec4(texture2D(tG,q2).rgb,1.)*k;}c=a.rgb/a.a;c=mix(c,texture2D(tG,u).rgb,smoothstep(.05,.6,mk));}else c=texture2D(tG,u).rgb;
 vec3 b=texture2D(tBl,u).rgb;c+=b*(.10*uSky+.34*uGr);
 vec3 a=c*mix(.92,.86,uSky);vec3 o=mix(pow(clamp(aces(a*.95),0.,1.),vec3(1./2.2)),vec3(0),0.);
 vec3 g=aces(c*.72);g=pow(g,vec3(1./2.2));float l=dot(g,vec3(.3,.59,.11));g=mix(vec3(l),g,1.18);g=mix(g,g*g*(3.-2.*g),.55);g+=mix(vec3(-.012,.012,.05),vec3(.045,.012,-.04),smoothstep(.1,.75,l))*1.;vec2 e=u-.5;g*=1.-.62*pow(length(e*vec2(.95,.85)),2.4)*1.5;g+=(h1(gl_FragCoord.xy+fract(uT)*91.)-.5)*.022;
 o=mix(o,g,uGr);gl_FragColor=vec4(o+(h1(gl_FragCoord.yx)-.5)/255.,1.);}`);
const pass=(m,t)=>{qd.material=m;R.setRenderTarget(t);R.render(qs,oc)};
const white=new T.MeshBasicMaterial({color:0xffffff}),depthM=new T.MeshBasicMaterial({colorWrite:false,side:2});
/* ---------- kadr ---------- */
const v1=new T.Vector3,v2=new T.Vector3,front=(t,a)=>t<a?-5:(t-a)>1.7?1e4:-5+((t-a)/1.7)**2.0*150;
function camAt(t,c){const x=px(t-.12)*.62,y=hop(t-.06)*.55,z=-D(t),g=ss(ST.mblur,ST.mblur+.7,t),intro=1-ss(0,2.2,t);let sh=ss(ST.mblur,ST.mblur+1,t)*.012;const bob=Math.sin(lerpT(Ph,t)*Math.PI*4)*.012;
 c.fov=58+13*g;c.position.set(x+.42+.25*Math.sin(t*.31)+Math.sin(t*31)*sh,2.02+y+bob+Math.sin(t*27)*sh-.12*g,z+3.75-.35*g);v2.set(x*1.05+.12*Math.sin(t*.4),1.42+y*.9+.12*g,z-5);c.up.set(Math.sin(t*.45)*.018,1,0);c.lookAt(v2);c.updateProjectionMatrix();c.updateMatrixWorld()}
const vis=(l,on)=>l.forEach(o=>o.visible=on);
window.draw=t=>{const k=a=>ss(a,a+1.1,t),B0=S.cutback,back=B0&&t>B0[0]&&t<B0[1],kk=a=>back?0:k(a);
 G.uT.value=t;const z=-D(t),x=px(t),y=hop(t);G.uZ.value=z;G.uF.value.set(...[ST.noise,ST.normal,ST.rough].map(a=>back?-5:front(t,a)));
 const sk=kk(ST.sky);scene.environmentIntensity=.95*sk;hemi.intensity=2.3*(1-sk)+.10;sun.color.setRGB(1,1-.36*sk,1-.68*sk);sun.intensity=1.5*(1-sk)+6.2*sk;G.uSunC.value.copy(sun.color).multiplyScalar(sun.intensity*.33);sun.shadow.intensity=kk(ST.shadow);G.uSSS.value=kk(ST.sss);
 U.uAO.value=kk(ST.ao);U.uSky.value=sk;U.uVol.value=kk(ST.vol);U.uMB.value=back?0:.62*kk(ST.mblur);U.uGr.value=kk(ST.grade);
 // qahramon
 const ph=lerpT(Ph,t);mix.setTime(((ph%1)+1)%1*.7);hero.position.set(x,y,z);const vx=(px(t+.05)-px(t-.05))*10;hero.rotation.y=-vx*.10;hero.rotation.z=-vx*.045;
 let ja=0;for(const j of J){const u=(t-j[0])/j[1];if(u>0&&u<1)ja=Math.max(ja,ss(0,.25,u)*(1-ss(.72,1,u)))}
 if(ja){B.LeftArm.rotation.z+=ja*.9;B.RightArm.rotation.z-=ja*.9;B.LeftForeArm.rotation.y*=1-ja*.7;B.RightForeArm.rotation.y*=1-ja*.7;B.LeftUpLeg.rotation.x-=ja*.35;B.RightUpLeg.rotation.x+=ja*.18;B.Spine.rotation.x+=ja*.12}
 hero.updateMatrixWorld(true);
 for(const r of ribs){const a=v1;if(r.i<2){B.Neck.getWorldPosition(a);a.y+=.0;a.z+=.12;a.x+=r.dx}else{B.Hips.getWorldPosition(a);a.x+=(r.i==2?-.13:-.17);a.y+=.05;a.z+=.12}
  const p=r.m.geometry.attributes.position,vv=speed(t)/6.6;for(let k=0;k<RN;k++){const u=k/(RN-1),s=u*r.l,tt=t-s/7*1.1,w=r.w*(.55+.6*u)*(1-.0*u),lx=(px(tt)-x)+Math.sin(u*7.5-t*11+r.ph)*.13*u*(1.1-.2*u)+r.dx*u*2.5,ly=(hop(tt)-y)*.8-(r.i<2?.16:.34)*s/vv+Math.sin(u*9-t*13+r.ph*2)*.10*u,tw=Math.sin(u*4-t*6+r.ph)*.45+.25,hx=Math.cos(tw)*w,hy=Math.sin(tw)*w,zz=s*(r.i<2?.95:.75);
   p.setXYZ(k*2,a.x+lx-hx,a.y+ly-hy,a.z+zz);p.setXYZ(k*2+1,a.x+lx+hx,a.y+ly+hy,a.z+zz)}p.needsUpdate=true;r.m.geometry.computeVertexNormals()}
 blades.forEach((b,i)=>blade[i].rotation.z=b.s*.62*Math.cos((t-b.t)*2.7));
 mount.position.set(0,0,z);birds.forEach((m,i)=>{const T0=t*1.0,a=T0*4+i;m.position.set(26-((t*3.4+i*2.3+hash(i)*9)%70)+10,16+hash(i*3)*9+Math.sin(T0+i),z-70-hash(i*5)*40);m.scale.setScalar(.75);const p=m.geometry.attributes.position,f=Math.sin(a*2.3)*.45;p.setY(2,f);p.setY(4,f);p.needsUpdate=true;m.visible=sk>.3});
 // zarralar
 {const P=pg.attributes.position,C=pg.attributes.col,Z=pg.attributes.size,on=kk(ST.part);let n=0;const add=(x,y,z,r,g,b,a,s)=>{if(n<PN){P.setXYZ(n,x,y,z);C.setXYZW(n,r,g,b,a);Z.setX(n++,s)}};
  if(on>0){for(let i=0;i<330;i++){const q=hash(i),X=(hash(i*2)-.5)*11+Math.sin(t*.6+i)*.4,Y=.2+hash(i*3)*5+Math.sin(t*.8+i*2)*.2,zz=z+3-(((hash(i*4)*26-z-t*.5)%26)+26)%26,f=.5+.5*Math.sin(t*3+i*5);const wz=Math.floor(0);add(X,Y,zz,2.2*f,1.35*f,.6*f,on*.75,.018+.03*q)}
   const rate=70,e1=Math.floor(t*rate);for(let e=e1;e>e1-110;e--){const te=e/rate,age=t-te;if(te<ST.part||hop(te)>.05)continue;const s=e%2?1:-1,zz=-D(te),pol=inPool(zz);if(pol)continue;const lf=ss(0,.08,age)*(1-ss(.3,1.55,age));add(px(te)+s*.13+(hash(e)-.5)*(.3+age*1.1),.06+age*(.35+hash(e*3)*.45),zz+.1+(hash(e*5)-.5)*.3+age*.5,1.0,.62,.36,on*.34*lf,.25+age*1.05)}
   for(const j of J){const te=j[0]+j[1],age=t-te;if(age>0&&age<1.3)for(let i=0;i<46;i++){const a=i*.41,q=.5+hash(i);add(px(te)+Math.cos(a)*age*1.5*q/(1+age),.08+age*.5*hash(i*2),-D(te)+Math.sin(a)*age*1.2*q,1.05,.66,.4,on*.4*(1-ss(.2,1.3,age)),.3+age*.9)}}}
  if(inPool(z)&&y<.05||inPool(z+4)){const rate=100,e1=Math.floor(t*rate),o=kk(ST.sky);for(let e=e1;e>e1-60;e--){const te=e/rate,age=t-te,zz=-D(te);if(!inPool(zz))continue;const Y=(1.3+hash(e)*1.5)*age-4.9*age*age;if(Y<0)continue;add(px(te)+(e%2?.14:-.14)+(hash(e*2)-.5)*2.2*age,Y+.03,zz-age*2.2*hash(e*3),1.3,1.1,.95,.8*o,.022+.03*hash(e*7))}}
  for(let i=n;i<PN;i++){Z.setX(i,0);C.setXYZW(i,0,0,0,0);P.setXYZ(i,0,-99,0)}P.needsUpdate=C.needsUpdate=Z.needsUpdate=true}
 // kamera
 const dt=1/30;camAt(t-dt,cam);U.pVP.value.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse);camAt(t,cam);
 sun.target.position.set(0,0,z-13);sun.position.copy(SUN).multiplyScalar(60).add(sun.target.position);sun.target.updateMatrixWorld();sun.updateMatrixWorld();R.shadowMap.needsUpdate=true;
 // aks
 const pv=z>POOL[1]-4&&z-60<POOL[0];water.visible=false;pts.visible=false;const wm=water.material.uniforms;wm.uR.value=kk(ST.refl);wm.uSk.value=sk;wm.uX.value=x;
 if(pv&&wm.uR.value>0){mir.fov=cam.fov;mir.position.set(cam.position.x,-cam.position.y,cam.position.z);const d=cam.getWorldDirection(v1);mir.up.set(0,-1,0);mir.lookAt(v2.copy(mir.position).add(v1.set(d.x,-d.y,d.z)));mir.updateProjectionMatrix();mir.updateMatrixWorld();wm.uM.value.multiplyMatrices(mir.projectionMatrix,mir.matrixWorldInverse);R.clippingPlanes=[new T.Plane(new T.Vector3(0,1,0),-.01)];mount.visible=true;R.setRenderTarget(refl);R.render(scene,mir);R.clippingPlanes=[]}
 water.visible=pv;pts.visible=true;R.setRenderTarget(rtM);R.render(scene,cam);
 if(U.uVol.value>0){sun.shadow.updateMatrices(sun);const lc=sun.shadow.camera;U.LM.value.multiplyMatrices(lc.projectionMatrix,lc.matrixWorldInverse);scene.overrideMaterial=depthM;pts.visible=false;R.setRenderTarget(rtL);R.render(scene,lc);scene.overrideMaterial=null;pts.visible=true}
 if(U.uMB.value>0){const hid=[];scene.children.forEach(o=>{if(o!==hero&&!ribs.find(r=>r.m===o)&&o.visible){hid.push(o);o.visible=false}});scene.overrideMaterial=white;R.shadowMap.needsUpdate=false;R.setRenderTarget(rtMask);R.render(scene,cam);scene.overrideMaterial=null;hid.forEach(o=>o.visible=true)}
 U.iVP.value.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse).invert();U.P.value.copy(cam.projectionMatrix);U.iP.value.copy(cam.projectionMatrixInverse);U.cp.value.copy(cam.position);
 if(U.uAO.value>0||U.uVol.value>0)pass(pAO,rtAO);pass(pC,rtC);if(sk>0){pass(pBr,rtA);for(let i=0;i<2;i++){U.tBl.value=rtA.texture;U.dir.value.set((1+i*1.6)*4/W,0);pass(pBl,rtB);U.tBl.value=rtB.texture;U.dir.value.set(0,(1+i*1.6)*4/H);pass(pBl,rtA)}U.tBl.value=rtA.texture}
 pass(pF,null);return R.info.render.triangles};
window.D=D;window.ok=1;
