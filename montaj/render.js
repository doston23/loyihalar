// node render.js <v:0|1> <chiqish.mp4> <qism> <qismlar>
const {chromium}=require('playwright'),{spawn}=require('child_process'),path=require('path');
(async()=>{const[v,out,p,n]=[process.argv[2],process.argv[3],+process.argv[4],+process.argv[5]];const B=8,I=2.5,T=I+B+15.6,F=Math.round(T*60);
const b=await chromium.launch(),pg=await b.newPage();pg.on('pageerror',e=>console.error(String(e)));await pg.goto('file://'+path.resolve('tez-montaj.html')+'?x=1&v='+v);await pg.evaluate(()=>ready);
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','60','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',out]);ff.stderr.pipe(process.stderr);
for(let i=Math.floor(F*p/n);i<Math.floor(F*(p+1)/n);i++){const d=await pg.evaluate(t=>{draw(t-2.5,t);return document.getElementById('c').toDataURL('image/jpeg',.94).slice(23)},i/60);if(!ff.stdin.write(Buffer.from(d,'base64')))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close()})()
