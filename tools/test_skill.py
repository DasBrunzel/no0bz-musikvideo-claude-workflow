"""Baut ein kleines erfundenes Projekt und lässt jedes Skript des Skills darin laufen. Dauert etwa eine Minute.

  python tools/test_skill.py [Zielordner]      mit Zielordner bleibt das Beispielprojekt zum Ansehen liegen (der Ordner muss neu sein)
Whisper und der echte Prompt Writer laufen nicht mit; der Prompt Writer wird durch einen kleinen lokalen Server ersetzt."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw

SKRIPTE = Path(__file__).resolve().parent.parent / "plugins/no0bz-video-workflow/skills/no0bz-video-workflow/scripts"
P = None
LISA = "a handmade felt puppet with round grey button eyes, a red knitted cap and a blue apron"


def lauf(skript, *args, soll=0, ordner=None):
    r = subprocess.run([sys.executable, str((ordner or P / "_tools/scripts") / skript), *map(str, args)], capture_output=True, text=True, encoding="utf-8",
                       env={**os.environ, "MV_PROJEKT": str(P), "PYTHONDONTWRITEBYTECODE": "1"})
    aus = r.stdout + r.stderr
    assert r.returncode == soll, f"{skript} {args}: Code {r.returncode} statt {soll}\n{aus}"
    assert "Traceback" not in aus, aus
    print("ok ", skript, *args)
    return aus


def zugleich(*aufrufe):
    """Unabhängige Schritte nebeneinander, höchstens drei zugleich."""
    with ThreadPoolExecutor(3) as t:
        return [f.result() for f in [t.submit(a[0], *a[1:]) for a in aufrufe]]


def js(pfad, daten=None):
    p = P / pfad
    if daten is None:
        return json.loads(p.read_text(encoding="utf-8"))
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(daten, ensure_ascii=False, indent=1), encoding="utf-8")


def song():
    """24 s bei 120 BPM, Eins bei 0,5 s, Stimme 8,5–11 und 13–15 s, Mix 0,2 s später als die Stems."""
    sr = 22050
    t = np.arange(24 * sr) / sr
    kick, bass, stimme = np.zeros_like(t), .15 * np.sin(2 * np.pi * 55 * t), np.zeros_like(t)
    for s in np.arange(.5, 23.9, .5):
        i = int(s * sr)
        n = min(3000, len(t) - i)
        kick[i:i + n] += .7 * np.sin(2 * np.pi * 60 * t[:n]) * np.exp(-t[:n] * 40)
    for a, b in ((8.5, 11), (13, 15)):
        m = (t >= a) & (t < b)
        stimme[m] = .3 * np.sin(2 * np.pi * 220 * t[m]) * (.6 + .4 * np.sin(2 * np.pi * 4 * t[m]))
    (P / "Song/stems").mkdir(parents=True, exist_ok=True)
    for n, y in (("drums", kick), ("bass", bass), ("gesang", stimme)):
        sf.write(P / f"Song/stems/{n}.wav", y, sr)
    sf.write(P / "Song/mix.wav", np.pad(kick + bass + stimme, (int(.2 * sr), 0))[:len(t)] * .8, sr)


def bild(pfad, groesse, farbe):
    p = P / pfad
    p.parent.mkdir(parents=True, exist_ok=True)
    im = Image.new("RGB", groesse, farbe)
    d, (b, h) = ImageDraw.Draw(im), groesse
    d.rectangle([b * .3, h * .3, b * .6, h * .9], fill=(150, 110, 90))
    d.ellipse([b * .37, h * .12, b * .53, h * .38], fill=(190, 170, 140))
    im.save(p)


def writer():
    class H(BaseHTTPRequestHandler):
        def do_POST(self):
            body = self.rfile.read(int(self.headers["Content-Length"]))
            if self.path.endswith("upload"):
                a = {}
            elif self.path.endswith("generate"):
                a = {"prompt": "[Shot 1] cinematic view of <Picture 1>. [Shot 2] Footsteps are heard."}
            else:
                assert "ungraded" in json.loads(body)["instruction"]
                a = {"prompt": "[Shot 1] `<Picture 1>` stays still. Flat, ungraded, low contrast. No film grain."}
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


def graph(prompt, turbo):
    """Kleiner ComfyUI-Graph wie im echten Workflow: Schalter für die Schritte, gerechnete Größe, zweiter Sampler vom Upscaler."""
    n = lambda typ, **e: {"class_type": typ, "inputs": e}
    return {"1": n("UNETLoader", unet_name="h3_test.safetensors"), "2": n("LoraLoaderModelOnly", lora_name="h3_turbo.safetensors", strength_model=1.0 if turbo else 0, model=["1", 0]),
            "3": n("ImpactIfNone", **({"any_input": ["4", 0]} if turbo else {})), "4": n("easy string", value="AN"), "5": n("easy int", value=10), "6": n("easy int", value=20),
            "7": n("ComfySwitchNode", switch=["3", 1], on_false=["6", 0], on_true=["5", 0]), "8": n("BasicScheduler", steps=["7", 0], model=["2", 0]), "9": n("RandomNoise", noise_seed=12345678901234567890),
            "10": n("Rechner", a=1), "11": n("easy showAnything", text="640", anything=["10", 0]), "12": n("easy showAnything", text="352", anything=["10", 1]), "13": n("PrimitiveStringMultiline", value=prompt),
            "14": n("MiniMaxH3ReferenceToVideo", prompt=["13", 0], width=["10", 0], height=["10", 1], ref_image_size="match"), "15": n("CFGGuider", model=["2", 0]),
            "16": n("SamplerCustomAdvanced", noise=["9", 0], guider=["15", 0], sigmas=["8", 0], latent_image=["14", 1]),
            "17": n("RandomNoise", noise_seed=7), "18": n("SamplerCustomAdvanced", noise=["17", 0], latent_image=["19", 0]), "19": n("LTXVLatentUpsampler", samples=["16", 0])}


def fuelle(pfad):
    """Platzhalter ersetzen, wie Claude es beim Ausfüllen macht."""
    t = pfad.read_text(encoding="utf-8")
    kopf, rumpf = t.split("\n---\n", 1)
    teile = re.split(r"(?=^## )", rumpf, flags=re.M)
    werte = lambda m: "a plain kitchen detail" if "Prompt" in m.string[:40] else "Küche, ruhig"
    teile = [x if "Nachbesserung" in x[:30] else re.sub(r"\{\{.*?\}\}", werte, x) for x in teile]
    if "Ohne Input" in rumpf and "inputs: []" in kopf:
        teile = [x.replace("Reference roles: Image 1 is a plain kitchen detail; Image 2 is a plain kitchen detail. ", "").replace("Reference roles: Image 1 is a plain kitchen detail. ", "") for x in teile]
    pfad.write_text(kopf + "\n---\n" + "".join(teile), encoding="utf-8")


def clip(ziel, vf, ton, sek):
    ziel.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "48", "-t", str(sek), "-i", str(P / "Referenzbilder/S02_start.png"), "-i", str(P / ton), "-vf", vf,
                    "-r", "48", "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(ziel)], check=True)


def main():
    global P
    P = Path(sys.argv[1]).resolve() if sys.argv[1:] else Path(tempfile.mkdtemp()) / "projekt"
    assert not P.exists(), f"{P} gibt es schon"
    lauf("projekt_anlegen.py", P, 'Lisa kocht "Suppe"', ordner=SKRIPTE)
    vorher = (P / "projekt.json").read_text(encoding="utf-8")
    assert "bleibt unverändert" in lauf("projekt_anlegen.py", P, "anders", ordner=SKRIPTE)
    assert (P / "projekt.json").read_text(encoding="utf-8") == vorher
    fp = P.parent / (P.name + "_fps")
    lauf("projekt_anlegen.py", fp, "Kino", "--fps", 24, ordner=SKRIPTE)
    assert json.loads((fp / "projekt.json").read_text(encoding="utf-8"))["clip"]["fps"] == 24
    assert json.loads(vorher)["clip"]["fps"] == 48
    lauf("projekt_anlegen.py", fp, "Kino", "--fps", 48, ordner=SKRIPTE, soll=1)
    lauf("projekt_anlegen.py", fp, "Kino", "--fps", 30, ordner=SKRIPTE, soll=1)
    shutil.rmtree(fp)
    song()
    k = js("projekt.json")
    k["song"].update(mix="Song/mix.wav", stems_ordner="Song/stems", gesang="Song/stems/gesang.wav", drums="Song/stems/drums.wav")
    k["raster"].update(art="takt", bpm=120, offset_s=.5)
    k["figuren"] = {"LISA": {"beschreibung": LISA, "bewegung": "She moves like a hand puppet.", "mund_art": "klappmaul", "bilder": ["LISA_portrait"], "mund_offen": "LISA_mund"}}
    k["writer"] = {"url": writer(), "modell": "ollama::test", "thinking": False}
    js("projekt.json", k)

    # Song
    zugleich((lauf, "analyze_structure.py"), (lauf, "transcribe_regions.py", "--nur-stellen"))
    pg = js("Timeline/pegel.json")
    assert abs(pg["mix_versatz_s"] - .2) < .002 and abs(pg["tempo"]["bestes_raster_bpm"] - 120) < .3, pg["tempo"]
    g = [(x["start"], x["ende"]) for x in js("Timeline/gesang.json")]
    assert len(g) == 2 and np.abs(np.array(g) - [(8.5, 11), (13, 15)]).max() <= .06, g
    lauf("build_timeline.py", soll=1)
    js("Timeline/sektionen.json", {"sektionen": [{"name": "Intro", "takt_von": 1, "takt_bis": 4, "energie": 1, "inhalt": "ruhig"}, {"name": "Strophe", "takt_von": 5, "takt_bis": 8, "energie": 3},
                                                 {"name": "Outro", "takt_von": 9, "takt_bis": 12, "energie": 2}], "stimme": [{"start": 8.5, "ende": 11, "text": "Die Suppe kocht", "sicher": "ja"}]})
    lauf("build_timeline.py")

    # Storyboard
    shots = [{"nr": "S01", "takt_von": 1, "takt_bis": 4, "sektion": "Intro", "szene": "Küche", "bild": "Die leere Küche", "set": "SET_kueche"},
             {"nr": "S02", "takt_von": 5, "takt_bis": 8, "sektion": "Strophe", "szene": "Küche", "zweck": "Lisa ist allein", "groesse": "nah", "blick": "links", "nach": {"shot": "S01", "zustand": "Topf dampft"}, "bild": "Lisa singt am Tisch", "figuren": ["LISA"], "lipsync": "LISA", "stimme_ab_s": .1, "set": ["SET_kueche", "SET_kueche_herd"],
              "props": ["PROP_loeffel"], "post": "warmes Abendlicht"},
             {"nr": "S03", "takt_von": 9, "takt_bis": 12, "sektion": "Outro", "szene": "Titel", "bild": "Titelgrafik", "art": "G"}]
    js("Storyboard/shots.json", {"shots": shots[:1] + shots[2:]})
    assert "Lücke" in lauf("build_storyboard.py", soll=1)
    js("Storyboard/shots.json", {"shots": shots})
    a = lauf("build_storyboard.py", "--audio")
    assert "ohne Zweck: S01" in a and "S02" not in a.split("HINWEISE")[1].split("Shots,")[0], a
    sys.path.insert(0, str(SKRIPTE))
    os.environ["MV_PROJEKT"], sys.dont_write_bytecode = str(P), True
    from build_storyboard import anschluesse
    r = lambda nr, **x: {"nr": nr, "art": "V", "szene": "A", "figuren": ["X"], "zweck": "z", "groesse": None, "blick": None, "bewegung": None, "nach": None, **x}
    h = anschluesse([r("S01", groesse="nah", bewegung="links>rechts"), r("S02", groesse="nah", bewegung="rechts>links", blick="links"), r("S03", figuren=["Y"], blick="links", nach={"shot": "S09", "zustand": "z"})])
    assert len(h) == 4 and [w for w in ("Einstellungsgröße", "Laufrichtung", "blicken beide", "kein früherer") if not any(w in x for x in h)] == [], h
    js("Storyboard/shots.json", {"shots": [{**shots[0], "blick": "oben"}, *shots[1:]]})
    assert "Erlaubt: links" in lauf("build_storyboard.py", soll=1)
    js("Storyboard/shots.json", {"shots": shots})
    assert "3× Tafel" in lauf("build_animatic.py")
    pegel = lambda p: float(np.abs(sf.read(P / p)[0][:44000 * 2]).max())
    assert .2 < pegel("Audio/Gesang/S02.wav") < .35 and len(sf.read(P / "Audio/Instrumental/S01.wav")[0]) == 480000

    # Set-Layout
    wand = {"b": 4.6, "t": 4.2, "h": 2.6, "boden": "#9a8b78", "wand": "#aeb3a6"}
    objekte = [{"id": "herd", "name": "Herd", "x": 1.1, "z": .35, "b": .9, "h": .9, "t": .6, "farbe": "#4d5357", "aussehen": "schwarzer Gusseisenherd"},
               {"id": "topf", "name": "Topf", "form": "zylinder", "x": 1.0, "y": .9, "z": .35, "b": .34, "h": .28, "farbe": "#b86f3a"},
               {"id": "fenster", "name": "Fenster", "x": 3.1, "y": 1.0, "z": .03, "b": 1.1, "h": 1.1, "t": .05, "farbe": "#a9c4d6"},
               {"id": "tisch", "name": "Tisch", "form": "tisch", "x": 3.0, "z": 2.1, "b": 1.5, "h": .76, "t": .9, "farbe": "#8c5f38"},
               {"id": "stuhl", "name": "Stuhl", "form": "stuhl", "x": 3.0, "z": 1.35, "b": .45, "h": .95, "t": .45, "farbe": "#a33b2e"}]
    kam = {"SET_kueche": {"pos": [2.3, 1.6, 6], "ziel": [2.3, 1, 1], "winkel": 55, "sichtbar": ["herd", "topf", "tisch"]},
           "SET_kueche_herd": {"pos": [1.9, 1.5, 2.6], "ziel": [1, 1, .3], "winkel": 52, "sichtbar": ["topf"], "unsichtbar": ["tisch"]},
           "S02": {"pos": [2.3, 1.5, 4.9], "ziel": [2.4, .95, 1], "winkel": 52, "sichtbar": ["lisa"], "zusatz": [{"id": "lisa", "name": "Lisa", "form": "figur", "x": 3, "z": 1.38, "haltung": "sitzt", "h": 1.6}]}}
    plan = {"id": "kueche", "name": "Küche", "raum": wand, "objekte": objekte, "kameras": kam, "regeln": ["Auf dem Herd steht genau ein Topf."]}
    js("Set-Layout/kueche.json", {**plan, "kameras": {**kam, "SET_kueche_herd": {**kam["SET_kueche_herd"], "unsichtbar": ["herd"], "sichtbar": ["fenster"]}}})
    a = lauf("set_layout.py", soll=1)
    assert "herd soll nicht zu sehen sein" in a and "fenster soll zu sehen sein" in a
    js("Set-Layout/kueche.json", plan)
    lauf("set_layout.py")

    # Bildprompts
    lauf("bildprompts.py", "neu", "LISA_portrait", "LISA_mund", "SET_kueche", "SET_kueche_herd", "PROP_loeffel")
    lauf("bildprompts.py", "neu", "--startbilder")
    assert "{{…}}" in lauf("bildprompts.py", "pruefen", soll=1)
    lauf("build_checkliste.py")
    docs = sorted((P / "Bildprompts").rglob("*.md"))
    for d in docs:
        fuelle(d)
    s02 = P / "Bildprompts/startbilder/S02_Start.md"
    t = s02.read_text(encoding="utf-8")
    assert "maul: leicht offen" in t and "LAYOUT_S02" in t and LISA in t and "opposite side" in t and "Topf dampft" in t, t[:900]
    s02.write_text(t.replace("This is the very first frame", "Dramatic light. This is the very first frame"), encoding="utf-8")
    assert "nicht flach: „dramatic“" in lauf("bildprompts.py", "pruefen", soll=1)
    s02.write_text(t, encoding="utf-8")
    lauf("bildprompts.py", "pruefen")
    assert "bleibt unverändert" in lauf("bildprompts.py", "neu", "SET_kueche") and "{{" not in (P / "Bildprompts/sets/SET_kueche.md").read_text(encoding="utf-8").split("Nachbesserung")[0]
    lauf("build_checkliste.py")
    seite = (P / "Checkliste/Checkliste.html").read_text(encoding="utf-8")
    daten = json.loads(re.search(r'type="application/json">(.*?)</script>', seite, re.S)[1])
    ids = [x["id"] for x in daten["schritte"]]
    assert len(ids) == 7 and ids.index("LISA_portrait") < ids.index("S02_Start") > ids.index("SET_kueche"), ids
    assert not re.search(r"[A-Z]:[\\/]\w|https?://", seite), "Seite enthält Laufwerkspfad oder Internetadresse"
    for f, g, c in (("Charaktere/LISA_portrait.png", (900, 1200), (176, 178, 180)), ("Charaktere/LISA_mund.png", (900, 1200), (176, 178, 180)), ("Referenzbilder/SET_kueche.png", (1920, 1080), (150, 155, 145)), ("Referenzbilder/SET_kueche_herd.png", (1920, 1080), (150, 155, 145)),
                    ("Referenzbilder/PROP_loeffel.png", (1920, 1080), (180, 180, 180)), ("Referenzbilder/S01_start.png", (1920, 1080), (150, 155, 145)), ("Referenzbilder/S02_start.png", (1920, 1080), (150, 155, 145))):
        bild(f, g, c)
    js("Checkliste/stand.json", {"SET_kueche": {"status": "abgenommen", "checks": [True], "notiz": "", "t": 1}, "LISA_mund": {"status": "nachbessern", "checks": [], "notiz": "Mund weiter auf", "t": 1}})
    a = lauf("build_checkliste.py", "stand")
    assert "SET_kueche: offen -> abgenommen" in a and "Mund weiter auf" in a

    # Briefs und Prompts
    js("Drehbuch/clipdaten.json", {"S01": {"ort": "The empty kitchen in a wide shot.", "summary": "An empty kitchen.", "action": "0.0–10.0s: steam rises.", "camera": "static wide shot"},
                                   "S02": {"ort": "The puppet sits at the table in the right half of the frame.", "summary": "She sings.", "action": "0.0–8.0s: she sings.", "camera": "static", "timing": "0.0–2.5s: voice", "text": "Die Suppe kocht"}})
    lauf("build_szenen.py")
    b1, b2 = ((P / f"Drehbuch/szenen/{n}.md").read_text(encoding="utf-8") for n in ("S01", "S02"))
    assert "NO CHARACTER" in b1 and "LISA" not in b1 and "LISA with the mouth open" in b2 and "hinged" in b2 and "ungraded" in b1
    assert "opposite side" in b2 and "AVOID" in b2
    assert "„statt“" not in lauf("build_szenen.py", "--ohne-verbote", "S02")
    b3 = (P / "Drehbuch/szenen/S02_ohne-verbote.md").read_text(encoding="utf-8")
    assert "AVOID" not in b3 and "WHAT STAYS TRUE" in b3 and "Exactly one character is" in b3 and "ungraded" in b3 and (P / "Drehbuch/szenen/S02.md").read_text(encoding="utf-8") == b2, b3
    assert "Prompt fehlt" in lauf("h3_prompt_writer.py", "--check", soll=1)
    lauf("h3_prompt_writer.py", "S01", "S02")
    assert "Abschnitt retention_analysis fehlt" in lauf("h3_prompt_writer.py", "--check")
    lauf("h3_prompt_writer.py", "S02", "--ohne-verbote")
    lauf("h3_prompt_writer.py", "--check", "S02", "--ohne-verbote")
    assert (P / "Drehbuch/prompts/S02.txt").exists() and (P / "Drehbuch/prompts/S02_ohne-verbote.txt").exists()
    (P / "Drehbuch/prompts/S01.txt").write_text("[Shot 1] A moody room. Low contrast. [Shot 2] <Picture 9>", encoding="utf-8")
    a = lauf("h3_prompt_writer.py", "--check", "S01", soll=1)
    assert "mehrere Shots" in a and "moody" in a and "Picture 9" in a

    # Clips
    # 2 ist hart beschnitten und hat den falschen Ton, 3 bewegt sich nur in jedem vierten Bild
    zugleich((clip, P / "Clips/S02_00001.mp4", "zoompan=z='1+0.0004*on':d=1:s=1920x1080:fps=48,format=yuv420p", "Audio/Gesang/S02.wav", 9),
             (clip, P / "Clips/S02_00002.mp4", "format=rgb24,lutrgb=r='if(gt(val,145),255,0)':g='if(gt(val,145),255,0)':b='if(gt(val,145),255,0)',format=yuv420p", "Audio/Instrumental/S01.wav", 9),
             (clip, P / "Clips/S02_00003.mp4", "crop=1200:675:'min(700,trunc(n/4)*24)':200,scale=1920:1080,format=yuv420p", "Audio/Gesang/S02.wav", 3))
    zugleich(*((lauf, "clip_pruefen.py", f"Clips/S02_0000{i}.mp4") for i in (1, 2, 3)))
    m = [js(f"Clips/_Pruefung/S02_0000{i}_messung.json") for i in (1, 2, 3)]
    assert not m[0]["hinweise"], m[0]
    assert any("nicht flach" in h for h in m[1]["hinweise"]) and any("Clipton" in h for h in m[1]["hinweise"]), m[1]
    assert any("ruckelt" in h for h in m[2]["hinweise"]) and any("kürzer" in h for h in m[2]["hinweise"]), m[2]
    # 24 fps als ProRes: jedes Bild zählt, Bild endet hier 0,3 s vor dem Ton
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(P / "Clips/S02_00001.mp4"), "-i", str(P / "Audio/Gesang/S02.wav"), "-map", "0:v", "-map", "1:a", "-vf", "fps=24,trim=end_frame=209", "-c:v", "prores_ks", "-profile:v", "hq",
                    "-pix_fmt", "yuv422p10le", "-t", "9", "-c:a", "aac", str(P / "Clips/S02_00004_.mov")], check=True)
    k = js("projekt.json")
    k["clip"]["fps"] = 24
    js("projekt.json", k)
    lauf("clip_pruefen.py", "Clips/S02_00004_.mov")
    x = js("Clips/_Pruefung/S02_00004__messung.json")
    assert x["fps"] == 24 and x["pixel"] == "yuv422p10le", x
    assert x["hinweise"] == ["Bild endet 0.29 s vor dem Ton"], x
    k["clip"]["fps"] = 30
    js("projekt.json", k)
    assert "Vielfaches" in lauf("clip_pruefen.py", "S02", soll=1)
    k["clip"]["fps"] = 48
    js("projekt.json", k)
    # Pilot-Messungen: Bild steht in jedem 24. Bild, Ton kommt 0,3 s zu spät
    muster = np.random.default_rng(1).integers(90, 170, (27, 48, 3), np.uint8)
    Image.fromarray(muster).resize((1920, 1080), Image.BICUBIC).save(P / "muster.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-r", "24", "-i", str(P / "muster.png"), "-i", str(P / "Audio/Gesang/S02.wav"), "-t", "9", "-vf", "crop=600:338:'6*(n-floor(n/24))':300,scale=1920:1080,fps=48,format=yuv420p",
                    "-af", "adelay=300:all=1", "-preset", "ultrafast", "-metadata", "prompt=" + json.dumps(graph((P / "Drehbuch/prompts/S02.txt").read_text(encoding="utf-8"), True)), "-movflags", "use_metadata_tags", str(P / "Clips/S01_00001.mp4")], check=True)
    (P / "Clips/S01_00001.mp4").replace(P / "Clips/S02_00005.mp4")
    lauf("clip_pruefen.py", "Clips/S02_00005.mp4")
    x = js("Clips/_Pruefung/S02_00005_messung.json")
    assert list(x["ruckeln_im_takt"]) == ["24"] and abs(x["ton_versatz_s"] - .3) <= .02 and any("zu spät" in h for h in x["hinweise"]), x
    assert not any(y["ruckeln_im_takt"] for y in m) and m[0]["ton_versatz_s"] == 0, m
    # Render-Protokoll: Werte aus der Datei, Handeinträge bleiben, auch nach dem Speichern in Excel
    assert "S02_00001.mp4" in lauf("renderlog.py")
    log = P / "Drehbuch/renderlog.csv"
    zeile = next(z for z in log.read_text(encoding="utf-8-sig").splitlines() if z.startswith("S02_00005;"))
    assert zeile == f"S02_00005;12345678901234567890;h3_test;10;ja;640x352;1920x1080;48;match;LTX;{zeile.split(';')[10]};aktuell;;", zeile
    log.write_bytes(log.read_text(encoding="utf-8-sig").replace(zeile, zeile[:-1] + "Mund gekürzt;schön").encode("cp1252"))
    lauf("renderlog.py", "S02")
    assert "aktuell;Mund gekürzt;schön" in log.read_text(encoding="utf-8-sig")
    from renderlog import schalter, wert
    g = graph("x", False)
    assert wert(g, ["7", 0]) == 20 and schalter(g, ["3", 1], 0) is False
    (P / "Clips/S02_00005.mp4").unlink()
    assert "flach genug" in lauf("flach_pruefen.py", P / "Referenzbilder/SET_kueche.png")
    js("Drehbuch/befunde.json", {"S02": {"empfehlung": "V1", "text": "V1 ab 0,0 s", "ampel": "gruen", "befund": ["Bild ist ruhig"], "varianten": {"V1": "gut", "V2": "nicht flach", "V3": "ruckelt", "V4": "Bild endet zu früh"}, "aenderungen": []}})
    (P / "Clips/S02_00003-audio.mp4").write_bytes((P / "Clips/S02_00003.mp4").read_bytes())
    assert "S02 4 Varianten" in lauf("build_sichtung.py")
    assert (P / "Clips/_Pruefung/Sichtung/S02.mp4").exists() and (P / "Clips/_Pruefung/Sichtung/Vorschau/S02_00004_.mov.mp4").exists()
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", str(P / "Clips/_Pruefung/Sichtung/S02.mp4")], capture_output=True, text=True)
    assert r.stdout.strip() == "48/1" and "Vorschau/S02_00004_.mov.mp4" in (P / "Clips/_Pruefung/Sichtung/shots.js").read_text(encoding="utf-8"), r.stdout
    js("Drehbuch/status.json", {"S02": {"status": "abgenommen", "variante": "V1"}})
    assert "Video-KI (None): gilt sie in meinem Land – noch offen" in lauf("build_drehbuch.py")
    k["lizenzen"] = [{"fuer": "Video-KI", "name": "Test", "link": "x", "gilt_in_meinem_land": True, "veroeffentlichen": True, "geld_verdienen": True, "geprueft_am": "2026-12-25"}]
    js("projekt.json", k)
    assert "LIZENZEN" not in lauf("build_drehbuch.py")
    a = lauf("build_animatic.py")
    assert "1× Startbild" in a and "1× Clip" in a and "1× Tafel" in a, a
    r = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", str(P / "Storyboard/Animatic.mp4")], capture_output=True, text=True)
    assert abs(int(r.stdout) - 24 * 24) <= 1, r.stdout
    assert "abgenommen V1" in (P / "Drehbuch/DREHBUCH.md").read_text(encoding="utf-8")

    # Schnitt: drei Farbflächen mit Schnitten bei 8,5 und 16,5 s
    v = P / "Schnitt/probe.mp4"
    v.parent.mkdir()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=0x707070:s=640x360:r=48:d=8.5", "-f", "lavfi", "-i", "color=white:s=640x360:r=48:d=8", "-f", "lavfi", "-i", "color=black:s=640x360:r=48:d=7.5",
                    "-i", str(P / "Song/mix.wav"), "-filter_complex", "[0][1][2]concat=n=3[v]", "-map", "[v]", "-map", "3:a", "-preset", "ultrafast", str(v)], check=True)
    a = lauf("schnitt_pruefen.py", v)
    assert "neben den Shotgrenzen: keine" in a and "oder verschoben): keine" in a, a
    a = lauf("schnitt_pruefen.py", v, "--export")
    assert "LUFS" in a and "Datenrate" in a and "Rec.709" in a and "Lizenz" not in a, a
    print("\nAlles bestanden." + (f" Beispielprojekt: {P}" if sys.argv[1:] else ""))


if __name__ == "__main__":
    main()
