// node post-yol.js <kadrlar papkasi> <natija papkasi> [kadr,kadr...]
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const[,,d,o,only]=process.argv,b=await chromium.launch(),g=await b.newPage();g.setDefaultTimeout(0);g.on('pageerror',e=>console.log(String(e)));
const u=n=>'data:image/png;base64,'+fs.readFileSync(`${d}/${n}.png`,'base64'),k=i=>String(i).padStart(3,'0');await g.goto('file://'+__dirname+'/post-yol.html');await g.evaluate(m=>init(m),u('mashina'));
for(const i of only?only.split(',').map(Number):[...Array(96).keys()])fs.writeFileSync(`${o}/${k(i)}.jpg`,Buffer.from(await g.evaluate(([t,s])=>frame(t,s),[i/24,u(k(i))]),'base64'));await b.close()})()
