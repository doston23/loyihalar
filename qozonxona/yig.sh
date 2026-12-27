#!/bin/sh
# Yakuniy yig'ish: sh yig.sh <kadrlar papkasi (0000.jpg...)> <ovoz.wav> <natija.mp4>
ffmpeg -v error -y -framerate 24 -i "$1/%04d.jpg" -i "$2" -af "${VOL:-anull}" -c:v libx264 -crf 19 -maxrate 14M -bufsize 28M -preset medium -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart "$3"
