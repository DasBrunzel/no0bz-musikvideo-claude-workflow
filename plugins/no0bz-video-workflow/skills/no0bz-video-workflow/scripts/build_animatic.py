"""Storyboard/Animatic.mp4: der ganze Song oder Film als grobe Vorschau, bevor Bilder und Clips entstehen.

  python build_animatic.py [--ohne-clips]
Je Shot das Beste, was es schon gibt: Clip, sonst Startbild, sonst Skizze (Storyboard/skizzen/S08.png oder .jpg), sonst Layoutbild, sonst eine Texttafel.
Bei mehreren Varianten zählt die gewählte aus Drehbuch/status.json, sonst die neueste. Nach jeder Runde neu bauen, so gibt es immer eine ganze Fassung.
Kurzfilm: Der Ton kommt aus den Clips, sonst aus Probestimmen (Ton/probe/S08.wav). Der Dialog steht als Untertitel im Bild."""
import subprocess
import sys
import tempfile
import textwrap
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageOps

import mv
from clip_pruefen import varianten
from set_layout import schrift

ZIEL, FPS = "Storyboard/Animatic.mp4", 24


def clip_von(nr, status):
    v = varianten(nr)
    wahl = str(status.get(nr, {}).get("variante", ""))
    return v[int(wahl[1:]) - 1] if wahl[1:].isdigit() and 0 < int(wahl[1:]) <= len(v) else max(v, key=lambda p: p.stat().st_mtime) if v else None


def quelle(k, nr, status, mit_clips):
    """(Art, Datei oder None) für einen Shot"""
    if mit_clips and (c := clip_von(nr, status)):
        return "Clip", c
    for art, pfad in (("Startbild", mv.bilddatei(k, f"{nr}_start")), ("Skizze", f"Storyboard/skizzen/{nr}.png"), ("Skizze", f"Storyboard/skizzen/{nr}.jpg"), ("Layout", f"Set-Layout/layoutbilder/LAYOUT_{nr}.png")):
        if (mv.ROOT / pfad).exists():
            return art, mv.ROOT / pfad
    return "Tafel", None


def teile(k, s, status, mit_clips):
    """[(Art, Datei, ab Sekunde, Bilder)]. Die Bildzahl kommt aus der Songzeit, damit sich Rundungen nicht aufaddieren."""
    n = round(s["ende"] * FPS) - round(s["start"] * FPS)
    if s["art"] != "K":
        return [(*quelle(k, s["nr"], status, mit_clips), 0.0, n)]
    q = s["quelle"] if isinstance(s["quelle"], list) else [s["quelle"]]
    lang = [max(.01, x["bis"] - x["von"]) if "bis" in x and "von" in x else 1 for x in q]
    grenzen = [round(n * sum(lang[:i]) / sum(lang)) for i in range(len(q) + 1)]
    return [(*quelle(k, x["clip"], status, mit_clips), float(x.get("von", 0)), b - a) for x, a, b in zip(q, grenzen, grenzen[1:]) if b > a]


