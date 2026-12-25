"""Scene Brief, Bilder und Audio an den lokalen H3 Prompt Writer schicken -> Drehbuch/prompts/<Nr>.txt (Rohantworten in _raw/).

  python h3_prompt_writer.py S02 S03 [--refine-only]     --refine-only überarbeitet die gespeicherte erste Fassung
  python h3_prompt_writer.py --check [S02 …]             prüft nur die fertigen Prompts
  … --ohne-verbote                                       zweite Fassung zum Vergleich, aus <Nr>_ohne-verbote.md nach <Nr>_ohne-verbote.txt
Adresse und Modell stehen in projekt.json unter „writer“. Danach jeden Prompt selbst lesen."""
import json
import re
import sys
import time
import uuid

import mv
from h3_refs import bilder

RUNDEN = 2
ABSCHNITTE = ("subject_definitions", "summary", "retention_analysis", "detailed_description", "overall_soundscape", "non_diegetic_music")


def anweisung(k, s, verbote=True):
    p = ["The whole clip is ONE continuous shot: use only [Shot 1] with timestamps (At 00:02.000 …), never [Shot 2].",
         "Keep place and size of everything exactly as in the first sentence of the brief, and keep the camera as in the brief.",
         "overall_soundscape: only the sounds named under SOUND in the brief. non_diegetic_music: N/A." if mv.film(k) else "overall_soundscape: the only sound is <Audio 1>. Do not invent any sound.",
         "Describe what stays the same instead of listing forbidden things. Do not mention objects that are not in <Picture 1> or in the brief.",
         "Keep the AVOID list from the brief as the final sentence of detailed_description." if verbote
         else "Say what is visible instead of what is forbidden. Do not write any list of forbidden things. Keep the section WHAT STAYS TRUE as the final sentences of detailed_description."]
    p.append("Keep every identity and motion detail of the characters from the brief." if s["figuren"]
             else "No character, person or hand appears in this clip, not even at the edge of the frame." if verbote else "The room is empty and stays empty for the whole clip.")
    if s["dialog"]:
        p.append("Dialogue: keep every <d> line word for word in its original language, with its speaker ID (S1), (S2) and in the given order, only inside detailed_description. "
                 "Add no line, translate nothing and never repeat words or delivery notes in summary or overall_soundscape. Audio references are marked reference and give only the voice timbre. After the last line every mouth stays closed.")
    elif s["lipsync"]:
        p.append("Lip sync: keep the exact AUDIO TIMING with timestamps and the exact words. The mouth moves only while the voice in <Audio 1> is audible and closes at once when it ends.")
    elif s["figuren"]:
        p.append("Nobody speaks or sings. Every mouth keeps the position from <Picture 1>. Do not write any exception for the mouth.")
    if k["look"]["flach"]:
        p.append(f"Keep this look sentence word for word: {mv.FLACH_VIDEO if verbote else mv.FLACH_VIDEO_POSITIV}")
    return "Revise the prompt: " + " ".join(f"{i}) {x}" for i, x in enumerate(p, 1))


def saeubern(p, film=False):
    """LaTeX-Reste und doppelte Kurzformen, die das Sprachmodell gern um die Bild-Tags schreibt."""
    p = re.sub(r"\$\\text\{([SP])\}?(\d)\}?\$", lambda m: f"<{'Subject' if m[1] == 'S' else 'Picture'} {m[2]}>", p)
    p = re.sub(r"`(<(?:Subject|Picture|Audio) \d>)`", r"\1", p)
    return re.sub(r" \(P\d\)" if film else r" \([SP]\d\)", "", p).strip()     # im Kurzfilm ist (S1) die Sprecher-Kennung


