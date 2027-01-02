cd /home/claude/gio; rm -f fatto.txt; python3 rendi.py video seg0.mkv 0 6321 > r0.log 2>&1 & 
cd /home/claude/gio; python3 rendi.py video seg1.mkv 6321 12643 > r1.log 2>&1 & wait; echo ok > /home/claude/gio/fatto.txt
bash /home/claude/gio/tutto.sh
