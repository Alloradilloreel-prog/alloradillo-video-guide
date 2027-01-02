import urllib.request,sys,time,os
UA={"User-Agent":"AlloradilloVideo/1.0 (https://www.alloradillo.com; redazione@alloradillo.com)"}
L=[l.strip().split(None,1) for l in open('lista.txt') if l.strip()]
t0=time.time()
while L and time.time()-t0<3600:
    n,u=L.pop(0)
    if os.path.exists('img/'+n): continue
    try:
        b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=300).read();open('img/'+n,'wb').write(b);print('ok',n,len(b),flush=True)
    except Exception as e: L.append([n,u]);print(n,str(e)[:60],flush=True)
    time.sleep(20)
