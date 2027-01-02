import json,urllib.request,urllib.parse,time
UA={"User-Agent":"AlloradilloVideo/1.0 (https://www.alloradillo.com; redazione@alloradillo.com)"}
Q=["Peruggia Mona Lisa","Joconde vol 1911","Mona Lisa 1911 Louvre","Mona Lisa 1913 Florence","Joconde 1914","Mona Lisa Kennedy 1963","Mona Lisa pipe Sapeck","Pissarro toits rouges","Pissarro Côte des Boeufs","Salon Carré Louvre","Béroud Louvre","Mona Lisa C2RMF","Petit Parisien Joconde","Louvre 1911","Guillaume Apollinaire 1911","Théophile Gautier Nadar","Pablo Picasso 1911","Franz Kafka 1910","Mona Lisa Washington 1963","Van Gogh Sunflowers National Gallery"]
out={}
t0=time.time()
while Q and time.time()-t0<3000:
    q=Q.pop(0)
    u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(format="json",action="query",generator="search",gsrsearch=q,gsrnamespace=6,gsrlimit=20,prop="imageinfo",iiprop="url|size|extmetadata",iiextmetadatafilter="LicenseShortName|DateTimeOriginal|Artist"))
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40))
        if "error" in d or "query" not in d: raise Exception(str(d)[:80])
        out[q]=[(i["width"],i["height"],i["size"]//1000,i.get("extmetadata",{}).get("LicenseShortName",{}).get("value"),p["title"],i["url"]) for p in sorted(d["query"]["pages"].values(),key=lambda p:p["index"]) for i in p["imageinfo"]]
        json.dump(out,open("trovate.json","w"),ensure_ascii=False,indent=0);print("ok",q,flush=True)
    except Exception as e: Q.append(q);print(q,str(e)[:60],flush=True)
    time.sleep(15)
