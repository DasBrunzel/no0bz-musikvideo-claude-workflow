"""Proberender des Schnitts gegen das Storyboard prüfen: Kontaktbogen, Schnittpunkte, Tonlänge, Lautheit.

  python schnitt_pruefen.py <render.mp4> [--szene 0.3]       Ergebnis neben dem Render: _kontakt.jpg und _schnitte.json
  python schnitt_pruefen.py <final.mp4> --export             misst nur die fertige Datei für den Upload: Format, Datenrate, Lautheit"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

import mv
from set_layout import schrift


def lautheit(video):
    """(LUFS, höchste Spitze in dBTP)"""
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-map", "0:a:0", "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    i, s = re.findall(r"I:\s+(-?[\d.]+) LUFS", p.stderr), re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", p.stderr)
    return (float(i[-1]) if i else None, float(s[-1]) if s else None)


def mindestrate(hoehe, fps):
    """Mindest-Datenrate in Mbit/s für YouTube, SDR (Angaben von YouTube für normale und hohe Bildrate)."""
    for h, normal, hoch in ((2160, 35, 53), (1440, 16, 24), (1080, 8, 12), (0, 5, 7.5)):
        if hoehe >= h:
            return hoch if fps > 30 else normal


def export(k, video):
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(video)], capture_output=True, check=True, text=True, encoding="utf-8").stdout)
    v = next(s for s in pr["streams"] if s["codec_type"] == "video")
    a = next((s for s in pr["streams"] if s["codec_type"] == "audio"), None)
    z, n = map(int, v["avg_frame_rate"].split("/"))
    fps, sek, m = z / n, float(pr["format"]["duration"]), []
    rate = int(v.get("bit_rate") or pr["format"]["bit_rate"]) / 1e6
    print(f"Bild: {v['codec_name']} {v['width']}x{v['height']}, {fps:g} fps, {v.get('pix_fmt')}, Farbe {v.get('color_space', 'nicht gekennzeichnet')}, {rate:.1f} Mbit/s, {mv.tc(sek)}")
    if abs(fps - k["clip"]["fps"]) > .1:
        m.append(f"{fps:g} fps, im Projekt stehen {k['clip']['fps']}")
    if v.get("color_space") != "bt709":
        m.append("Farbraum ist nicht als Rec.709 (bt709) gekennzeichnet")
    if rate < mindestrate(min(v["width"], v["height"]), fps):
        m.append(f"Datenrate {rate:.1f} Mbit/s, YouTube empfiehlt hier mindestens {mindestrate(min(v['width'], v['height']), fps):g}")
    if abs(sek - mv.gesamtdauer(k)) > .1:
        m.append(f"Länge weicht {sek - mv.gesamtdauer(k):+.2f} s {'vom Storyboard' if mv.film(k) else 'vom Song'} ab")
    if a:
        i, spitze = lautheit(video)
        print(f"Ton: {a['codec_name']} {int(a['sample_rate']) / 1000:g} kHz, {i} LUFS, Spitze {spitze} dBTP")
        if a["sample_rate"] != "48000":
            m.append("Ton hat nicht 48 kHz")
        if spitze is not None and spitze > -1:
            m.append(f"Spitze {spitze} dBTP liegt über −1")
        if i is not None and i > -13:
            m.append(f"{i} LUFS ist lauter als −14, Plattformen regeln das herunter (kein Fehler)")
    else:
        m.append("Tonspur fehlt")
    m += [f"Lizenz: {x}" for x in mv.lizenz_hinweise(k)]
    print("HINWEISE:", *m, sep="\n- ") if m else print("Nichts auffällig")


def main():
    if not sys.argv[1:]:
        sys.exit(__doc__)
    if "--export" in sys.argv:
        return export(mv.konfig(), Path(sys.argv[1]).resolve())
    video, k, shots = Path(sys.argv[1]).resolve(), mv.konfig(), mv.shots()
    schwelle = float(sys.argv[sys.argv.index("--szene") + 1]) if "--szene" in sys.argv else .3
    W, H, f, liste = 320, 180, schrift(16), []
    for s in shots:
        for t in (min(s["start"] + .3, s["ende"] - .05), (s["start"] + s["ende"]) / 2):
            r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t):.3f}", "-i", str(video), "-frames:v", "1", "-vf",
                                f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:-1:-1,format=rgb24", "-f", "rawvideo", "-"], capture_output=True)
            im = Image.fromarray(np.frombuffer(r.stdout, np.uint8).reshape(H, W, 3)) if len(r.stdout) == W * H * 3 else Image.new("RGB", (W, H), "#802020")
            ImageDraw.Draw(im).text((6, 4), f"{s['nr']}  {mv.tc(t)}", font=f, fill="white", stroke_width=2, stroke_fill="black")
            liste.append(im)
    blatt = Image.new("RGB", (8 * W, -(-len(liste) // 8) * H), "#26282a")
    for i, im in enumerate(liste):
        blatt.paste(im, (i % 8 * W, i // 8 * H))
    blatt.save(video.with_name(video.stem + "_kontakt.jpg"), quality=88)
    p = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(video), "-vf", f"select='gt(scene,{schwelle})',showinfo", "-an", "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    cuts, soll, toleranz = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", p.stderr)], [(s["start"], s["nr"]) for s in shots[1:]], 1.5 / k["clip"]["fps"] + .005
    fremd = [round(c, 3) for c in cuts if not any(abs(c - t) <= toleranz for t, _ in soll)]
    leise = [nr for t, nr in soll if not any(abs(c - t) <= toleranz for c in cuts)]
    ton = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=duration", "-of", "csv=p=0", str(video)], capture_output=True, text=True).stdout.strip()
    diff = round(float(ton) - mv.gesamtdauer(k), 3) if re.fullmatch(r"[\d.]+", ton) else None
    mv.schreib_json(video.with_name(video.stem + "_schnitte.json"), {"schnitte": cuts, "nicht_auf_shotgrenze": fremd, "ohne_erkannten_schnitt": leise, "ton_minus_soll_s": diff})
    print("Schnitte neben den Shotgrenzen:", fremd or "keine")
    print("Shotgrenzen ohne erkannten Schnitt (Blende, ähnliches Bild oder verschoben):", ", ".join(leise) or "keine")
    print("Tonspur:", "fehlt" if diff is None else f"{diff:+.3f} s gegen {'das Storyboard' if mv.film(k) else 'den Song'}")


if __name__ == "__main__":
    main()
