import * as T from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {clone} from 'three/addons/utils/SkeletonUtils.js';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||720),H=W*16/9,V=(x,y,z)=>new T.Vector3(x,y,z);
const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)},mx=(a,b,k)=>a+(b-a)*k,cl=(x,a,b)=>Math.min(b,Math.max(a,x));
const hash=n=>{const x=Math.sin(n*127.1+3.7)*43758.5453;return x-Math.floor(x)};
/* ---- voqealar vaqti (sahna soniyasi) ---- */
const JT=2.0,G=14,VY=3.9,BH=4.0,HP=.0,FL=(VY+Math.sqrt(VY*VY+2*G*BH))/G,LT=JT+FL,CT=LT+2.75,TOP=4.9,WX=2.5;
// video vaqti -> sahna vaqti (saltoda sekinlashuv)
const rate=s=>1-.58*ss(JT+.12,JT+.3,s)*(1-ss(LT-.38,LT-.12,s))-.3*ss(CT+.45,CT+.6,s)*(1-ss(CT+.85,CT+1.05,s));
const SD=1/600,Sm=[0];{let s=0;while(s<CT+4.9){s+=rate(s)*SD;Sm.push(s)}}
const toS=t=>{const x=t/SD,i=Math.min(Sm.length-2,x|0);return mx(Sm[i],Sm[i+1],Math.min(1,x-i))};window.END=(Sm.length-2)*SD;
/* ---- oldinga yo'l ---- */
const vel=s=>s<JT?6.4:s<LT?5.4:s<CT?mx(5.4,2.3,ss(LT,LT+.16,s))+(6.6-2.3)*ss(LT+.24,LT+.75,s):0;
const ZD=1/480,Za=[0];for(let s=0;s<CT+1;s+=ZD)Za.push(Za.at(-1)-vel(s)*ZD);
const Z0=s=>{if(s<0)return -s*6.4;const x=s/ZD,i=Math.min(Za.length-2,x|0);return mx(Za[i],Za[i+1],Math.min(1,x-i))};
const ZC=Z0(CT),ZW=ZC-1.55;                                   // devorga chiqish joyi
/* ---- render ---- */
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,H,false);document.body.append(R.domElement);
R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=.95;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;
const scene=new T.Scene(),cam=new T.PerspectiveCamera(58,W/H,.08,600);
const sky=new T.DataTexture(new Uint16Array(await(await fetch('sky.bin')).arrayBuffer()),2048,1024,T.RGBAFormat,T.HalfFloatType);sky.mapping=T.EquirectangularReflectionMapping;sky.minFilter=sky.magFilter=T.LinearFilter;sky.wrapS=T.RepeatWrapping;sky.needsUpdate=true;
scene.background=sky;scene.environment=new T.PMREMGenerator(R).fromEquirectangular(sky).texture;scene.environmentIntensity=.75;scene.fog=new T.FogExp2(0xd9a57c,.011);
const hemi=new T.HemisphereLight(0xffe2c4,0x8a6a50,1.1),sun=new T.DirectionalLight(0xffd09a,4.2);scene.add(hemi,sun,sun.target);const SD_=V(-.42,.62,-.45).normalize();
sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-13,right:13,top:14,bottom:-14,near:1,far:70});sun.shadow.bias=-.0005;sun.shadow.normalBias=.03;
const TL=new T.TextureLoader(),tex=async(f,c)=>{const t=await TL.loadAsync(f);t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;if(c)t.colorSpace=T.SRGBColorSpace;return t};
const M={};for(const k of 'bfs')M[k]=new T.MeshStandardMaterial({map:await tex(k+'_a.jpg',1),normalMap:await tex(k+'_n.jpg'),roughnessMap:await tex(k+'_r.jpg')});
const cm=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.85,side:2,...o});M.wood=cm(0x5a3820);M.dark=cm(0x24160f);M.red=cm(0xa8242c);M.och=cm(0xd08a2a);M.teal=cm(0x1c6470);
const box=(m,x0,x1,y0,y1,z0,z1,u=2.2)=>{const g=new T.BoxGeometry(x1-x0,y1-y0,z1-z0);g.translate((x0+x1)/2,(y0+y1)/2,(z0+z1)/2);const p=g.attributes.position,n=g.attributes.normal,t=g.attributes.uv;for(let i=0;i<p.count;i++){const a=Math.abs(n.getX(i))>.5?[p.getZ(i),p.getY(i)]:Math.abs(n.getY(i))>.5?[p.getX(i),p.getZ(i)]:[p.getX(i),p.getY(i)];t.setXY(i,a[0]/u,a[1]/u)}(bin[m]??=[]).push(g)},bin={};
const cyl=(m,a,b,r)=>{const d=b.clone().sub(a),g=new T.CylinderGeometry(r,r,d.length(),10);g.applyQuaternion(new T.Quaternion().setFromUnitVectors(V(0,1,0),d.clone().normalize()));g.translate(...a.clone().add(b).multiplyScalar(.5).toArray());(bin[m]??=[]).push(g)};
/* ---- personajlar ---- */
const gl=await new GLTFLoader().loadAsync('Xbot.glb'),RUN=gl.animations.find(a=>a.name=='run');
const nz=(x,y,z)=>Math.sin(x*41+y*9)*Math.sin(y*37+z*23)*.5+Math.sin(z*51-y*29+x*13)*.5,ax=Math.abs;
const LIMB={la:['LeftArm','LeftForeArm','LeftHand'],ra:['RightArm','RightForeArm','RightHand'],ll:['LeftUpLeg','LeftLeg','LeftFoot'],rl:['RightUpLeg','RightLeg','RightFoot']};
const FAX={};{const o=clone(gl.scene),B={};o.traverse(b=>{if(b.isBone)B[b.name.replace(/mixamorig:?/,'')]=b});const R0={};for(const n in B)R0[n]=B[n].quaternion.clone();const x=new T.AnimationMixer(o);x.clipAction(RUN).play();x.setTime(.1);for(const n in B)if(/Hand(Index|Middle|Ring|Pinky)[123]$/.test(n)){const q=R0[n].invert().multiply(B[n].quaternion);if(q.w<0)q.set(-q.x,-q.y,-q.z,-q.w);const a=V(q.x,q.y,q.z);if(a.length()>.02)FAX[n]=a.normalize()}console.log(JSON.stringify(Object.entries(FAX).filter(e=>/Index|Middle/.test(e[0])).map(e=>[e[0],...e[1].toArray().map(v=>+v.toFixed(2))])))}
class Man{constructor(o){
 const r=this.root=new T.Group,m=this.m=clone(gl.scene);m.rotation.y=Math.PI;r.add(m);scene.add(r);const B=this.B={};m.traverse(b=>{if(b.isBone)B[b.name.replace(/mixamorig:?/,'')]=b});
 this.bones=Object.values(B);r.updateMatrixWorld(true);this.rest=this.bones.map(b=>b.quaternion.clone());this.hp=B.Hips.position.clone();this.h=B.Hips.getWorldPosition(V()).y;m.position.y=-this.h;
 this.mix=new T.AnimationMixer(m);this.mix.clipAction(RUN).play();const body=[];m.traverse(x=>{if(x.isSkinnedMesh)body.push(x)});
 const shell=(mat,pred,off)=>{for(const b of body){const g=b.geometry,p=g.attributes.position,n=g.attributes.normal,ix=g.index,keep=[],q=p.clone(),v=V();for(let i=0;i<ix.count;i+=3){let ok=1;for(let j=0;j<3;j++){v.fromBufferAttribute(p,ix.getX(i+j));if(!pred(v.x,v.y,v.z))ok=0}if(ok)keep.push(ix.getX(i),ix.getX(i+1),ix.getX(i+2))}if(!keep.length)continue;
  for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);const o=off(v.x,v.y,v.z);q.setXYZ(i,v.x+n.getX(i)*o,v.y+n.getY(i)*o*.6,v.z+n.getZ(i)*o)}const h=g.clone();h.setAttribute('position',q);h.setIndex(keep);const s=new T.SkinnedMesh(h,mat);s.bind(b.skeleton,b.bindMatrix);s.castShadow=s.receiveShadow=true;s.frustumCulled=false;b.parent.add(s)}};
 for(const b of body){b.material=cm(0x9a6545,{roughness:.6});b.castShadow=b.receiveShadow=true;b.frustumCulled=false}
 const coat=new T.MeshPhysicalMaterial({color:o.coat,roughness:.78,side:2,sheen:o.hood?.5:.2,sheenRoughness:.45,sheenColor:new T.Color(o.hood?0x7a889c:0x8090b0)}),pant=cm(o.pant),sash=cm(o.sash),lea=cm(0x3b2214,{roughness:.55}),gold=cm(0xd9a040,{metalness:.9,roughness:.35});this.coat=coat;this.sash=sash;
 shell(pant,(x,y)=>ax(x)<.32&&y>.30&&y<1.07,(x,y,z)=>.020+.035*ss(.30,.42,y)*(1-ss(.62,.95,y))+.008*nz(x,y*1.6,z));shell(lea,(x,y)=>ax(x)<.32&&y<.42,(x,y)=>.012+.02*ss(.35,.42,y));
 shell(coat,(x,y)=>ax(x)<.60&&y>.80&&y<1.53&&(ax(x)<.3||y>1.2),(x,y,z)=>.034+.008*nz(x*.8,y*1.3,z)+.012*ss(.98,1.25,y)*(1-ss(1.3,1.42,y))+.035*ss(.38,.6,ax(x)));
 shell(sash,(x,y)=>ax(x)<.3&&y>.985&&y<1.115,(x,y,z)=>.050+.006*Math.sin(y*160+x*14));shell(lea,(x,y)=>ax(x)>.56&&ax(x)<.725&&y>1.2,()=>.014);
 const add=(p,g,mat,x,y,z)=>{const e=new T.Mesh(g,mat);e.scale.setScalar(100);e.position.set(x,y,z);e.castShadow=true;B[p].add(e);return e};
 if(o.hood){ // qalpoq: yuzi ochiq
  const A=30,K=14,ps=[],ix=[];for(let k=0;k<K;k++){const f=k/(K-1);for(let j=0;j<=A;j++){const a=(j/A)*2*Math.PI*.80-Math.PI*.80+Math.PI/2,ca=Math.cos(a),sa=Math.sin(a);// f=0 yuz cheti, f=1 orqa uch
    const rr=Math.pow(1-Math.pow(f,2.6),.5),rx=.135*(1+.06*Math.sin(f*3)),ry=.175,x=ca*rx*rr,y=.035+sa*ry*rr*(sa<0?1.25:1)+.02*f,z=.135-.31*f+(sa>.2?.035*(1-f)*sa:0)-.05*Math.max(0,-sa)*(1-f)+.006*Math.sin(j*1.7+k);ps.push(x,y-(f>.7?.05*(f-.7)/.3:0),z)}}
  for(let k=0;k<K-1;k++)for(let j=0;j<A;j++){const a=k*(A+1)+j;ix.push(a,a+1,a+A+1,a+1,a+A+2,a+A+1)}const g=new T.BufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(ps,3));g.setIndex(ix);g.computeVertexNormals();add('Head',g,coat,0,8,1);
  shell(cm(0x060607,{roughness:1,envMapIntensity:.15}),(x,y,z)=>ax(x)<.16&&y>1.49,()=>.014);{const e=add('Head',new T.SphereGeometry(1,20,14),cm(0x060607,{roughness:1,envMapIntensity:.15}),0,7.5,3.2);e.scale.set(10.6,15.5,10.8)}
  shell(coat,(x,y)=>ax(x)<.27&&y>1.27&&y<1.62,(x,y,z)=>.062+.012*nz(x*.7,y*2,z)+.02*(1-ss(1.27,1.36,y)))}
 else{const c=[];for(let i=0;i<4;i++){const t=new T.TorusGeometry(.098-.012*i,.034,8,22);t.rotateX(Math.PI/2+.22*(i%2?1:-1));t.translate(0,.035*i,0);c.push(t)}const d=new T.SphereGeometry(.09,14,10);d.translate(0,.09,0);c.push(d);add('Head',mergeGeometries(c),sash,0,12,1);shell(cm(0x1a100b),(x,y,z)=>ax(x)<.09&&y>1.54&&y<1.615&&z>.05,()=>.022)}
 this.sk=o.skirt&&(()=>{const C=40,N=16,g=new T.BufferGeometry,ix=[];g.setAttribute('position',new T.BufferAttribute(new Float32Array((C+1)*N*3),3));for(let k=0;k<N-1;k++)for(let j=0;j<C;j++){const a=k*(C+1)+j;ix.push(a,a+1,a+C+1,a+1,a+C+2,a+C+1)}g.setIndex(ix);const e=new T.Mesh(g,coat);e.frustumCulled=false;e.castShadow=e.receiveShadow=true;scene.add(e);return{e,C,N,l:o.skirt}})();
 this.rib=(o.tails||[]).map(([w,l,off,mt])=>{const RN=18,g=new T.BufferGeometry;g.setAttribute('position',new T.BufferAttribute(new Float32Array(RN*9),3));const ix=[];for(let k=0;k<RN-1;k++)for(let j=0;j<2;j++){const a=k*3+j;ix.push(a,a+1,a+3,a+1,a+4,a+3)}g.setIndex(ix);const e=new T.Mesh(g,mt=='s'?sash:coat);e.frustumCulled=false;e.castShadow=e.receiveShadow=true;scene.add(e);return{e,w,l,off:V(...off),RN}})}
 runPose(ph){this.mix.setTime(((ph%1)+1)%1*RUN.duration)}
 save(){return{q:this.bones.map(b=>b.quaternion.clone()),p:this.B.Hips.position.clone()}}
 bind(){this.bones.forEach((b,i)=>b.quaternion.copy(this.rest[i]));this.B.Hips.position.copy(this.hp)}
 blend(o,k){this.bones.forEach((b,i)=>b.quaternion.slerp(o.q[i],k));this.B.Hips.position.lerp(o.p,k)}
 aim(b,c,d){const a=b.getWorldPosition(V()),e=c.getWorldPosition(V()).sub(a).normalize(),q=new T.Quaternion().setFromUnitVectors(e,d.clone().normalize()),w=b.getWorldQuaternion(new T.Quaternion()),p=b.parent.getWorldQuaternion(new T.Quaternion());b.quaternion.copy(p.invert().multiply(q.multiply(w)));b.updateMatrixWorld(true)}
 ik(n,t,pole){const[A,Bn,C]=LIMB[n].map(x=>this.B[x]),a=A.getWorldPosition(V()),l1=Bn.getWorldPosition(V()).distanceTo(a),l2=C.getWorldPosition(V()).distanceTo(Bn.getWorldPosition(V()));const d=t.clone().sub(a);let L=cl(d.length(),.12,(l1+l2)*.995);d.normalize();const x=(l1*l1-l2*l2+L*L)/(2*L),h=Math.sqrt(Math.max(0,l1*l1-x*x)),p=pole.clone().addScaledVector(d,-pole.dot(d)).normalize();
  const e=a.clone().addScaledVector(d,x).addScaledVector(p,h);this.aim(A,Bn,e.clone().sub(a));this.aim(Bn,C,a.clone().addScaledVector(d,L).sub(e))}
 twist(names,ang){for(const n of names)this.B[n].rotateX(ang/names.length);this.root.updateMatrixWorld(true)}
 grip(k){for(const s of['Left','Right'])for(const f of['Index','Middle','Ring','Pinky'])for(let i=1;i<4;i++){const n=s+'Hand'+f+i;if(FAX[n])this.B[n].rotateOnAxis(FAX[n],k)}}
}
const hero=new Man({coat:0x17191e,pant:0x15151a,sash:0x7d1420,hood:1,skirt:.70,tails:[[.055,.6,[-.2,.02,.02],'s'],[.045,.48,[-.19,.02,.05],'s']]});
const guards=[0,1,2].map(i=>new Man({coat:[0x27457a,0x8a2a2e,0x27457a][i],pant:0xb9a888,sash:[0xe6dcc4,0xd9b45a,0xe6dcc4][i],skirt:.40}));
/* ---- yugurish fazasi: oyoq yerga tegishi ---- */
const CY=.66,ph0=s=>s/CY,HH=hero.h;const foot=[];{hero.root.position.set(0,HH,0);for(let i=0;i<96;i++){hero.runPose(i/96);hero.root.updateMatrixWorld(true);foot.push(['LeftToeBase','RightToeBase'].map(n=>hero.B[n].getWorldPosition(V())))}}
const strike=[0,1].map(k=>{let b=0;for(let i=0;i<96;i++)if(foot[i][k].y<foot[b][k].y)b=i;return{u:b/96,x:foot[b][k].x,z:foot[b][k].z,y:foot[b][k].y}});console.log('hip',HH,JSON.stringify(strike));
/* ---- qahramon gavdasi: chanoq o'rni va burilishi ---- */
const HX=-1.55;
const hermite=(K,s,i)=>{let n=K.findIndex(k=>k[0]>s);if(n==0)return K[0][i];if(n<0)return K.at(-1)[i];const a=K[n-1],b=K[n],p=K[n-2]||a,q=K[n+1]||b,h=b[0]-a[0],u=(s-a[0])/h,ma=n-2<0?0:(b[i]-p[i])/(b[0]-p[0])*h,mb=!K[n+1]?0:(q[i]-a[i])/(q[0]-a[0])*h,u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*a[i]+(u3-2*u2+u)*ma+(-2*u3+3*u2)*b[i]+(u3-u2)*mb};
const HF=-Math.PI/2; // devorga qarash
// chiqish: [vaqt, x, y, z(ZW dan), yaw, pitch, curl]
const CK=[[-.12,.72,HH,2.35,-.45,0,.1],[0,1.02,HH-.05,1.55,-.6,0,.1],[.18,1.62,HH-.10,.62,-1.05,-.05,.15],[.34,1.93,1.38,.22,-1.4,.12,-.1],[.52,2.0,1.92,.04,HF,.12,-.15],[.72,2.03,1.84,0,HF,.05,0],[.95,1.98,1.98,0,HF,-.05,.2],[1.22,2.03,2.55,-.05,HF,-.02,.05],[1.5,2.04,2.80,.03,HF,-.02,.1],[1.8,2.06,3.32,0,HF,-.02,0],[2.05,2.04,3.62,-.03,HF,-.02,.1],[2.35,2.07,4.05,0,HF,-.03,.1],[2.65,2.13,4.75,0,HF,-.28,.35],[2.95,2.55,5.35,0,HF,-.45,.55],[3.25,2.95,TOP+.62,-.02,HF-.02,-.2,.45],[3.55,3.15,TOP+HH-.08,-.1,HF+.25,0,.1],[3.85,3.35,TOP+HH-.03,-.8,-.7,0,.05],[4.2,3.5,TOP+HH,-2.6,-.12,0,0],[4.5,3.5,TOP+HH,-4.5,0,0,0],[4.95,3.5,TOP+HH,-7.45,0,0,0]];
function body(s){const o={x:HX,y:HH,z:Z0(s),yaw:0,pitch:0,curl:0};
 if(s<JT){o.y=BH+HH}
 else if(s<LT){const t=s-JT,u=t/FL;o.y=BH+HH+VY*t-G/2*t*t;o.pitch=-2*Math.PI*(ss(.10,.86,u)*.86+.14*cl((u-.04)/.9,0,1));o.curl=.15+1.0*ss(.1,.3,u)*(1-ss(.62,.82,u));o.y-=.10*ss(.8,1,u)}
 else if(s<CT-.12){const t=s-LT;o.y=HH-.10-.42*ss(0,.13,t)*(1-ss(.17,.62,t))+.10*ss(.3,.7,t);o.pitch=-.42*ss(0,.13,t)*(1-ss(.2,.8,t));o.curl=.15+.5*ss(0,.13,t)*(1-ss(.2,.6,t));o.x=mx(HX,.72,ss(LT+.7,CT-.0,s));o.yaw=-.45*ss(CT-.7,CT-.12,s)}
 else{const t=s-CT,f=i=>hermite(CK,t,i);o.x=f(1);o.y=f(2);o.z=ZW+f(3);o.yaw=f(4);o.pitch=f(5);o.curl=f(6)}
 if(s>=CT-.5&&s<CT-.12){const k=ss(CT-.5,CT-.12,s);o.z=mx(o.z,ZW+2.35+(CT-.12-s)*6.6,k);o.x=mx(o.x,.72-(CT-.12-s)*1.6,k)}return o}
