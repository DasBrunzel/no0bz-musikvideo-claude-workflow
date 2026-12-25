"""Misst, ob Bilder und Clips flach genug für die Farbkorrektur in Resolve sind. Ändert nichts.

  python flach_pruefen.py Referenzbilder/S08_start.png Clips/S08_00001.mp4 …
Entscheidend ist, was nicht mehr zu retten ist: zugelaufene Schatten und ausgefressene Lichter. Dazu Kontrast, Sättigung und
Helligkeitsschwankung im Clip. Die Grenzen sind Startwerte und werden im Pilot an abgenommenen Clips nachgestellt."""
import subprocess
import sys
from pathlib import Path

import numpy as np

import mv

GRENZEN = {"schwarz_pct": 2.0, "weiss_pct": 1.0, "kontrast": 215, "saettigung": 0.55, "schwankung": 12}
B, H = 320, 180


def bilder(p, je_s=2):
    film = p.suffix.lower() in (".mp4", ".mov", ".mkv", ".webm")
    vf = (f"fps={je_s}," if film else "") + f"scale={B}:{H}:flags=area,format=rgb24"
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", vf, "-f", "rawvideo", "-"], capture_output=True)
    if r.returncode or not r.stdout:
        mv.fehler(f"{p}: nicht lesbar {r.stderr.decode(errors='replace')[:200]}")
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, H, B, 3).astype(np.float32)


def messen(p):
    a = bilder(Path(p))
    y = a @ np.array([.2126, .7152, .0722], np.float32)
    mx, mn = a.max(3), a.min(3)
    m = {"schwarz_pct": round(100 * float((y < 5).mean()), 2), "weiss_pct": round(100 * float((y > 250).mean()), 2),
         "kontrast": round(float(np.percentile(y, 99) - np.percentile(y, 1))), "saettigung": round(float(((mx - mn) / np.maximum(mx, 1))[mx > 25].mean()) if (mx > 25).any() else 0, 2),
         "schwankung": round(float(np.ptp(y.mean((1, 2)))), 1)}
    m["auffaellig"] = [n for n, g in GRENZEN.items() if m[n] > g]
    return m


def main():
    if not sys.argv[1:]:
        sys.exit(__doc__)
    for p in sys.argv[1:]:
        m = messen(p)
        print(f"{Path(p).name}: Schatten zu {m['schwarz_pct']} %, Lichter zu {m['weiss_pct']} %, Kontrast {m['kontrast']}, Sättigung {m['saettigung']}, "
              f"Helligkeit schwankt um {m['schwankung']} -> {'flach genug' if not m['auffaellig'] else 'ANSEHEN: ' + ', '.join(m['auffaellig'])}")


if __name__ == "__main__":
    main()
