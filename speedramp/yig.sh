cd "$1"
python3 code/post2.py f2 tu o2 720 && ffmpeg -v error -y -framerate 30 -i o2/%03d.png -i snd2.wav -vf format=yuv420p -af alimiter=limit=0.89:level=0 -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 192k -movflags +faststart spark_speedramp_toliq.mp4
ffprobe -v error -show_entries format=duration,size -of csv spark_speedramp_toliq.mp4