const E=new T.Euler(0,0,0,'YXZ');const qOf=o=>new T.Quaternion().setFromEuler(E.set(o.pitch,o.yaw,0));
const runW=s=>s<JT+.2?1-ss(JT-.16,JT+.12,s):s<CT-.1?ss(LT+.22,LT+.55,s):s<CT+1?(1-ss(CT-.1,CT+.12,s)):ss(CT+3.45,CT+3.85,s);
/* ---- qoziqlar ---- */
const GX=WX-.24,PA=[2.78,-.28],PB=[2.98,.28],PC=[3.70,-.24],PD=[4.0,.28],pg=(p,x=GX)=>V(x,p[0]+.03,ZW+p[1]),ph=p=>V(GX-.05,p[0]-.055,ZW+p[1]);
// oyoq-qo'l nishonlari: [vaqt, nuqta | null(havoda, tanaga nisbatan)]
const W_=(x,y,z)=>({w:V(x,y,ZW+z)}),L_=(x,y,z)=>({l:V(x,y,z)});
const LK={
 la:[[0,L_(-.3,.2,-.3)],[.3,L_(-.22,.75,-.4)],[.5,{w:ph(PA)}],[1.02,{w:ph(PA)}],[1.28,{w:ph(PC)}],[1.88,{w:ph(PC)}],[2.12,W_(WX+.05,TOP+.03,-.26)],[2.95,W_(WX+.10,TOP+.03,-.28)],[3.2,L_(-.35,.0,-.3)],[3.6,L_(-.3,-.1,-.1)]],
 ra:[[0,L_(.3,.1,.1)],[.3,L_(.22,.85,-.35)],[.48,{w:ph(PB)}],[1.32,{w:ph(PB)}],[1.58,{w:ph(PD)}],[2.15,{w:ph(PD)}],[2.4,W_(WX+.05,TOP+.03,.26)],[2.95,W_(WX+.10,TOP+.03,.30)],[3.2,L_(.35,.0,-.3)],[3.6,L_(.3,-.1,-.1)]],
 ll:[[0,L_(-.1,-.8,.25)],[.2,L_(-.1,-.5,-.35)],[.5,L_(-.1,-.82,.10)],[.72,L_(-.12,-.84,-.14)],[.95,W_(WX-.12,1.55,-.16)],[1.3,W_(WX-.12,1.75,-.14)],[1.55,W_(WX-.12,2.2,-.18)],[1.8,{w:pg(PA,WX-.20).add(V(0,.1,0))}],[2.4,{w:pg(PA,WX-.20).add(V(0,.1,0))}],[2.66,W_(WX-.12,3.95,-.2)],[2.9,W_(WX-.05,4.6,-.22)],[3.15,W_(WX+.42,TOP+.10,-.16)],[3.6,W_(WX+.62,TOP+.10,-.3)]],
 rl:[[0,L_(.1,-.75,-.3)],[.16,W_(WX-.13,.82,.25)],[.33,W_(WX-.13,.86,.25)],[.52,L_(.1,-.80,.24)],[.74,L_(.12,-.8,-.05)],[.98,W_(WX-.12,1.25,.18)],[1.24,W_(WX-.12,1.95,.16)],[1.6,W_(WX-.12,2.3,.18)],[1.95,{w:pg(PB,WX-.20).add(V(0,.1,0))}],[2.32,{w:pg(PB,WX-.20).add(V(0,.1,0))}],[2.55,W_(WX-.32,TOP-.75,.3)],[2.86,W_(WX+.22,TOP+.12,.2)],[3.6,W_(WX+.45,TOP+.10,.16)]]};
