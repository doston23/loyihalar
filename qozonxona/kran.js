import * as THREE from 'three';
const W=1080,H=1920,V3=THREE.Vector3;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
let sd=11;const R=(a=0,b=1)=>{sd=(sd*16807)%2147483647;return a+(b-a)*sd/2147483647};
const ren=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});ren.setSize(W,H,false);
ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFShadowMap;ren.toneMapping=THREE.ACESFilmicToneMapping;ren.toneMappingExposure=1.0;
const sc=new THREE.Scene();sc.fog=new THREE.Fog(0x8fa9c8,22,135);
sc.add(new THREE.HemisphereLight(0xa9c6ee,0x8593ab,1.75));
const sun=new THREE.DirectionalLight(0xffc796,2.1);sun.position.set(16,13,14);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.radius=5;sun.shadow.bias=-.0008;sun.shadow.normalBias=.04;
Object.assign(sun.shadow.camera,{left:-20,right:20,top:20,bottom:-20,near:1,far:80});sun.target.position.set(-3,0,-4);sc.add(sun,sun.target);
// kamera: rasm olingan tomondan, gorizontal, linza siljitilgan
const CEN=new V3(-2.2,0,-.79),dir=new V3(6.15,0,7.5).normalize(),DIST=14.6,CAM=CEN.clone().addScaledVector(dir,DIST).setY(1.35);
const cam=new THREE.PerspectiveCamera(51,W/H,.1,600);
const bg=new THREE.Group();bg.position.set(CAM.x,0,CAM.z);bg.rotation.y=Math.atan2(dir.x,dir.z);sc.add(bg); // x=o'ng, -z=ichkariga
const std=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.85,...o});
const add=(p,g,m,x=0,y=0,z=0,sh=1)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=!!sh;p.add(o);return o};
const box=(p,w,h,d,m,x,y,z)=>add(p,new THREE.BoxGeometry(w,h,d),m,x,y,z);
const rod=(p,a,b,r,m,r2=r,s=8)=>{const v=b.clone().sub(a),o=add(p,new THREE.CylinderGeometry(r2,r,v.length(),s),m);o.position.copy(a).addScaledVector(v,.5);o.quaternion.setFromUnitVectors(new V3(0,1,0),v.normalize());return o};
const tex=(w,h,f,srgb=1)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));const t=new THREE.CanvasTexture(c);if(srgb)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t};
// osmon
sc.add(new THREE.Mesh(new THREE.SphereGeometry(300,32,20),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,fog:false,vertexShader:`varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
fragmentShader:`varying vec3 d;float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.03+7.1;a*=.5;}return s;}
void main(){vec3 v=normalize(d);float y=max(v.y,0.);vec3 c=mix(vec3(.83,.68,.62),vec3(.50,.62,.78),smoothstep(0.,.2,y));c=mix(c,vec3(.17,.29,.49),smoothstep(.12,.7,y));float k=smoothstep(.42,.8,fb(v.xz/(y+.25)*1.6));c=mix(c,vec3(.66,.70,.79),k*.6*smoothstep(.02,.2,y));gl_FragColor=vec4(c,1.);}`})));
// qorli yer
const gt=tex(2048,2048,g=>{g.fillStyle='#dfe7f2';g.fillRect(0,0,2048,2048);for(let i=0;i<900;i++){const r=R(20,130),x=R(0,2048),y=R(0,2048),a=g.createRadialGradient(x,y,0,x,y,r),c=R()>.5?'255,255,255':'178,196,222';a.addColorStop(0,`rgba(${c},.22)`);a.addColorStop(1,`rgba(${c},0)`);g.fillStyle=a;g.fillRect(x-r,y-r,2*r,2*r)}});
gt.wrapS=gt.wrapT=THREE.RepeatWrapping;gt.repeat.set(14,14);
{const geo=new THREE.PlaneGeometry(360,360,240,240),p=geo.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,p.getZ(i)+Math.sin(p.getX(i)*.7)*.03+R(-.05,.05));geo.computeVertexNormals();const m=add(sc,geo,std(0xffffff,{map:gt}));m.rotation.x=-Math.PI/2;m.castShadow=false}
// g'ildirak izlari
const tr=tex(128,1024,g=>{for(let y=0;y<1024;y+=16){g.fillStyle='rgba(110,126,152,.35)';g.fillRect(16,y,96,9)}g.fillStyle='rgba(135,150,176,.35)';g.fillRect(10,0,108,1024)});
for(const x of[2.6,4.7]){const m=add(bg,new THREE.PlaneGeometry(.55,30),new THREE.MeshStandardMaterial({map:tr,transparent:true,depthWrite:false,roughness:1}),x,.09,-15);m.rotation.set(-Math.PI/2,0,-.09);m.castShadow=false}
// beton maydoncha
const ct=tex(1024,512,g=>{g.fillStyle='#8d929b';g.fillRect(0,0,1024,512);for(let i=0;i<14000;i++){const v=R(110,175)|0;g.fillStyle=`rgba(${v},${v+3},${v+9},.35)`;g.fillRect(R(0,1024),R(0,512),R(1,4),R(1,4))}});
const PAD=.24;box(sc,6.6,PAD,3.5,std(0xffffff,{map:ct}),-2.0,PAD/2,-.79);
const snow=std(0xf0f5fd,{roughness:1});
for(let i=0;i<46;i++){const a=R(0,6.283),x=-2+Math.cos(a)*R(4.1,4.9),z=-.79+Math.sin(a)*R(2.4,3);const o=add(sc,new THREE.IcosahedronGeometry(1,2),snow,x,.02,z);o.scale.set(R(.3,.75),R(.1,.26),R(.3,.6));o.rotation.y=R(0,3)}
// modul: devorlar rasmning o'zidan, proyeksiya orqali
const mod=new THREE.Group();sc.add(mod);const swing=new THREE.Group();mod.add(swing);
const pm=new THREE.ShaderMaterial({side:THREE.DoubleSide,uniforms:{t:{value:null},glow:{value:0}},vertexShader:`varying vec3 l;varying vec3 nn;void main(){l=position;nn=normal;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
fragmentShader:`varying vec3 l;varying vec3 nn;uniform sampler2D t;uniform float glow;
float bx(vec2 p,vec4 b){return smoothstep(-1.,2.,min(min(p.x-b.x,b.z-p.x),min(p.y-b.y,b.w-p.y)));}
void main(){float X=1.319+.765*l.x-.644*l.z,Z=7.7-.644*l.x-.765*l.z;vec2 p=vec2(660.+1985.*X/Z,1200.-1985.*(l.y-1.505)/Z);
vec3 c=texture2D(t,vec2((p.x-260.)/1030.,1.-(p.y-860.)/760.)).rgb;
c=c*2.3+vec3(.004,.007,.013);c*=mix(vec3(.93,1.,1.13),vec3(1.12,1.,.9),abs(nn.x)*.55);
if(nn.x>.5&&l.x<.01){float g=max(bx(p,vec4(1041.,1061.,1081.,1250.)),bx(p,vec4(1096.,1060.,1144.,1261.)));vec3 w=mix(vec3(1.,.27,.05),vec3(1.,.47,.13),smoothstep(1260.,1080.,p.y));c=mix(c,w*(.95+c*2.),g*glow);}
gl_FragColor=vec4(c,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`});
const L=4.42,D=1.57;
const poly=(pts,n)=>{const g=new THREE.BufferGeometry(),v=[],nr=[];for(let i=1;i<pts.length-1;i++)for(const q of[pts[0],pts[i],pts[i+1]]){v.push(...q);nr.push(...n)}g.setAttribute('position',new THREE.Float32BufferAttribute(v,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(nr,3));const m=new THREE.Mesh(g,pm);m.castShadow=true;swing.add(m)};
poly([[-L,0,0],[0,0,0],[0,2.64,0],[-L,2.64,0]],[0,0,1]);
poly([[0,1.1,0],[0,1.1,-D],[0,2.44,-D],[0,2.64,0]],[1,0,0]);
const dk=std(0x2b323d,{metalness:.35,roughness:.5});
poly([[0,0,0],[0,0,-.31],[0,1.1,-.31],[0,1.1,0]],[1,0,0]);
{const e=.43,a=-.311,b=-1.565;poly([[0,1.1,a],[0,1.095,b],[e,.555,b],[e,.57,a]],[.7,.7,0]);poly([[e,.06,a],[e,.06,b],[e,.555,b],[e,.57,a]],[1,0,.01]);poly([[0,.06,a],[e,.06,a],[e,.57,a],[0,1.1,a]],[0,0,1]);box(swing,e,.02,1.25,dk,e/2,.05,(a+b)/2)}
box(swing,L-.06,2.4,.03,dk,-L/2,1.25,-D);box(swing,.03,2.4,D-.04,dk,-L+.03,1.25,-D/2);
// rama, tom, ilgaklar
const fr=std(0xb9c0c8,{metalness:.3,roughness:.6});box(swing,L,.07,D,fr,-L/2,-.035,-D/2);for(let i=0;i<7;i++)box(swing,.09,.1,D-.04,dk,-L+.2+i*.67,-.1,-D/2);for(const z of[-.06,-D+.06])box(swing,L,.12,.1,fr,-L/2,-.11,z);
{const s=new THREE.Shape(),n=26,w=L+.2;s.moveTo(0,0);for(let i=0;i<n;i++){const x=i*w/n,k=w/n;s.lineTo(x,.035);s.lineTo(x+k*.2,.075);s.lineTo(x+k*.55,.075);s.lineTo(x+k*.75,.035)}s.lineTo(w,.035);s.lineTo(w,0);const g=new THREE.ExtrudeGeometry(s,{depth:D+.24,bevelEnabled:false}),o=add(swing,g,std(0x46505e,{metalness:.35,roughness:.5}),-L-.1,2.4,-D-.12);o.rotation.x=-Math.atan(.2/D);o.position.y=2.425}
const eyes=[[-3.3,-.25],[-1.15,-.25],[-3.3,-1.3],[-1.15,-1.3]].map(([x,z])=>{const y=2.62+z*.127+.13;add(swing,new THREE.TorusGeometry(.1,.026,10,24),std(0x8a939e,{metalness:.6,roughness:.4}),x,y,z);return new V3(x,y+.08,z)});
const gl=new THREE.PointLight(0xff9a45,0,8,1.6);gl.position.set(.9,1.7,-.8);swing.add(gl);
// yer soyasi
const sh=tex(256,256,g=>{const a=g.createRadialGradient(128,128,20,128,128,128);a.addColorStop(0,'rgba(8,14,28,.95)');a.addColorStop(.55,'rgba(8,14,28,.6)');a.addColorStop(1,'rgba(8,14,28,0)');g.fillStyle=a;g.fillRect(0,0,256,256)});
const blob=add(sc,new THREE.PlaneGeometry(6.2,2.9),new THREE.MeshBasicMaterial({map:sh,transparent:true,depthWrite:false}),-2.05,PAD+.012,-.72,0);blob.rotation.x=-Math.PI/2;
// binolar
function fac(w,h,cols,rows,o){const S=o.s||40,win=[];for(let r=0;r<rows;r++)for(let c=0;c<cols;c++)win.push([r,c,R()<o.lit]);
 const draw=e=>tex(w*S,h*S,g=>{const cw=w*S/cols,rh=(h-(o.top||1))*S/rows,y0=(o.top||1)*S;g.fillStyle=e?'#000':o.wall;g.fillRect(0,0,w*S,h*S);
  if(!e){for(let i=0;i<3000;i++){g.fillStyle=R()>.5?'rgba(255,255,255,.05)':'rgba(30,40,60,.05)';g.fillRect(R(0,w*S),R(0,h*S),R(2,26),R(2,14))}g.strokeStyle='rgba(40,50,70,.28)';g.lineWidth=2;for(let r=0;r<=rows;r++)g.strokeRect(-9,y0+r*rh,w*S+18,1);if(o.panel)for(let c=0;c<=cols;c++)g.strokeRect(c*cw,-9,1,h*S+18);if(o.band){g.fillStyle=o.band;g.fillRect(0,0,w*S,y0*.75);g.fillRect(0,h*S-.7*S,w*S,.7*S)}}
  for(const[r,c,l]of win){const ww=cw*(o.ww||.6),wh=rh*.55,x=c*cw+(cw-ww)/2,y=y0+r*rh+rh*.18;if(!e){g.fillStyle='#eef2f7';g.fillRect(x-4,y-4,ww+8,wh+8);const a=g.createLinearGradient(x,y,x+ww,y+wh);a.addColorStop(0,'#5a7596');a.addColorStop(.5,'#34475f');a.addColorStop(1,'#26364b');g.fillStyle=l?'#33241a':a}else g.fillStyle=l?(c%2?'#ff9a3e':'#ffae58'):'#000';g.fillRect(x,y,ww,wh);if(e&&l){g.fillStyle='rgba(90,40,8,.45)';g.fillRect(x,y,ww*.16,wh);g.fillRect(x+ww*.84,y,ww*.16,wh)}
   g.fillStyle=e?'#000':'#e8edf3';g.fillRect(x+ww/2-2,y,4,wh);if(ww>70)for(const k of[.25,.75])g.fillRect(x+ww*k-2,y,3,wh);if(!e){g.fillStyle='#f6f9ff';g.fillRect(x-8,y+wh+4,ww+16,6)}}
 },1);const map=draw(0),em=draw(1);return new THREE.MeshStandardMaterial({map,emissiveMap:em,emissive:0xffffff,emissiveIntensity:.95,roughness:.9})}
function bld(x,z,ry,w,h,d,f,s){const g=new THREE.Group();g.position.set(x,0,z);g.rotation.y=ry;bg.add(g);const p=std(0xc9cdd3);const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),[s,s,p,p,f,f]);m.position.y=h/2;m.castShadow=m.receiveShadow=true;g.add(m);box(g,w+.7,.35,d+.7,snow,0,h+.17,0);return g}
{const w=30,h=11.6,d=11,g=bld(-9.4,-39,.36,w,h,d,fac(w,h,10,3,{wall:'#d9cdb4',lit:.3,ww:.72,top:1.5,band:'#7f97b8'}),fac(d,h,3,3,{wall:'#cfc3ab',lit:.2,ww:.6,top:1.5,band:'#7f97b8'}));
 // kirish va yozuv
 box(g,7,4.1,2.6,std(0xe4dcc9),5.2,2.05,6.4);box(g,7.8,.3,3.3,std(0x6f88ab),5.2,4.2,6.5);box(g,7.8,.16,3.3,snow,5.2,4.43,6.5);
 const dr=add(g,new THREE.PlaneGeometry(4.6,2.8),new THREE.MeshStandardMaterial({color:0x5a4a3a,emissive:0xffb060,emissiveIntensity:.75}),5.2,1.55,7.72);for(const x of[-1.5,0,1.5])box(g,.1,2.8,.06,std(0xeef2f7),5.2+x,1.55,7.76);
 const sg=tex(1024,200,c=>{c.fillStyle='#2d568f';c.fillRect(0,0,1024,200);c.fillStyle='#fff';c.font='800 140px Inter';c.textAlign='center';c.textBaseline='middle';c.fillText('MAKTAB',512,108)});add(g,new THREE.PlaneGeometry(5.6,1.09),new THREE.MeshStandardMaterial({map:sg,emissiveMap:sg,emissive:0xffffff,emissiveIntensity:.35}),1.4,h-.72,5.6)}
