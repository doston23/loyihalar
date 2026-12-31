#!/bin/bash
# To'liq video: bash yig.sh PYTHON [MASSHTAB%] [SAMPLES]   (100 = 1080x1920)
set -e; cd "$(dirname "$0")"; PY=$1; PCT=${2:-50}; SPP=${3:-10}; D=$PWD/kadrlar/$PCT
$PY sahna.py $D 0 899 1 $PCT $SPP > kadrlar/a.log 2>&1 & A=$!
$PY sahna.py $D 900 1499 1 $PCT $SPP > kadrlar/b.log 2>&1 & B=$!
wait $A; wait $B
$PY ovoz.py $D/voqealar.json kadrlar/ovoz.wav
ffmpeg -v error -y -framerate 30 -i $D/%05d.png -i kadrlar/ovoz.wav -vf "scale=1080:1920:flags=lanczos" -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart kotyol_$PCT.mp4
echo TAYYOR
