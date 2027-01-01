cd /home/claude/lavoro; for i in 1 2 3 4; do rm -rf v$i; git clone -q --depth 1 -b voci-yt_lungo_obelisco_$i https://github.com/Alloradilloreel-prog/alloradillo-video-guide v$i 2>/dev/null; [ -f v$i/controllo.json ] && python3 - <<E
import json;c=json.load(open('v$i/controllo.json'))
for k,v in c.items(): print(k,{a:(b if len(str(b))<300 else str(b)[:300]) for a,b in v.items() if a not in('parole',)})
E
done; true
