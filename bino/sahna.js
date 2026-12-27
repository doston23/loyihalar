import * as THREE from 'three';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||720),H=W*16/9;
// rasmdan topilgan kamera
const F=1163,CX=376,CY=717,PW=752,PH=1258,CROP=707.6,X0=12;
const wv=new THREE.Vector3(.571,0,-.821),rv=new THREE.Vector3(.821,0,.571),CAM=new THREE.Vector3(-11.48,9.32,20.52);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k,ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},out=x=>1-Math.pow(1-cl(x),3);
let sd=7;const R=(a=0,b=1)=>{sd=(sd*16807)%2147483647;return a+(b-a)*sd/2147483647};
const ground=(px,py)=>{const d=F*CAM.y/(py-CY),xc=(px-CX)/F*d;return[CAM.x+wv.x*d+rv.x*xc,CAM.z+wv.z*d+rv.z*xc]};
const frontX=(px,z)=>{const k=(px-CX)/F,ax=-CAM.x,az=z-CAM.z,d0=ax*wv.x+az*wv.z,c0=ax*rv.x+az*rv.z;return(k*d0-c0)/(rv.x-k*wv.x)};
const ren=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});ren.setSize(W,H,false);ren.shadowMap.enabled=true;ren.shadowMap.type=THREE.PCFShadowMap;ren.toneMapping=THREE.ACESFilmicToneMapping;ren.toneMappingExposure=1.05;ren.autoClear=false;
const sc=new THREE.Scene();sc.fog=new THREE.Fog(0xc4d6ea,45,170);
const sun=new THREE.DirectionalLight(0xfff0d8,3.6);sun.position.set(-26,38,30);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-24,right:24,top:26,bottom:-18,near:5,far:110});sun.shadow.bias=-.0006;sun.shadow.normalBias=.04;sun.target.position.set(5,8,-5);sc.add(sun,sun.target);
const hemi=new THREE.HemisphereLight(0xbfd8ff,0x8a7560,1.5);sc.add(hemi);
const U={dusk:{value:0},pave:{value:0},lit:{value:0},time:{value:0},photo:{value:null},fade:{value:0}};
// osmon
const NOI=`float hh(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hh(i),hh(i+vec2(1,0)),f.x),mix(hh(i+vec2(0,1)),hh(i+vec2(1,1)),f.x),f.y);}float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*ns(p);p=p*2.03+7.1;a*=.5;}return s;}`;
const sky=new THREE.Mesh(new THREE.SphereGeometry(400,32,20),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:U,vertexShader:`varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:NOI+`varying vec3 d;uniform float dusk,time;void main(){vec3 v=normalize(d);float y=max(v.y,0.);vec3 day=mix(vec3(.74,.85,.95),vec3(.20,.45,.80),pow(y,.55));vec3 ev=mix(vec3(.80,.77,.80),vec3(.60,.71,.86),smoothstep(0.,.35,y));vec2 q=v.xz/(y+.18)*1.1+time*.03;float c=smoothstep(.48,.78,fb(q));day=mix(day,vec3(1.),c*.9*smoothstep(0.,.12,y));ev=mix(ev,vec3(.70,.70,.78),c*.35);gl_FragColor=vec4(mix(day,ev,dusk),1.);}`}));sc.add(sky);
// yer: tuproq va tayyor ko'cha
const TS=4096,TM=80,TX=-34,TZ=-34,tp=(x,z)=>[(x-TX)/TM*TS,(z-TZ)/TM*TS];
const curb=[[0,1064],[100,1146],[150,1190],[200,1210],[250,1214],[300,1208],[400,1178],[500,1146],[600,1114],[688,1096]].map(p=>ground(p[0],p[1]));
function gtex(done){const c=document.createElement('canvas');c.width=c.height=TS;const g=c.getContext('2d');const col=(x,y,w,h,s)=>{g.fillStyle=s;g.fillRect(x,y,w,h)};col(0,0,TS,TS,'#4b4f57');
 for(let i=0;i<60000;i++){const v=R(60,95)|0;col(R(0,TS),R(0,TS),R(1,4),R(1,4),`rgba(${v},${v+3},${v+9},.35)`)}
 const a=curb[0],b=curb[1],e=curb[9],f=curb[8],ext=(p,q,k)=>[q[0]+(q[0]-p[0])*k,q[1]+(q[1]-p[1])*k];const pts=[ext(b,a,9),...curb,ext(f,e,9)];
 const path=()=>{g.beginPath();pts.forEach((p,i)=>g[i?'lineTo':'moveTo'](...tp(...p)));g.lineTo(TS*2,-TS);g.lineTo(-TS,-TS);g.closePath()};
 g.lineJoin='round';path();g.strokeStyle='#e8e8ea';g.lineWidth=9;g.stroke();g.save();path();g.clip();
 if(done){col(0,0,TS,TS,'#a39d98');for(let y=0;y<TS;y+=11)for(let x=0;x<TS;x+=22){const v=R(-14,14);g.fillStyle=`rgb(${163+v|0},${157+v|0},${153+v|0})`;g.fillRect(x+(y/11%2)*11,y,20.5,9.5)}
  const [gx,gz]=tp(-1.2,-13.2);g.fillStyle='#53703c';g.fillRect(0,0,TS,gz);for(let i=0;i<50000;i++)col(R(0,TS),R(0,gz),2,5,`rgba(${R(50,110)|0},${R(95,140)|0},50,.5)`)}
 else{col(0,0,TS,TS,'#8d6f50');for(let i=0;i<2600;i++){const x=R(0,TS),y=R(0,TS),r=R(20,190),k=g.createRadialGradient(x,y,0,x,y,r),d=R()<.5;k.addColorStop(0,d?'rgba(92,68,46,.28)':'rgba(176,146,110,.24)');k.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=k;g.fillRect(x-r,y-r,2*r,2*r)}for(let i=0;i<90000;i++){const v=R(-45,45);col(R(0,TS),R(0,TS),R(1,6),R(1,5),`rgba(${140+v|0},${112+v|0},${84+v|0},.6)`)}
  g.strokeStyle='rgba(70,50,34,.35)';g.lineWidth=16;for(const o of[0,60]){g.beginPath();g.moveTo(...tp(-6,8).map(v=>v+o));g.bezierCurveTo(...tp(2,4),...tp(8,-4),...tp(20,-12));g.stroke()}}
 g.restore();path();g.strokeStyle=done?'#8b8d93':'#77736d';g.lineWidth=20;g.setLineDash([]);g.save();path();g.clip();g.stroke();g.restore();
 g.strokeStyle='#dcdcdc';g.lineWidth=8;const m=ground(462,1226),n=ground(601,1181);const ux=n[0]-m[0],uz=n[1]-m[1],L=Math.hypot(ux,uz);for(let i=-3;i<16;i++){const s=i*5.2/L,q=(i*5.2+2.4)/L;g.beginPath();g.moveTo(...tp(m[0]+ux*s,m[1]+uz*s));g.lineTo(...tp(m[0]+ux*q,m[1]+uz*q));g.stroke()}
 const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}
const gm=new THREE.MeshStandardMaterial({map:gtex(false),roughness:1}),t2=gtex(true);gm.onBeforeCompile=s=>{s.uniforms.t2={value:t2};s.uniforms.pave=U.pave;s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform sampler2D t2;uniform float pave;').replace('#include <map_fragment>',`vec4 a1=texture2D(map,vMapUv),a2=texture2D(t2,vMapUv);float dd=distance(floor(vMapUv*110.)/110.,vec2(.43,.56))+.02*fract(sin(dot(floor(vMapUv*110.),vec2(12.9,78.2)))*4375.5);diffuseColor*=mix(a1,a2,smoothstep(0.,.006,pave*.75-dd));`)};
const gp=new THREE.PlaneGeometry(TM,TM);gp.rotateX(-Math.PI/2);const gr=new THREE.Mesh(gp,gm);gr.position.set(TX+TM/2,0,TZ+TM/2);gr.receiveShadow=true;sc.add(gr);
const far=new THREE.Mesh(new THREE.CircleGeometry(390,48).rotateX(-Math.PI/2),new THREE.MeshStandardMaterial({color:0x6f7a55,roughness:1}));far.position.y=-.15;sc.add(far);
// xom devorlar: g'ishtlar
const YF=[0,2.94,6.42,9.9,13.38,16.1,20.2];const L=11.76,D=11.7;
const op=[];// teshiklar [x0,x1,pastdan,balandlik]
const fo=[[.7,3.3,.05,2.3],[4,4.9,.9,1.4],[7.4,8,.9,1.4],[8.9,11,.05,2.3]],so=[[2.1,2.9,.9,1.5],[6.6,8.8,.05,2.3],[10.6,11,.9,1.4]];
const BL=.4,BH=.155,BD=.2,bricks=[];
function wall(k,len,ops,fn,y0,y1,t0,t1){const rows=Math.floor((y1-y0)/BH);for(let r=0;r<rows;r++)for(let i=-1;i<len/BL;i++){const u=i*BL+(r%2)*BL/2+BL/2,v=y0+r*BH+BH/2;if(u<BL*.4||u>len-BL*.4)continue;if(ops.some(o=>u>o[0]&&u<o[1]&&v-y0>o[2]&&v-y0<o[2]+o[3]))continue;const p=fn(u);bricks.push({p:new THREE.Vector3(p[0],v,p[1]),r:p[2],t:lerp(t0,t1,cl(r/rows*.75+.25*Math.abs(Math.sin(u*.9+k))))+R(-.05,.05),o:[R(-3,3),R(9,17),R(-3,3)],q:[R(-6,6),R(-6,6),R(-6,6)],c:R(.72,1.12),h:R()})}}
const SL=[2.3,4,4.8,5.6,6.4,7.2,8.05];
for(let k=0;k<6;k++){const y0=YF[k]+(k?.28:.12),y1=YF[k+1]-.02,a=SL[k]+.12,b=SL[k+1]-.12,g=k==0?[[.7,4.3,.05,2.2],[5.4,6.9,.05,2.4],[8,11.2,.4,1.9]]:fo;
 wall(k,L-(k?.5:.9),g,u=>[u+(k?.25:.62),-1.45,0],y0,y1,a,b);wall(k+3,D-1.6,so,u=>[k?.3:.5,-1.5-u,Math.PI/2],y0,y1,a,b);wall(k+5,D-1.6,[[1,3,.6,1.5],[6,8,.6,1.5]],u=>[L-.3,-1.5-u,Math.PI/2],y0,y1,a,b)}
wall(1,L-.8,[],u=>[u+.5,-.75,0],20.45,20.95,8.25,8.8);wall(2,D-1,[],u=>[.35,-.8-u,Math.PI/2],20.45,20.95,8.25,8.8);
wall(1,3.4,[],u=>[u+.05,-5.12,0],20.45,24.1,8.5,9.3);wall(2,2.4,[],u=>[.15,-5.1-u,Math.PI/2],20.45,24.1,8.5,9.3);
function brickTex(){const c=document.createElement('canvas');c.width=128;c.height=64;const g=c.getContext('2d');g.fillStyle='#c4785c';g.fillRect(0,0,128,64);for(let i=0;i<900;i++){const v=R(-40,40);g.fillStyle=`rgba(${190+v|0},${112+v|0},${84+v|0},.5)`;g.fillRect(R(0,128),R(0,64),R(1,5),R(1,4))}g.strokeStyle='rgba(205,190,175,.75)';g.lineWidth=5;g.strokeRect(0,0,128,64);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t}
const bg=new THREE.BoxGeometry(BL*.985,BH*.97,BD),bm=new THREE.MeshStandardMaterial({map:brickTex(),roughness:.95});
const RN=1500;const im=new THREE.InstancedMesh(bg,bm,bricks.length+RN);im.castShadow=im.receiveShadow=true;im.frustumCulled=false;const cc=new THREE.Color();
bricks.forEach((b,i)=>im.setColorAt(i,cc.setRGB(b.c,b.c*.93,b.c*.9)));const rain=[];for(let i=0;i<RN;i++){const c=R(.75,1.1);im.setColorAt(bricks.length+i,cc.setRGB(c,c*.92,c*.88));rain.push({x:R(-13,14),z:R(-14,15),t:R(-1.1,2.6),v:R(9,14),q:[R(-7,7),R(-7,7),R(-7,7)],s:R(1,1.7)})}sc.add(im);
const hero=new THREE.Mesh(new THREE.BoxGeometry(.5,.2,.25),new THREE.MeshStandardMaterial({color:0xf2e2da,roughness:.95,map:(()=>{const c=document.createElement('canvas');c.width=512;c.height=256;const g=c.getContext('2d');g.fillStyle='#c4785c';g.fillRect(0,0,512,256);for(let i=0;i<9000;i++){const v=R(-60,45);g.fillStyle=`rgba(${190+v|0},${112+v|0},${84+v|0},.55)`;g.fillRect(R(0,512),R(0,256),R(1,9),R(1,7))}for(let i=0;i<60;i++){g.fillStyle='rgba(80,35,22,.6)';g.beginPath();g.ellipse(R(0,512),R(0,256),R(2,9),R(1,5),R(0,3),0,7);g.fill()}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t})()}));hero.castShadow=true;sc.add(hero);
// beton
const conT=(()=>{const c=document.createElement('canvas');c.width=c.height=512;const g=c.getContext('2d');g.fillStyle='#b9b6b0';g.fillRect(0,0,512,512);for(let i=0;i<9000;i++){const v=R(-28,24);g.fillStyle=`rgba(${184+v|0},${181+v|0},${174+v|0},.35)`;g.fillRect(R(0,512),R(0,512),R(1,26),R(1,7))}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t})(),con=new THREE.MeshStandardMaterial({map:conT,roughness:.9});
const drops=[];function drop(x0,x1,y0,y1,z0,z1,t,h=14,m=con,tilt=.12){const o=new THREE.Mesh(new THREE.BoxGeometry(x1-x0,y1-y0,z1-z0),m);o.castShadow=o.receiveShadow=true;sc.add(o);drops.push({o,p:[(x0+x1)/2,(y0+y1)/2,(z0+z1)/2],t,h,tilt:R(-tilt,tilt)});return o}
drop(-.1,L+.1,-.3,.12,-D-.1,-.6,2.3,16);
for(let k=1;k<=6;k++)drop(.06,L-.06,YF[k]+.0,YF[k]+.28,-D+.06,k==5?-.95:-.06,SL[k]);
for(let k=0;k<6;k++)for(const x of[.55,5.15,6.95,L-.55])for(const z of[-1.75,-6,-10.8])drop(x-.18,x+.18,YF[k]+.1,YF[k+1],z-.18,z+.18,SL[k]+.12+R(0,.2),9,con,0);
for(let k=0;k<6;k++)drop(1,L-1,YF[k]+.1,YF[k+1],-6.2,-6.05,SL[k]+.45,0,new THREE.MeshStandardMaterial({color:0x6b5a50,roughness:1}),0);
// rasmdan olingan fasad bo'laklari
const ph=new THREE.TextureLoader().loadAsync(window.PHOTO).then(t=>{t.colorSpace=THREE.NoColorSpace;t.generateMipmaps=false;t.minFilter=THREE.LinearFilter;U.photo.value=t});
const GRADE=`uniform sampler2D photo;uniform float dusk,lit;vec3 grade(vec2 px,float wy){vec3 c=texture2D(photo,vec2(px.x/752.,1.-px.y/1258.)).rgb;float l=dot(c,vec3(.3,.59,.11));float w=smoothstep(.10,.30,c.r-c.b)*smoothstep(.42,.72,l);vec3 off=mix(c,vec3(.50,.53,.58)*(.35+.55*l),w*.8);float on=smoothstep(0.,.35,lit*7.6-wy/3.5);c=mix(off,c,on);vec3 day=pow(max(c,0.),vec3(.74,.78,.86))*vec3(1.10,1.07,1.0);return mix(day,c,dusk);}`;
const fm=new THREE.ShaderMaterial({uniforms:U,vertexShader:`attribute vec3 rest;attribute vec3 rn;varying vec3 vr;varying vec3 vn;void main(){vr=rest;vn=rn;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:GRADE+`varying vec3 vr,vn;void main(){vec3 q=vr-vec3(${CAM.x},${CAM.y},${CAM.z});float d=dot(q,vec3(.571,0.,-.821)),x=dot(q,vec3(.821,0.,.571));vec2 px=vec2(${CX}.+${F}.*x/d,${CY}.-${F}.*q.y/d);vec3 c=grade(px,vr.y);if(dot(vn,-q)<=0.02)c=mix(vec3(.62,.61,.60),vec3(.45,.47,.53),dusk);gl_FragColor=vec4(c,1.);}`});
const pcs=[];function pc(x0,x1,y0,y1,z0,z1,t,dir){const g=new THREE.BoxGeometry(x1-x0,y1-y0,z1-z0),c=[(x0+x1)/2,(y0+y1)/2,(z0+z1)/2],p=g.attributes.position,a=new Float32Array(p.count*3);for(let i=0;i<p.count;i++){a[i*3]=p.getX(i)+c[0];a[i*3+1]=p.getY(i)+c[1];a[i*3+2]=p.getZ(i)+c[2]}g.setAttribute('rest',new THREE.BufferAttribute(a,3));g.setAttribute('rn',g.attributes.normal);const o=new THREE.Mesh(g,fm);sc.add(o);
 const s=new THREE.Mesh(g,new THREE.MeshBasicMaterial({colorWrite:false,depthWrite:false}));s.castShadow=true;o.add(s);pcs.push({o,p:c,t,dir,q:[R(-1.2,1.2),R(-1.2,1.2),R(-.8,.8)]})}
