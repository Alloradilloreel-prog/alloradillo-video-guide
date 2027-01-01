cd /home/claude/lavoro
printf "file seg0.mkv\nfile seg1.mkv\n" > l.txt
C="-c:v libx264 -preset medium -b:v 1040k -maxrate 5000k -bufsize 10000k -aq-mode 3 -tune animation -g 125 -pix_fmt yuv420p -r 25 -colorspace bt709 -color_primaries bt709 -color_trc bt709"
ffmpeg -v error -y -f concat -i l.txt $C -pass 1 -an -f null /dev/null && ffmpeg -v error -y -f concat -i l.txt -i audio.wav $C -pass 2 -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart obelisco.mp4; echo FATTO > fatto.txt
