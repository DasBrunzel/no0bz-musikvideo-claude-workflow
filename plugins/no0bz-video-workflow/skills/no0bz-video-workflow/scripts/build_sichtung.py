"""Sichtungsseite Clips/_Pruefung/Sichtung/: je Shot ein 2×2-Vergleich von bis zu vier Varianten mit dem Song an der richtigen Stelle.

  python build_sichtung.py [S03 S04 …]        ohne Angabe: alle Shots mit Clips
Befunde kommen aus Drehbuch/befunde.json und werden von Claude geschrieben:
 {"S03": {"empfehlung": "V2", "text": "V2 ab 0,4 s", "start": 0.4, "ampel": "gruen", "stimme": "…", "befund": ["…"],
          "varianten": {"V1": "…"}, "aenderungen": [{"id": "ok", "text": "Nichts ändern", "on": true}]}}
„empfehlung“ darf auch „neu“ sein (neu rendern). Ausgewählt wird auf der Seite, Export als Auswahl.md."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import mv
from clip_pruefen import finde, varianten

ZIEL = "Clips/_Pruefung/Sichtung"


def vergleich(k, s, clips, ziel):
    # Kurzfilm: im Vergleich läuft der Ton von V1, einzeln hat jede Variante ihren eigenen
    mix, ab = (clips[0], 0) if mv.film(k) else (mv.projektdatei(k["song"]["mix"], "song.mix"), s["start"] + k["song"]["mix_versatz_s"])
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for c in clips:
        cmd += ["-i", str(c)]
    cmd += ["-ss", f"{max(0, ab):.3f}", "-t", f"{s['clip_s']}", "-i", str(mix)]
    quer = k["clip"]["breite"] >= k["clip"]["hoehe"]
    b, h = (960, 540) if quer else (540, 960)
    f = [f"[{i}:v]scale={b}:{h}:force_original_aspect_ratio=decrease,pad={b}:{h}:-1:-1,setsar=1,fps={k['clip']['fps']}[v{i}]" for i in range(len(clips))]
    f += [f"color=c=0x26282a:s={b}x{h}:r={k['clip']['fps']}:d={s['clip_s']}[v{i}]" for i in range(len(clips), 4)]
    f.append(f"[v0][v1][v2][v3]xstack=inputs=4:layout=0_0|{b}_0|0_{h}|{b}_{h}[v]")
    subprocess.run(cmd + ["-filter_complex", ";".join(f), "-map", "[v]", "-map", f"{len(clips)}:a?", "-t", str(s["clip_s"]), "-c:v", "libx264", "-crf", "22", "-preset", "veryfast",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart", str(ziel)], check=True)


def abspielbar(clip, aus):
    """Browser spielen ProRes gar nicht und H.265 nicht überall. Solche Clips bekommen eine H.264-Vorschau, das Original bleibt."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_name,pix_fmt", "-of", "csv=p=0", str(clip)], capture_output=True, text=True, check=True)
    if clip.suffix.lower() == ".mp4" and r.stdout.strip() in ("h264,yuv420p", "av1,yuv420p"):
        return clip
    ziel = aus / "Vorschau" / f"{clip.name}.mp4"
    if not ziel.exists() or ziel.stat().st_mtime < clip.stat().st_mtime:
        ziel.parent.mkdir(exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(clip), "-map", "0:v:0", "-map", "0:a:0?", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-movflags", "+faststart", str(ziel)], check=True)
    return ziel


def main():
    k, befunde, daten = mv.konfig(), mv.lies_json("Drehbuch/befunde.json", pflicht=False, sonst={}), []
    aus = mv.ROOT / ZIEL
    aus.mkdir(parents=True, exist_ok=True)
    for s in mv.shots():
        if s["art"] != "V" or (sys.argv[1:] and s["nr"] not in sys.argv[1:]):
            continue
        if not mv.clips(s["nr"]):
            continue
        clips = finde([s["nr"]])
        if len(clips) > 4:
            print(f"{s['nr']}: {len(clips)} Clips, gezeigt werden die vier neuesten")
            clips = varianten(s["nr"])
        ziel = aus / f"{s['nr']}.mp4"
        if not ziel.exists() or ziel.stat().st_mtime < max(c.stat().st_mtime for c in clips):
            vergleich(k, s, clips, ziel)
        b, namen = befunde.get(s["nr"], {}), [f"V{i}" for i in range(1, len(clips) + 1)]
        if b.get("empfehlung", "neu") not in (*namen, "neu"):
            mv.fehler(f"{s['nr']}: Empfehlung {b['empfehlung']} gibt es nicht")
        daten.append({"id": s["nr"], "a": s["start"], "b": s["ende"], "abschnitt": " – ".join(x for x in (s["sektion"], s["szene"]) if x) or "Ohne Abschnitt", "lip": bool(s["lipsync"] or mv.sprecher(s, sichtbar=True)),
                      "bild": s["bild"], "kamera": s["kamera"], "stimme": b.get("stimme", "Lipsync: " + s["lipsync"] if s["lipsync"] else "Kein Dialog" if mv.film(k) and not s["dialog"] else " / ".join(f"{z['figur']}: {z['text']}" for z in s["dialog"]) + " (im Vergleich läuft der Ton von V1)" if s["dialog"] else "Kein Gesang im Bild"),
                      "befund": b.get("befund", ["Noch nicht geprüft"]), "varianten": b.get("varianten", {}), "empf": b.get("empfehlung", ""), "start": b.get("start", 0),
                      "empfText": b.get("text", b.get("empfehlung", "noch keine")), "ampel": b.get("ampel", "gelb"), "aenderungen": b.get("aenderungen", []),
                      "dateien": {n: "../../" + abspielbar(c, aus).relative_to(mv.ROOT / "Clips").as_posix() for n, c in zip(namen, clips)}})
        print(s["nr"], len(clips), "Varianten", flush=True)
    if not daten:
        mv.fehler("Keine Clips gefunden")
    mv.schreib(f"{ZIEL}/shots.js", "window.TITEL = " + json.dumps(k["titel"], ensure_ascii=False) + ";\nwindow.SHOTS = " + json.dumps(daten, ensure_ascii=False, indent=1) + ";")
    shutil.copy(Path(__file__).resolve().parent.parent / "references/sichtungsseite/Sichtung.html", aus / "Sichtung.html")
    print(f"{ZIEL}/Sichtung.html öffnen")


if __name__ == "__main__":
    main()
