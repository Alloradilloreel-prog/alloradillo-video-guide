import json,urllib.request,urllib.parse,sys,time
UA={"User-Agent":"AlloradilloVideo/1.0 (https://www.alloradillo.com; redazione@alloradillo.com)"}
def api(**k):
    u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(dict(format="json",**k))
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40))
        except Exception as e: err=e; time.sleep(5)
    print("KO",err)
for q in sys.argv[1:]:
    d=api(action="query",generator="search",gsrsearch=q,gsrnamespace=6,gsrlimit=12,prop="imageinfo",iiprop="url|size|extmetadata",iiextmetadatafilter="LicenseShortName|DateTimeOriginal")
    print("##",q)
    for p in sorted((d or {}).get("query",{}).get("pages",{}).values(),key=lambda p:p["index"]):
        i=p["imageinfo"][0];m=i.get("extmetadata",{})
        print(i["width"],i["height"],i["size"]//1000,"k",m.get("LicenseShortName",{}).get("value"),p["title"])
    time.sleep(4)
