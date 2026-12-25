"""Kurzfilm: Hat die Figur gesagt, was im Drehbuch steht? Whisper hört den Clipton ab und vergleicht Wort für Wort.

  python dialog_pruefen.py [S08 Clips/S08_00001.mp4 …]       ohne Angabe: alle Clips mit Dialog
Findet fehlende, abgeschnittene und erfundene Wörter und nennt eine Schnittstelle kurz nach dem letzten Wort.
Ergebnis: Clips/_Pruefung/<Clip>_dialog.json. Whisper verhört sich auch, deshalb Auffälliges immer selbst anhören."""
import re
import subprocess
import sys
from difflib import SequenceMatcher

import numpy as np

import mv
from clip_pruefen import finde, shot_nr

NACH_ZEILE_S = .3


def woerter(text):
    return re.findall(r"\w+", text.lower().replace("ß", "ss"))


def vergleiche(soll, gehoert, dauer):
    """soll: Text aus dem Drehbuch. gehoert: [{"start", "ende", "wort"}]. Zusammengesetzte Wörter zählen auch getrennt geschrieben."""
    a, b = woerter(soll), [w for x in gehoert for w in woerter(x["wort"])]
    fehlt, zuviel = [], []
    for art, i, j, m, n in SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if art != "equal" and "".join(a[i:j]) != "".join(b[m:n]):
            fehlt += a[i:j]
            zuviel += b[m:n]
    m = {"soll": soll, "gehoert": " ".join(x["wort"] for x in gehoert), "treffer_pct": round(100 * (1 - len(fehlt) / len(a))) if a else None, "fehlt": fehlt, "zuviel": zuviel, "hinweise": []}
    if gehoert:
        m.update(erstes_wort_s=gehoert[0]["start"], letztes_wort_s=gehoert[-1]["ende"], schnitt_ab_s=round(min(dauer, gehoert[-1]["ende"] + NACH_ZEILE_S), 2))
    if a and not gehoert:
        m["hinweise"].append("keine Sprache gehört")
    elif fehlt:
        m["hinweise"].append(f"fehlt oder anders: {' '.join(fehlt)}")
    if zuviel:
        m["hinweise"].append(f"zusätzlich oder anders: {' '.join(zuviel)}")
    if a and gehoert and dauer - gehoert[-1]["ende"] < .25:
        m["hinweise"].append("Dialog reicht bis ans Clipende, vielleicht abgeschnitten")
    return m


def ton(datei):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(datei), "-vn", "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32)


def main():
    k, sb = mv.konfig(), {s["nr"]: s for s in mv.shots()}
    if not mv.film(k):
        mv.fehler("Dieses Skript gehört zum Kurzfilm (projekt.json: art)")
    clips = finde(sys.argv[1:]) if sys.argv[1:] else [p for nr, s in sb.items() if s["dialog"] and mv.clips(nr) for p in finde([nr])]
    if not clips:
        mv.fehler("Keine Clips mit Dialog gefunden")
    from transcribe_regions import lade_modell
    modell = lade_modell(k)
    for p in clips:
        y, s = ton(p), sb.get(shot_nr(p))
        if not s:
            mv.fehler(f"{p.name}: kein Shot im Storyboard")
        worte = []
        if len(y) and np.sqrt((y ** 2).mean()) > 1e-3:     # bei Stille erfindet Whisper Sätze
            segs, _ = modell.transcribe(y, language=k["sprache"], beam_size=5, word_timestamps=True, vad_filter=False, condition_on_previous_text=False)
            worte = [{"start": round(float(w.start), 2), "ende": round(float(w.end), 2), "wort": w.word.strip()} for g in segs for w in (g.words or [])]
        m = vergleiche(" ".join(z["text"] for z in s["dialog"]), worte, len(y) / 16000)
        mv.schreib_json(f"Clips/_Pruefung/{p.stem}_dialog.json", m)
        print(f"{p.name}: {'; '.join(m['hinweise']) or 'Text stimmt'}" + (f". Schnitt frühestens bei {m['schnitt_ab_s']} s" if worte and s["dialog"] else ""), flush=True)


if __name__ == "__main__":
    main()
