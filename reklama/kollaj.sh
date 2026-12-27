#!/bin/bash
# bash kollaj.sh <4 ta mp4 papkasi> <sfx json papkasi> <chiqish.mp4>: 2x2 reels
set -e; cd "$(dirname "$0")"; W=$(mktemp -d); export NODE_PATH=$(npm root -g)
cat > $W/a.html <<'H'
<meta charset=utf-8><style>@font-face{font-family:Ar;src:url(data:font/woff2;base64,);font-weight:100 900;font-stretch:62% 125%}
*{margin:0}body{width:1080px;height:1920px;font-family:Ar}.k{position:absolute;width:484px;height:860px;border-radius:40px}
.bg{background:radial-gradient(circle at 50% 45%,#3a3a3a,#141414)}.bg .k{box-shadow:0 24px 50px rgba(0,0,0,.55);background:#fcfcfc}
.m{background:#000}.m .k{background:#fff}
.p{position:absolute;height:54px;line-height:54px;width:300px;border-radius:30px;text-align:center;font-size:27px;font-weight:800;font-stretch:112%;color:#1c1c1c;background:linear-gradient(#fff,#dedede);box-shadow:0 8px 20px rgba(0,0,0,.35)}</style><body>
H
python3 - $W/a.html <<'P'
import sys,base64;p=sys.argv[1];s=open(p).read();s=s.replace('base64,)','base64,'+base64.b64encode(open('lib/archivo-n.woff2','rb').read()).decode()+')');open(p,'w').write(s)
P
node -e "
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),g=await b.newPage({viewport:{width:1080,height:1920}});await g.goto('file://$W/a.html');
const P=[[44,86],[552,86],[44,990],[552,990]],N=['Klinika','Kiyim do‘koni','O‘quv markazi','Milliy taomlar'];
const go=async(c,h,f,t)=>{await g.evaluate(([c,h])=>{document.body.className=c;document.body.innerHTML=h},[c,h]);await g.evaluate(()=>document.fonts.ready);await g.screenshot({path:'$W/'+f,omitBackground:!!t})};
const K=P.map(([x,y])=>'<div class=k style=left:'+x+'px;top:'+y+'px></div>').join('');
await go('bg',K,'bg.png');await go('m',K,'m.png');
await go('',P.map(([x,y],i)=>'<div class=p style=left:'+(x+92)+'px;top:'+(y-27)+'px>'+N[i]+'</div>').join(''),'p.png',1);await b.close()})()"
# SFX: faqat asosiy zarbalar, chap/o'ng joylashuvi bilan
python3 - $2 $W/s.json <<'P'
import json,sys
o=[]
for v,p in(('klinika',-.7),('kiyim',.7),('oquv',-.7),('taom',.7)):
    for c in json.load(open(f'{sys.argv[1]}/{v}.json')):
        if c['n'] in('tick','key','bub','clock'):continue
        o.append({**c,'g':c['g']*(.45 if c['n'] in('whoosh','swish','air') else .7),'p':p})
json.dump(o,open(sys.argv[2],'w'))
P
python3 ovoz.py $W/s.json $W/s.wav
F=$1; ffmpeg -v error -y -loop 1 -framerate 60 -i $W/bg.png -i $F/1-*.mp4 -i $F/2-*.mp4 -i $F/3-*.mp4 -i $F/4-*.mp4 -loop 1 -framerate 60 -i $W/m.png -loop 1 -framerate 60 -i $W/p.png -i $W/s.wav -filter_complex "
[1:v]scale=484:860:flags=lanczos,format=gbrp[a];[2:v]scale=484:860:flags=lanczos,format=gbrp[b];[3:v]scale=484:860:flags=lanczos,format=gbrp[c];[4:v]scale=484:860:flags=lanczos,format=gbrp[d];
[0:v]format=gbrp,split[g][z];[z][a]overlay=44:86:format=gbrp[z1];[z1][b]overlay=552:86:format=gbrp[z2];[z2][c]overlay=44:990:format=gbrp[z3];[z3][d]overlay=552:990:format=gbrp[z4];
[5:v]format=gray[m];[z4][m]alphamerge[f];[g][f]overlay=format=gbrp[h];[h][6:v]overlay=format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" -map '[v]' -map 7:a -af "volume=-3dB,aresample=192000,alimiter=limit=0.75:level=false,aresample=48000" -t 10 -r 60 -c:v libx264 -crf 16 -preset fast -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart $3; rm -r $W
