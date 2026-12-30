// ikki brauzer oynasi birga o'ynaydi (mahalliy PeerJS server bilan)
const {chromium}=require('playwright');const {PeerServer}=require('/tmp/claude-0/s/154332433481/scratchpad/gt/pj/node_modules/peer');
(async()=>{const srv=PeerServer({port:9017,host:'127.0.0.1',path:'/'});const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-features=WebRtcHideLocalIpsWithMdns']});
const och=async(n)=>{const c=await b.newContext({viewport:{width:900,height:506}});const p=await c.newPage();p.on('console',m=>{const x=m.text();if(!/GPU stall|GL Driver|ERR_|swiftshader|KHR/i.test(x))console.log(n,'|',x.slice(0,400))});p.on('pageerror',e=>console.log(n,'ERR',e.stack.slice(0,600)));await p.addInitScript(()=>{window.PEER_OPT={host:'127.0.0.1',port:9017,path:'/',config:{iceServers:[]}}});await p.goto('http://127.0.0.1:8140/index.html');await p.waitForFunction('window.ok',null,{timeout:45000});await p.evaluate(()=>{window.sim=(s,dt=1/40)=>{for(let t=0;t<s;t+=dt)__o.sim(dt)}});return p};
const [A,B]=await Promise.all([och('A'),och('B')]);console.log('ochildi');
const kir=async(p,nm)=>{await p.click('#xona summary');await p.fill('#xism',nm)};await kir(A,'Ali');await kir(B,'Vali <b>');await A.click('#xoch');await A.waitForFunction('__o.XN',null,{timeout:15000});const kod=await A.textContent('#xkod b');console.log('kod',kod);
await B.fill('#xk6','000111');await B.click('#xkr');await B.waitForFunction("/topilmadi/.test(document.querySelector('#xhol').textContent)",null,{timeout:16000});console.log('xato kod:',await B.textContent('#xhol'));
await B.fill('#xk6',kod);await B.click('#xkr');await B.waitForFunction('__o.XN',null,{timeout:15000});await B.waitForTimeout(700);console.log('A:',await A.textContent('#xhol'),'| B:',await B.textContent('#xhol'));await A.screenshot({path:'p_menu.jpg',type:'jpeg'});
for(const p of [A,B]){await p.click('#start');await p.evaluate(()=>{__o.W.play=false})}
// A mashinaga o'tiradi va yuradi
await A.evaluate(()=>{__o.enter(__o.W.own);sim(.3)});await B.waitForTimeout(400);
let r=[];for(let i=0;i<14;i++){await A.evaluate(()=>{__o.K.KeyW=__o.me.car.sp<9;sim(.25)});await B.evaluate(()=>sim(.25));if(i%3==2)r.push(await Promise.all([A.evaluate(()=>[__o.me.car.x,__o.me.car.z,__o.me.car.sp]),B.evaluate(()=>{const q=[...__o.SH.values()][0];return [q.x,q.z,q.car&&q.car.k,q.nom]})]))}
console.log(r.map(([a,b])=>`farq ${Math.hypot(a[0]-b[0],a[1]-b[1]).toFixed(1)} m, v ${a[2].toFixed(1)}, ${b[2]} ${b[3]}`).join('\n'));
await A.evaluate(()=>{__o.K.KeyW=false;__o.K.Space=true;sim(2.5);__o.K.Space=false});await B.waitForTimeout(400);
// B sherik yoniga keladi va yo'lovchi bo'lib o'tiradi
await B.evaluate(()=>{const o=__o,q=[...o.SH.values()][0];sim(1);const c=q.car;o.me.x=c.x-c.fz*1.8;o.me.z=c.z+c.fx*1.8;o.F.man.set(o.me.x,.05,o.me.z);sim(.3);o.cam.position.set(c.x-c.fx*6,2.5,c.z-c.fz*6);o.G.yaw=c.ry+Math.PI+.5;for(let i=0;i<20;i++)o.draw(.05);o.ui(1)});await B.screenshot({path:'p_b0.jpg',type:'jpeg'});
await B.evaluate(()=>{__o.W.play=true;__o.press('KeyF');__o.W.play=false;sim(.2)});console.log("yo'lovchi:",await B.evaluate(()=>!!__o.W.yol));
for(let i=0;i<10;i++){await A.evaluate(()=>{__o.K.KeyW=__o.me.car.sp<9;sim(.25)});await B.evaluate(()=>sim(.25))}
console.log('birga:',JSON.stringify(await Promise.all([A.evaluate(()=>[__o.me.car.x|0,__o.me.car.z|0,[...__o.SH.values()][0].h[4]]),B.evaluate(()=>[__o.me.x|0,__o.me.z|0])])));
await A.evaluate(()=>{for(let i=0;i<16;i++)__o.draw(.05);__o.ui(1)});await B.evaluate(()=>{for(let i=0;i<4;i++)__o.draw(.05);__o.ui(1)});await A.screenshot({path:'p_a1.jpg',type:'jpeg'});await B.screenshot({path:'p_b1.jpg',type:'jpeg'});
await A.evaluate(()=>{__o.K.KeyW=false;__o.K.Space=true;sim(3);__o.K.Space=false});await B.waitForTimeout(300);await B.evaluate(()=>{sim(1);__o.W.play=true;__o.press('KeyF');__o.W.play=false;sim(.5)});console.log('tushdi:',await B.evaluate(()=>!__o.W.yol));
await B.evaluate(()=>__o.xonaChiq());await A.waitForTimeout(1500);console.log('B chiqdi, A da:',await A.evaluate(()=>__o.SH.size));await b.close();process.exit(0)})().catch(e=>{console.log(String(e).slice(0,700));process.exit(1)})
