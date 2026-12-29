/* ================= VAQT ================= */
const S_=await (await fetch('sched.json?'+Math.random())).json(),K=S_.st,CU=S_.cu,FN=S_.end;
const ss=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)},mx=(a,b,k)=>a+(b-a)*k,V3=(a,b,k)=>a.map((v,i)=>mx(v,b[i],k));
const spd=t=>5+ss(K[3],K[3]+1.5,t)*7+ss(K[5],K[5]+1.5,t)*5+ss(K[8],K[8]+1.4,t)*16+ss(K[9]-.1,K[9]+1.3,t)*29;
const DT=1/240,DI=[0];for(let i=1;i<=70/DT;i++)DI.push(DI[i-1]+spd(i*DT)*DT);const dist=t=>{const x=Math.max(0,t)/DT,i=Math.floor(x);return mx(DI[i],DI[i+1],x-i)};
const RV=S_.riv;// x,z0,tezlik
const NC=['#ff2f4e','#2fe0ff','#ff4fc4','#ffb13b','#39ffa8','#6d8bff'].map(C),WQ={};for(const[n,g]of[['',car],...CP.R.map((g,i)=>[i,g])]){WQ[n]=[];g.traverse(o=>{if(/^Wheel(Front|Rear)[LR]$/.test(o.name)){const pq=new T.Quaternion;o.parent.updateWorldMatrix(true,false);o.parent.getWorldQuaternion(pq);WQ[n].push([o,o.quaternion.clone(),V(1,0,0).applyQuaternion(pq.invert())])}})}
const paint0=C(0xb0141a),paint1=C(0x7a0004),GC=V(.30,.33,.37);
/* kamera: har so'zga bitta kadr */
const SH=[[0,()=>[[.5,2.7,10.8],[.1,1.25,-4],48],()=>[[.5,2.5,9.6],[.1,1.2,-4],48]],
[S_.w1,()=>[[-5.4,2.6,7.8],[.25,1.5,.3],50],()=>[[-4.8,2.2,7.2],[.2,1.45,.3],50]],
[S_.w2,()=>[[5.2,2.0,-7.8],[-.2,1.55,-.3],50],()=>[[4.2,1.8,-7.8],[-.15,1.55,-.3],50]],
[K[1]-.12,()=>[[-6.2,2.3,7.6],[.1,1.4,.1],52],()=>[[-6.6,1.7,6.2],[.1,1.3,.1],52]],
[K[2]-.12,()=>[[-5.2,1.35,-6.6],[.15,1.2,-.4],48],()=>[[-3.6,1.15,-7.8],[.15,1.2,-.4],48]],
[K[3]-.12,()=>[[1.6,1.1,10.5],[0,5.2,-14],58],()=>[[.8,1.7,9.6],[0,4.4,-14],56]],
[K[4]-.12,()=>[[-3.0,.95,8.8],[.95,2.7,-2],47],()=>[[-2.4,.8,8.0],[.75,2.5,-2],47]],
[K[5]-.12,()=>[[2.7,.46,9.4],[-.75,1.2,-3],48],()=>[[3.3,.40,8.6],[-.95,1.2,-3],48]],
[K[6]-.12,()=>[[-3.6,1.25,-4.4],[.1,1.25,.2],42],()=>[[-4.0,1.05,-3.2],[0,1.2,.3],42]],
[K[7]-.12,()=>[[-4.6,.75,-10.2],[-.2,1.7,-.6],46],()=>[[-3.6,.7,-9.6],[.1,1.7,2],46]],
[K[8]-.12,0],[1e9]];
const cam8=t=>{const a=ss(K[8]-.1,K[8]+2.1,t)*Math.PI,k=ss(K[9]-.1,K[9]+1.5,t),e=ss(CU-6,CU,t);const x=-3.6*Math.cos(a/2)**2-5.2*Math.sin(a)+.45*Math.sin(a/2)**2,z=-9.6*Math.cos(a)+(a>Math.PI/2?1.0*(-Math.cos(a)):0)-k*1.3*(1-e);return[[x,mx(.7,2.7,ss(.25,1,a/Math.PI))-.35*k*(1-e),z],[.1,mx(1.7,1.25,a/Math.PI),a<Math.PI/2?mx(2,.1,ss(0,.5,a/Math.PI)):mx(.1,-4,ss(.5,1,a/Math.PI))],mx(46,48,a/Math.PI)+13*Math.sin(a)+9*k*(1-e)]};
window.KS=K;window.draw=(t,o={})=>{const g=o.grey,T_=g?0:t,on=(i,d=.8,l=0)=>g?0:ss(K[i]+l,K[i]+l+d,t);
 U.uC.value=g?0:Math.min(1,Math.max(0,(t-K[3])/2.0));const n=on(3,1.3,.7);U.uN.value=n;U.uL.value=.30*n+.70*on(4,.7);U.uNe.value=g?0:Math.min(1,Math.max(0,(t-K[4])/1.1));U.uW.value=on(5,1.3);U.uRa.value=on(6,1.0);U.uDr.value=on(6,1.0);U.uHL.value=on(7,.35,.15);
 const v=g?5:spd(t),s=dist(t);U.uV.value=v;U.uS.value=s;city.position.z=s%PER;const cu=U.uC.value;city.visible=cu>0;det.position.y=-60*(1-ss(.35,1,cu));wk.forEach(m=>{m.visible=cu>0});wk[0].position.y=wk[1].position.y=mx(-.1,.16,ss(0,.3,cu));gnd.forEach(m=>m.visible=cu<1);
 const fg=on(7,1.2);U.uF.value.set(mx(GC.x,FOG[0],n),mx(GC.y,FOG[1],n),mx(GC.z,FOG[2],n),mx(.0105,mx(.0078,.0105,fg),n));scene.fog.color.setRGB(U.uF.value.x,U.uF.value.y,U.uF.value.z);scene.fog.density=U.uF.value.w;
 hemi.color.setRGB(mx(1,.083,n),mx(1,.123,n),mx(1,.212,n));hemi.groundColor.setRGB(mx(.35,.01,n),mx(.35,.006,n),mx(.35,.004,n));hemi.intensity=mx(1.5,.8,n);sun.intensity=2.2*(1-n);
 LG.forEach(m=>m.material.opacity=U.uL.value);LB.color.set(0xffc27a).multiplyScalar(9*U.uL.value+.05);
 const lz=(o)=>{const z=((s+o)%24+24)%24-12;return[z,Math.cos(Math.PI*z/24)**2]};PLm.forEach((l,i)=>{const[z,w]=lz(i?18:6);l.position.z=z;l.intensity=230*w*U.uL.value*n});PN.forEach((l,i)=>{const q=(s+i*5)/11,z=(q%1)*22-11;l.position.z=z;l.intensity=95*Math.cos(Math.PI*z/22)**2*U.uNe.value;l.color.copy(NC[(Math.floor(q)*(i?1:5)+i*2)%6])});
 /* mashina */
 const sw=(g?0:ss(K[9],K[9]+2,t)),cx=(g?0:sw*(.34*Math.sin(t*1.15)+.12*Math.sin(t*2.3+1)))*(1-ss(CU-1.4,CU,t)),dx=(sw*.34*1.15*Math.cos(t*1.15))*(1-ss(CU-1.4,CU,t));car.position.set(cx,.004*Math.sin(t*23)*Math.min(1,v/20),0);car.rotation.set(0,-dx*.045,dx*.035);U.uCar.value.set(cx,0);
 const sc=g?-1:(t-K[1]-.05)/1.25,zz=mx(3.0,-3.0,Math.min(1,Math.max(0,sc)));clA.constant=-zz;clB.constant=zz;const tr=sc>0&&sc<1;clip(tr);BX.visible=sc<1;BX.position.y=.02*Math.abs(Math.sin(t*9));car.visible=sc>0;scan.visible=tr;scan.position.z=zz;scan.material.uniforms.a.value=1;
 const pk=on(2,.9);for(const m of[CP.paint]){m.color.copy(paint0).lerp(paint1,pk*(.55+.45*n));m.metalness=.85*pk;m.roughness=mx(.85,.27,pk);m.clearcoat=Math.max(.01,pk);m.envMapIntensity=mx(.35,1,pk)}
 const sb=(g?0:on(2,.8))*(1-n);sbm.color.setScalar(9*sb);SB.position.z=mx(-3,3,ss(K[2],K[3],t));scene.environmentIntensity=mx(.8,1.55,n);
 const hl=U.uHL.value*(t<K[7]+.6&&t>K[7]+.22&&t<K[7]+.30?.25:1);CP.hl.material.color.set(0xeaf4ff).multiplyScalar(.5+21.5*hl);CP.hg.forEach(m=>m.material.opacity=hl);const tl=Math.max(hl,.35*n);CP.bl.color.set(0xff1408).multiplyScalar(.4+19.6*tl);CP.tg.forEach(m=>m.material.opacity=tl);
 far.visible=t>K[8]-.2&&!g;CP.R.forEach((G,i)=>{const[x,z0,rv]=RV[i];const z=z0+rv*(t-K[8]);G.visible=!g&&t>K[8]+.3&&z<16;G.position.set(x+.12*Math.sin(t*.8+i*2),0,z)});
 const rot=s/.375;for(const n_ in WQ)for(const[o,q0,ax]of WQ[n_])o.quaternion.copy(new T.Quaternion().setFromAxisAngle(ax,-rot)).multiply(q0);
 SP.forEach(m=>m.visible=U.uRa.value>0&&!g);
 let P,L,F;if(o.cam)[P,L,F]=o.cam;else if(t>=K[8]-.12)[P,L,F]=cam8(t);else{let i=0;while(t>=SH[i+1][0])i++;const k=(t-SH[i][0])/(SH[i+1][0]-SH[i][0]),a=SH[i][1](),b=SH[i][2]();P=V3(a[0],b[0],k);L=V3(a[1],b[1],k);F=mx(a[2],b[2],k)}
 const vb=g?0:ss(K[9],K[9]+.8,t),sh=v>25?.012*Math.min(1,(v-25)/30):0;P=[P[0]+cx*.45+sh*Math.sin(t*31),P[1]+sh*Math.sin(t*37+1),P[2]];L=[L[0]+cx*.6,L[1]+sh*.6*Math.sin(t*29+2),L[2]];
 const fo=Math.hypot(P[0]-cx,P[1]-.8,P[2])-1.2;post(t,{p:P,l:L,f:F,fo,ap:mx(.0015,.010,n)*(t>K[8]?.75:1),e:mx(1.25,1,n),v:.62*v/62*vb})};
console.log('tayyor');window.ok=1;
