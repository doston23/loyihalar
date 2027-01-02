cd "$1"
python3 code/sp.py $1 $(seq -s, 0 2 96) 720 1280 28 fin > lf0 2>&1 &
python3 code/sp.py $1 $(seq -s, 1 2 96) 720 1280 28 fin > lf1 2>&1 &
wait
ls fin | wc -l; grep -h Error lf0 lf1
python3 code/post.py fin finp && ffmpeg -v error -y -framerate 30 -i finp/%03d.png -i snd.wav -vf format=yuv420p -af "volume=-2dB,alimiter=limit=0.89:level=0,afade=t=out:st=3.08:d=0.15" -c:v libx264 -crf 16 -preset slow -c:a aac -b:a 192k -shortest -movflags +faststart spark_speedramp_sinov.mp4
ffprobe -v error -show_entries format=duration,size -of csv spark_speedramp_sinov.mp4
