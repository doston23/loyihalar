#!/bin/bash
# bash kollaj2.sh <ish papkasi> <chiqish.mp4>: och fonli 2x2 reels + o'rtada plashka
set -e; cd "$(dirname "$0")"; W=$1; mkdir -p $W; export NODE_PATH=$(npm root -g)
DY=(-120 -70 60 60); i=0
for v in klinika kiyim oquv taom; do
  if [ ! -f $W/$v.ok ]; then (node render.js $v $W kadr 0; DY=${DY[$i]} node render.js $v $W/$v.mp4 0 1 60; touch $W/$v.ok) & fi; i=$((i+1)); done; wait
node -e "
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),g=await b.newPage({viewport:{width:1080,height:1920}});await g.goto('file://$PWD/plashka.html');await g.evaluate(()=>document.fonts.load('800 20px Mo'));
for(const c of['bg','m','pl']){await g.evaluate(c=>document.body.className=c,c);await g.screenshot({path:'$W/'+c+'.png',omitBackground:c=='pl'})}await b.close()})()"
python3 ovoz.py $W/${SFX:-taom}.json $W/s.wav  # faqat bitta videoning SFX'i
z='scale=432:768:flags=lanczos,format=gbrp'
ffmpeg -v error -y -loop 1 -framerate 60 -i $W/bg.png -i $W/klinika.mp4 -i $W/kiyim.mp4 -i $W/oquv.mp4 -i $W/taom.mp4 -loop 1 -framerate 60 -i $W/m.png -loop 1 -framerate 60 -i $W/pl.png -i $W/s.wav -filter_complex "
[1:v]$z[a];[2:v]$z[b];[3:v]$z[c];[4:v]$z[d];[0:v]format=gbrp,split[g][z];[z][a]overlay=93:179:format=gbrp[z1];[z1][b]overlay=553:179:format=gbrp[z2];[z2][c]overlay=93:985:format=gbrp[z3];[z3][d]overlay=553:985:format=gbrp[z4];
[5:v]format=gray[m];[z4][m]alphamerge[f];[g][f]overlay=format=gbrp[h];[h][6:v]overlay=format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" -map '[v]' -map 7:a -af "volume=-3dB,aresample=192000,alimiter=limit=0.75:level=false,aresample=48000" -t 10 -r 60 -c:v libx264 -crf 15 -preset fast -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart $2; echo tayyor
