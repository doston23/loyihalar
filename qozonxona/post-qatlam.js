// node post-qatlam.js <html> <qatlamlar papkasi> <qatlam,qatlam...> <natija papkasi> [kadr,kadr...]
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const[,,h,d,ly,o,only]=process.argv,b=await chromium.launch(),g=await b.newPage();g.setDefaultTimeout(0);g.on('pageerror',e=>console.log(String(e)));
await g.goto('file://'+__dirname+'/'+h);await g.evaluate(m=>init(m),ly.split(',').map(n=>'data:image/png;base64,'+fs.readFileSync(`${d}/${n}.png`,'base64')));
for(const i of only?only.split(',').map(Number):[...Array(96).keys()])fs.writeFileSync(`${o}/${String(i).padStart(3,'0')}.jpg`,Buffer.from(await g.evaluate(t=>frame(t),i/24),'base64'));await b.close()})()