const pt=(e,o,q)=>e.w?e.w.clone():e.l.clone().applyQuaternion(q).add(V(o.x,o.y,o.z));
function track(K,t,o,q){let n=K.findIndex(k=>k[0]>t);if(n==0)return pt(K[0][1],o,q);if(n<0)return pt(K.at(-1)[1],o,q);const a=K[n-1],b=K[n],u=ss(a[0],b[0],t),A=pt(a[1],o,q),B_=pt(b[1],o,q),d=A.distanceTo(B_);const p=A.lerp(B_,u);if(a[1].w&&b[1].w&&d>.2)p.x-=.16*Math.sin(Math.PI*u);return p}
// salto va qo'nish nishonlari (tanaga nisbatan)
const FK={la:[[0,L_(-.3,.55,-.35)],[.16,L_(-.24,.2,-.5)],[.3,L_(-.17,-.08,-.42)],[.62,L_(-.17,-.10,-.42)],[.8,L_(-.65,.35,-.12)],[1,L_(-.55,.25,-.25)]],ra:[[0,L_(.3,.65,-.3)],[.16,L_(.24,.2,-.5)],[.3,L_(.17,-.08,-.42)],[.62,L_(.17,-.10,-.42)],[.8,L_(.65,.4,-.12)],[1,L_(.5,.15,-.3)]],
 ll:[[0,L_(-.1,-.82,.35)],[.14,L_(-.1,-.6,.3)],[.3,L_(-.1,-.26,-.22)],[.62,L_(-.1,-.27,-.22)],[.82,L_(-.12,-.78,-.12)],[1,L_(-.13,-.78,-.12)]],rl:[[0,L_(.1,-.62,-.4)],[.14,L_(.1,-.42,-.38)],[.3,L_(.1,-.26,-.22)],[.62,L_(.1,-.27,-.22)],[.82,L_(.12,-.70,-.2)],[1,L_(.13,-.70,.02)]]};
