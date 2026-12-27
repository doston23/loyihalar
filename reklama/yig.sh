#!/bin/bash
# bash yig.sh <v> <ish papkasi> <chiqish.mp4>: 60fps render + SFX
set -e; cd "$(dirname "$0")"; export NODE_PATH=$(npm root -g)
node render.js $1 $2 kadr 0; python3 ovoz.py $2/$1.json $2/$1.wav
node render.js $1 $2/$1_v.mp4 0 1 60
ffmpeg -v error -y -i $2/$1_v.mp4 -i $2/$1.wav -c:v copy -af "volume=-3dB,aresample=192000,alimiter=limit=0.75:level=false,aresample=48000" -c:a aac -b:a 256k -t 10 -movflags +faststart $3; echo tayyor $1
