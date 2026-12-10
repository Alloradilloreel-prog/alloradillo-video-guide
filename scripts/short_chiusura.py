"""Short con chiusura letta da Andrea: voce clonata fino alla riga TAGLIO, poi frase vera + «Ahoj, ciao!» vero.
Uso: python scripts/short_chiusura.py spec.json cartella_voce firma.wav frase.wav ahoj.wav out.mp4 [musica.mp3]"""
import json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from short import scena

spec_p, vdir, firma, frase, ahoj, out = sys.argv[1:7]
musica = sys.argv[7] if len(sys.argv) > 7 else None
spec = json.load(open(spec_p, encoding="utf-8"))
dur = lambda f: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())
tempi = {t["riga"]: t for t in json.load(open(os.path.join(vdir, "tempi.json"), encoding="utf-8"))}
taglio = spec["chiusura"]["dopo_riga"]
fine_voce = tempi[taglio]["fine"] + 0.05
df, dfr, da = dur(firma), dur(frase), dur(ahoj)
P1, P2, P3, CODA = 0.25, 0.55, 0.45, 1.6
tmp = tempfile.mkdtemp()
voce = os.path.join(tmp, "voce.wav")
fc = ("[0]aresample=48000,aformat=channel_layouts=mono[a0];"
      f"[1]atrim=0:{fine_voce},aresample=48000,aformat=channel_layouts=mono,adelay={int(P1*1000)}[a1];"
      f"[2]aresample=48000,aformat=channel_layouts=mono,adelay={int(P2*1000)}[a2];"
      f"[3]aresample=48000,aformat=channel_layouts=mono,adelay={int(P3*1000)}[a3];"
      f"[a0][a1][a2][a3]concat=n=4:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11,apad=pad_dur={CODA}[a]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", firma, "-i", os.path.join(vdir, "voce.flac"), "-i", frase, "-i", ahoj,
                "-filter_complex", fc, "-map", "[a]", voce], check=True)
totale = df + P1 + fine_voce + P2 + dfr + P3 + da + CODA
audio = voce
if musica:  # musica bassa sotto la voce, che si abbassa ancora quando si parla, con chiusura dolce
    audio = os.path.join(tmp, "mix.wav")
    mi = float(os.environ.get("MUSICA_INIZIO", "0"))
    fc = (f"[1]aresample=48000,aformat=channel_layouts=mono,atrim={mi}:{mi + totale},asetpts=PTS-STARTPTS,loudnorm=I={spec.get('musica_lufs', -33)}:TP=-6,"
          f"afade=t=in:d=0.6,afade=t=out:st={totale-2.2}:d=2.2[m];"
          "[0]asplit[v][k];[m][k]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[md];"
          "[v][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", voce, "-i", musica, "-filter_complex", fc, "-map", "[a]", audio], check=True)
sub = {int(k): v for k, v in spec.get("sottotitoli", {}).items()}
files, durate = [], []
def add(sc, testo, d):
    p = os.path.join(tmp, f"s{len(files):02d}.png"); scena(sc, testo, p); files.append(p); durate.append(d)
for sc in spec["scene"]:
    r = sc["righe"]
    if r == "firma_inizio":
        add(sc, "Ahoj, ciao!", df + P1)
    elif r == "chiusura_vera":
        parti = spec["chiusura"]["sottotitoli"]
        lun = [len(x) for x in parti]
        for x, l in zip(parti, lun):
            add(sc, x, (dfr + P2) * l / sum(lun))
    elif r == "firma_fine":
        add(sc, "Ahoj, ciao!", P3 + da + CODA)
    else:
        a = tempi[r[0]]["inizio"]
        succ = [t["inizio"] for k, t in tempi.items() if k > r[-1] and k <= taglio]
        b = succ[0] if succ else fine_voce
        add(sc, " ".join(sub.get(i, tempi[i]["testo"]) for i in r), b - a)
if os.environ.get("SOLO_PIANO"):
    import shutil
    shutil.copy(voce, out + ".voce.wav"); shutil.copy(audio, out + ".audio.wav")
    t = 0; piano = []
    for sc_i, d in enumerate(durate): piano.append({"inizio": round(t, 3), "fine": round(t + d, 3)}); t += d
    json.dump(piano, open(out + ".piano.json", "w"), indent=1); print("piano", out); sys.exit()
lista = os.path.join(tmp, "lista.txt")
with open(lista, "w") as f:
    for p, d in zip(files, durate): f.write(f"file '{p}'\nduration {d:.3f}\n")
    f.write(f"file '{files[-1]}'\n")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lista, "-i", audio,
                "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
print(out, round(totale, 1), "s")