const XL=frontX(457,0),XR=frontX(519,0),TF=10;const XA=frontX(447,0);
for(let k=1;k<=5;k++){const y0=YF[k],y1=YF[k+1],t=TF+(k-1)*.36,zw=k==5?-.95:-1.25,top=k==5;
 for(const[a,b,s]of[[0,k>3?XA:XL,0],[k>3?frontX(521,0):XR,L,1]]){const n=3;for(let i=0;i<n;i++)pc(lerp(a,b,i/n),lerp(a,b,(i+1)/n),y0,y1,zw-.06,zw,t+i*.07+s*.12,'z');
  if(k!=4){pc(a,b,y0-.02,y0+.34,zw,0,t+.25,'z');pc(a,a+.24,y0,y1,zw,0,t+.32,'y');pc(b-.16,b,y0,y1,zw,0,t+.36,'y');if(top||k==3)pc(a,b,y1-.34,y1+(top?.02:.03),zw,.01,t+.4,'y')}}
 const zs=[0,2.05,3.6,5.7,8.9,D+.05];for(let i=0;i<5;i++)pc(-.02,.06,y0-(k==1?.02:0),y1,-zs[i+1],-(i==0&&k==4?1.2:zs[i]),t+.1+i*.07,'x')}
{const n=6;for(let i=0;i<n;i++)pc(lerp(.35,L-.3,i/n),lerp(.35,L-.3,(i+1)/n),20.18,20.98,-.6,-.52,11.75+i*.04,'y');for(let i=0;i<n;i++)pc(.1,.18,20.18,20.98,-lerp(.52,D,(i+1)/n),-lerp(.52,D,i/n),11.75+i*.04,'y')}
pc(-.02,3.54,20.3,24.33,-7.55,-4.98,11.85,'y');pc(-.5,3.7,22.55,23.0,-8,-4.5,11.95,'y');
{const a=frontX(448,.03),b=frontX(521,.03),n=8;for(let i=0;i<n;i++)pc(a,b,lerp(2.55,22.4,i/n),lerp(2.55,22.4,(i+1)/n),-1.3,.03,9.15+i*.09,'z')}
{const e=[.3,3.6,5.7,8.3,L+.04];for(let i=0;i<4;i++)pc(e[i],e[i+1],0,2.95,-.9,-.83,TF-.15+i*.08,'z');for(let i=0;i<4;i++)pc(.28,.34,0,2.95,-lerp(.83,D-.3,(i+1)/4),-lerp(.83,D-.3,i/4),TF-.1+i*.08,'x')}
// chang
const dT=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');for(let i=0;i<46;i++){const a=R(0,6.28),r=R(0,34),x=64+Math.cos(a)*r,y=64+Math.sin(a)*r,q=R(10,28),k=g.createRadialGradient(x,y,0,x,y,q);k.addColorStop(0,'rgba(255,255,255,.13)');k.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=k;g.fillRect(0,0,128,128)}return new THREE.CanvasTexture(c)})();
const dust=[];function puff(t,y,n,sz,dirt){for(let i=0;i<n;i++){const s=R()<.55,u=R(0,11.8),m=new THREE.Sprite(new THREE.SpriteMaterial({map:dT,color:dirt?0xc2a27e:0xd8cfc4,transparent:true,depthWrite:false,rotation:R(0,6)}));sc.add(m);dust.push({m,t:t+R(0,.12),p:s?[u,y,R(-.5,.6)]:[R(-.6,.4),y,-u],v:s?[R(-1,1),R(.4,1.8),R(1.5,5)]:[R(-5,-1.5),R(.4,1.8),R(-1,1)],s:sz*R(.6,1.4),l:R(.8,1.5)})}}
puff(2.3,.2,70,3.4,1);for(let k=1;k<=6;k++){puff(SL[k],YF[k],20,1.9,0);puff(SL[k]-.45,YF[k-1]+.4,12,1.6,0)}for(let i=0;i<9;i++)puff(.4+i*.2,.1,7,1.5,1);puff(9.9,.3,20,1.6,0);puff(11.8,.1,26,1.8,1);
// daraxtlar
const lg=new THREE.PlaneGeometry(.34,.24),lm=new THREE.MeshStandardMaterial({color:0xffffff,side:THREE.DoubleSide,roughness:.9,alphaTest:.5,map:(()=>{const c=document.createElement('canvas');c.width=64;c.height=48;const g=c.getContext('2d');g.fillStyle='#fff';for(const[x,y,a]of[[20,18,.5],[42,16,-.4],[32,32,0]]){g.beginPath();g.ellipse(x,y,15,8,a,0,7);g.fill()}return new THREE.CanvasTexture(c)})()});
const trees=[];function tree(x,z,h,t,n=1300){const G=new THREE.Group(),l=new THREE.InstancedMesh(lg,lm,n),o=new THREE.Object3D(),cs=[];for(let i=0;i<9;i++)cs.push([R(-.22,.22)*h,h*R(.48,.86),R(-.22,.22)*h,h*R(.11,.19)]);for(let i=0;i<n;i++){const c=cs[i%9],a=R(0,6.28),b=Math.acos(R(-1,1)),r=c[3]*Math.pow(R(),.35);o.position.set(c[0]+r*Math.sin(b)*Math.cos(a),c[1]+r*Math.cos(b),c[2]+r*Math.sin(b)*Math.sin(a));o.rotation.set(R(0,6),R(0,6),R(0,6));o.scale.setScalar(h*.2*R(.7,1.3));o.updateMatrix();l.setMatrixAt(i,o.matrix);const v=R(.5,1.1)*(.6+.5*(o.position.y/h));l.setColorAt(i,cc.setRGB(.085*v,.155*v,.05*v))}l.castShadow=true;l.frustumCulled=false;const k=new THREE.Mesh(new THREE.CylinderGeometry(h*.014,h*.024,h*.6,7),new THREE.MeshStandardMaterial({color:0x4a3a2c}));k.position.y=h*.3;k.castShadow=true;G.add(l,k);G.position.set(x,0,z);sc.add(G);trees.push({G,t})}
{const a=ground(151,1146),b=ground(38,1062);tree(a[0],a[1],3.6,12.0);tree(b[0],b[1],3.7,12.15)}
for(const[x,z,h]of[[-9,-20,8],[-4,-24,9],[2,-22,8],[9,-21,9],[17,-16,8.5],[19,-9,8],[22,-20,9],[-14,-28,9],[27,-13,8],[-20,-24,8],[14,-26,9],[33,-22,9],[-27,-31,9]])tree(x,z,h,-9,1100);
const nb=(x,z,w,h,d,c)=>{const o=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),new THREE.MeshStandardMaterial({color:c,roughness:.9}));o.position.set(x,h/2,z);sc.add(o);for(let i=0;i<w/3-1;i++)for(let y=2;y<h-1;y+=3.2){const q=new THREE.Mesh(new THREE.PlaneGeometry(1.5,1.6),new THREE.MeshStandardMaterial({color:0x2c3642,roughness:.25,metalness:.3}));q.position.set(x-w/2+2+i*3,y,z+d/2+.03);sc.add(q)}};
nb(-13,-42,15,10,10,0xd6d3cd);nb(29,-32,16,10,12,0xc9c6c2);nb(6,-48,16,8,10,0xb9b3ab);nb(-36,-38,14,9,10,0xcfc4b4);nb(48,-34,14,11,10,0xd8d2c6);
{const m=new THREE.MeshStandardMaterial({color:0xb7b4ae,roughness:1});const f=new THREE.Mesh(new THREE.BoxGeometry(40,1.7,.2),m);f.position.set(33,.85,-8);sc.add(f)}
// oxirgi rasm qatlami
const qs=new THREE.Scene(),qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);qs.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({uniforms:U,transparent:true,depthTest:false,vertexShader:`varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:GRADE+`uniform float fade;varying vec2 v;void main(){vec2 px=vec2(${X0}.+v.x*${CROP},(1.-v.y)*1258.);float wy=9.32+(717.-px.y)*27./1163.;gl_FragColor=vec4(grade(px,wy),fade);}`})));
// kamera yo'li [t, pos, target, f]
const E=CAM.clone().addScaledVector(wv,23.4);const K=[[0,[-7.5,1.1,11],[-1,8.5,-3],820],[1.3,[-8.5,1.9,12.5],[1,4.2,-4],820],[2.4,[-9,3.4,10.5],[3,2.6,-4],840],[4,[-12.5,4.6,9.5],[3,4.6,-4.5],860],[5.6,[-15.5,9.2,8],[3,8.2,-4.5],880],[7.2,[-15,16.5,14],[3.5,13.2,-4.5],880],[8.7,[-8,25.5,20],[4,16.5,-4.5],900],[10,[-2.5,17,26],[4.6,11.8,-3],960],[11.3,[-6.5,11.5,26.5],[4,10.6,-2],1020],[12.6,[-12.6,9.0,22.2],[2.2,9.3,.4],1120],[13.3,CAM.toArray(),E.toArray(),F],[16,CAM.toArray(),E.toArray(),F]];
const cv=(i,f)=>K.map(f)[cl(i,0,K.length-1)];const cat=(a,b,c,d,u)=>.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u*u*u);
const cam=new THREE.PerspectiveCamera(50,W/H,.1,900);
function setCam(t){let i=0;while(i<K.length-2&&t>=K[i+1][0])i++;const u=cl((t-K[i][0])/(K[i+1][0]-K[i][0]));const at=g=>i>=K.length-2?g(K[i]):cat(cv(i-1,g),cv(i,g),cv(i+1,g),i==K.length-3?cv(i+1,g):cv(i+2,g),i==K.length-3?1-Math.pow(1-u,1.6):u);
 const P=[0,1,2].map(j=>at(k=>k[1][j])),T=[0,1,2].map(j=>at(k=>k[2][j])),f=at(k=>k[3]);let sh=0;for(const s of SL)if(t>s)sh+=Math.exp(-(t-s)*7)*(s==2.3?1.6:1);sh*=.07;cam.position.set(P[0]+sh*Math.sin(t*71),P[1]+sh*Math.sin(t*93),P[2]);cam.up.set(.0+.10*Math.sin(t*.9)*(1-ss(9,12.5,t)),1,0);cam.lookAt(...T);cam.updateMatrixWorld();
 const k=ss(11.5,13.3,t),cx=lerp(CROP/2,CX-X0,k),cy=lerp(PH/2,CY,k),n=.1,q=900,m=cam.projectionMatrix;m.set(2*f/CROP,0,1-2*cx/CROP,0,0,2*f/PH,2*cy/PH-1,0,0,0,-(q+n)/(q-n),-2*q*n/(q-n),0,0,-1,0);cam.projectionMatrixInverse.copy(m).invert()}
const O=new THREE.Object3D(),Z=new THREE.Matrix4().makeScale(0,0,0);
function pose(t){U.time.value=t;U.dusk.value=ss(12.4,14.1,t);U.lit.value=cl((t-13)/1.35);U.pave.value=ss(11.4,13.2,t);U.fade.value=ss(13.1,13.8,t);const dk=U.dusk.value;sun.intensity=lerp(3.6,.25,dk);hemi.intensity=lerp(1.5,1.0,dk);sc.fog.color.setRGB(lerp(.58,.5,dk),lerp(.70,.5,dk),lerp(.84,.6,dk));
 const hideRaw=t>13.85;bricks.forEach((b,i)=>{const u=(t-b.t+.5)/.5;if(u<=0||hideRaw){im.setMatrixAt(i,Z);return}if(u>=1&&b.done&&!b.dirty)return;const k=cl(u),e=k*k,v=1-e;O.position.set(b.p.x+b.o[0]*v,b.p.y+b.o[1]*v,b.p.z+b.o[2]*v);O.rotation.set(b.q[0]*v,b.r+b.q[1]*v,b.q[2]*v);O.scale.setScalar(1);O.updateMatrix();im.setMatrixAt(i,O.matrix)});
 const slow=x=>x<.35?x:x<1.5?.35+(x-.35)*.28:.672+(x-1.5)*1.15;const st=slow(t)*1.7;rain.forEach((r,i)=>{const a=st-r.t,y=20-r.v*a-3*a*a;if(a<0||y<-.2||t>4.4){im.setMatrixAt(bricks.length+i,Z);return}O.position.set(r.x,y,r.z);O.rotation.set(r.q[0]*a,r.q[1]*a,r.q[2]*a);O.scale.setScalar(r.s);O.updateMatrix();im.setMatrixAt(bricks.length+i,O.matrix)});im.instanceMatrix.needsUpdate=true;
 {const a=slow(t);hero.visible=t<2.2;hero.position.set(-6.55+a*.35,3.35-a*2.3,8.9+a*.2);hero.rotation.set(.5+a*1.6,.6+a*1.2,.4+a*.9)}
 for(const d of drops){const u=cl((t-d.t+.42)/.42);d.o.visible=u>0&&!hideRaw;const v=1-u*u;d.o.position.set(d.p[0],d.p[1]+d.h*v,d.p[2]);d.o.rotation.z=d.tilt*v}
 for(const p of pcs){const u=cl((t-p.t+.1)/.55);p.o.visible=u>0;const v=Math.pow(1-u,3);p.o.position.set(p.p[0]-(p.dir=='x'?14*v:0),p.p[1]+(p.dir=='y'?13*v:3*v),p.p[2]+(p.dir=='z'?15*v:0));p.o.rotation.set(p.q[0]*v,p.q[1]*v,p.q[2]*v)}
 for(const d of dust){const a=(t-d.t)/d.l;d.m.visible=a>0&&a<1;if(!d.m.visible)continue;const e=out(a);d.m.position.set(d.p[0]+d.v[0]*e*.7,d.p[1]+d.v[1]*e,d.p[2]+d.v[2]*e*.7);d.m.scale.setScalar(d.s*(.5+1.1*e));d.m.material.opacity=.62*(1-a)*Math.min(1,a*9)}
 for(const r of trees){const u=cl((t-r.t)/.6);r.G.visible=u>0;const s=u>=1?1:1+2.2*Math.pow(u-1,3)+1.2*Math.pow(u-1,2);r.G.scale.set(s,s,s)}
 setCam(t)}
const c2=document.createElement('canvas');c2.width=W;c2.height=H;document.body.append(c2);const g2=c2.getContext('2d');
window.info=()=>({bricks:bricks.length,XL,XR});
window.frame=(t,n=3)=>{const m=t>13.8?1:n;for(let i=0;i<m;i++){pose(t+(i/m)*.5/30);cam.projectionMatrix.elements[8]+=((i+.5)/m-.5)*2/W;cam.projectionMatrix.elements[9]+=(((i*2)%m+.5)/m-.5)*2/H;ren.clear();if(U.fade.value<1)ren.render(sc,cam);if(U.fade.value>0)ren.render(qs,qc);g2.globalAlpha=1/(i+1);g2.drawImage(ren.domElement,0,0)}return c2.toDataURL('image/jpeg',.95).slice(23)};
window.ready=ph.then(()=>1);
