"""Baut einen kleinen erfundenen Kurzfilm ohne Song und lässt die Skripte darin laufen. Dauert etwa eine halbe Minute.

  python tools/test_kurzfilm.py [Zielordner] [--whisper <Modell oder Modellordner>]
Mit --whisper spricht eine Windows-Stimme den Dialog, und dialog_pruefen.py hört ihn wirklich ab (nur Windows, braucht eine deutsche Stimme)."""
import json
import re
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import numpy as np
import soundfile as sf

import test_skill as t
from test_skill import SKRIPTE, bild, js, lauf, zugleich

GELADEN, SR = [], 48000


def writer():
    """Stellt den Prompt Writer nach: gibt den Dialog aus dem Brief zurück."""
    class H(BaseHTTPRequestHandler):
        def do_POST(self):
            body = self.rfile.read(int(self.headers["Content-Length"]))
            a = {}
            if self.path.endswith("upload"):
                GELADEN.append(re.search(rb'filename="(.*?)"', body)[1].decode())
            else:
                b = json.loads(body)
                zeilen = re.findall(r"<d>.*?</d>", b["creative_brief"])
                if self.path.endswith("refine"):
                    assert ("Dialogue: keep every <d>" in b["instruction"]) == bool(zeilen) and "only sound is <Audio 1>" not in b["instruction"], b["instruction"]
                    zeilen = [f"(S{i}) says: {z}" for i, z in enumerate(zeilen, 1)]
                else:
                    zeilen = zeilen[:1]
                a = {"prompt": "detailed_description: Flat, ungraded, low contrast. [Shot 1] <Picture 1> (P1) stays. " + " ".join(zeilen) + "\noverall_soundscape: Soft room tone.\nnon_diegetic_music: N/A"}
            d = json.dumps(a).encode()
            self.send_response(200)
            self.send_header("Content-Length", str(len(d)))
            self.end_headers()
            self.wfile.write(d)

        def log_message(self, *a):
            pass
    s = ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{s.server_port}"


def ton(pfad, sek, hz):
    p = t.P / pfad
    p.parent.mkdir(parents=True, exist_ok=True)
    sf.write(p, .3 * np.sin(2 * np.pi * hz * np.arange(int(sek * SR)) / SR), SR)


def clip(ziel, sek, audio=None):
    a = ["-i", str(audio), "-af", "apad", "-c:a", "aac"] if audio else []
    (t.P / ziel).parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "48", "-i", str(t.P / "Referenzbilder/S02_start.png"), *a, "-vf", "zoompan=z='1+0.0004*on':d=1:s=1920x1080:fps=48,format=yuv420p",
                    "-t", str(sek), "-c:v", "libx264", "-preset", "ultrafast", str(t.P / ziel)], check=True)


def sprich(text, ziel):
    """Deutsche Windows-Stimme. Text über die Umgebung, damit Umlaute und Anführungszeichen heil bleiben."""
    ps = ("Add-Type -AssemblyName System.Speech; $s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
          "$v = $s.GetInstalledVoices() | ? { $_.VoiceInfo.Culture.Name -eq 'de-DE' } | select -First 1; if (-not $v) { exit 3 }; "
          "$s.SelectVoice($v.VoiceInfo.Name); $s.SetOutputToWaveFile($env:SPRICH_ZIEL); $s.Speak($env:SPRICH_TEXT); $s.Dispose()")
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True, env={**t.os.environ, "SPRICH_TEXT": text, "SPRICH_ZIEL": str(ziel)})


