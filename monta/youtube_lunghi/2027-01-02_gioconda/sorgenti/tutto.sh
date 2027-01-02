cd /home/claude/gio; rm -f finito.txt
printf "file seg0.mkv\nfile seg1.mkv\n" > l.txt
C="-c:v libx264 -preset medium -b:v 1230k -maxrate 6000k -bufsize 12000k -aq-mode 3 -tune animation -g 125 -pix_fmt yuv420p -r 25 -colorspace bt709 -color_primaries bt709 -color_trc bt709"
ffmpeg -v error -y -f concat -i l.txt $C -pass 1 -an -f null /dev/null && ffmpeg -v error -y -f concat -i l.txt -i audio.wav $C -pass 2 -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart -dn -map_metadata -1 gioconda.mp4; echo FATTO > finito.txt