def maengel(k, s, p):
    m = []
    if "$" in p:
        m.append("LaTeX-Reste")
    if set(re.findall(r"\[Shot (\d+)\]", p)) - {"1"}:
        m.append("mehrere Shots")
    if not s["lipsync"] and not s["dialog"] and re.search(r"mouth[^.]{0,120}\b(except|unless|but for)\b", p, re.I):
        m.append("Ausnahme für den Mund")
    m += dialog_maengel(s, p) if mv.film(k) else []
    for satz in [] if mv.film(k) else re.split(r"(?<=[.;])\s+", p):
        if re.search(r"crackl|creak|room tone|footstep|foley", satz, re.I) and not re.search(r"\b(no|without|never)\b", satz, re.I):
            m.append("erfundene Geräusche")
            break
    zahl = [int(x) for x in re.findall(r"<Picture (\d+)>", p)]
    if zahl and max(zahl) > len(bilder(k, s)):
        m.append(f"nennt <Picture {max(zahl)}>, geladen werden {len(bilder(k, s))}")
    if k["look"]["flach"]:
        if not re.search(r"\b(ungraded|low contrast)\b", p, re.I):
            m.append("Satz zum flachen Bild fehlt")
        m += [f"nicht flach: „{w}“" for w in stoerer(p)]
    return m


def dialog_maengel(s, p):
    glatt, m = lambda t: " ".join(t.split()), []
    ist = [glatt(re.sub(r"^\s*\[\w+\]", "", x)) for x in re.findall(r"<d>(.*?)</d>", p, re.S)]
    soll = [glatt(z["text"]) for z in s["dialog"]]
    m += [f"Zeile fehlt oder ist verändert: „{t}“" for t in soll if t not in ist]
    m += [f"zusätzliche Zeile: „{t}“" for t in ist if t not in soll]
    if not m and ist != soll:
        m.append("Dialog steht in anderer Reihenfolge oder doppelt")
    if soll and not re.search(r"\(S1\)", p):
        m.append("Sprecher-Kennung (S1) fehlt")
    if re.search(r"<Audio \d+>[^\n]{0,200}(fully|partially)_copy", p):
        m.append("Stimmprobe ist als Kopie markiert, richtig ist „reference“")
    if (musik := re.search(r"non_diegetic_music\W*([^\n]*)", p)) and musik[1].strip() and not re.match(r"(N/A|none|no\b)", musik[1].strip(), re.I):
        m.append("Musik im Clip, die kommt erst in der Post")
    return m


def aufbau(p, film=False):
    """Pilot-Prüfung: die sechs Abschnitte der H3-Anleitung für Referenz-Videos. Nur Hinweise, kein Mangel."""
    m = [f"Abschnitt {a} fehlt" for a in ABSCHNITTE if not re.search(rf"\b{a}\b", p)]
    if not film and not re.search(r"<Audio 1>[^\n]{0,200}fully_copy", p):
        m.append("<Audio 1> ist nicht als fully_copy markiert")
    return m


def stoerer(p):
    """Wörter, die einen fertigen Look verlangen. Verneinte Stellen („no film grain“) und AVOID-Listen zählen nicht."""
    aus = []
    for teil in re.split(r"[.;\n]", p):
        if re.search(r"\b(no|not|without|never|avoid)\b", teil, re.I):
            teil = re.split(r"\b(?:no|not|without|never|avoid)\b", teil, maxsplit=1, flags=re.I)[0]
        aus += [w for w in mv.NICHT_FLACH if re.search(rf"\b{re.escape(w)}\b", teil, re.I) and w not in aus]
    return aus


