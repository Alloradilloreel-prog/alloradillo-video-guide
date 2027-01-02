"""python3 rendi.py foto USCITA t1 t2 ... | python3 rendi.py video USCITA.mkv DA A (fotogrammi)"""
import sys,asyncio,subprocess,json,http.server,threading,functools,os
from playwright.sync_api import sync_playwright
W='/home/claude/gio/web'
H=functools.partial(type('Q',(http.server.SimpleHTTPRequestHandler,),{'log_message':lambda *a:None}),directory=W)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--font-render-hinting=none','--disable-lcd-text']);pg=b.new_page(viewport=dict(width=1920,height=1080))
    err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('console',lambda m:err.append(m.text) if m.type=='error' else None)
    pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html');pg.wait_for_function('window.PRONTO',timeout=60000) if not err else None
    if err: print('ERRORI',err[:30])
    if sys.argv[1]=='margini': print('\n'.join(pg.evaluate('margini()')))
    elif sys.argv[1]=='foto':
        open('/home/claude/gio/suoni.json','w').write(pg.evaluate('JSON.stringify({s:SUONI,scene:SCENE.map(s=>[s.t0,s.t1])})'))
        for t in map(float,sys.argv[3:]): pg.evaluate(f'vai({t})');pg.screenshot(path=f'{sys.argv[2]}/f_{t:06.2f}.jpg',type='jpeg',quality=85)
    else:
        a,z=int(sys.argv[3]),int(sys.argv[4])
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','25','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',sys.argv[2]],stdin=subprocess.PIPE)
        for f in range(a,z):
            pg.evaluate(f'vai({f/25})');ff.stdin.write(pg.screenshot(type='jpeg',quality=95))
            if f%250==0: print(f,flush=True)
        ff.stdin.close();ff.wait()
    if err: print('ERRORI',err[:30])
    b.close()