for(const[x,z,r,w,h,f]of[[-19,-86,.25,30,29,9],[12,-94,-.22,27,36,12],[36,-78,-.4,24,29,9]])bld(x,z,r,w,h,13,fac(w,h,Math.round(w/3),f,{s:30,wall:'#b9bfc9',lit:.27,panel:1,ww:.56}),fac(13,h,4,f,{s:30,wall:'#a9b0bc',lit:.2,panel:1,ww:.45}));
// avtokran
const yl=std(0xf0a818,{roughness:.45,metalness:.15}),bk=std(0x1f242c,{roughness:.6}),gls=std(0x20344c,{roughness:.15,metalness:.6}),wh=std(0xe9edf2,{roughness:.5});
const cr=new THREE.Group();cr.position.set(5.1,0,-26);cr.rotation.y=.42;bg.add(cr);
box(cr,9.6,.5,2.5,bk,0,1.15,0);box(cr,7.2,.32,2.55,yl,1.1,1.5,0);
box(cr,2.1,2.2,2.5,yl,-4.2,2.2,0);box(cr,2.14,.8,2.2,gls,-4.2,2.75,0);box(cr,1.6,.8,2.54,gls,-4.15,2.75,0);box(cr,.14,.35,2.56,wh,-5.3,1.2,0);
for(const x of[-4,-1.2,1.6,3])for(const z of[-1.1,1.1]){const w=add(cr,new THREE.CylinderGeometry(.56,.56,.42,28),bk,x,.56,z);w.rotation.x=Math.PI/2;const u=add(cr,new THREE.CylinderGeometry(.25,.25,.45,16),wh,x,.56,z);u.rotation.x=Math.PI/2}
for(const x of[-2.6,4.4])for(const z of[-1,1]){box(cr,.28,.25,2,yl,x,1.05,z*2);box(cr,.2,1,.2,wh,x,.55,z*2.95);box(cr,.7,.1,.7,bk,x,.08,z*2.95)}
add(cr,new THREE.CylinderGeometry(1,1.1,.4,28),bk,1.6,1.85,0);box(cr,3.4,1.3,2.2,yl,2.3,2.7,0);box(cr,1.1,1.6,2.3,bk,4.3,2.7,0);box(cr,1.5,1.8,.95,yl,.6,2.95,1.5);box(cr,1.3,1.1,.98,gls,.55,3.2,1.52);
bg.updateMatrixWorld(true);cr.updateMatrixWorld(true);
const root=cr.localToWorld(new V3(2.4,3.3,0)),TIP=new V3(-2.22,17.5,-.79),bd=TIP.clone().sub(root),bl=bd.length(),bn=bd.clone().normalize();
const bm=new THREE.Group();bm.position.copy(root);bm.quaternion.setFromRotationMatrix(new THREE.Matrix4().lookAt(new V3(),bn.clone().negate(),new V3(0,1,0)));sc.add(bm); // +z = strela yo'nalishi
[[0,.42,.78],[.36,.66,.64],[.58,.84,.5],[.78,1,.38]].forEach(([a,b,s],i)=>{box(bm,s*.8,s,(b-a)*bl,yl,0,0,(a+b)/2*bl);if(i<3)box(bm,s*.8+.08,s+.08,.22,bk,0,0,b*bl)});
rod(sc,cr.localToWorld(new V3(1.2,2.2,0)),root.clone().addScaledVector(bn,bl*.27),.17,wh);
// tros va ilgak
const hook=new THREE.Group();sc.add(hook);box(hook,.42,.62,.26,yl,0,.55,0);box(hook,.44,.14,.28,bk,0,.55,0);{const o=add(hook,new THREE.TorusGeometry(.14,.045,10,24,4.6),bk,0,.05,0);o.rotation.z=2.4}rod(hook,new V3(0,.15,0),new V3(0,.3,0),.05,bk);
const cable=std(0x333a45,{metalness:.5}),mk=r=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(r,r,1,6),cable);m.castShadow=true;sc.add(m);return m},hoist=[mk(.022),mk(.022)],sl=eyes.map(()=>mk(.024));
const span=(m,a,b)=>{const v=b.clone().sub(a);m.scale.y=v.length();m.position.copy(a).addScaledVector(v,.5);m.quaternion.setFromUnitVectors(new V3(0,1,0),v.normalize())};
// daraxtlar
const bark=std(0x39322f);function tree(x,z,s){const g=new THREE.Group();g.position.set(x,0,z);bg.add(g);const go=(a,d,l,r,n)=>{const b=a.clone().addScaledVector(d,l);rod(g,a,b,r,n>3||R()<.6?bark:snow,r*.68,5);if(!n)return;const k=n>3?3:2+(R()>.55);for(let i=0;i<k;i++)go(b,d.clone().add(new V3(R(-.65,.65),R(-.05,.4),R(-.65,.65))).normalize(),l*R(.66,.84),r*.62,n-1)};go(new V3(),new V3(R(-.05,.05),1,0).normalize(),s*.27,s*.021,5)}
tree(-8.2,-25,7);tree(9.4,-37,9);tree(3.4,-46,8.5);tree(-1.8,-50,8);
// issiqlik quvurlari: maktabdan maydonchagacha
const al=std(0xc3ccd6,{metalness:.65,roughness:.38});for(const k of[0,.42]){const a=new V3(-4.8,.55,-1.0-k),b=new V3(-10.5,.55,-1-k);rod(sc,a,b,.13,al,.13,18);rod(sc,a,new V3(-4.8,.1,-1-k),.13,al,.13,18);for(let i=0;i<6;i++){const p=a.clone().lerp(b,(i+.5)/6),o=add(sc,new THREE.CylinderGeometry(.145,.145,.05,18),wh,p.x,p.y,p.z);o.rotation.z=Math.PI/2}}for(const x of[-6.3,-9])box(sc,.18,.5,1,bk,x,.2,-1.2);
// qor
const N=1500,fl=[];for(let i=0;i<N;i++)fl.push([R(-.5,.5),R(),R(1.6,34),R(.6,1.3),R(0,6.3)]);
const dot=tex(64,64,g=>{const a=g.createRadialGradient(32,32,0,32,32,32);a.addColorStop(0,'rgba(255,255,255,1)');a.addColorStop(.4,'rgba(255,255,255,.7)');a.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=a;g.fillRect(0,0,64,64)});
const sg=new THREE.BufferGeometry();sg.setAttribute('position',new THREE.BufferAttribute(new Float32Array(N*3),3));const sp=new THREE.Points(sg,new THREE.PointsMaterial({map:dot,size:.075,transparent:true,opacity:.85,depthWrite:false,fog:false}));sp.frustumCulled=false;bg.add(sp);
// tegish paytidagi qor changi
const pf=[];for(let i=0;i<34;i++){const a=i/34*6.283,m=new THREE.Sprite(new THREE.SpriteMaterial({map:dot,color:0xe6eefa,transparent:true,opacity:0,depthWrite:false}));sc.add(m);pf.push([m,a,R(.6,1.3)])}
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const cx=cv.getContext('2d');document.body.append(cv);
const grain=document.createElement('canvas');grain.width=grain.height=512;{const g=grain.getContext('2d'),d=g.createImageData(512,512);for(let i=0;i<d.data.length;i+=4){d.data[i]=d.data[i+1]=d.data[i+2]=R(0,255);d.data[i+3]=7}g.putImageData(d,0,0)}
const LAND=2.65,UP=2.5;
window.ready=(async()=>{pm.uniforms.t.value=await new THREE.TextureLoader().loadAsync(PHOTO);pm.uniforms.t.value.colorSpace=THREE.SRGBColorSpace;pm.uniforms.t.value.anisotropy=8;await document.fonts.ready;await ren.compileAsync(sc,cam)})();
window.frame=t=>{
 const k=cl(t/LAND),e=1-Math.pow(1-k,2.1),y=UP*(1-e),am=.018*(1-ss(LAND-.9,LAND,t));
 mod.position.set(-2.22,PAD+.17+y,-.79);swing.position.set(2.22,0,.79);mod.rotation.y=am*2.2*Math.sin(t*1.5+.6);mod.rotation.z=am*.7*Math.sin(t*2.1);
 const g=ss(LAND+.1,LAND+.75,t);pm.uniforms.glow.value=.12+.88*g;gl.intensity=9*g;
 blob.material.opacity=.25+.7*Math.pow(e,3);
 hook.position.set(-2.22+Math.sin(t*1.5+.6)*am,PAD+.17+y+4.75,-.79);sc.updateMatrixWorld(true);
 const hp=hook.position.clone();eyes.forEach((q,i)=>span(sl[i],swing.localToWorld(q.clone()),hp));[-.1,.1].forEach((d,i)=>span(hoist[i],hp.clone().add(new V3(d,.8,0)),TIP.clone().add(new V3(d,0,0))));
 const a=sg.attributes.position;fl.forEach((f,i)=>{const h=12*(f[2]/14+.35),z=f[2];a.setXYZ(i,f[0]*z*.7+Math.sin(t*1.3+f[4])*.18-t*.25,((f[1]*h-t*f[3]*1.25)%h+h)%h,-z)});a.needsUpdate=true;
 const q=t-LAND+.05;for(const[m,an,s]of pf){const u=cl(q/1.1);m.material.opacity=q>0?.42*(1-u)*Math.min(1,q*9):0;const r=1+u*.45*s;m.position.set(-2+Math.cos(an)*2.9*r,PAD+.1+u*.4*s,-.75+Math.sin(an)*1.35*r);m.scale.setScalar(.5+u*1.3*s)}
 const f=1920/(2*Math.tan(51*Math.PI/360));cam.position.copy(CAM).addScaledVector(dir,-.35*ss(0,4,t));cam.lookAt(cam.position.clone().sub(dir));cam.setViewOffset(W,H,0,-205,W,H);
 ren.render(sc,cam);cx.globalAlpha=1;cx.drawImage(ren.domElement,0,0);
 // yumshoq nur va vinyetka
 cx.save();cx.globalCompositeOperation='screen';cx.globalAlpha=.16;cx.filter='blur(22px) brightness(.8)';cx.drawImage(ren.domElement,0,0);cx.restore();
 let v=cx.createLinearGradient(0,1250,0,H);v.addColorStop(0,'rgba(8,18,36,0)');v.addColorStop(1,'rgba(8,18,36,.62)');cx.fillStyle=v;cx.fillRect(0,1250,W,H-1250);v=cx.createLinearGradient(0,0,0,420);v.addColorStop(0,'rgba(8,18,40,.4)');v.addColorStop(1,'rgba(8,18,40,0)');cx.fillStyle=v;cx.fillRect(0,0,W,420);
 cx.globalAlpha=1;cx.drawImage(grain,(t*997|0)%200-200,(t*613|0)%200-200,1536,1536);cx.drawImage(grain,(t*997|0)%200-200,900,1536,1536);
 const T=(s,x,y,at,c)=>{const o=ss(at,at+.4,t);if(!o)return;cx.save();cx.globalAlpha=o;cx.translate(0,(1-o)*40);cx.font='800 92px Inter';cx.textAlign='left';cx.fillStyle=c;cx.shadowColor='rgba(0,10,30,.55)';cx.shadowBlur=26;cx.fillText(s,x,y);cx.restore()};
 T('O‘rnatamiz',84,1490,.35,'#fff');T('va ulaymiz',84,1594,LAND+.05,'#ffb04d');
 return cv.toDataURL('image/jpeg',.95).split(',')[1]};
