"""Cerca su Wikimedia Commons registrazioni con licenza libera per uso commerciale (pubblico dominio, CC0, CC BY;
esclusi NC, ND e SA) e scarica le migliori. Uso: python scripts/cerca_musica.py "Humoresque Dvořák" out/"""
import json, os, re, sys, urllib.parse, urllib.request
q, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
UA = {"User-Agent": "alloradillo-video-guide/1.0 (collezioneam.art@gmail.com)"}
def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
p = {"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrlimit": 40,
     "gsrsearch": f"{q} filemime:audio", "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata"}
r = get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p))
ris = []
for pg in r.get("query", {}).get("pages", {}).values():
    ii = pg["imageinfo"][0]; md = ii.get("extmetadata", {})
    lic = md.get("LicenseShortName", {}).get("value", "")
    ok = bool(re.search(r"public domain|pd|cc0|cc by(?!-nc|-nd|-sa)|cc-by-[0-9]", lic, re.I)) and not re.search(r"nc|nd|sa", lic.lower().replace("public domain", ""))
    artista = re.sub("<[^>]+>", "", md.get("Artist", {}).get("value", ""))[:120]
    ris.append({"titolo": pg["title"], "licenza": lic, "ok": ok, "autore": artista, "url": ii["url"],
                "pagina": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(pg["title"].replace(" ", "_")),
                "byte": ii.get("size"), "durata": md.get("Duration", {}).get("value")})
json.dump(ris, open(os.path.join(out, "risultati.json"), "w"), ensure_ascii=False, indent=1)
for x in ris: print(("OK " if x["ok"] else "-- ") + x["titolo"], "|", x["licenza"], "|", x["autore"][:60])
for i, x in enumerate([x for x in ris if x["ok"]][:4]):
    ext = os.path.splitext(x["url"])[1]
    req = urllib.request.Request(x["url"], headers=UA)
    open(os.path.join(out, f"brano_{i}{ext}"), "wb").write(urllib.request.urlopen(req, timeout=120).read())
