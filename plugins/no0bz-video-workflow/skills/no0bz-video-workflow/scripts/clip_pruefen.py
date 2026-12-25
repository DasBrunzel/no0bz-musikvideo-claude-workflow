"""Gerenderte Clips messen und Kontaktbögen bauen -> Clips/_Pruefung/. Ändert keinen Clip.

  python clip_pruefen.py S03 S04          alle Varianten dieser Shots
  python clip_pruefen.py Clips/S03_00001.mp4
Misst Technik, Abstand zum Startbild, Ruckeln (nur an den echten Bildern des Modells, bei 48 fps also an jedem zweiten), ob das Bild vor dem Ton endet, Ruckeln in festem Takt (alle 17 oder 24 Bilder),
helle Randstreifen, Bildsprünge, flaches Bild und bei Lipsync, wie gut der Clipton zur Gesangsspur passt und um wie viel er verschoben ist.
Der Mund selbst wird am Kontaktbogen beurteilt, nicht gemessen."""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

import flach_pruefen
import mv
from set_layout import schrift

W, H = 480, 270


def shot_nr(p):
    return p.name.split("_")[0]


def finde(args):
    """ComfyUI legt neben S08_00001-audio.mp4 oft dieselbe Fassung ohne Ton ab; dann zählt nur die mit Ton."""
    alle, aus = [p for p in mv.clips() if not any(p.with_name(p.stem + e + p.suffix).exists() for e in ("-audio", "_audio"))], []
    for a in args:
        treffer = [Path(a).resolve()] if Path(a).is_file() else [mv.ROOT / a] if (mv.ROOT / a).is_file() else [p for p in alle if shot_nr(p) == a]
        if not treffer:
            mv.fehler(f"{a}: kein Clip gefunden")
        aus += treffer
    return aus


def varianten(nr):
    """Die Varianten V1 bis V4 eines Shots, wie auf der Sichtungsseite: höchstens die vier neuesten, nach Namen sortiert."""
    alle = finde([nr]) if mv.clips(nr) else []
    return sorted(sorted(alle, key=lambda p: p.stat().st_mtime)[-4:]) if len(alle) > 4 else alle


def rohbilder(p, breite, hoehe, vf=""):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-vf", f"{vf}scale={breite}:{hoehe}:flags=area,format=rgb24", "-fps_mode", "passthrough", "-f", "rawvideo", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, hoehe, breite, 3)


def ruckeln(g):
    """Anteil bewegter Nachbarbilder, bei denen sich nur jedes zweite Bild bewegt (in Prozent)."""
    if len(g) < 4:
        return 0, 0
    d = np.abs(np.diff(g.astype(np.int16), axis=0)).mean((1, 2))
    e = np.maximum(d - np.percentile(d, 20), 0)
    q = [min(a, b) / max(a, b) < .25 for a, b in zip(e, e[1:]) if max(a, b) > .8]
    return (round(100 * float(np.mean(q))) if q else 0), len(q)


def takt_ruckeln(d, takte=(17, 24)):
    """Stockt das Bild in festem Abstand? {Abstand: [Bildnummern innerhalb des Abstands]}
    Eine Stelle zählt nur, wenn sie in mindestens 80 % aller Wiederholungen stockt. So löst Musik im gleichen Tempo nicht aus."""
    if len(d) < 72 or np.median(d) < .5:
        return {}
    rand = np.pad(d, 4, mode="edge")
    e = d / np.maximum([np.median(rand[i:i + 9]) for i in range(len(d))], .3)
    aus = {t: [p + 1 for p in range(t) if (e[p::t] < .7).mean() >= .8] for t in takte}
    return {t: p for t, p in aus.items() if p}


def huelle(datei, sr=8000, schritt=80):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(datei), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True)
    y = np.frombuffer(r.stdout, np.float32)
    n = len(y) // schritt
    return np.sqrt((y[:n * schritt].reshape(n, schritt) ** 2).mean(1)) if n else np.zeros(0)


def ton_passt(clip, soll):
    a, b = huelle(clip), huelle(soll)
    n = min(len(a), len(b))
    if n < 50 or a[:n].std() < 1e-6 or b[:n].std() < 1e-6:
        return None
    return round(float(np.corrcoef(a[:n], b[:n])[0, 1]), 2)


def ton_versatz(clip, soll, schritt_s=.01, max_s=1.5):
    """(Versatz in s, Übereinstimmung danach), positiv = Clipton kommt später. (0, …), solange Verschieben nicht deutlich besser passt."""
    a, b, m = huelle(clip), huelle(soll), int(max_s / schritt_s)
    n = min(len(a), len(b))
    a, b, best, null = a[:n], b[:n], (0.0, -1.0), -1.0
    for v in range(-m, m + 1):
        x, y = (a[v:], b[:n - v]) if v >= 0 else (a[:n + v], b[-v:])
        if len(x) > 50 and x.std() > 1e-6 and y.std() > 1e-6:
            r = float(np.corrcoef(x, y)[0, 1])
            null = r if v == 0 else null
            best = (round(v * schritt_s, 2), r) if r > best[1] else best
    return best[0] if best[1] - null >= .1 else 0.0, round(best[1], 2)