def lauf(k, s, nur_refine, zweite=False):
    import requests
    nr, w, verbote = s["nr"] + ("_ohne-verbote" if zweite else ""), k["writer"], k["prompt"]["verbotsliste"] and not zweite
    if not w["modell"]:
        mv.fehler("projekt.json: writer.modell fehlt (Name wie in der Oberfläche des Prompt Writers)")
    brief = (mv.ROOT / f"Drehbuch/szenen/{nr}.md").read_text(encoding="utf-8")
    dateien = [mv.projektdatei(p, f"Bild für {nr}") for p, _, _ in bilder(k, s)] + [mv.projektdatei(a, f"Audio für {nr}") for a in mv.tonspuren(k, s)]
    basis, sid, t0 = w["url"].rstrip("/"), str(uuid.uuid4()), time.time()

    def post(weg, **kw):
        try:
            r = requests.post(f"{basis}/{weg}", timeout=3600, **kw)
        except requests.ConnectionError:
            mv.fehler(f"Der Prompt Writer antwortet nicht unter {basis}. Bitte starten.")
        if not r.ok:
            mv.fehler(f"{nr}: Prompt Writer meldet {r.status_code}: {r.text[:400]}")
        return r.json() if r.content else {}

    for f in dateien:
        with open(f, "rb") as fh:
            post("media/upload", data={"session_id": sid, "mode": "Reference"}, files={"file": (f.name, fh)})
    body = {"session_id": sid, "mode": "Reference", "model_id": w["modell"], "ollama_model": w["modell"].split("::", 1)[-1], "external_server": None,
            "ollama_host": None, "api_provider": None, "thinking": w["thinking"], "context_profile": "auto", "kv_cache": "auto", "generation_budget": None,
            "system_prompt_override": None, "unload_after": False, "duration_seconds": s["clip_s"], "creative_brief": brief, "seed": None,
            "aspect_ratio": "16:9" if k["clip"]["breite"] > k["clip"]["hoehe"] else "9:16"}
    roh = f"Drehbuch/prompts/_raw/{nr}"
    v1 = mv.ROOT / f"{roh}_v1.txt"
    if nur_refine and v1.exists():
        prompt = v1.read_text(encoding="utf-8").strip()
    else:
        antwort = post("generate", json=body)
        mv.schreib_json(f"{roh}.json", antwort)
        prompt = (antwort.get("prompt") or "").strip()
        if not prompt:
            mv.fehler(f"{nr}: leere Antwort, siehe {roh}.json")
        mv.schreib(f"{roh}_v1.txt", prompt)
    for r in range(1, RUNDEN + 1):
        antwort = post("refine", json={**body, "current_prompt": prompt, "instruction": anweisung(k, s, verbote)})
        mv.schreib_json(f"{roh}_refine{r}.json", antwort)
        if not antwort.get("prompt"):
            print(f"{nr}: Überarbeitung {r} ohne Ergebnis, vorige Fassung bleibt")
            break
        prompt = saeubern(antwort["prompt"], mv.film(k))
        if not maengel(k, s, prompt):
            break
    ziel = f"Drehbuch/prompts/{nr}.txt"
    mv.sichern(ziel)
    mv.schreib(ziel, saeubern(prompt, mv.film(k)))
    print(f"{nr}: fertig in {time.time() - t0:.0f} s, offen: {', '.join(maengel(k, s, prompt)) or 'nichts'}", flush=True)


def main():
    zweite = "--ohne-verbote" in sys.argv
    k, clips = mv.konfig(), {s["nr"]: s for s in mv.shots() if s["art"] == "V"}
    wahl = [a for a in sys.argv[1:] if not a.startswith("--")]
    if falsch := [n for n in wahl if n not in clips]:
        mv.fehler(f"kein V-Clip im Storyboard: {', '.join(falsch)}")
    if "--check" in sys.argv:
        schlecht = 0
        for nr in wahl or clips:
            p = mv.ROOT / f"Drehbuch/prompts/{nr}{'_ohne-verbote' if zweite else ''}.txt"
            text = p.read_text(encoding="utf-8") if p.exists() else ""
            m = maengel(k, clips[nr], text) if text else ["Prompt fehlt"]
            if text and (hin := aufbau(text, mv.film(k))):
                print(f"{nr}: Hinweis zum Aufbau: {', '.join(hin)}")
            schlecht += bool(m)
            print(f"{nr}: {', '.join(m) or 'ok'}")
        sys.exit(1 if schlecht else 0)
    if not wahl:
        sys.exit(__doc__)
    for nr in wahl:
        lauf(k, clips[nr], "--refine-only" in sys.argv, zweite)


if __name__ == "__main__":
    main()
