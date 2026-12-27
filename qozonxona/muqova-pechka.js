// node muqova-pechka.js <kadr.png> <natija.jpg>
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),g=await b.newPage({viewport:{width:1080,height:1920}});await g.goto('file://'+__dirname+'/muqova-pechka.html');
await g.evaluate(async s=>{f.src=s;await f.decode();await document.fonts.ready},'data:image/png;base64,'+fs.readFileSync(process.argv[2],'base64'));await g.screenshot({path:process.argv[3],type:'jpeg',quality:94});await b.close()})()
