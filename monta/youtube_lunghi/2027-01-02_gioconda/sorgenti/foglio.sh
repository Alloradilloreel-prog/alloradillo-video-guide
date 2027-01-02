# foglio.sh DA A : fogli con fotogramma a meta' e a fine scena, per le scene DA..A
cd /home/claude/gio; python3 rendi.py foto f 0 >/dev/null; rm -f f/*.jpg
T=$(python3 - $1 $2 <<'P'
import json,sys
d=json.load(open('suoni.json'))['scene'][int(sys.argv[1]):int(sys.argv[2])]
print(' '.join(f'{a+(b-a)*.5:.2f} {b-.08:.2f}' for a,b in d))
P
)
python3 rendi.py foto f $T; montage -label '%t' f/*.jpg -tile 6x -resize 420x -geometry +3+3 -pointsize 16 foglio.jpg
