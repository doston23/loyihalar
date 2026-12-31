// node post-yigilish.js <kadrlar> <faqat chizma kadrlari> <natija> <w/n | kadr,kadr...>   (24 kadr/s, 804 kadr)
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const[,,a,b,o,q]=process.argv,N=804,br=await chromium.launch(),g=await br.newPage();g.setDefaultTimeout(0);g.on('pageerror',e=>console.log(String(e)));
const u=f=>`data:image/png;base64,`+fs.readFileSync(f,'base64'),p=i=>String(i).padStart(4,'0');await g.goto('file://'+__dirname+'/post-yigilish.html');await g.evaluate(l=>init(l),u(__dirname+'/logo.png'));
let L;if(q.includes('/')){const[w,n]=q.split('/').map(Number);L=[...Array(N).keys()].slice(Math.floor(N*w/n),Math.floor(N*(w+1)/n))}else L=q.split(',').map(Number);
for(const i of L){const k=Math.min(i,731),A=`${a}/${p(k)}.png`,B=`${b}/${p(k)}.png`;fs.writeFileSync(`${o}/${p(i)}.jpg`,Buffer.from(await g.evaluate(([t,A,B])=>frame(t,A,B),[i/24,u(A),k>=698&&fs.existsSync(B)?u(B):null]),'base64'))}await br.close()})()
