"""Baut Drehbuch/DREHBUCH.md: eine Datei mit allem, was pro Clip zum Rendern gebraucht wird.
Quellen: Storyboard/storyboard.json (Shots, Zeiten, Referenzen, Audio),
         Drehbuch/szenen/Sxx.md  (Szenenbeschreibung für den H3 Prompt Writer, bis 8000 Zeichen),
         Drehbuch/prompts/Sxx.txt (fertiger H3-Prompt aus dem Tool).
Fehlt eine Datei, steht dort „offen“."""
import json
from pathlib import Path

ROOT = Path(__import__("os").environ.get("MV_PROJEKT", ".")).resolve()  # Projektordner (Umgebungsvariable MV_PROJEKT); DB = ROOT / "Drehbuch"
SB = json.loads((ROOT / "Storyboard" / "storyboard.json").read_text(encoding="utf-8"))
fmt = lambda t: f"{int(t // 60)}:{t % 60:05.2f}".replace(".", ",")
import sys; sys.path.insert(0, str(Path(__file__).parent))
from h3_refs import pictures

# 14.11.2026: S04/S05 alte Clips mit Maul ohne Stimme, neuer Prompt da.
# 21.11.2026: Sichtung des Nutzers (Clips/_Pruefung/Auswahl.md), Grund je Shot
# 22.11.2026: alle 10 neu gerendert (Clips/neu render/), Abnahme in Drehbuch/Abnahme-Clips-Neurender.md,
# Auswahl des Nutzers in Clips/_Pruefung/Auswahl-Neurender.md (bei allen 10 wie Claudes Empfehlung). Damit ist nichts mehr neu zu rendern.
NEU_RENDERN = {}
# 3. Runde (27.11.2026, CachyOS, RTX 3060 Ti), Clips in Clips/neu render 3/, Abnahme Drehbuch/Abnahme-Clips-Neurender-3.md
NEU3_ABGENOMMEN = {"S02": "3. Runde, abgenommen: V1 (Clips/neu render 3/) – spielt mit beiden Händen, auch in der Fernsehwand (S36)",
                   "S05": "3. Runde, abgenommen: V6 (Clips/neu render 3/S05_00006) – nur 0–5,67 s, danach geht das Maul auf; S06 beginnt dafür schon bei 0:28,50"}
# Neu-Renders: Shot → (Variante, Hinweis für den Schnitt); die Clips liegen in Clips/neu render/
NEU_ABGENOMMEN = {"S02": (1, ""), "S04": (3, ""), "S05": (2, ""), "S06": (4, ""),
                  "S08": (4, "0–3,6 s auf 3,77 s dehnen, Kick-Shake in Resolve"), "S14": (4, ""),
                  "S15": (3, "0–4,6 s auf 5,67 s dehnen, dann ist die Schürze immer zu sehen"),
                  "S19": (1, "auch für S20; „Nur 3 Dollar!“ in Resolve auf die Tafeln"), "S21": (1, ""), "S32": (1, "")}
# Abgenommen: Shot → (Variante, Quellsekunde im Schnitt)
ABGENOMMEN = {"S03": (3, 0), "S07": (2, 0.5), "S09": (1, 0), "S10": (1, 0.1), "S11": (4, 0), "S12": (2, 0), "S13": (1, 0),
              "S16": (4, 0), "S17": (4, 0.3), "S18": (3, 0), "S22": (1, 0), "S24": (4, 0), "S25": (2, 0.4), "S26": (1, 0), "S27": (2, 0),
              "S28": (2, 0), "S29": (1, 0), "S30": (2, 0), "S31": (1, 0), "S33": (2, 0), "S37": (1, 0), "S38": (1, 0), "S40": (1, 0),
              "S41": (4, 0.4), "S42": (1, 0)}

def status(nr):
    if nr in NEU_RENDERN: return NEU_RENDERN[nr]
    if nr in NEU3_ABGENOMMEN: return NEU3_ABGENOMMEN[nr]
    if nr in NEU_ABGENOMMEN:
        v, h = NEU_ABGENOMMEN[nr]
        return f"neu gerendert, abgenommen: V{v} (Clips/neu render/)" + (f" – {h}" if h else "")
    if nr in ABGENOMMEN:
        v, ab = ABGENOMMEN[nr]
        return f"abgenommen: V{v}" + (f" ab {str(ab).replace('.', ',')} s" if ab else "")
    sz, pr = DB / "szenen" / f"{nr}.md", DB / "prompts" / f"{nr}.txt"
    n = len(list((ROOT / "Clips").glob(f"{nr}_*.mp4"))) + len(list((ROOT / "Clips" / nr).glob("*.mp4")))
    if n: return f"gerendert ({n} Varianten)"
    if pr.exists(): return "Prompt da"
    if sz.exists(): return "Szene da"
    return "offen"

