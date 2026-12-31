# yigish.sh N|. chiq.mp4
cd /tmp/claude-0/s/154332433481/scratchpad/sp; rm -f o/p*.mp4
for a in 0 360 720 1080; do python3 yig.py $1 v $a $((a+360)) & done; wait
for f in o/p*.mp4; do echo "file '$PWD/$f'"; done > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -i mix.wav -c:v copy -af loudnorm=I=-15:TP=-1.2:LRA=9 -ar 48000 -c:a aac -b:a 192k -movflags +faststart $2
ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets:format=duration,size -of csv $2
ffmpeg -v error -y -i $2 -vf "fps=1/2.5,scale=190:-1,tile=8x3" -frames:v 1 e.jpg