def tafel(s, groesse):
    im = Image.new("RGB", groesse, "#3a3d40")
    d, b, h = ImageDraw.Draw(im), *groesse
    d.text((b * .07, h * .12), s["nr"], font=schrift(h // 6), fill="white")
    zeile = ", ".join(x for x in (s["sektion"], s["szene"], s.get("groesse") or "", s["kamera"]) if x)
    text = textwrap.wrap(zeile, 60)[:2] + [""] + textwrap.wrap(s["bild"] or "noch ohne Beschreibung", 60)[:7]
    d.multiline_text((b * .07, h * .36), "\n".join(text), font=schrift(max(12, min(b, h) // 22)), fill="#e6e6e6", spacing=8)
    return im


def fuss(im, s, art):
    b, h = im.size
    g = max(12, min(b, h) // 30)
    d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([0, h - 2 * g, b, h], fill=(0, 0, 0, 170))
    if s["dialog"]:
        text = "\n".join(t for z in s["dialog"] for t in textwrap.wrap(f"{z['figur']}: {z['text']}", 58))
        d.multiline_text((b / 2, h - 2.6 * g), text, font=schrift(int(g * 1.3)), fill="white", stroke_width=2, stroke_fill="black", anchor="md", align="center")
    d.text((g, h - 1.75 * g), f"{s['nr']}   {mv.tc(s['start'])}–{mv.tc(s['ende'])}   {art}", font=schrift(g), fill="white")


def bauen(auftrag):
    s, (art, datei, ab, n), groesse, ziel = auftrag
    b, h = groesse
    aus = ["-frames:v", str(n), "-an", "-threads", "2", "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-pix_fmt", "yuv420p", "-video_track_timescale", "12288", str(ziel)]
    bild = ziel.with_suffix(".png")
    if art == "Clip":
        leiste = Image.new("RGBA", groesse, (0, 0, 0, 0))
        fuss(leiste, s, art)
        leiste.save(bild)
        cmd = ["-ss", f"{ab:.3f}", "-i", str(datei), "-i", str(bild), "-filter_complex",
               f"[0:v]fps={FPS},scale={b}:{h}:force_original_aspect_ratio=decrease,pad={b}:{h}:-1:-1,setsar=1,tpad=stop_mode=clone:stop=-1[v];[v][1:v]overlay=0:0,format=yuv420p"]
    else:
        if datei:
            with Image.open(datei) as q:
                im = ImageOps.pad(q.convert("RGB"), groesse, color="#26282a")
        else:
            im = tafel(s, groesse)
        fuss(im, s, art)
        im.save(bild)
        cmd = ["-loop", "1", "-framerate", str(FPS), "-i", str(bild)]
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", *cmd, *aus], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        mv.fehler(f"{s['nr']}: {datei.name if datei else 'Tafel'} lässt sich nicht umwandeln: {r.stderr.strip()[-300:]}")


def filmton(liste, dauer, ziel):
    """Tonspur eines Kurzfilms: je Teil der Clipton oder die Probestimme an der Stelle des Shots, sonst Stille."""
    sr, bild = 48000, 0
    y = np.zeros((round(dauer * sr) + sr, 2), np.float32)
    for s, (art, datei, ab, n), _, _ in liste:
        probe = mv.ROOT / f"Ton/probe/{s['nr']}.wav"
        quelle, von = (datei, ab) if art == "Clip" else (probe, 0) if probe.exists() else (None, 0)
        if quelle:
            r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{von:.3f}", "-t", f"{n / FPS:.4f}", "-i", str(quelle), "-vn", "-ar", str(sr), "-ac", "2", "-f", "f32le", "-"], capture_output=True)
            x, a = np.frombuffer(r.stdout, np.float32).reshape(-1, 2), round(bild / FPS * sr)
            y[a:a + len(x)] += x
        bild += n
    sf.write(ziel, y[:round(dauer * sr)], sr)


def main():
    k, status = mv.konfig(), mv.lies_json("Drehbuch/status.json", pflicht=False, sonst={})
    groesse = (1280, 720) if k["clip"]["breite"] >= k["clip"]["hoehe"] else (720, 1280)
    mix, liste, art, ab = None if mv.film(k) else mv.projektdatei(k["song"]["mix"], "song.mix"), [], {}, max(0, k["song"]["mix_versatz_s"])
    ziel = mv.ROOT / ZIEL
    with tempfile.TemporaryDirectory(prefix="animatic_") as t:
        for s in mv.shots():
            for x in teile(k, s, status, "--ohne-clips" not in sys.argv):
                liste.append((s, x, groesse, Path(t) / f"{len(liste):04d}.mp4"))
                art.setdefault(s["nr"], x[0])
        with ThreadPoolExecutor(3) as pool:
            list(pool.map(bauen, liste))
        if not mix:
            mix, ab = Path(t) / "ton.wav", 0
            filmton(liste, mv.gesamtdauer(k), mix)
        folge = Path(t) / "liste.txt"
        folge.write_text("".join(f"file '{a[3].name}'\n" for a in liste), encoding="utf-8")
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", str(folge), "-ss", f"{ab:.3f}", "-i", str(mix), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
                            "-b:a", "192k", "-t", f"{mv.gesamtdauer(k):.3f}", "-movflags", "+faststart", str(ziel)], capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode:
            mv.fehler(f"{ZIEL} lässt sich nicht schreiben (noch im Player offen?): {r.stderr.strip()[-300:]}")
    print(f"{ZIEL}: {len(art)} Shots, " + ", ".join(f"{n}× {a}" for a, n in Counter(art.values()).most_common()))


if __name__ == "__main__":
    main()