def main():
    shots = SB["shots"]; clips = [s for s in shots if s["art"] == "V"]
    out = ["# Drehbuch – The Lonely Banjo Man (Channel 350 + Sumpf-Rave)", "",
           "Stand: wird von `_tools/scripts/build_drehbuch.py` erzeugt. Nicht von Hand editieren: Szenen stehen in `Drehbuch/szenen/`, Prompts in `Drehbuch/prompts/`.", "",
           "**Video:** MiniMax H3, Ref2Video, 10 s pro Clip, 1920×1080, 48 fps. Im Schnitt wird ab Clipsekunde 0 genommen, höchstens 9 s.",
           "**Prompt Writer:** Modus **Reference**, Bilder und Audio in genau der Reihenfolge unten laden. Dieselbe Reihenfolge in ComfyUI.",
           "**Audio:** Lipsync-Clips bekommen den reinen Lead-Vocal-Stem (`Audio\\Vocals\\`), alle anderen den Mix (`Audio\\`). Jeweils 10 s ab Shotbeginn, ohne Vorlauf.",
           "**Ton im Schnitt:** nur der Song, Clip-Ton stumm. Zeiten unten im Stem-Raster; die MP3 läuft 0,029 s (1,4 Frames) später.",
           "**Clips speichern:** `<Projektordner>\\Clips\\Sxx\\`, `filename_prefix` = Shotnummer (z. B. `S05`). Nichts löschen.", "",
           "Status: offen · Szene da · Prompt da · gerendert · abgenommen · neu rendern", "",
           "| Clip | Sendung | Im Song | Bilder | Audio | Lipsync | Status |", "|---|---|---|---|---|---|---|"]
    for s in clips:
        out.append(f"| {s['nr']} | {s['sendung']} | {fmt(s['start'])}–{fmt(s['ende'])} | {len(pictures(s))} | {'Vocals' if s['lipsync'] else ('Mix' if 'Instrumental' not in s['audio'] else 'Instrumental')} | {s['lipsync'] or '–'} | {status(s['nr'])} |")
    out += ["", "**Ohne eigenen Clip (nur Schnitt):** " + " · ".join(
        f"{s['nr']} ({s['bild']}" + (f"; aus {s['quelle']['clip']}, Clipsekunde {s['quelle']['von']}–{s['quelle']['bis']}" if s['quelle'] else "") + ")"
        for s in shots if s["art"] != "V"), ""]
    for s in clips:
        nr = s["nr"]
        out += ["---", "", f"## {nr} – {s['sendung']}: {s['bild']}", "",
                f"**Im Schnitt:** {fmt(s['start'])}–{fmt(s['ende'])} ({s['dauer']:.2f} s, Takt {s['takt_von']}–{s['takt_bis']}) → Clipsekunde 0,00–{s['dauer']:.2f}".replace(".", ","),
                *([f"**Wird außerdem genutzt für:** " + ", ".join(f"{o['nr']} (Clipsekunde {o['quelle']['von']:.2f}–{o['quelle']['bis']:.2f})".replace(".", ",") for o in shots if o['quelle'] and nr in o['quelle']['clip'])] if any(o['quelle'] and nr in o['quelle']['clip'] for o in shots) else []),
                f"**Kamera:** {s['kamera']} · **Lipsync:** {s['lipsync'] or 'nein'} · **Status:** {status(nr)}", "",
                "**Bilder (in dieser Reihenfolge laden):**"]
        for i, (folder, f) in enumerate(pictures(s), 1):
            out.append(f"{i}. `{folder}\\{f}`")
        out += ["", f"**Audio:** `{s['audio'].replace('/', chr(92))}`", ""]
        sz = DB / "szenen" / f"{nr}.md"; pr = DB / "prompts" / f"{nr}.txt"
        out += ["**Szenenbeschreibung (Creative Brief für den Prompt Writer):**", ""]
        out += (["```", sz.read_text(encoding="utf-8").strip(), "```"] if sz.exists() else ["*offen*"]) + [""]
        out += ["**H3-Prompt (aus dem Prompt Writer, so in ComfyUI einfügen):**", ""]
        out += (["```", pr.read_text(encoding="utf-8").strip(), "```"] if pr.exists() else ["*offen*"]) + ["", "**Notiz:**", ""]
    (DB / "DREHBUCH.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(len(clips), "Clips")

if __name__ == "__main__":
    main()
