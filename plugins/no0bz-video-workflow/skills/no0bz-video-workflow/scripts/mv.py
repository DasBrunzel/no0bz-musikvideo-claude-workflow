"""Gemeinsame Grundlage aller Skripte: Projektordner, projekt.json, Pfade, Raster, feste Prompt-Bausteine.

Der Projektordner kommt aus MV_PROJEKT, sonst wird ab dem aktuellen Ordner aufwärts nach projekt.json gesucht.
Projektdaten gehören in projekt.json, Storyboard/shots.json, Timeline/sektionen.json und Drehbuch/clipdaten.json, nie in die Skripte."""
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

VORGABEN = {
    "titel": "Musikvideo",
    "art": "musikvideo",
    "sprache": "de",
    "song": {"mix": None, "stems_ordner": None, "gesang": None, "drums": None, "dauer_s": None, "mix_versatz_s": 0.0},
    "raster": {"art": "phrasen", "bpm": None, "offset_s": 0.0, "schlaege": 4},
    "clip": {"laenge_s": 10.0, "reserve_s": 1.0, "zugabe_s": None, "min_s": 5.0, "fps": 48, "fps_modell": 24, "breite": 1920, "hoehe": 1080, "roh_groesse": None, "max_bilder": 9},
    "figuren": {},
    "stil": "",
    "look": {"flach": True},
    "ordner": {"figuren": "Charaktere", "bilder": "Referenzbilder"},
    "writer": {"url": "http://127.0.0.1:8765/h3studio", "modell": None, "thinking": True},
    "prompt": {"verbotsliste": True},
    "lizenzen": [],
    "sprechen": {"start_s": .5, "wort_s": .28, "wechsel_s": 1.2, "ende_s": 1.0},
    "whisper": {"modell": "large-v3", "geraet": "cpu"},
}

# Flaches Bild: Farbe und Kontrast entstehen erst in DaVinci Resolve. Kontaktschatten bleiben, sonst wirkt die Figur eingeklebt.
FLACH_BILD = ("Flat, neutral, ungraded image: soft even light, low contrast, open shadows with visible detail, no blown-out highlights, "
              "natural colours that are not oversaturated, neutral white balance, soft contact shadows where things touch. "
              "No colour grading, no vignette, no film grain, no lens flare.")
FLACH_VIDEO = ("Flat, neutral, ungraded footage for later colour correction: low contrast, open shadows with visible detail, no blown-out highlights, "
               "natural colours that are not oversaturated. Exposure, white balance and colours stay constant from the first to the last frame. "
               "No colour grading, no vignette, no added film grain, no lens flare, no light flashes.")
FLACH_VIDEO_POSITIV = ("Plain, evenly exposed, ungraded camera footage for later colour correction: low contrast, open shadows with visible detail, soft highlights that keep their detail, "
                       "natural restrained colours, clean and even from corner to corner. Exposure, white balance and colours stay constant from the first to the last frame.")
NICHT_FLACH = ["cinematic", "dramatic", "hdr", "8k", "film grain", "teal and orange", "vignette", "high contrast", "moody", "color graded",
               "colour graded", "lens flare", "bloom", "oversaturated", "vibrant", "crushed blacks",
               "log footage", "s-log", "c-log", "v-log"]

# Dialogsprachen, die MiniMax H3 laut Modellkarte stabil unterstützt
SPRACHEN = {"ar": "Arabic", "zh": "Chinese", "en": "English", "fr": "French", "de": "German", "it": "Italian", "ja": "Japanese", "ko": "Korean", "pt": "Portuguese", "ru": "Russian", "es": "Spanish"}
CLIP_ENDUNGEN = (".mp4", ".mov")


def fehler(text):
    sys.exit(f"FEHLER: {text}")


