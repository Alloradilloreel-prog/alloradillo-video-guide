#!/usr/bin/env python3
"""Regia della diffusione – raccolta dei CANDIDATI della settimana (gira il sabato su GitHub, gratis: repo pubblico).

Non sceglie e non pubblica: prepara per la regia del sabato pomeriggio (Claude + squadra esperti) un file
regia/candidati.json sul ramo uscite con:
  - articoli usciti negli ultimi 8 giorni su alloradillo.com (titolo, link, categorie, immagine in evidenza);
  - articoli «sempreverdi» sui temi dei gruppi (Praga, Repubblica Ceca, Brno, parole...), con immagine;
  - articoli usciti negli ANNI PASSATI nella settimana che sta per cominciare (ricorrenze che tornano ogni anno);
  - video pronti sul ramo uscite (pubblicati/ e bozze/) con l'indirizzo pubblico per la pubblicazione.
Uso: python scripts/regia_candidati.py CARTELLA_RAMO_USCITE FILE_USCITA
"""
import datetime, html, json, pathlib, re, sys, urllib.parse, urllib.request

SITO = "https://www.alloradillo.com/wp-json/wp/v2"
RAW = "https://raw.githubusercontent.com/Alloradilloreel-prog/alloradillo-video-guide/uscite/"
TEMI = ["Praga", "Repubblica Ceca", "Boemia", "Brno", "cechi", "Mucha", "Kafka", "Čapek", "Hrabal", "Dvořák",
        "parola", "etimologia", "museo", "viaggio"]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Alloradillo-regia/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())


def pulito(t):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", t or ""))).strip()


def articoli(parametri):
    q = {"per_page": 30, "_embed": "wp:featuredmedia", "orderby": "date", **parametri,
         "_fields": "id,link,title,date,categories,tags,excerpt,featured_media,_links,_embedded"}
    out = []
    for a in get(f"{SITO}/posts?" + urllib.parse.urlencode(q)):
        img = ""
        try:
            m = a["_embedded"]["wp:featuredmedia"][0]
            img = m.get("source_url", "")
        except (KeyError, IndexError, TypeError):
            pass
        out.append({"id": a["id"], "titolo": pulito(a["title"]["rendered"]), "link": a["link"], "data": a["date"][:10],
                    "categorie": a.get("categories", []), "estratto": pulito(a["excerpt"]["rendered"])[:300],
                    "immagine": img})
    return out


def main():
    ramo, uscita = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    oggi = datetime.date.today()
    dati = {"creato": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes"), "errori": []}
    try:
        cat = get(f"{SITO}/categories?per_page=100&_fields=id,name,count")
        dati["categorie"] = {c["id"]: pulito(c["name"]) for c in cat}
    except Exception as e:
        dati["errori"].append(f"categorie: {e}")
    try:
        dati["nuovi"] = articoli({"after": (oggi - datetime.timedelta(days=8)).isoformat() + "T00:00:00"})
    except Exception as e:
        dati["nuovi"] = []; dati["errori"].append(f"nuovi: {e}")
    visti, sempre = set(), []
    for t in TEMI:
        try:
            for a in articoli({"search": t, "per_page": 15}):
                if a["id"] not in visti and a["immagine"]:
                    visti.add(a["id"]); a["tema"] = t; sempre.append(a)
        except Exception as e:
            dati["errori"].append(f"tema {t}: {e}")
    dati["sempreverdi"] = sempre
    # RICORRENZE (Andrea 10/12/2026): articoli usciti NEGLI ANNI PASSATI nella stessa settimana che sta per
    # cominciare (es. il giorno più lungo dell'anno, anniversari, feste): ogni anno tornano da soli in regia.
    anni, inizio = [], oggi + datetime.timedelta(days=1)
    for k in range(1, 8):
        try:
            a0 = inizio.replace(year=inizio.year - k) - datetime.timedelta(days=1)
        except ValueError:
            continue
        a1 = a0 + datetime.timedelta(days=9)
        try:
            for a in articoli({"after": a0.isoformat() + "T00:00:00", "before": a1.isoformat() + "T23:59:59", "per_page": 50}):
                a["anni_fa"] = k; anni.append(a)
        except Exception as e:
            dati["errori"].append(f"anni passati {k}: {e}")
    dati["stessa_settimana_anni_passati"] = anni
    video = []
    for p in sorted(list(ramo.glob("pubblicati/*.mp4")) + list(ramo.glob("bozze/*/*.mp4"))):
        rel = p.relative_to(ramo).as_posix()
        video.append({"file": rel, "url": RAW + urllib.parse.quote(rel), "mb": round(p.stat().st_size / 1e6, 1),
                      "stato": "pubblicato" if rel.startswith("pubblicati/") else "bozza (serve OK di Andrea)"})
    dati["video"] = video
    uscita.parent.mkdir(parents=True, exist_ok=True)
    json.dump(dati, open(uscita, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"anni passati {len(anni)}, nuovi {len(dati['nuovi'])}, sempreverdi {len(sempre)}, video {len(video)}, errori {len(dati['errori'])}")


if __name__ == "__main__":
    main()