const footL=V(HX-.14,.10,Z0(LT)-.10),footR=V(HX+.15,.10,Z0(LT)+.12);
const setBody=(m,o)=>{m.root.position.set(o.x,o.y,o.z);m.root.quaternion.copy(qOf(o));m.root.updateMatrixWorld(true)};
function poseHero(s){const o=body(s),w=runW(s),q=qOf(o);setBody(hero,o);let ro;if(w>0){hero.runPose(ph0(s));ro=hero.save()}
 if(w<1){hero.bind();hero.root.updateMatrixWorld(true);hero.twist(['Spine','Spine1','Spine2'],o.curl);const fwd=V(0,0,-1).applyQuaternion(q),up=V(0,1,0).applyQuaternion(q),rt=V(1,0,0).applyQuaternion(q);let tg={},gr=.25,hd=0;
  if(s<LT&&s>JT-.2){const u=(s-JT)/FL;for(const n in FK)tg[n]=track(FK[n],u,o,q);gr=.5;hd=.35*(1-ss(.7,.85,u))}
  else if(s<CT-.2){const t=s-LT;for(const n in FK)tg[n]=pt(FK[n].at(-1)[1],o,q);const k=ss(-.02,.02,t);tg.ll.lerp(footL,k);tg.rl.lerp(footR,k);tg.ra.lerp(V(HX+.42,.10,o.z-.42),ss(0,.14,t)*(1-ss(.2,.4,t)));hd=-.4}
  else{const t=s-CT;for(const n in LK)tg[n]=track(LK[n],t,o,q);gr=t>.4&&t<2.2?.75:.15;hd=t<2.5?-.35:.1}
  const cli=s>CT-.2,side=k=>rt.clone().multiplyScalar(k);
  hero.ik('la',tg.la,cli?side(-.7).addScaledVector(V(0,-1,0),.8).addScaledVector(fwd,-.3):side(-1).addScaledVector(up,-.3));hero.ik('ra',tg.ra,cli?side(.7).addScaledVector(V(0,-1,0),.8).addScaledVector(fwd,-.3):side(1).addScaledVector(up,-.3));
  hero.ik('ll',tg.ll,fwd.clone().addScaledVector(rt,cli?-.7:-.12));hero.ik('rl',tg.rl,fwd.clone().addScaledVector(rt,cli?.7+.5*ss(CT+2.2,CT+2.5,s)*(1-ss(CT+3.1,CT+3.4,s)):.12).addScaledVector(V(0,1,0),1.6*ss(CT+2.2,CT+2.5,s)*(1-ss(CT+3.0,CT+3.4,s))));
  const air=s<LT-.12,toe=air?fwd.clone().multiplyScalar(.5).addScaledVector(up,-1):cli?fwd.clone().addScaledVector(V(0,1,0),s-CT<2.7?.45:-.05):V(0,0,-1).addScaledVector(V(0,-1,0),.12);for(const l of['Left','Right'])hero.aim(hero.B[l+'Foot'],hero.B[l+'ToeBase'],toe);
  if(cli){const t=s-CT;for(const l of['Left','Right']){const L=l=='Left',on=L?ss(.4,.5,t)*(1-ss(2.95,3.1,t)):ss(.38,.48,t)*(1-ss(2.95,3.1,t)),led=L?ss(1.95,2.1,t):ss(2.25,2.4,t);if(on>.5)hero.aim(hero.B[l+'Hand'],hero.B[l+'HandMiddle1'],V(mx(.3,1,led),mx(1,-.05,led),0));if(on>0){const dir=V(mx(.3,1,led),mx(1,-.05,led),0).normalize(),b=hero.B[l+'Hand'],wq=b.getWorldQuaternion(new T.Quaternion()),pq=b.parent.getWorldQuaternion(new T.Quaternion()),rq=new T.Quaternion().setFromAxisAngle(dir,(L?1:-1)*mx(Math.PI/2,Math.PI,led)*on);b.quaternion.copy(pq.invert().multiply(rq).multiply(wq));b.updateMatrixWorld(true)}}if(t>2.05)gr=.15}
  hero.grip(gr);hero.B.Head.rotateX(hd);if(w>0)hero.blend(ro,w)}else hero.blend(ro,1);
 if(s>CT+3.0&&s<CT+4.4){const k=ss(CT+3.05,CT+3.35,s)*(1-ss(CT+3.7,CT+4.1,s));hero.B.Spine2.rotateY(-.5*k);hero.B.Neck.rotateY(-.6*k);hero.B.Head.rotateX(.35*k)}
 hero.root.updateMatrixWorld(true);return o}
