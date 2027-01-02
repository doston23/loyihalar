cd "$1"   # $2: referens video (musiqasi undan olinadi, 179-kadrdan)
python3 code/post2.py f3 tu o3 720 && ffmpeg -v error -y -framerate 30 -i o3/%03d.png -ss 5.9667 -i "$2" -map 0:v -map 1:a -vf format=yuv420p -af "afade=t=in:d=0.03,apad" -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 192k -shortest -movflags +faststart spark_speedramp_musiqali.mp4
ffprobe -v error -show_entries stream=codec_type,duration -of csv spark_speedramp_musiqali.mp4
