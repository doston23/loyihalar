#!/bin/bash
# Manba videodan parchalar: ./tayyorla.sh video.mp4
set -e; V=$1; A=assets; S=/root/.claude/skills/media-use/audio/assets/sfx
enc="-an -r 30 -c:v libx264 -crf 14 -preset slow -g 15 -pix_fmt yuv420p -y"
up="unsharp=5:5:0.7:5:5:0"
c(){ ffmpeg -v error -ss $1 -t $2 -i "$V" -vf "crop=$3,scale=$4:flags=lanczos,$up" $enc $A/$5.mp4; }
# eski ekran yozuvi: c 9.6 4 408:486:436:106 1080:1286 haydash
# sekinlashtirilgan zarba: o'yin xabari chiqqunicha
ffmpeg -v error -ss 33.78 -t 0.62 -i "$V" -vf "crop=408:486:476:106,setpts=2.6*PTS,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,scale=1080:1286:flags=lanczos,$up" $enc $A/politsiya.mp4

# eski ekran yozuvi: c 8 8 1116:486:82:106 1116:486 shahar
# eski ekran yozuvi: c 5 8.7 408:486:436:106 1080:1286 uzun
a(){ ffmpeg -v error -y -ss $1 -t $2 -i "$V" -vn -af "$3" -ar 48000 $A/$4.wav; }
a 9.6 3 "afade=t=out:st=2.6:d=0.4" s_haydash
a 33.72 2.4 "afade=t=out:st=2:d=0.4" s_politsiya
a 18.5 7 "afade=t=in:d=0.4" s_past
a 5 8.7 "afade=t=in:d=0.3,afade=t=out:st=7:d=1.2" s_uzun
for f in whoosh whoosh-short whoosh-cinematic impact-bass-1 pop typing click-soft notification riser; do cp $S/$f.mp3 $A/; done
