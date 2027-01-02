import sys
from playwright.sync_api import sync_playwright
import functools,http.server,threading
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/gio/web');s=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=1920,height=1080));g.goto(f'http://127.0.0.1:{s.server_port}/cop.html');g.wait_for_timeout(1500)
    for c in sys.argv[1]: g.evaluate(f"document.querySelectorAll('.c').forEach(e=>e.classList.toggle('on',e.id=='{c}'))");g.wait_for_timeout(400);g.screenshot(path=f'cop_{c}.png')