/* ---- mato uchlari ---- */
function cloth(m,B0,s){const cx=B0(s),q0=qOf(cx),P0=m.B.Hips.getWorldPosition(V());for(const r of m.rib){const base=r.off.clone().applyQuaternion(q0).add(P0),sg=r.l/(r.RN-1),rt=V(1,0,0).applyQuaternion(q0),bk=V(0,0,1).applyQuaternion(q0);let p=base.clone(),d=V(0,-1,0).applyQuaternion(q0).addScaledVector(bk,.3).normalize();const a=r.e.geometry.attributes.position;
 for(let k=0;k<r.RN;k++){const f=k/(r.RN-1);if(k){const o=B0(s-.012*k-.03*f),h=r.off.clone().applyQuaternion(qOf(o)).add(V(o.x,o.y,o.z)),wnd=V(Math.sin(s*9+k*.5+r.off.x*30)*.25*f,Math.sin(s*12+k*.6+r.off.x*20)*.18*f,0);const g=h.sub(p).multiplyScalar(2.2).add(V(0,-.55,0)).addScaledVector(bk,.18).add(wnd);d.lerp(g.normalize(),.42).normalize();p=p.clone().addScaledVector(d,sg)}
  const ww=r.w*(.55+.45*f)*(.5+.5*Math.min(1,f*4+.6));for(let j=0;j<3;j++){const y=p.clone().addScaledVector(rt,(j-1)*ww*.5);if(j==1)y.addScaledVector(bk,.02);if(m==hero&&y.x>WX-.04&&y.y<TOP&&s>CT)y.x=WX-.04;y.y=Math.max(y.y,.03);a.setXYZ(k*3+j,y.x,y.y,y.z)}}a.needsUpdate=true;r.e.geometry.computeVertexNormals()}}
