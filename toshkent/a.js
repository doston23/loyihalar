import * as T from 'three';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||540),H=Math.round(W*16/9),V=(x,y,z)=>new T.Vector3(x,y,z),C=c=>new T.Color(c);
let sd=7;const rnd=()=>{sd=(sd*1664525+1013904223)>>>0;return sd/4294967296},rr=(a,b)=>a+(b-a)*rnd(),pk=a=>a[Math.floor(rnd()*a.length)];
await document.fonts.load('80px I8');
const R=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(W,H,false);document.body.append(R.domElement);R.toneMapping=T.NoToneMapping;R.outputColorSpace=T.LinearSRGBColorSpace;
const scene=new T.Scene(),cam=new T.PerspectiveCamera(46,W/H,1,9000),TM={value:0};
const N=`float h1(vec2 p){p=mod(p,2039.);vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<6;i++){s+=a*vn(p);p=mat2(.8,.6,-.6,.8)*p*2.03+17.1;a*=.5;}return s;}
vec3 skyc(vec3 d){float y=max(d.y,0.),g=exp(-pow((d.x+.30)*1.7,2.));vec3 c=mix(vec3(.055,.085,.20),vec3(.010,.020,.062),smoothstep(.12,.75,y));c=mix(c,vec3(.34,.15,.17),exp(-y*7.)*(.45+.55*g));c=mix(c,vec3(1.05,.40,.12),exp(-y*15.)*(.25+.75*g));return c;}
vec3 haze(vec3 c,vec3 w){vec3 v=w-cameraPosition;float r=length(v);vec3 d=v/r;float hd=exp(-max(0.,w.y)*.006);return mix(c,skyc(vec3(d.x,.035,d.z))*.55+vec3(.04,.026,.02)*exp(-max(w.y,0.)*.03),1.-exp(-r*.00030*(.35+.9*hd)));}`;
/* osmon */
{const m=new T.Mesh(new T.SphereGeometry(8000,48,32),new T.ShaderMaterial({side:1,depthWrite:false,uniforms:{T:TM},vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:N+`uniform float T;varying vec3 d;void main(){vec3 n=normalize(d);vec3 c=skyc(n);vec2 q=n.xz/(n.y+.10);float f=fb(q*vec2(.9,1.6)+vec2(T*.004,3.)),k=smoothstep(.47,.80,f)*smoothstep(.02,.12,n.y);float e=fb(q*vec2(.9,1.6)+vec2(.10,3.22));vec3 lit=mix(vec3(.13,.09,.14),vec3(1.10,.40,.20),exp(-n.y*4.5))*(.35+1.6*clamp((f-e)*3.+.35,0.,1.));c=mix(c,lit,k*.72);vec2 g=n.xy/abs(n.z)*430.;vec2 i=floor(g);float s=h1(i);float st=smoothstep(.30,.0,length(fract(g)-.3-.4*vec2(h1(i+9.),h1(i+17.))))*step(.990,s)*smoothstep(.22,.5,n.y)*(1.-k);c+=vec3(.8,.9,1.)*st*(.15+.7*h1(i+3.));gl_FragColor=vec4(c,1.);}`}));m.frustumCulled=false;m.renderOrder=-9;scene.add(m)}
/* tog'lar: Chimyon tomon */
for(const[z,h,sn,o]of[[-7200,820,.55,1.],[-6300,560,.95,4.]]){const g=new T.PlaneGeometry(9000,h,1,1);const m=new T.Mesh(g,new T.ShaderMaterial({transparent:true,depthWrite:false,vertexShader:'varying vec2 u;varying vec3 w;void main(){u=uv;w=(modelMatrix*vec4(position,1.)).xyz;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}',fragmentShader:N+`varying vec2 u;varying vec3 w;float rg(float x){float a=.5,s=0.;for(int i=0;i<6;i++){s+=a*(1.-abs(2.*vn(vec2(x,${o.toFixed(1)}))-1.));x=x*2.07+3.1;a*=.40;}return s*.86;}void main(){float x=u.x*17.+${o.toFixed(1)};float t=.25+.72*rg(x);float a=smoothstep(t+.004,t-.004,u.y);vec3 d=normalize(w-cameraPosition);float r=fb(vec2(x*5.+u.y*3.,u.y*9.));vec3 rock=vec3(.055,.055,.10),snow=vec3(.34,.24,.32);float s=smoothstep(${sn.toFixed(2)}-.1,${sn.toFixed(2)}+.12,u.y+.5*(r-.5));vec3 c=mix(rock,snow*(.62+.5*smoothstep(.25,.75,fb(vec2(x*5.-u.y*7.,u.y*4.)))),s);c=mix(c,skyc(vec3(d.x,.03,d.z))*.62,.60-.26*u.y);gl_FragColor=vec4(c,a);}`}));m.position.set(0,h/2-30,z);m.renderOrder=-8;scene.add(m)}
/* yoritish */
const hemi=new T.HemisphereLight(0x6f86c8,0x3a2418,.55);scene.add(hemi);const dl=new T.DirectionalLight(0xff9a62,.55);dl.position.set(-60,16,-40);scene.add(dl);
// materialga dunyo koordinatasida yorug'lik qo'shish
const lit=(p,glsl)=>{const m=new T.MeshStandardMaterial(p);m.onBeforeCompile=q=>{q.uniforms.T=TM;q.vertexShader=q.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vWW,vWN,vLL;').replace('#include <fog_vertex>',`#include <fog_vertex>
vec4 _w=vec4(transformed,1.);vec3 _n=objectNormal;
#ifdef USE_INSTANCING
_w=instanceMatrix*_w;_n=mat3(instanceMatrix)*_n;
#endif
vLL=_w.xyz;vWW=(modelMatrix*_w).xyz;vWN=normalize(mat3(modelMatrix)*_n);`);q.fragmentShader=q.fragmentShader.replace('#include <common>','#include <common>\nuniform float T;varying vec3 vWW,vWN,vLL;\n'+N).replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\n{vec3 E=vec3(0.),alb=diffuseColor.rgb;'+glsl+'\ntotalEmissiveRadiance+=E;}').replace('#include <opaque_fragment>','outgoingLight=haze(outgoingLight,vWW);\n#include <opaque_fragment>')};m.customProgramCacheKey=()=>glsl;return m};
const box=new T.BoxGeometry(1,1,1);const inst=(g,mt,L,par=scene)=>{const m=new T.InstancedMesh(g,mt,L.length),o=new T.Object3D;L.forEach((b,i)=>{o.position.set(b[0],b[1],b[2]);o.scale.set(b[3],b[4],b[5]);o.rotation.set(b[6]||0,b[7]||0,b[8]||0);o.updateMatrix();m.setMatrixAt(i,o.matrix)});m.frustumCulled=false;par.add(m);return m};
const beam=(a,b,r)=>{const m=new T.Vector3().addVectors(a,b).multiplyScalar(.5),d=new T.Vector3().subVectors(b,a),q=new T.Quaternion().setFromUnitVectors(V(0,1,0),d.clone().normalize()),e=new T.Euler().setFromQuaternion(q);return[m.x,m.y,m.z,r,d.length(),r,e.x,e.y,e.z]};
const cyl=new T.CylinderGeometry(1,1,1,8);
const glT=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.1,'rgba(255,255,255,.5)');g.addColorStop(.35,'rgba(255,255,255,.1)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);return new T.CanvasTexture(c)})();
// ko'p chiroqlar: nuqtali
const PT=[];const spot=(x,y,z,s,c,k)=>PT.push([x,y,z,s,c.r*k,c.g*k,c.b*k]);
/* ================= TELEMINORA 375 m ================= */
const TW=new T.Group;TW.position.set(96,0,-690);scene.add(TW);{
 const led=`float y=vLL.y;vec3 c1=vec3(.10,.42,1.),c2=vec3(.55,.18,1.),c3=vec3(.10,1.,.62);float k=.5+.5*sin(y*.022-T*.8);vec3 cc=mix(c1,c2,k);cc=mix(cc,c3,smoothstep(.6,1.,sin(y*.013+1.4-T*.5))*.6);`;
 const steel=lit({color:0x9aa3b4,metalness:.5,roughness:.45},led+`float fl=pow(.5+.5*vWN.z,1.3);E=alb*cc*(.55+1.35*fl)*mix(1.25,.75,smoothstep(20.,230.,y));`);
 const B=[];const n=9;
 // o'zak: uch qirrali, panjarali
 inst(new T.CylinderGeometry(1,1,1,24),lit({color:0x3c4350,metalness:.6,roughness:.35},led+`float s=step(.5,fract(y/3.4));float a=atan(vLL.x,vLL.z);float w=smoothstep(.46,.40,abs(fract(a*12./6.283)-.5))*smoothstep(.40,.34,abs(fract(y/3.4)-.5));E=alb*cc*.30+w*vec3(1.,.72,.40)*step(.55,h1(vec2(floor(a*12./6.283),floor(y/3.4))))*.55;`),[[0,115,0,4.6,230,4.6]],TW);
 const tr=(y0,y1,r0,r1,m,st)=>{for(let j=0;j<st;j++){const ya=y0+(y1-y0)*j/st,yb=y0+(y1-y0)*(j+1)/st,ra=r0+(r1-r0)*j/st,rb=r0+(r1-r0)*(j+1)/st;for(let i=0;i<m;i++){const a=i/m*6.2832,b=(i+1)/m*6.2832,P=(q,r,y)=>V(Math.sin(q)*r,y,Math.cos(q)*r);B.push(beam(P(a,ra,ya),P(a,rb,yb),.34),beam(P(a,ra,ya),P(b,rb,yb),.16),beam(P(b,ra,ya),P(a,rb,yb),.16),beam(P(a,ra,ya),P(b,ra,ya),.18))}}};
 tr(0,94,8.6,7.2,n,16);tr(118,214,7,5.6,n,18);
 // uchta qiya oyoq
 for(let i=0;i<3;i++){const a=i/3*6.2832+.42,F=V(Math.sin(a)*56,0,Math.cos(a)*56),U=V(Math.sin(a)*8,112,Math.cos(a)*8),d=U.clone().sub(F),sx=V(Math.cos(a),0,-Math.sin(a)),up=d.clone().normalize().cross(sx);const pt=(k,j)=>{const w=mix(5.4,2.6,k),s=[[1,1],[1,-1],[-1,-1],[-1,1]][j%4];return F.clone().addScaledVector(d,k).addScaledVector(sx,s[0]*w).addScaledVector(up,s[1]*w*.7)};for(let k=0;k<15;k++)for(let j=0;j<4;j++){const p=k/15,q=(k+1)/15;B.push(beam(pt(p,j),pt(q,j),.42),beam(pt(p,j),pt(q,j+1),.17),beam(pt(p,j+1),pt(q,j),.17),beam(pt(p,j),pt(p,j+1),.18))}inst(new T.CylinderGeometry(1,1.12,1,24),lit({color:0x8f8d88,roughness:.8},'E=alb*vec3(1.,.62,.32)*.35;'),[[F.x,2.4,F.z,8.5,4.8,8.5]],TW);spot(TW.position.x+F.x,7,TW.position.z+F.z+9,26,C(0x6fa8ff),.5)}
 inst(cyl,steel,B,TW);
 // aylana qavatlar (kuzatuv maydonchasi, restoran)
 const dk=lit({color:0xaeb6c4,metalness:.4,roughness:.35},led+`float s=smoothstep(.30,.34,fract(vLL.y/4.2))*smoothstep(.86,.82,fract(vLL.y/4.2))*step(abs(vWN.y),.5);float a=atan(vLL.x,vLL.z);float m=smoothstep(.47,.44,abs(fract(a*30./6.283)-.5));E=alb*cc*.55+s*m*vec3(1.,.74,.42)*(1.1+1.1*h1(vec2(floor(a*30./6.283),floor(vLL.y/4.2))));`);
 const LT=[[0,2],[9.5,2],[15.5,6.5],[17,9],[17,13.4],[14.6,14.4],[14.6,18.4],[12.6,19.4],[12.6,23.4],[9,25.5],[7,27]].map(p=>new T.Vector2(p[0],p[1]+91));TW.add(new T.Mesh(new T.LatheGeometry(LT,64),dk));
 TW.add(new T.Mesh(new T.LatheGeometry([[5.6,212],[8.4,215],[9.4,217],[9.4,224],[7,227],[4.2,230]].map(p=>new T.Vector2(...p)),48),dk));
 for(const[y,r]of[[42,10.4],[66,9.8],[146,8.4],[172,8]])TW.add(new T.Mesh(new T.LatheGeometry([[r-2.4,y-1.5],[r,y-.7],[r,y+.7],[r-2.4,y+1.5]].map(p=>new T.Vector2(...p)),48),steel));
 // antenna: oq-qizil halqalar
 const an=lit({color:0xffffff,roughness:.5},`float b=step(.5,fract((vLL.y-230.)/19.));alb=mix(vec3(.62,.03,.03),vec3(.72),b);diffuseColor.rgb=alb;E=alb*vec3(.8,.85,1.)*(.28+.55*pow(.5+.5*vWN.z,2.));`);
 inst(new T.CylinderGeometry(1,1.12,1,20),an,[[0,248,0,2.3,40,2.3],[0,288,0,1.7,42,1.7],[0,325,0,1.15,36,1.15],[0,356,0,.6,36,.6]],TW);inst(cyl,an,[[0,268,0,3.2,1.4,3.2],[0,308,0,2.5,1.2,2.5],[0,343,0,1.8,1,1.8]],TW);
 for(const[y,s]of[[374,30],[308,18],[229,16]])spot(TW.position.x,y,TW.position.z+4,s,C(0xff2a1c),2.4)}
function mix(a,b,k){return a+(b-a)*k}
/* ================= MEHMONXONA "O'ZBEKISTON" ================= */
const HT=new T.Group;HT.position.set(-26,0,-262);HT.rotation.y=.20;scene.add(HT);{
 const FL=17,FH=3.25,Y0=9.5,WG=47,NB=26,bw=WG/NB,an=.27;
 // panjara bo'lagi: uchli gumbazli teshik
 const sh=new T.Shape([[-.5,0],[.5,0],[.5,1],[-.5,1]].map(p=>new T.Vector2(...p)));const ho=new T.Path();ho.moveTo(-.34,.10);ho.lineTo(-.34,.56);ho.quadraticCurveTo(-.32,.78,0,.93);ho.quadraticCurveTo(.32,.78,.34,.56);ho.lineTo(.34,.10);ho.closePath();sh.holes.push(ho);const pan=new T.ExtrudeGeometry(sh,{depth:1,bevelEnabled:false,curveSegments:6});
 const wall=lit({color:0xe2ddd2,roughness:.85},`float y=vLL.y;float u=exp(-max(0.,y-9.)*.050)*1.55+exp(-max(0.,66.-y)*.16)*.55+.10;float dp=smoothstep(-.1,.62,vLL.z);u*=mix(.35,1.,dp);float ins=clamp(1.-abs(vWN.y)*.3,0.,1.);float side=mix(.42,1.,smoothstep(.2,.9,vWN.z));E=alb*vec3(1.,.66,.38)*u*.72*side*ins*(.92+.16*vn(vLL.xy*.7));`);
 const win=lit({color:0x0c1016,metalness:.2,roughness:.12},`vec2 q=vec2(vLL.x/${bw.toFixed(4)},(vLL.y-${Y0})/${FH});vec2 c=floor(q),f=fract(q);float r=h1(c+vec2(sign(vLL.x)*31.,5.)),on=step(.64,r);vec3 lc=mix(mix(vec3(1.,.56,.24),vec3(1.,.78,.50),h1(c+3.)),vec3(.62,.82,1.),step(.93,h1(c+9.)));float cu=smoothstep(.10,.16,abs(f.x-.5)+.18*h1(c+5.)-.1);E=vec3(.010,.016,.032)+on*lc*(.35+1.0*h1(c+1.7))*mix(1.,.45,cu)*(.55+.65*f.y);`);
 for(const s of[-1,1]){const G=new T.Group;G.rotation.y=-s*an;HT.add(G);
  const cx=s*WG/2;inst(box,win,[[cx,Y0+FL*FH/2,-.55,WG,FL*FH,.3]],G);
  const P=[],F=[],Rb=[];for(let f=0;f<FL;f++){for(let i=0;i<NB;i++)P.push([s*(i+.5)*bw,Y0+f*FH,0,bw,FH,.62]);F.push([cx,Y0+f*FH,.62,WG,.22,.5])}for(let i=0;i<=NB;i++)Rb.push([s*i*bw,Y0+FL*FH/2,.75,.20,FL*FH,.62]);inst(pan,wall,P,G);inst(box,wall,F,G);inst(box,wall,Rb,G);
  inst(box,wall,[[cx,Y0+FL*FH/2,-8,WG,FL*FH,14.6],[s*(WG+.55),Y0+FL*FH/2+1,-6.8,1.1,FL*FH+3,16.4],[cx,Y0+FL*FH+1.1,-6.6,WG+1.6,2.2,16.6],[cx*.7,Y0+FL*FH+3.6,-11,WG*.45,3.4,7]],G);
  // pastki qavat
  inst(box,lit({color:0xd9d2c4,roughness:.6},`float y=vLL.y;float g=step(1.,y)*step(y,6.4)*smoothstep(.47,.43,abs(fract(vLL.x/2.6)-.5))*step(.5,vWN.z);E=alb*vec3(1.,.66,.36)*.35+g*vec3(1.,.70,.38)*(1.2+.9*h1(vec2(floor(vLL.x/2.6),2.)));`),[[cx,4.2,-3,WG+3,8.4,18]],G);inst(box,wall,[[cx,8.9,1.4,WG+6,1.1,15]],G)}
 inst(box,wall,[[0,Y0+FL*FH/2+.6,-.6,2.2,FL*FH+3.4,3.4]],HT);
 // tom ustidagi yozuv
 const c=document.createElement('canvas');c.width=2048;c.height=256;const x=c.getContext('2d');x.font='190px I8';x.textAlign='center';x.textBaseline='middle';x.shadowColor='#ffb45e';x.shadowBlur=26;x.fillStyle='#ffe3b8';x.fillText('O‘ZBEKISTON',1024,136);const t=new T.CanvasTexture(c);t.anisotropy=8;const m=new T.Mesh(new T.PlaneGeometry(64,8),new T.MeshBasicMaterial({map:t,transparent:true,blending:T.AdditiveBlending,depthWrite:false,color:C(0xffffff).multiplyScalar(1.15)}));m.position.set(0,Y0+FL*FH+6.4,3);HT.add(m)}
