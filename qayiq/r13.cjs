// node r13.cjs W mode(0 oldin,1 keyin) cam out t...   | to'liq: t oralig'i "a-b/k/K"
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const [,,W,mode,cam,out,...ts]=process.argv;
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.stack));await p.goto('http://127.0.0.1:8125/index13.html?w='+W);await p.waitForFunction('window.ok',null,{timeout:180000});
await p.evaluate(([m,c])=>{if(m=='0')for(let i=1;i<KST.length;i++)KST[i]=9999;window.CO=(b,F)=>({p:F(b,c[0],c[1],c[2]),l:F(b,c[3],c[4],c[5]),f:c[6],a:0,sh:0,e:1.0})},[mode,cam.split(',').map(Number)]);
let L=[];for(const t of ts){const m=t.match(/^(\d+)-(\d+)\/(\d)\/(\d)$/);if(m)for(let n=+m[1]+ +m[3];n<=+m[2];n+=+m[4])L.push(n);else L.push(+t)}
for(const n of L){const f=out+String(n).padStart(5,'0')+'.jpg';if(ts[0].includes('-')&&fs.existsSync(f))continue;const d=await p.evaluate(t=>{draw(t);return document.querySelector('canvas').toDataURL('image/jpeg',.96)},n/24);fs.writeFileSync(f+'.t',Buffer.from(d.split(',')[1],'base64'));fs.renameSync(f+'.t',f)}
await b.close();console.log('TAYYOR')})()
