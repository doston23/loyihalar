#!/bin/bash
# ./musiqa.sh musiqa.mp3 : drop 4-sahnaga (6.53 s) tushadi, diktor gapirganda musiqa pasayadi
ffmpeg -v error -y -ss 1.78 -t 13.62 -i "$1" -i assets/ovoz.wav -filter_complex "[0:a]aresample=48000,volume=-6dB,afade=t=out:st=13.1:d=0.5[m];[1:a]aresample=48000,apad,atrim=0:13.62[v];[m][v]sidechaincompress=threshold=0.03:ratio=2.2:attack=15:release=220:knee=4[o]" -map "[o]" -ar 48000 assets/musiqa.wav