def _finde_projekt():
    if os.environ.get("MV_PROJEKT"):
        return Path(os.environ["MV_PROJEKT"]).resolve()
    hier = Path.cwd().resolve()
    return next((p for p in (hier, *hier.parents) if (p / "projekt.json").exists()), hier)


ROOT = _finde_projekt()


def clips(nr=None):
    """Alle gerenderten Clips (MP4 und MOV) oder die eines Shots, ohne Altes und Prüfdateien."""
    return [p for p in sorted((ROOT / "Clips").rglob(f"{nr}_*" if nr else "*")) if p.suffix.lower() in CLIP_ENDUNGEN
            and not {"_alt", "_Pruefung", "_to_delete"} & set(p.relative_to(ROOT).parts)]


def lies_json(pfad, pflicht=True, sonst=None):
    p = ROOT / pfad
    if not p.exists():
        if pflicht:
            fehler(f"{pfad} fehlt im Projektordner {ROOT}")
        return sonst
    try:
        return json.loads(p.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as e:
        fehler(f"{pfad}: Zeile {e.lineno}, Spalte {e.colno}: {e.msg}")


def schreib(pfad, text):
    p = ROOT / pfad
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8", newline="\n")
    return p


def schreib_json(pfad, daten):
    return schreib(pfad, json.dumps(daten, ensure_ascii=False, indent=1))


def sichern(pfad):
    """Vorhandene Datei nach _alt/ daneben kopieren (nichts geht verloren)."""
    p = ROOT / pfad
    if not p.exists():
        return None
    z = p.parent / "_alt" / f"{p.stem}_{time.strftime('%Y%m%d-%H%M%S')}{p.suffix}"
    z.parent.mkdir(exist_ok=True)
    z.write_bytes(p.read_bytes())
    return z


def konfig():
    k = lies_json("projekt.json")
    aus = {}
    for name, vor in VORGABEN.items():
        wert = k.get(name, vor)
        aus[name] = {**vor, **wert} if isinstance(vor, dict) and isinstance(wert, dict) else wert
    if aus["art"] not in ("musikvideo", "kurzfilm"):
        fehler("projekt.json: art muss „musikvideo“ oder „kurzfilm“ sein")
    if aus["raster"]["art"] not in ("takt", "phrasen"):
        fehler("projekt.json: raster.art muss „takt“ oder „phrasen“ sein")
    if aus["raster"]["art"] == "takt" and not aus["raster"]["bpm"]:
        fehler("projekt.json: Beim Taktraster fehlt raster.bpm")
    c = aus["clip"]
    if not all(isinstance(c[x], (int, float)) and c[x] > 0 for x in ("fps", "fps_modell")) or c["fps"] % c["fps_modell"]:
        fehler(f"projekt.json: clip.fps ({c['fps']}) muss gleich clip.fps_modell ({c['fps_modell']}) oder ein Vielfaches davon sein, zum Beispiel 24 oder 48")
    return aus


def takt_s(k):
    return 60 / k["raster"]["bpm"] * k["raster"]["schlaege"]


def takt_zeit(k, n):
    """Startzeit von Takt n (1 = erster Takt) in Sekunden."""
    return round(k["raster"]["offset_s"] + (n - 1) * takt_s(k), 3)


def dauer(datei):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(datei)], capture_output=True, text=True)
    if r.returncode:
        fehler(f"ffprobe kann {datei} nicht lesen: {r.stderr.strip()}")
    return float(r.stdout.strip())


def film(k):
    """Kurzfilm: kein Song, die Zeit kommt aus den Shots, der Ton aus den Clips."""
    return k["art"] == "kurzfilm"


def gesamtdauer(k):
    return shots()[-1]["ende"] if film(k) else songdauer(k)


def sprecher(s, sichtbar=False):
    """Sprechende Figuren in der Reihenfolge ihrer ersten Zeile. Daraus werden (S1), (S2) …"""
    return list(dict.fromkeys(z["figur"] for z in s.get("dialog") or [] if not (sichtbar and z.get("off"))))


