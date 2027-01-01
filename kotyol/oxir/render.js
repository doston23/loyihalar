// node render.js CHIQISH_PAPKA SONIYA   -> 30 kadr/s PNG (3 oqim)
const {chromium}=require('playwright'),[,,D,T]=process.argv,fs=require('fs');fs.mkdirSync(D,{recursive:true});
(async()=>{const b=await chromium.launch(),N=Math.round(T*30);await Promise.all([0,1,2].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/oxir.html');await p.evaluate(()=>Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode())]));
for(let i=w;i<N;i+=3){await p.evaluate(t=>qoy(t),(i+1)/30);await p.screenshot({path:`${D}/${String(i).padStart(5,'0')}.png`})}}));await b.close()})()
