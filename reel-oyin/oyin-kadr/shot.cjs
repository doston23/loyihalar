// node shot.cjs nom olcham(1=4K)  -> kadrlar f_<nom>/%04d.jpg
const {och}=require('./lib.cjs'),fs=require('fs');const [,,nom,kk='1',a0='0',b0='9999']=process.argv,k=+kk;
const S={A:{e:13930,s:25,v:18,n:64,seed:3},E:{e:13922,s:30,v:15,n:218,seed:5},C:{e:26738,s:40,v:17,n:106,seed:3,land:1},P:{e:14557,s:60,v:17,n:44,seed:4,cop:1},M:{map:1,land:1,seed:3,n:1}}[nom];
(async()=>{const W=S.land?744:540,H=S.land?324:643,D=(S.land?3:4)*k;const {b,p}=await och(W,H,D,S.seed);const dir=`f_${nom}${k<1?'_p':''}`;fs.mkdirSync(dir,{recursive:true});
if(S.map){await p.evaluate(async()=>{await joyla(13930,30,1,0);__o.sim(.01);__o.draw(.01);document.querySelector('#hud').style.display='none';__o.bigmap(true);__o.xsurat&&0});
 await p.addStyleTag({content:'#xt,#xz,#xx{display:none!important}'});await p.evaluate(()=>{delete window.requestAnimationFrame});await p.mouse.move(370,160);await p.evaluate(()=>{window.requestAnimationFrame=f=>setTimeout(f,0);__o.xsurat()});await p.waitForTimeout(1500);await p.screenshot({path:dir+'/map.png'});await b.close();return}
await p.evaluate(async([S,land,D])=>{const f=new FontFace('UU','url(unb.ttf)',{weight:'200 900'});document.fonts.add(await f.load());
 await joyla(S.e,S.s,1,S.v);const o=__o,W=o.W;
 window.toza=()=>{const c=R.c;for(const q of W.peds){const a=(q.x-c.x)*c.fx+(q.z-c.z)*c.fz,l=(q.x-c.x)*c.fz-(q.z-c.z)*c.fx;if(Math.abs(l)<8&&a>-15&&a<140)q.on=false}};
 {const c=R.c;for(const q of [...W.cars]){if(q==c)continue;const a=(q.x-c.x)*c.fx+(q.z-c.z)*c.fz,l=(q.x-c.x)*c.fz-(q.z-c.z)*c.fx;if(a>-25&&a<260&&Math.abs(l)<5){W.cars.splice(W.cars.indexOf(q),1);o.F.drop(q.b)}}}
 const h0=hayda;window.hayda=(d,g)=>{if(!S.cop)toza();h0(d,g)};
 for(let i=0;i<40;i++){hayda(1/30,R.c.sp>S.v?0:1)}
 const cv=document.querySelector('#c');window.K2=document.createElement('canvas');K2.width=cv.width;K2.height=cv.height;
 o.draw(.5);if(S.cop){const c=R.c;W.heat=5;W.stars=5;const add=(k,b,l,v)=>{const x=c.x-c.fx*b+c.fz*l,z=c.z-c.fz*b-c.fx*l;const q=o.mk(k,x,z,c.ry,{fl:1,col:[.8,.8,.8],ai:'pol',rt:0});o.sync(q);o.F.vel(q.b,c.fx*v,0,c.fz*v);q.sp=v;return q};for(const q of [...W.cars])if(q!=c&&Math.hypot(q.x-c.x,q.z-c.z)<60)q.x+=0;add('gentra',5.5,2.9,S.v+5);add('malibu',10,-3.1,S.v+8);add('gentra',17,.5,S.v+6)}
 for(let i=0;i<(S.cop?5:14);i++){hayda(1/30);if(!S.cop)o.draw(1/30)}
 const DT=S.cop?1/50:1/30;window.kadr=(draw)=>{hayda(DT);if(!draw){o.draw(0.0001);return}o.draw(DT);o.ui(.2);const g=K2.getContext('2d'),w=K2.width,h=K2.height;g.drawImage(cv,0,0);const u=h/486;g.textBaseline='alphabetic';
  const v=String(Math.round(Math.hypot(R.c.vx,R.c.vz)*3.6));g.fillStyle='#fff8ee';g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=10*u;g.font=`800 ${44*u}px UU`;const cx=w/2,y=h-46*u;g.textAlign='right';g.fillText(v,cx-6*u,y);g.textAlign='left';g.font=`600 ${20*u}px UU`;g.fillText('km/soat',cx+6*u,y);g.shadowBlur=0;
  g.fillStyle='#ffe3b3';g.beginPath();g.roundRect(cx-73*u,h-24*u,146*u,8*u,4*u);g.fill();
  if(land){const m=document.querySelector('#mini'),r=84*u,X=102*u,Y=100*u;g.save();g.beginPath();g.arc(X,Y,r,0,7);g.clip();g.drawImage(m,X-r,Y-r,r*2,r*2);g.restore();g.lineWidth=5*u;g.strokeStyle='#f4ead8';g.beginPath();g.arc(X,Y,r,0,7);g.stroke();g.textAlign='right';g.shadowBlur=8*u;g.fillStyle='#c9f2b8';g.font=`800 ${26*u}px UU`;g.fillText('142 000 so‘m',w-26*u,92*u);g.fillStyle='rgba(20,14,26,.45)';for(let i=0;i<5;i++){g.font=`${34*u}px sans-serif`;g.fillText('★',w-26*u-(4-i)*44*u,54*u)}g.shadowBlur=0}
  return K2.toDataURL('image/jpeg',.95)}},[S,!!S.land,D]);
if(process.argv[4]=='tek'){console.log(nom,await p.evaluate(n=>{const r=[];for(let i=0;i<n;i++){hayda(1/30);if(i%12==0)r.push(Math.round(R.c.sp*3.6)+'/'+Math.round(R.c.hp))}return r.join(' ')},S.n));await b.close();return}
for(let i=0;i<S.n;i++){const t=Date.now(),u=await p.evaluate(()=>kadr(1));fs.writeFileSync(`${dir}/${String(i).padStart(4,0)}.jpg`,Buffer.from(u.split(',')[1],'base64'));if(i%20==0)console.log(nom,i,Date.now()-t)}
await b.close()})()
