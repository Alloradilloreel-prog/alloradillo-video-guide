import sys,base64,time,os,json
from playwright.sync_api import sync_playwright
import threading,http.server,functools
modo=sys.argv[1];W=int(os.environ.get('W',1080));PAG=os.environ.get('PAG','scena');DIR='/tmp/cv/f_'+PAG;porta=int(os.environ.get('PORTA',8123))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
SAL=[tuple(map(int,x.split('-'))) for x in os.environ.get('SALTA','').split(',') if x]
s=http.server.ThreadingHTTPServer(('127.0.0.1',porta),functools.partial(Q,directory='/tmp/cv'));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page();g.on('console',lambda m:print('LOG',m.text[:300]) if 'ReadPixels' not in m.text else None);g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    g.goto(f'http://127.0.0.1:{porta}/{PAG}.html?w={W}');g.wait_for_function('window.pronto===true',timeout=60000)
    O=g.evaluate('window.O');json.dump(O,open('/tmp/cv/O_'+PAG+'.json','w'))
    if modo=='s':
        for t in map(float,sys.argv[2:]):
            q=time.time();d=g.evaluate(f'scatta({t})');open(f'/tmp/cv/s_{PAG}_{t:05.2f}.jpg','wb').write(base64.b64decode(d[23:]));print(t,round(time.time()-q,2),'s')
    else:
        i0,passo=int(sys.argv[2]),int(sys.argv[3]);os.makedirs(DIR,exist_ok=True)
        for n in range(i0,int(O['fine']*30),passo):
            f=f'{DIR}/{n:05d}.jpg'
            if os.path.exists(f) or any(a<=n<b for a,b in SAL):continue
            open(f,'wb').write(base64.b64decode(g.evaluate(f'scatta({n/30})')[23:]))
    b.close()
print(O)
