# yig.sh S_papka Q_papka chiqish crf
F=$(ls /root/.claude/uploads/*/6c1f875d*)
ffmpeg -v error -y -framerate 24 -i $1/S%04d.jpg -framerate 24 -i $2/Q%04d.jpg -i $F -filter_complex "[0]scale=720:1280:flags=lanczos,setsar=1,format=yuv420p[a];[1]scale=720:1280:flags=lanczos,setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1[v]" -map "[v]" -map 2:a -c:v libx264 -crf $4 -preset medium -pix_fmt yuv420p -af "afade=t=out:st=15.0:d=0.33" -t 15.333 -c:a aac -b:a 192k -movflags +faststart $3