function skirt(m,B0,s){const S=m.sk,cx=B0(s),q0=qOf(cx),P0=m.B.Hips.getWorldPosition(V()),pb=V(cx.x,cx.y,cx.z),a=S.e.geometry.attributes.position,C=S.C,N=S.N,sg=S.l/(N-1),X=V(1,0,0).applyQuaternion(q0),Y=V(0,1,0).applyQuaternion(q0),Z=V(0,0,1).applyQuaternion(q0);
 const cap=[];for(const l of['Left','Right']){const h=m.B[l+'UpLeg'].getWorldPosition(V()),k=m.B[l+'Leg'].getWorldPosition(V()),f=m.B[l+'Foot'].getWorldPosition(V());cap.push([h,k,m==hero?.125:.155,m==hero?.10:.125],[k,f,.098,.085])}
 const hist=[];for(let k=0;k<N;k++){const o=B0(s-.011*k),q=qOf(o);hist.push([V(o.x,o.y,o.z),q])}const P=[],e=V(),d2=V();
 for(let j=0;j<=C;j++){const ph=(j/C)*1.94*Math.PI+.03*Math.PI,sx=Math.sin(ph),cz=-Math.cos(ph),out=X.clone().multiplyScalar(sx).addScaledVector(Z,cz),of=V(sx*.185,.03,cz*.15),fold=Math.sin(j*2.2)*.5+Math.sin(j*1.3+1)*.5;
  let p=of.clone().applyQuaternion(q0).add(P0),d=Y.clone().negate().addScaledVector(out,.35).normalize();const col=[p.clone()];
  for(let k=1;k<N;k++){const f=k/(N-1),h=of.clone().applyQuaternion(hist[k][1]).add(hist[k][0]).sub(pb).add(P0),g=h.sub(p).multiplyScalar(1.5).add(V(0,-.62,0)).addScaledVector(Y,-.38).addScaledVector(out,.20+.10*fold*f);g.x+=Math.sin(s*10+j*.5+k*.4)*.10*f;g.z+=Math.sin(s*11.3+j*.7-k*.5)*.10*f;d.lerp(g.normalize(),.40).normalize();p=p.clone().addScaledVector(d,sg);
   for(let it=0;it<2;it++)for(const[A,Bq,ra,rb]of cap){d2.copy(Bq).sub(A);const u=cl(e.copy(p).sub(A).dot(d2)/d2.lengthSq(),0,1),rr=mx(ra,rb,u);e.copy(A).addScaledVector(d2,u);const w=p.clone().sub(e),L=w.length();if(L<rr){w.addScaledVector(out,.06);p.copy(e).addScaledVector(w.normalize(),rr)}}
   p.y=Math.max(p.y,.04);col.push(p.clone())}P.push(col)}
 for(let it=0;it<3;it++)for(let k=1;k<N;k++){const c=P.map(q=>q[k].clone());for(let j=1;j<C;j++)P[j][k].copy(c[j]).multiplyScalar(.5).addScaledVector(c[j-1],.25).addScaledVector(c[j+1],.25)}
 for(let j=0;j<=C;j++)for(let k=0;k<N;k++){const p=P[j][k];if(m==hero&&p.x>WX-.03&&p.y<TOP&&s>CT)p.x=WX-.03;a.setXYZ(k*(C+1)+j,p.x,p.y,p.z)}a.needsUpdate=true;S.e.geometry.computeVertexNormals()}
/* ---- mirshablar ---- */
const GT=[{x:.55,z:.95,at:.95,off:3.3,x0:.6},{x:.95,z:-.55,at:1.05,off:-7,x0:-.3},{x:-.1,z:.2,at:1.35,off:5.2,x0:-.8}];
function gBody(i,s){const g=GT[i],a=CT+g.at,k=s-a,tz=ZW+g.z;let z,x,yaw;const v=6.3;if(i==1){z=tz-Math.max(0,-k)*v+0;x=mx(g.x,g.x0,cl(-k/1.6,0,1));yaw=Math.PI+ (Math.PI/2)*ss(-.35,.1,k)}else{z=tz+Math.max(0,-k)*v;x=mx(g.x,g.x0,cl(-k/1.6,0,1));yaw=HF*ss(-.35,.1,k)}
 const j=i==0?.42*Math.max(0,Math.sin(Math.PI*cl((k-.12)/.5,0,1))):i==2?.3*Math.max(0,Math.sin(Math.PI*cl((k-.5)/.5,0,1))):0;const dx=.22*ss(0,.4,k);return{x:x+dx,y:HH-.05*ss(-.1,.1,k)+j,z,yaw,pitch:0,curl:0,k,j}}