def pruefe(k, p, shots):
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(p)], capture_output=True, check=True, text=True).stdout)
    v = next(s for s in pr["streams"] if s["codec_type"] == "video")
    z, n = map(int, v["avg_frame_rate"].split("/"))
    fps, c, s, hinweise = z / n, k["clip"], shots.get(shot_nr(p)), []
    m = {"datei": p.name, "groesse": f"{v['width']}x{v['height']}", "fps": round(fps, 2), "pixel": v.get("pix_fmt"), "dauer_s": round(float(pr["format"]["duration"]), 2)}
    m["roh"] = [v["width"], v["height"]] == c["roh_groesse"]
    if not m["roh"] and (v["width"], v["height"]) != (c["breite"], c["hoehe"]):
        hinweise.append(f"Größe {m['groesse']} statt {c['breite']}x{c['hoehe']}")
    if abs(fps - c["fps"]) > .1:
        hinweise.append(f"{fps:g} statt {c['fps']} fps")
    ton = next((x for x in pr["streams"] if x["codec_type"] == "audio"), {})
    if "duration" in v and "duration" in ton:
        m["ton_minus_bild_s"] = round(float(ton["duration"]) - float(v["duration"]), 3)
        if m["ton_minus_bild_s"] > .06:
            hinweise.append(f"Bild endet {m['ton_minus_bild_s']:.2f} s vor dem Ton")
    if s and m["dauer_s"] < s["dauer"]:
        hinweise.append(f"kürzer als der Schnitt ({s['dauer']} s)")
    stufe = max(1, round(fps / c["fps_modell"]))
    a, takt = rohbilder(p, W, H, f"select=not(mod(n\\,{stufe}))," if stufe > 1 else ""), fps / stufe
    grau = a @ np.array([.299, .587, .114])
    m["ruckeln_pct"], m["bewegte_paare"] = ruckeln(grau)
    if m["ruckeln_pct"] >= 20 and m["bewegte_paare"] >= 20:
        hinweise.append(f"ruckelt ({m['ruckeln_pct']} %)")
    d = np.abs(np.diff(grau, axis=0)).mean((1, 2)) if len(a) > 1 else np.zeros(1)
    m["ruckeln_im_takt"] = takt_ruckeln(d)
    for t, stellen in m["ruckeln_im_takt"].items():
        hinweise.append(f"stockt alle {t} Bilder (Stelle {', '.join(map(str, stellen))})")
    i = int(d.argmax())
    m["groesster_sprung"] = {"s": round((i + 1) / takt, 2), "wert": round(float(d[i]), 1)}
    if d[i] > 18 and d[i] > 6 * (np.median(d) + .5):
        hinweise.append(f"Bildsprung bei {m['groesster_sprung']['s']} s")
    spalten = np.median(grau[::max(1, int(takt / 2))].mean(1), 0)
    kante, r = spalten[:-2] - spalten[2:], W // 4
    m["randstreifen"] = [round(float(kante[:r].max())), round(float(-kante[-r:].min()))]
    if min(m["randstreifen"]) > 40:
        hinweise.append("helle Randstreifen")
    start = mv.ROOT / mv.bilddatei(k, s["startbild"]) if s and s["startbild"] else None
    if start and start.exists():
        st = np.asarray(Image.open(start).convert("RGB").resize((W, H), Image.BOX), float)
        m["abstand_startbild"] = round(float(np.abs(a[0] - st).mean()), 1)
        if m["abstand_startbild"] > 25:
            hinweise.append(f"weicht am Anfang vom Startbild ab ({m['abstand_startbild']})")
    if k["look"]["flach"]:
        m["flach"] = flach_pruefen.messen(p)
        hinweise += [f"nicht flach: {x} {m['flach'][x]}" for x in m["flach"]["auffaellig"]]
    if s and s["dialog"] and not ton:
        hinweise.append("Tonspur fehlt, der Shot hat Dialog")
    if s and s["lipsync"] and any(x["codec_type"] == "audio" for x in pr["streams"]) and (mv.ROOT / s["audio"]).exists():
        m["ton_zu_gesang"] = ton_passt(p, mv.ROOT / s["audio"])
        m["ton_versatz_s"], nachher = ton_versatz(p, mv.ROOT / s["audio"]) if m["ton_zu_gesang"] is not None else (0.0, 0)
        if abs(m["ton_versatz_s"]) >= .08 and nachher >= .6:
            hinweise.append(f"Clipton kommt {abs(m['ton_versatz_s']):.2f} s zu {'spät' if m['ton_versatz_s'] > 0 else 'früh'}")
        elif m["ton_zu_gesang"] is not None and m["ton_zu_gesang"] < .6:
            hinweise.append(f"Clipton passt schlecht zur Gesangsspur ({m['ton_zu_gesang']})")
    m["hinweise"] = hinweise
    # Kontaktbogen alle 0,5 s, der Teil hinter dem Schnitt abgedunkelt
    f, zeiten = schrift(20), np.arange(0, len(a) / takt, .5)
    blatt = Image.new("RGB", (4 * W, -(-len(zeiten) // 4) * H), "#26282a")
    for j, t in enumerate(zeiten):
        im = Image.fromarray(a[min(int(t * takt), len(a) - 1)])
        if s and t >= s["dauer"]:
            im = im.point(lambda x: x // 2)
        ImageDraw.Draw(im).text((8, 5), f"{t:.1f} s", font=f, fill="white", stroke_width=2, stroke_fill="black")
        blatt.paste(im, (j % 4 * W, j // 4 * H))
    aus = mv.ROOT / "Clips/_Pruefung"
    aus.mkdir(parents=True, exist_ok=True)
    blatt.save(aus / f"{p.stem}_bogen.jpg", quality=88)
    mv.schreib_json(f"Clips/_Pruefung/{p.stem}_messung.json", m)
    print(f"{p.name}: {'; '.join(hinweise) or 'nichts auffällig'}", flush=True)


def main():
    if not sys.argv[1:]:
        sys.exit(__doc__)
    k, sb = mv.konfig(), {s["nr"]: s for s in mv.shots()}
    for p in finde(sys.argv[1:]):
        pruefe(k, p, sb)


if __name__ == "__main__":
    main()
