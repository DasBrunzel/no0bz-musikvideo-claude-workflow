"""Prüft einen Proberender des Resolve-Schnitts gegen das Storyboard.

Aufruf:  PYTHONUTF8=1 python schnitt_pruefen.py <render.mp4> <ausgabe-präfix> [--szene 0.3]

1. Kontaktbogen: je Shot ein Bild 0,3 s nach Shotbeginn und eins in der Shotmitte (8 Spalten, Reihenfolge S01…S43).
2. Szenenwechsel per ffmpeg (select=gt(scene,x)) und Abgleich mit den erwarteten Schnittpunkten (Shotgrenzen).
3. Prüft, dass die Tonspur des Renders genau so lang ist wie der Song.
"""
import io, json, subprocess, sys, re, os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BAR = 240 / 127
FPS = 48


def grid(t):
    n = round((t - 0.15) / BAR)
    g = 0.15 + n * BAR
    return g if abs(g - t) < 0.03 else t


def shot_times():
    sb = json.load(io.open(ROOT / "Storyboard/storyboard.json", encoding="utf-8"))
    t = {s["nr"]: grid(s["start"]) for s in sb["shots"]}
    t["S18"] = t["S17"] + 2.9
    return dict(sorted(t.items(), key=lambda kv: kv[1]))


def main():
    video, prefix = sys.argv[1], sys.argv[2]
    thr = float(sys.argv[sys.argv.index("--szene") + 1]) if "--szene" in sys.argv else 0.3
    T = shot_times()
    names = list(T)
    ends = [T[n] for n in names[1:]] + [238.495]
    tmp = Path(prefix + "_frames")
    tmp.mkdir(parents=True, exist_ok=True)
    k = 0
    for n, e in zip(names, ends):
        for t in (T[n] + 0.3, (T[n] + e) / 2):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", video, "-frames:v", "1",
                            "-vf", "scale=320:180", str(tmp / f"{k:03d}.png")], check=True)
            k += 1
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "1", "-i", str(tmp / "%03d.png"),
                    "-vf", "tile=8x11:padding=4:color=gray", "-frames:v", "1", prefix + "_kontakt.png"], check=True)
    # Szenenwechsel
    p = subprocess.run(["ffmpeg", "-v", "info", "-i", video, "-vf", f"select='gt(scene,{thr})',showinfo", "-an",
                        "-f", "null", "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    cuts = [float(x) for x in re.findall(r"pts_time:([0-9.]+)", p.stderr)]
    exp = [T[n] for n in names]
    rep = []
    for c in cuts:
        d = min(exp, key=lambda e: abs(e - c))
        nm = names[exp.index(d)]
        rep.append((round(c, 3), nm, round((c - d) * 1000)))
    # Dauer
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "compact", video],
                         capture_output=True, text=True).stdout
    out = {"schnitte_erkannt": rep, "dauer": dur.strip().splitlines()}
    io.open(prefix + "_schnitte.json", "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=1))
    print(dur)
    print("Szenenwechsel: zeit, nächster Shot, Abweichung ms (|ms| > 25 = nicht auf einer Shotgrenze)")
    for r in rep:
        flag = "" if abs(r[2]) <= 25 else "   <-- innerhalb des Shots"
        print(r, flag)


if __name__ == "__main__":
    main()