function poseGuard(i,s,H_){const m=guards[i],o=gBody(i,s),w=1-ss(-.12,.14,o.k),q=qOf(o);m.root.visible=!(i==1&&s<LT+.2)&&s>LT-.2;m.sk.e.visible=m.root.visible;if(!m.root.visible){m.rib.forEach(r=>r.e.visible=false);return}m.rib.forEach(r=>r.e.visible=true);setBody(m,o);m.runPose(s/.68+i*.37);const ro=m.save();
 if(w<1){m.bind();m.root.updateMatrixWorld(true);m.twist(['Spine','Spine1','Spine2'],-.18);const rt=V(1,0,0).applyQuaternion(q),fw=V(0,0,-1).applyQuaternion(q),P=V(o.x,o.y,o.z),down=ss(1.6,2.4,o.k),sw=Math.sin(s*5+i*2)*.08;
  const tR=P.clone().addScaledVector(rt,.24).addScaledVector(fw,.35).add(V(0,mx(.95+sw,.25+sw,i==1?0:down),0)),tL=P.clone().addScaledVector(rt,-.26).addScaledVector(fw,.3).add(V(0,mx(.85-sw,-.05,down),0));
  m.ik('ra',tR,rt.clone().add(V(0,-.5,0)));m.ik('la',tL,rt.clone().negate().add(V(0,-.5,0)));const fy=.10+o.j*.85;m.ik('ll',V(o.x,fy,o.z).addScaledVector(rt,-.16).addScaledVector(fw,.12),fw);m.ik('rl',V(o.x,fy,o.z).addScaledVector(rt,.17).addScaledVector(fw,-.2),fw);m.B.Head.rotateX(-.5);m.B.Neck.rotateX(-.15);for(const l of['Left','Right'])m.aim(m.B[l+'Foot'],m.B[l+'ToeBase'],fw.clone().add(V(0,-.15-o.j,0)));m.blend(ro,w)}else m.blend(ro,1);m.root.updateMatrixWorld(true);skirt(m,x=>gBody(i,x),s)}
/* ---- ko'cha ---- */
const Zend=ZW-46,z1=8;box('f',-2.7,2.7,-.3,0,Zend,z1,1.9);
{let z=z1,i=0;while(z>Zend){const L=5+3*hash(i),h=6.2+2.4*hash(i+9);box('s',-6.5,-2.5,0,h,z-L,z);box('b',-2.62,-2.38,0,.55,z-L,z);box('s',-6.6,-2.36,h,h+.22,z-L-.05,z+.05);
  for(let k=0;k<2;k++){const c=z-L*(.27+.46*k);box('dark',-2.52,-2.47,h-1.75,h-.55,c-.4,c+.4);box('wood',-2.5,-2.4,h-1.86,h-1.75,c-.52,c+.52);box('wood',-2.5,-2.42,h-.55,h-.46,c-.48,c+.48);for(let b=0;b<3;b++)box('wood',-2.5,-2.44,h-1.75,h-.55,c-.22+b*.22-.02,c-.22+b*.22+.02)}
  const c=z-L*.5;box('dark',-2.52,-2.46,0,2.15,c-.55,c+.55);box('wood',-2.5,-2.38,2.15,2.3,c-.7,c+.7);z-=L;i++}}
{let z=z1,i=30;while(z>Zend){const L=5.5+2.5*hash(i),h=TOP;box('s',2.5,7,0,h-.16,z-L,z);box('b',2.42,7,h-.16,h,z-L,z);box('b',2.38,2.6,0,.45,z-L,z);const c=z-L*.5,near=ax(c-ZW)<2.6;if(!near){box('dark',2.46,2.52,0,2.1,c-.55,c+.55);box('wood',2.38,2.5,2.1,2.25,c-.7,c+.7);for(const q of[-1.7,1.7]){box('dark',2.46,2.52,2.8,3.9,c+q-.35,c+q+.35);box('wood',2.4,2.5,2.7,2.8,c+q-.45,c+q+.45)}}
  z-=L;i++}
 for(let k=0;k<7;k++){const z=ZW-9-k*6.5;box('s',4.6+hash(k)*1,7,TOP,TOP+2.4+hash(k+4)*2,z-3.4,z)}}
