"""Schickt Szenenbeschreibung + Referenzbilder + Audio an den lokalen H3 Prompt Writer (Standalone, 127.0.0.1:8765)
und speichert den fertigen H3-Prompt nach Drehbuch/prompts/Sxx.txt (Rohantwort in Drehbuch/prompts/_raw/Sxx.json).
Aufruf: python h3_prompt_writer.py S02 S03 ...   (Modell, Thinking und Keep-loaded wie in der Writer-Oberfläche)"""
import json, re, sys, time, uuid
from pathlib import Path
import requests

ROOT = Path(__import__("os").environ.get("MV_PROJEKT", ".")).resolve()  # Projektordner (Umgebungsvariable MV_PROJEKT); DB = ROOT / "Drehbuch"
BASE = "http://127.0.0.1:8765/h3studio"
MODEL = "ollama::jikepjikep_16HEX/gemma-4-4b-nightshift-heretic-uncensored-q6:latest"
SB = {s["nr"]: s for s in json.loads((ROOT / "Storyboard" / "storyboard.json").read_text(encoding="utf-8"))["shots"]}
sys.path.insert(0, str(Path(__file__).parent)); from h3_refs import pictures, NO_JOE

REFINE = ("Revise the prompt: 1) The whole clip is ONE continuous shot without any cut: use only [Shot 1] and describe the action inside it with timestamps "
          "(At 00:02.000 …), never [Shot 2] or more. 2) Keep the camera movement exactly as in the brief. 3) overall_soundscape: do not invent any sound effects "
          "(no fire crackling, no creaking, no room tone, no footsteps); state that the only sound is <Audio 1>. 4) Keep that Banjo Joe is a felt puppet with a hinged mouth, "
          "fixed ping-pong-ball eyes that never blink, yellow-orange felt (not ochre), small nose, short beard, and that he moves like a puppet. "
          "5) Keep the AVOID list from the brief as a final sentence in detailed_description. ")
REFINE_LIP = ("6) Lip sync: keep the exact AUDIO TIMING from the brief with timestamps; the hinged mouth opens and closes once per syllable only while the voice in <Audio 1> is audible, "
              "stays open on held vowels, and is fully closed and still in all silent parts. Write the spoken words exactly as in the brief.")
REFINE_NOLIP = ("6) There is no speaking or singing and <Audio 1> has no voice: the hinged mouth keeps exactly the position it has in <Picture 1> for the whole clip "
                "and never opens and closes. Do not write any exception for the mouth (no reaction, no sigh with the mouth, no calling out).")

def files(s):
    f = [ROOT / d / n for d, n in pictures(s)] + [ROOT / s["audio"]]
    for x in f: assert x.exists(), x
    return f

