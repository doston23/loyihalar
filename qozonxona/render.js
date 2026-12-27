// node render.js <kran.html> <papka> <soniya,soniya,... | all> [qism] [qismlar]
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const[,,h,o,s,p=0,n=1]=process.argv;const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']}),g=await b.newPage();g.setDefaultTimeout(0);g.on('pageerror',e=>console.log(String(e)));g.on('console',m=>m.type()=='error'&&console.log(m.text()));await g.goto('file://'+h);await g.evaluate(()=>ready);
const ts=s=='all'?[...Array(120).keys()].map(i=>i/30):s.split(',').map(Number);
for(let i=+p;i<ts.length;i+=+n)fs.writeFileSync(`${o}/${String(i).padStart(3,'0')}.jpg`,Buffer.from(await g.evaluate(t=>frame(t),ts[i]),'base64'));await b.close()})()
