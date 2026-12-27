// node render.js <v> <chiqish.mp4> <qism> <qismlar> [fps]   |   node render.js <v> <papka> kadr <t1,t2,...>
const {chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs'),http=require('http'),path=require('path');
(async()=>{const[,,v,out,p,n,fp]=process.argv,FPS=+(fp||60);
const mt={'.html':'text/html','.js':'text/javascript','.png':'image/png','.svg':'image/svg+xml','.json':'application/json','.woff2':'font/woff2'};
const s=http.createServer((q,r)=>{const f=path.join(__dirname,path.normalize(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{r.writeHead(e?404:200,{'content-type':mt[path.extname(f)]||'text/plain'});r.end(d)})}).listen(0,'127.0.0.1');await new Promise(r=>s.on('listening',r));
const b=await chromium.launch(),g=await b.newPage({viewport:{width:1080,height:1920}});g.on('pageerror',e=>console.error(String(e)));
await g.goto(`http://127.0.0.1:${s.address().port}/sahna.html?v=${v}&dy=${process.env.DY||0}`);await g.evaluate(()=>ready);
const shot=async(t,q)=>{await g.evaluate(t=>seek(t),t);return g.screenshot({type:'jpeg',quality:q})};
if(p=='kadr'){fs.mkdirSync(out,{recursive:true});fs.writeFileSync(`${out}/${v}.json`,JSON.stringify(await g.evaluate(()=>SFX)));for(const t of n.split(','))fs.writeFileSync(`${out}/${v}_${(+t).toFixed(2).padStart(5,'0')}.jpg`,await shot(+t,80))}
else{const F=FPS*10,ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',''+FPS,'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,lutyuv=u=val+1:v=val+1','-c:v','libx264','-crf','16','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out]);ff.stderr.pipe(process.stderr);
for(let i=Math.floor(F*p/n);i<Math.floor(F*(+p+1)/n);i++){const d=await shot(i/FPS,95);if(!ff.stdin.write(d))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r))}
await b.close();s.close()})()