def main():
    args, modell = sys.argv[1:], None
    if "--whisper" in args:
        i = args.index("--whisper")
        modell = args[i + 1]
        del args[i:i + 2]
    t.P = P = Path(args[0]).resolve() if args else Path(tempfile.mkdtemp()) / "film"
    assert not P.exists(), f"{P} gibt es schon"

    lauf("projekt_anlegen.py", P, "Die Suppe", "--kurzfilm", ordner=SKRIPTE)
    assert not (P / "Song").exists() and not (P / "Timeline").exists() and (P / "Ton/TONPLAN.md").exists() and (P / "Konzepte/GESCHICHTE.md").exists() and (P / "_tools/references/kurzfilm.md").exists()
    assert (P / "Storyboard/shots.json").exists() and (P / "Drehbuch/PILOT.md").exists()
    lauf("projekt_anlegen.py", P, "Die Suppe", "--kurzfilm", ordner=SKRIPTE, soll=1)
    k = js("projekt.json")
    assert k["art"] == "kurzfilm" and k["sprechen"]["wort_s"] == .28
    k["figuren"] = {"LISA": {"beschreibung": t.LISA, "bilder": ["LISA_portrait"], "mund_offen": "LISA_mund", "mund_art": "klappmaul"},
                    "OTTO": {"beschreibung": "a tall wooden puppet with a green coat", "bilder": ["OTTO_portrait"]}}
    k["writer"] = {"url": writer(), "modell": "ollama::test", "thinking": False}
    js("projekt.json", k)

    # Storyboard: Fehler, die beim Dialog abbrechen müssen
    d = [{"figur": "LISA", "text": "Wo warst du?", "wie": "quietly, tired", "geste": "looks up from the pot"}, {"figur": "OTTO", "text": "Nur kurz am See."}]
    s = [{"nr": "S01", "dauer": 4, "szene": "Küche", "zweck": "Ort", "bild": "Die leere Küche", "set": "SET_kueche", "geraeusche": "Topf blubbert"},
         {"nr": "S02", "szene": "Küche", "zweck": "er lügt", "bild": "Beide am Tisch", "figuren": ["LISA", "OTTO"], "set": "SET_kueche", "dialog": d},
         {"nr": "S03", "dauer": 5, "szene": "Küche", "zweck": "sie weiß es", "bild": "Lisa hört zu", "figuren": ["LISA"], "set": "SET_kueche", "dialog": [{"figur": "OTTO", "text": "Es war schön dort.", "off": True}]},
         {"nr": "S04", "dauer": 3, "szene": "Titel", "zweck": "Ende", "bild": "Titelgrafik", "art": "G"}]
    for falsch, meldung in (({"dialog": [{"figur": "LISA", "text": "Na ja..."}]}, "Satzzeichen"), ({"dialog": [{"figur": "LISA", "text": "Hallo"}]}, "Satzzeichen"), ({"figuren": ["LISA"]}, "nicht im Bild"),
                            ({"dialog": [{"figur": "EVA", "text": "Hallo."}]}, "steht nicht in"), ({"dialog": []}, "dauer in Sekunden fehlt")):
        js("Storyboard/shots.json", {"shots": [s[0], {**s[1], **falsch}, *s[2:]]})
        assert meldung in (a := lauf("build_storyboard.py", soll=1)), a
    lang = {**s[2], "dialog": [{"figur": "OTTO", "text": "Wort " * 60 + "Ende.", "off": True}]}
    js("Storyboard/shots.json", {"shots": [*s[:2], lang, s[3]]})
    a = lauf("build_storyboard.py")
    assert "Zeilen kürzen oder teilen" in a and "S02: LISA hat noch keine Stimme" in a, a
    k["figuren"]["LISA"]["stimme"] = {"datei": "Stimmen/LISA.wav", "beschreibung": "a warm low female voice, slow"}
    k["figuren"]["OTTO"]["stimme"] = {"beschreibung": "a thin high male voice, hurried"}
    js("projekt.json", k)
    js("Storyboard/shots.json", {"shots": s})
    a = lauf("build_storyboard.py")
    assert "Länge" in a and "HINWEISE" not in a, a
    lauf("build_storyboard.py", "--audio", soll=1)
    r = js("Storyboard/storyboard.json")["shots"]
    # 7 Wörter, ein Wechsel: 0,5 + 1,96 + 1,2 + 1
    assert abs(r[1]["dauer"] - 4.66) < .03 and r[1]["audio"] is None and r[1]["clip_s"] >= r[1]["dauer"], r[1]
    gesamt, ab2 = r[-1]["ende"], r[1]["start"]
    liste = (P / "Storyboard/SHOTLISTE.md").read_text(encoding="utf-8")
    assert "Wo warst du?" in liste and "S01 0:00.00: Topf blubbert" in liste, liste

    # Animatic: Probestimme liegt genau unter ihrem Shot
    ton("Ton/probe/S02.wav", 2, 440)
    lauf("build_animatic.py")
    probe = lambda: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(P / "Storyboard/Animatic.mp4"), "-ac", "1", "-ar", "8000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    y, laut = probe(), lambda y, a, b: float(np.abs(y[int(a * 8000):int(b * 8000)]).max())
    assert abs(len(y) / 8000 - gesamt) < .1 and laut(y, 0, ab2 - .1) < .01 < .2 < laut(y, ab2 + .1, ab2 + 1.8) and laut(y, ab2 + 2.2, gesamt) < .01

    # Bilder, Briefs, Prompts
    lauf("bildprompts.py", "neu", "--startbilder")
    kopf = (P / "Bildprompts/startbilder/S02_Start.md").read_text(encoding="utf-8")
    assert "lipsync: ja" in kopf and "maul: zu" in kopf, kopf[:500]
    assert "lipsync: nein" in (P / "Bildprompts/startbilder/S03_Start.md").read_text(encoding="utf-8")
    for f in ("Charaktere/LISA_portrait.png", "Charaktere/LISA_mund.png", "Charaktere/OTTO_portrait.png"):
        bild(f, (900, 1200), (176, 178, 180))
    for f in ("SET_kueche", "S01_start", "S02_start", "S03_start"):
        bild(f"Referenzbilder/{f}.png", (1920, 1080), (150, 155, 145))
    ton("Stimmen/LISA.wav", 4, 220)
    grund = {"ort": "The two puppets sit at the table.", "summary": "A quiet talk.", "action": "0.0-5.0s: they sit.", "camera": "static", "sound": "a softly boiling pot"}
    js("Drehbuch/clipdaten.json", {n: grund for n in ("S01", "S02", "S03")})
    lauf("build_szenen.py")
    b1, b2, b3 = ((P / f"Drehbuch/szenen/S0{i}.md").read_text(encoding="utf-8") for i in (1, 2, 3))
    assert "<d>[German] Wo warst du?</d>" in b2 and "LISA (S1) looks up from the pot and says quietly, tired:" in b2 and "OTTO (S2) says: <d>[German] Nur kurz am See.</d>" in b2, b2
    assert "<Audio 1>: reference - only the voice timbre of LISA (S1)" in b2 and "LISA with the mouth open" in b2 and "Only <Audio 1>" not in b2 and "No music" in b2
    assert "off-screen voiceover" in b3 and "LISA: listens, the mouth stays fully closed" in b3 and "<Audio" not in b3 and "mouth open" not in b3, b3
    assert "Audio 1" not in b1 and "DIALOGUE" not in b1 and "boiling pot" in b1, b1
    assert "\n\n\n" not in b1 + b2 + b3
    lauf("h3_prompt_writer.py", "S01", "S02", "S03")
    assert [g for g in GELADEN if g.endswith(".wav")] == ["LISA.wav"], GELADEN
    p2 = P / "Drehbuch/prompts/S02.txt"
    gut = p2.read_text(encoding="utf-8")
    assert "(S1)" in gut and "(P1)" not in gut
    assert "fully_copy" not in lauf("h3_prompt_writer.py", "--check")
    for alt, neu, meldung in (("Nur kurz am See.", "Nur kurz am Meer.", "Zeile fehlt oder ist verändert"), ("N/A", "Slow piano.", "Musik im Clip"), ("Flat,", "<Audio 1>: fully_copy. Flat,", "als Kopie markiert")):
        p2.write_text(gut.replace(alt, neu), encoding="utf-8")
        assert meldung in (a := lauf("h3_prompt_writer.py", "--check", "S02", soll=1)), a
    p2.write_text(gut, encoding="utf-8")

    # Clips, Sichtung, Drehbuch
    text = " ".join(z["text"] for z in d)
    if modell:
        zugleich((sprich, text, P / "richtig.wav"), (sprich, "Wo warst du? Nur kurz im Wald bei Oma.", P / "falsch.wav"))
    else:
        ton("richtig.wav", 3, 440)
        ton("falsch.wav", 3, 300)
    zugleich((clip, "Clips/S02_00001.mp4", 6, P / "richtig.wav"), (clip, "Clips/S02_00002.mp4", 6, P / "falsch.wav"), (clip, "Clips/S02_00003.mp4", 6))
    zugleich(*((lauf, "clip_pruefen.py", f"Clips/S02_0000{i}.mp4") for i in (1, 2, 3)))
    m = [js(f"Clips/_Pruefung/S02_0000{i}_messung.json") for i in (1, 2, 3)]
    assert not m[0]["hinweise"] and any("Tonspur fehlt" in h for h in m[2]["hinweise"]), m
    if modell:
        k["whisper"] = {"modell": modell, "geraet": "cpu"}
        js("projekt.json", k)
        a = lauf("dialog_pruefen.py")
        print(a)
        x, z = (js(f"Clips/_Pruefung/S02_0000{i}_dialog.json") for i in (1, 2))
        assert x["treffer_pct"] == 100 and not x["zuviel"] and "see" in z["fehlt"] and "wald" in z["zuviel"], (x, z)
        assert "keine Sprache gehört" in a
    (P / "Clips/S02_00003.mp4").unlink()
    js("Drehbuch/befunde.json", {"S02": {"empfehlung": "V1", "text": "V1", "ampel": "gruen", "befund": ["ruhig"], "varianten": {"V1": "gut", "V2": "falscher Text"}, "aenderungen": []}})
    assert "S02 2 Varianten" in lauf("build_sichtung.py")
    assert "Wo warst du?" in (P / "Clips/_Pruefung/Sichtung/shots.js").read_text(encoding="utf-8")
    js("Drehbuch/status.json", {"S02": {"status": "abgenommen", "variante": "V1"}})
    lauf("build_drehbuch.py")
    db = (P / "Drehbuch/DREHBUCH.md").read_text(encoding="utf-8")
    assert "**LISA:** Wo warst du?" in db and "**OTTO (Off):**" in db and "`Stimmen/LISA.wav`" in db and "keine Datei laden" in db and "Song" not in db, db[:900]
    assert "1× Clip" in lauf("build_animatic.py") and laut(probe(), ab2 + .3, ab2 + 2) > .02

    # Schnitt in Filmlänge
    v = P / "Schnitt/film.mp4"
    v.parent.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=0x707070:s=640x360:r=48:d={gesamt}", "-f", "lavfi", "-i", f"sine=440:r=48000:d={gesamt}", "-preset", "ultrafast", str(v)], check=True)
    a = lauf("schnitt_pruefen.py", v, "--export")
    assert "LUFS" in a and "Länge weicht" not in a and "Song" not in a, a

    # Textvergleich ohne Whisper
    from dialog_pruefen import vergleiche
    w = lambda *x: [{"start": i * .4, "ende": i * .4 + .3, "wort": y} for i, y in enumerate(x)]
    assert not vergleiche("Das Haustürschloss ist groß.", w("Das", "Haustür", "Schloss", "ist", "gross."), 6)["hinweise"]
    x = vergleiche("Wo warst du?", w("Wo", "warst"), .75)
    assert x["fehlt"] == ["du"] and any("Clipende" in h for h in x["hinweise"]) and x["schnitt_ab_s"] == .75, x
    assert vergleiche("Hallo.", [], 5)["hinweise"] == ["keine Sprache gehört"] and vergleiche("", w("Danke"), 5)["zuviel"] == ["danke"]
    print("\nAlles bestanden." + (f" Beispielprojekt: {P}" if args else ""))


if __name__ == "__main__":
    t.os.environ["PYTHONDONTWRITEBYTECODE"], sys.dont_write_bytecode = "1", True
    sys.path.insert(0, str(SKRIPTE))
    main()
