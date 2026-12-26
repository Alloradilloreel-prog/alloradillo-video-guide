cd /home/claude/lavoro
# seg0=fotogrammi 0-6514, seg1=6515-, toppa=8700-9524
F="[0:v]setpts=PTS-STARTPTS[a];[1:v]trim=start_frame=0:end_frame=2185,setpts=PTS-STARTPTS[b];[2:v]setpts=PTS-STARTPTS[c];[1:v]trim=start_frame=3010,setpts=PTS-STARTPTS[d];[a][b][c][d]concat=n=4:v=1[v]"
C="-r 25 -c:v libx264 -preset slow -b:v 1230k -maxrate 5000k -bufsize 10000k -aq-mode 3 -g 125 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"
I="-i seg0.mkv -i seg1.mkv -i toppa.mkv"
ffmpeg -v error -y $I -filter_complex "$F" -map "[v]" $C -pass 1 -an -f null /dev/null && ffmpeg -v error -y $I -i audio.wav -filter_complex "$F" -map "[v]" -map 3:a $C -pass 2 -c:a aac -b:a 160k -ar 48000 -movflags +faststart vermeer.mp4; echo FATTO > fatto.txt
