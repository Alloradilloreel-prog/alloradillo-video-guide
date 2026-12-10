"""Audio e piano di uno Short «Parole in viaggio» (e simili): firma vera «Ahoj, ciao!» + voce clonata + «Ahoj, ciao!» vero finale.
Uso: python scripts/monta_short.py spec.json cartella_voce firma.wav ahoj_finale.wav out_prefisso [musica.mp3]
Scrive out_prefisso.audio.wav (mix finale) e out_prefisso.piano.json (inizio/fine di ogni scena).
La musica (facoltativa) sta sotto la voce a spec["musica_lufs"] e si abbassa da sola quando si parla.
"""
import json, os, subprocess, sys, tempfile

spec_p, vdir, firma, ahoj, out = sys.argv[1:6]
musica = sys.argv[6] if len(sys.argv) > 6 else None
spec = json.load(open(spec_p, encoding="utf-8"))
dur = lambda f: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())
tempi = {t["riga"]: t for t in json.load(open(os.path.join(vdir, "tempi.json"), encoding="utf-8"))}
fine_voce = max(t["fine"] for t in tempi.values()) + 0.05
df, da = dur(firma), dur(ahoj)
P1, P3, CODA = 0.25, 0.55, 1.6
tmp = tempfile.mkdtemp()
voce = os.path.join(tmp, "voce.wav")
fc = ("[0]aresample=48000,aformat=channel_layouts=mono[a0];"
      f"[1]atrim=0:{fine_voce},aresample=48000,aformat=channel_layouts=mono,adelay={int(P1*1000)}[a1];"
      f"[2]aresample=48000,aformat=channel_layouts=mono,adelay={int(P3*1000)}[a2];"
      f"[a0][a1][a2]concat=n=3:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11,apad=pad_dur={CODA}[a]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", firma, "-i", os.path.join(vdir, "voce.flac"), "-i", ahoj,
                "-filter_complex", fc, "-map", "[a]", "-ar", "48000", voce], check=True)
totale = df + P1 + fine_voce + P3 + da + CODA
audio = out + ".audio.wav"
if musica:
    mi = float(spec.get("musica_inizio", 0))
    fc = (f"[1]aresample=48000,aformat=channel_layouts=mono,atrim={mi}:{mi + totale},asetpts=PTS-STARTPTS,"
          f"loudnorm=I={spec.get('musica_lufs', -33)}:TP=-6,afade=t=in:d=0.6,afade=t=out:st={totale-2.2}:d=2.2[m];"
          "[0]asplit[v][k];[m][k]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[md];"
          "[v][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", voce, "-i", musica, "-filter_complex", fc, "-map", "[a]", audio], check=True)
else:
    subprocess.run(["cp", voce, audio], check=True)

# piano delle scene
off = df + P1
piano, corpo = [], [sc for sc in spec["scene"] if isinstance(sc["righe"], list)]
for sc in spec["scene"]:
    r = sc["righe"]
    if r == "firma_inizio":
        piano.append([0.0, off])
    elif r == "firma_fine":
        piano.append([off + fine_voce, totale])
    else:
        a = off + tempi[r[0]]["inizio"]
        i = corpo.index(sc)
        b = off + (tempi[corpo[i + 1]["righe"][0]]["inizio"] if i + 1 < len(corpo) else fine_voce)
        piano.append([a, b])
piano[0][0] = 0.0
for k in range(1, len(piano)): piano[k][0] = piano[k - 1][1]  # nessun buco tra le scene
json.dump([{"inizio": round(a, 3), "fine": round(b, 3)} for a, b in piano], open(out + ".piano.json", "w"), indent=1)

# v5: leggero «swish» a ogni cambio di scheda (rumore filtrato generato qui, nessun diritto di terzi)
SWISH_DB = float(spec.get("swish_db", -30))
if SWISH_DB > -60 and len(piano) > 2:
    sw = os.path.join(tmp, "swish.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anoisesrc=color=pink:duration=0.34:sample_rate=48000",
                    "-af", "highpass=f=500,lowpass=f=6000,afade=t=in:d=0.16,afade=t=out:st=0.16:d=0.18,loudnorm=I=-20",
                    "-ac", "1", sw], check=True)
    tagli = [a for a, _ in piano[1:]]
    ins = ["-i", audio] + sum([["-i", sw] for _ in tagli], [])
    parti = "".join(f"[{k+1}]adelay={int(max(t - 0.12, 0) * 1000)},volume={10 ** ((SWISH_DB + 20) / 20):.4f}[s{k}];" for k, t in enumerate(tagli))
    fc = parti + "[0]" + "".join(f"[s{k}]" for k in range(len(tagli))) + f"amix=inputs={len(tagli)+1}:duration=first:normalize=0,alimiter=limit=0.89[a]"
    mix = os.path.join(tmp, "con_swish.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", fc, "-map", "[a]", mix], check=True)
    subprocess.run(["cp", mix, audio], check=True)
print("audio", audio, round(totale, 1), "s; scene", len(piano))
