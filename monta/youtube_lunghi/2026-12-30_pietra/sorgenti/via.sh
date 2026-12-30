cd /home/claude/lavoro; rm -f fatto.txt
python3 rendi.py 0 2 > r0.log 2>&1 & python3 rendi.py 1 2 > r1.log 2>&1 & wait
bash tutto.sh > tutto.log 2>&1
