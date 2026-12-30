const {chromium}=require('playwright');
exports.och=async(w,h,d,seed)=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:d});p.on('pageerror',e=>console.log('ERR',e.message));
await p.addInitScript(s=>{let a=s;Math.random=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}},seed);
await p.goto('http://localhost:8123/index.html?tel&noaa');await p.waitForFunction('window.ok==1',null,{timeout:100000});
await p.evaluate(()=>{window.requestAnimationFrame=()=>0;document.querySelector('#start').click();const o=__o,W=o.W,Y=o.Y;
// yo'l chizig'i bo'ylab haydovchi
window.joyla=async(eid,s,f,v,off)=>{const e=Y.E[eid],q=Y.at(e,s),g=f?1:-1;await o.kut(q.x,q.z);const dx=q.dx*g,dz=q.dz*g,O=off??(e.ow?0:e.w/4);const x=q.x-dz*O,z=q.z+dx*O;
 for(const c of [...W.cars])if(Math.hypot(c.x-x,c.z-z)<12&&c!=o.me.car)c.x+=0;
 for(let i=0;i<9;i++)o.F.chunk(x,z);const c=o.mk('damas',x,z,Math.atan2(dx,dz),{col:[.05,.09,.22],ai:'tur'});o.sync(c);o.enter(c);W.stars=W.heat=0;o.G.yaw=c.ry+Math.PI;
 o.F.vel(c.b,dx*v,0,dz*v);window.R={e,g,O,c};document.querySelector('#xabar').textContent='';return [x,z]};
window.hayda=(dt,gaz=1)=>{const {g,O,c}=R;let e=R.e;const n=Y.near(c.x,c.z,2,7);let tx,tz;const L=9+Math.abs(c.sp)*.55;
 const q0=n;let q=null; // joriy qirradan oldinga
 if(q0){const s=q0.s,dr=(q0.dx*c.fx+q0.dz*c.fz)>0?1:-1;e=q0.e;let ss=s+dr*L;q=Y.at(e,Math.max(0,Math.min(e.L,ss)));const ex=Math.max(0,ss-e.L,-ss);const dx=q.dx*dr,dz=q.dz*dr;const OO=e.ow?0:e.w/4;tx=q.x+dx*ex-dz*OO;tz=q.z+dz*ex+dx*OO}
 else{tx=c.x+c.fx*10;tz=c.z+c.fz*10}
 let a=Math.atan2(tx-c.x,tz-c.z)-c.ry;a=Math.atan2(Math.sin(a),Math.cos(a));__inp.jx=Math.max(-1,Math.min(1,-a*2.2));o.K.KeyW=gaz>0;o.K.KeyS=gaz<0;o.sim(dt/2);o.sim(dt/2)}});
return {b,p}};