// boshlang'ich to'sinlar: har bir qadam ostida
const beams=[];for(let n=-3;n<9;n++)for(const k of[0,1]){const s=(n+strike[k].u)*CY;if(s<-1||s>JT-.12)continue;beams.push([Z0(s)+strike[k].z,s])}beams.push([Z0(JT)-.05,JT]);beams.sort((a,b)=>b[0]-a[0]);
{let last=99;for(const[z]of beams){if(last-z<.9)continue;last=z;box('wood',-2.7,-1.12,BH-.17,BH,z-.13,z+.13);cyl('wood',V(-2.5,BH-.95,z),V(-1.55,BH-.15,z),.045)}}
for(const p of[PA,PB,PC,PD]){cyl('wood',V(WX+.1,p[0]-.02,ZW+p[1]),V(WX-.40,p[0]+.02,ZW+p[1]),.036)}
for(const p of[PA,PB,PC,PD])box('dark',WX-.02,WX+.02,p[0]-.08,p[0]+.08,ZW+p[1]-.08,ZW+p[1]+.08);
// bozor: soyabon, sandiq, ko'za
for(let i=0;i<7;i++){const z=Z0(LT)-4.5-i*6.2,l=i%2==0,x=l?-2.45:2.45,d=l?1:-1;if(ax(z-ZW)<3.2&&!l)continue;const g=new T.PlaneGeometry(1.35,2.4,8,6),p=g.attributes.position;for(let k=0;k<p.count;k++){const u=p.getX(k)/1.35+.5,v=p.getY(k);p.setXYZ(k,x+d*u*1.3,2.75-.55*u-.12*Math.sin(Math.PI*u)*Math.cos(v*2),z+v)}g.computeVertexNormals();(bin[['red','och','teal'][i%3]]??=[]).push(g);for(const q of[-1.15,1.15])cyl('wood',V(x+d*1.28,0,z+q),V(x+d*1.28,2.2,z+q),.03);box('wood',Math.min(x,x+d*.75),Math.max(x,x+d*.75),0,.7,z-.9,z+.9)}
for(let i=0;i<9;i++){const z=-14-i*7.3+2*hash(i),y=5.3+hash(i+2);if(ax(z-ZW)<4||z>Z0(LT)-3)continue;const n=10,a=V(-2.5,y+.6,z),b=V(2.5,y-.3,z+.6);for(let k=0;k<n;k++){const f=u=>a.clone().lerp(b,u).add(V(0,-.7*4*u*(1-u)*.5,0));cyl('dark',f(k/n),f((k+1)/n),.008);if(k%2){const c=f((k+.5)/n),g=new T.PlaneGeometry(.34,.5);g.rotateY(Math.PI/2*0);g.translate(c.x,c.y-.26,c.z);(bin[['red','och','teal'][(k+i)%3]]??=[]).push(g)}}}
for(let i=0;i<44;i++){const x=9+hash(i)*42,z=ZW+16-hash(i+70)*95,w=3+3*hash(i+5),h=3.2+hash(i+9)*3.4;box('s',x,x+w,0,h,z-w,z);box('b',x-.1,x+w+.1,h,h+.2,z-w-.1,z+.1);if(i%6==0){const g=new T.SphereGeometry(1.5,18,12,0,7,0,1.7);g.translate(x+w/2,h+.1,z-w/2);bin.teal.push(g)}}
box('s',7,60,-.5,.02,Zend-40,z1+20,4);
for(let i=0;i<5;i++){const z=Zend-6-i*9;box('s',-9+i*4,-3+i*4,0,7+i*1.2,z-6,z)}{const g=new T.SphereGeometry(4.2,28,16,0,7,0,1.7);g.scale(1,1.2,1);g.translate(1,14,Zend-22);(bin.teal).push(g);box('s',-3.4,5.4,0,13.8,Zend-27,Zend-18);cyl('s',V(-6,0,Zend-12),V(-6,21,Zend-12),1);const c=new T.ConeGeometry(1.25,2.6,14);c.translate(-6,22.3,Zend-12);bin.teal.push(c)}
for(const k in bin){const e=new T.Mesh(mergeGeometries(bin[k].map(g=>{const h=g.index?g.toNonIndexed():g;return h})),M[k]);e.castShadow=e.receiveShadow=true;scene.add(e)}
/* ---- chang ---- */
const PN=70,dg=new T.BufferGeometry;dg.setAttribute('position',new T.BufferAttribute(new Float32Array(PN*3),3));dg.setAttribute('a',new T.BufferAttribute(new Float32Array(PN*2),2));const dust=new T.Points(dg,new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{h:{value:H}},vertexShader:'attribute vec2 a;varying float o;uniform float h;void main(){o=a.x;vec4 p=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*p;gl_PointSize=min(a.y*h*projectionMatrix[1][1]*.5/-p.z,240.);}',fragmentShader:'varying float o;void main(){float d=length(gl_PointCoord-.5)*2.;float k=smoothstep(1.,0.,d);gl_FragColor=vec4(.92,.74,.56,k*k*o);}'}));dust.frustumCulled=false;scene.add(dust);
/* ---- kamera: [vaqt, joy, qarash] ; qahramonga nisbatan ---- */
const CAMK=[[-1,.5,5.6,4.4,-1.3,5.0,-2.5],[1.2,.6,5.6,4.2,-1.3,4.8,-2.0],[JT,.9,5.0,4.2,-1.3,4.7,-1.2],[JT+.55,1.2,3.3,4.1,-1.25,3.6,-.6],[LT,.9,1.5,4.0,-1.25,1.3,-.6],[LT+.8,.1,1.75,4.4,-.9,1.25,-2],[CT-.5,-.9,1.8,4.3,.7,1.3,-1.6]];
const CW=[[CT-.1,-1.5,1.75,4.6,.9,1.5,-.2],[CT+.5,-1.9,1.5,4.0,1.9,2.2,-.2],[CT+1.2,-2.05,1.7,3.7,2.1,2.7,-.1],[CT+2.0,-2.05,2.9,3.6,2.2,3.7,-.1],[CT+2.8,-2.0,5.0,3.8,2.5,4.9,-.1],[CT+3.4,-1.2,6.6,4.0,2.9,5.6,-.6],[CT+4.1,1.6,7.0,2.6,3.3,5.9,-4],[CT+4.9,2.9,6.9,-2.2,3.4,5.9,-9]];
const camAt=s=>{const f=(K,z)=>[1,2,3,4,5,6].map(i=>hermite(K,s,i)+(i%3?0:z));const k=ss(CT-.5,CT-.05,s);const a=f(CAMK,Z0(Math.min(s,CT-.0))),b=f(CW,ZW);return a.map((v,i)=>mx(v,b[i],k))};
window.draw=t=>{if(Q.get('cs')){const l=Q.get('cs').split(';').map(x=>x.split(',').map(Number)),m=l.find(x=>x[0]==t);window.CO=m&&m.slice(1)}const s=toS(t),o=poseHero(s);cloth(hero,body,s);skirt(hero,body,s);for(let i=0;i<3;i++)poseGuard(i,s,o);
 {const p=dg.attributes.position,a=dg.attributes.a;const ev=[];for(let n=0;n<40;n++){const k=n&1,u=((n>>1)+strike[k].u)*CY+LT+.35;const e=(Math.floor((LT+.5)/CY)+(n>>1)+strike[k].u)*CY;if(e<CT-.1&&e>LT+.3)ev.push([e,body(e).x+strike[k].x,Z0(e),.5])}for(let i=0;i<30;i++)ev.push([LT,HX+(hash(i)-.5)*.9,Z0(LT)+(hash(i+50)-.5)*.9,1]);let n=0;for(const[e,x,z,k]of ev){for(let j=0;j<(k==1?1:3)&&n<PN;j++){const d=(s-e)/.8,r=hash(n*7+3)-.5,q=hash(n*3+11)-.5;const on=d>0&&d<1;p.setXYZ(n,x+r*(.3+d*1.6*k),.08+d*.45*hash(n),z+q*(.3+d*1.6*k)+.1);a.setXY(n,on?.30*(1-d)*Math.min(1,d*10):0,.25+.8*d);n++}}for(;n<PN;n++)a.setXY(n,0,0);p.needsUpdate=a.needsUpdate=true}
 const c=window.CO?window.CO.map((v,i)=>v+[o.x,o.y,o.z][i%3]):camAt(s);const sh=.09*Math.exp(-Math.max(0,s-LT)*9)*(s>LT);cam.position.set(c[0]+sh*Math.sin(s*90),c[1]+sh*Math.cos(s*77),c[2]);cam.lookAt(c[3],c[4],c[5]);cam.updateMatrixWorld();
 sun.target.position.set(0,2,o.z-2);sun.position.copy(sun.target.position).addScaledVector(SD_,34);R.render(scene,cam)};
console.log('END',window.END,'JT',JT,'LT',LT,'CT',CT);
window.HB=n=>hero.B[n].getWorldPosition(V()).toArray();
window.ok=1;
