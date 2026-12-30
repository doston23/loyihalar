const {och}=require('./lib.cjs'),fs=require('fs');const k=+process.argv[2]||.4,only=process.argv[3];
(async()=>{const {b,p}=await och(540,960,4*k,5);
await p.evaluate(async()=>{await joyla(13922,70,1,17);const o=__o,W=o.W,c=R.c;
 for(const q of [...W.cars]){if(q==c)continue;const a=(q.x-c.x)*c.fx+(q.z-c.z)*c.fz,l=(q.x-c.x)*c.fz-(q.z-c.z)*c.fx;if(Math.abs(a)<120&&Math.abs(l)<7){W.cars.splice(W.cars.indexOf(q),1);o.F.drop(q.b)}}
 for(let i=0;i<20;i++)hayda(1/30);W.heat=W.stars=5;
 const add=(k,b,l,y)=>{const q=o.mk(k,c.x-c.fx*b+c.fz*l,c.z-c.fz*b-c.fx*l,c.ry+y,{fl:1,col:[.8,.8,.8],ai:'pol',rt:9,los:true});o.sync(q);o.F.vel(q.b,c.fx*c.sp,0,c.fz*c.sp);q.sp=c.sp;return q};
 add('gentra',5.2,3,-.16);add('gentra',6.4,-3,.16);add('gentra',14,.4,0);for(let i=0;i<4;i++)hayda(1/60);W.peds.forEach(q=>q.on=false);o.draw(.03);o.draw(.03)});
const V=[[5.6,1.6,.75,1.5,0,50,-.05],[4.8,-2.6,.6,1.7,-1,56,.06],[8.6,-.5,1.5,1.55,-1,47,.04]];
for(let i=0;i<V.length;i++){if(only!==undefined&&+only!=i)continue;const u=await p.evaluate(([f,l,y,ty,tb,fov,roll])=>{const o=__o,c=R.c;window.__cam=cam=>{cam.fov=fov;cam.position.set(c.x+c.fx*f+c.fz*l,y,c.z+c.fz*f-c.fx*l);cam.up.set(c.fz*roll,1,-c.fx*roll);cam.lookAt(c.x+c.fx*tb,ty+1.1,c.z+c.fz*tb);cam.updateProjectionMatrix();cam.updateMatrixWorld()};o.draw(.001);o.draw(.001);return document.querySelector('#c').toDataURL('image/jpeg',.97)},V[i]);fs.writeFileSync(`mq${i}.jpg`,Buffer.from(u.split(',')[1],'base64'))}
await b.close()})()
