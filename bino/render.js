// node render.js <sahna.html> <papka> <qism> <qismlar>
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const[,,h,o,p,n]=process.argv,N=450;const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']}),g=await b.newPage();g.setDefaultTimeout(0);g.on('pageerror',e=>console.log(String(e)));await g.goto('file://'+h+'?w=1080');await g.evaluate(()=>ready);
for(let i=+p;i<N;i+=+n){const f=`${o}/${String(i).padStart(3,'0')}.jpg`;fs.writeFileSync(f,Buffer.from(await g.evaluate(t=>frame(t,6),i/30),'base64'))}await b.close()})()