def sprechdauer(k, zeilen):
    """Geschätzte Cliplänge für Dialog. Die Werte stehen in projekt.json unter „sprechen“ und werden im Pilot nachgestellt."""
    w, wechsel = k["sprechen"], sum(a["figur"] != b["figur"] for a, b in zip(zeilen, zeilen[1:]))
    return round(w["start_s"] + w["wort_s"] * sum(len(z["text"].split()) for z in zeilen) + w["wechsel_s"] * wechsel + w["ende_s"], 2)


def tonspuren(k, s):
    """Audiodateien eines Clips in Ladereihenfolge. Musikvideo: der Schnitt aus dem Song. Kurzfilm: je Sprecher die Stimmprobe."""
    if not film(k):
        return [s["audio"]]
    return [d for f in sprecher(s) if (d := (k["figuren"][f].get("stimme") or {}).get("datei"))]


def songdauer(k):
    return k["song"]["dauer_s"] or dauer(projektdatei(k["song"]["mix"], "song.mix"))


def projektdatei(rel, feld):
    if not rel:
        fehler(f"projekt.json: {feld} ist nicht gesetzt")
    p = ROOT / rel
    if not p.exists():
        fehler(f"{feld}: {rel} gibt es nicht")
    return p


def stems(k):
    o = k["song"]["stems_ordner"]
    return sorted(p for p in projektdatei(o, "song.stems_ordner").iterdir() if p.suffix.lower() in (".wav", ".flac", ".mp3", ".aif", ".aiff")) if o else []


def tc(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def shots():
    # Storyboards aus der Zeit vor dem Kurzfilm-Modus haben diese Felder noch nicht
    return [{"dialog": [], "geraeusche": "", **s} for s in lies_json("Storyboard/storyboard.json")["shots"]]


def bilddatei(k, name):
    """Pfad eines Bilds aus seinem Namen: SET_, PROP_ und Startbilder liegen im Bilder-Ordner, alles andere bei den Figuren."""
    name = name if name.lower().endswith((".png", ".jpg", ".jpeg", ".webp")) else name + ".png"
    if "/" in name:
        return name
    ordner = "bilder" if name.startswith(("SET_", "PROP_")) or re.match(r"^[A-Z]\w*_start\.", name) else "figuren"
    return f"{k['ordner'][ordner]}/{name}"


def sets(s):
    """Set-Bilder eines Shots als Liste: Hauptansicht zuerst, dann eine Gegenansicht."""
    return [s["set"]] if isinstance(s["set"], str) else list(s["set"] or [])


def lizenz_hinweise(k):
    """Was vor dem Rendern und Veröffentlichen noch offen ist. Entscheiden muss der Nutzer."""
    if not k["lizenzen"]:
        return ["In projekt.json steht noch keine Lizenz. Für Bild-KI, Video-KI und Musik eintragen."]
    fragen = {"gilt_in_meinem_land": "gilt sie in meinem Land", "veroeffentlichen": "darf ich veröffentlichen", "geld_verdienen": "darf ich damit Geld verdienen"}
    aus = []
    for x in k["lizenzen"]:
        name = f"{x.get('fuer', '?')} ({x.get('name', '?')})"
        aus += [f"{name}: {f} – {'NEIN' if x.get(feld) is False else 'noch offen'}" for feld, f in fragen.items() if x.get(feld) is not True]
        aus += [f"{name}: {feld} fehlt" for feld in ("link", "geprueft_am") if not x.get(feld)]
    return aus


def cliplaenge(k, schnitt_s):
    """Renderlänge: fest, oder Schnittlänge + zugabe_s (dann mindestens min_s, höchstens laenge_s)."""
    c = k["clip"]
    return c["laenge_s"] if c["zugabe_s"] is None else round(min(c["laenge_s"], max(c["min_s"], schnitt_s + c["zugabe_s"])), 2)