def run(nr):
    s = SB[nr]; brief = (DB / "szenen" / f"{nr}.md").read_text(encoding="utf-8")
    sid = str(uuid.uuid4())
    for f in files(s):
        with open(f, "rb") as fh:
            r = requests.post(f"{BASE}/media/upload", data={"session_id": sid, "mode": "Reference"}, files={"file": (f.name, fh)}, timeout=300)
        r.raise_for_status()
    man = requests.get(f"{BASE}/media/manifest", params={"session_id": sid, "mode": "Reference"}, timeout=60).json()
    names = [a.get("filename") or a.get("name") for a in man.get("assets", [])]
    body = {"session_id": sid, "mode": "Reference", "model_id": MODEL, "external_server": None,
            "ollama_model": MODEL.split("::", 1)[1], "ollama_host": None, "api_provider": None,
            "thinking": True, "context_profile": "auto", "kv_cache": "auto", "generation_budget": None,
            "system_prompt_override": None, "unload_after": False,
            "duration_seconds": 10, "aspect_ratio": "16:9", "creative_brief": brief, "seed": None}
    t0 = time.time(); raw = DB / "prompts" / "_raw"; raw.mkdir(parents=True, exist_ok=True)
    v1 = raw / f"{nr}_v1.txt"
    if REFINE_ONLY and v1.exists():
        prompt = v1.read_text(encoding="utf-8").strip()
    else:
        r = requests.post(f"{BASE}/generate", json=body, timeout=3600); res = r.json()
        (raw / f"{nr}.json").write_text(json.dumps({"manifest": names, "status": r.status_code, "response": res}, ensure_ascii=False, indent=1), encoding="utf-8")
        if r.status_code != 200 or not res.get("prompt"):
            print(nr, "FEHLER", r.status_code, json.dumps(res, ensure_ascii=False)[:600]); return False
        prompt = res["prompt"].strip(); v1.write_text(prompt + "\n", encoding="utf-8")
    # Refine wie bei „Warum“: bis zu zwei Runden, bis nur noch [Shot 1] vorkommt und keine Geräusche erfunden sind
    ins = REFINE + (REFINE_LIP if s["lipsync"] else REFINE_NOLIP)
    if nr in NO_JOE:  # Insert ohne Joe: keine Figur-Regeln, sondern ausdrücklich keine Figur
        ins = ins.split(" 4) ")[0] + " 4) No puppet, no person, no Banjo Joe and no banjo appear in this clip, not even at the edge of the frame. 5) Keep the AVOID list from the brief as a final sentence in detailed_description."
    for rnd in (1, 2):
        r2 = requests.post(f"{BASE}/refine", json=dict(body, current_prompt=prompt, instruction=ins), timeout=3600); res2 = r2.json()
        (raw / f"{nr}_refine{rnd}.json").write_text(json.dumps({"status": r2.status_code, "instruction": ins, "response": res2}, ensure_ascii=False, indent=1), encoding="utf-8")
        if r2.status_code != 200 or not res2.get("prompt"):
            print(nr, "Refine", rnd, "fehlgeschlagen", r2.status_code, json.dumps(res2, ensure_ascii=False)[:400]); break
        prompt = res2["prompt"].strip()
        if not issues(prompt, not s["lipsync"]): break
    prompt = clean_latex(prompt)
    (DB / "prompts" / f"{nr}.txt").write_text(prompt + "\n", encoding="utf-8")
    print(nr, "ok", round(time.time() - t0), "s,", len(prompt), "Zeichen, Bilder+Audio:", len(names), "· offen:", issues(prompt, not s["lipsync"]) or "nichts")
    return True

# 21.11.2026 (S08): das Modell schrieb LaTeX-Reste wie $\text{S1}$ statt <Subject 1>. Backslash als chr(92), damit kein Escape-Ärger.
LATEX = re.compile("[$]" + re.escape(chr(92)) + r"text[{]([SP])[}]?(\d)[}]?[$]")

def clean_latex(p):
    p = LATEX.sub(lambda m: f"<{'Subject' if m.group(1) == 'S' else 'Picture'} {m.group(2)}>", p)
    p = re.sub(r" [(](<(?:Subject|Picture) \d>)[)]", "", p)  # „Banjo Joe (<Subject 1>)“ nach der Ersetzung doppelt
    p = re.sub(r"`(<(?:Subject|Picture|Audio) \d>)`", r"\1", p)  # Backticks um Tags (S15)
    return re.sub(r" [(][SP]\d[)]", "", p)  # Kurzformen wie „(S1)“ (S14, S15)

def issues(p, NOLIP=False):
    out = []
    if "$" in p: out.append("LaTeX-Reste")
    shots = set(re.findall(r"\[Shot (\d+)\]", p))
    if shots - {"1"}: out.append(f"{len(shots)} Shots")
    if NOLIP and re.search(r"mouth[^.]{0,120}(except|unless|but for)", p, re.I): out.append("Maul-Ausnahme")
    if re.search(r"crackl|creak|room tone|footstep|foley", p, re.I) and not re.search(r"no (fire )?crackl|no creak|no room tone|no foley", p, re.I): out.append("Geräusche")
    return out

REFINE_ONLY = "--refine-only" in sys.argv

if __name__ == "__main__":
    for nr in [a for a in sys.argv[1:] if not a.startswith("--")]:
        run(nr)
