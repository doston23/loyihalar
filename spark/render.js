const{chromium}=require('playwright'),fs=require('fs');const[,,out,...a]=process.argv;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage();p.on('pageerror',e=>console.error('ERR',String(e)));p.on('console',m=>m.type()=='error'&&console.error(m.text()));
await p.goto('http://127.0.0.1:8123/');await p.waitForFunction('window.ok',null,{timeout:90000});
let fr=a.map(Number);if(a[0]=='all'){fr=[];for(let i=+a[1];i<150;i+=+a[2])fr.push(i)}
const t=Date.now();for(const f of fr)fs.writeFileSync(`${out}/${String(f).padStart(3,'0')}.jpg`,Buffer.from(await p.evaluate(f=>frame(f),f),'base64'));console.log('s/kadr',(Date.now()-t)/1000/fr.length);await b.close()})()
