"""Render-Protokoll Drehbuch/renderlog.csv: womit wurde welcher Clip gerendert? Die Werte stecken in der Videodatei, wenn ComfyUI den Workflow mitspeichert.

  python renderlog.py [S08 Clips/S08_00001.mp4 …]        ohne Angabe: alle Clips
Die Spalten „geaendert“ und „urteil“ füllt der Nutzer oder Claude aus, sie bleiben beim Neubau erhalten. Unbekanntes bleibt leer, geraten wird nichts."""
import csv
import hashlib
import io
import json
import subprocess
import sys

import mv

ZIEL = "Drehbuch/renderlog.csv"
SPALTEN = ("clip", "seed", "modell", "schritte", "turbo", "groesse_modell", "groesse_datei", "fps", "referenzen", "danach", "prompt_nr", "prompt_stand", "geaendert", "urteil")
VON_HAND = ("geaendert", "urteil")
DANACH = (("LTXVLatentUpsampler", "LTX"), ("RTXVideoSuperResolution", "VSR"), ("RIFE", "RIFE"), ("ImageUpscaleWithModel", "Upscale-Modell"))


def wert(g, v, tiefe=0):
    """Folgt Verbindungen im ComfyUI-Graph bis zu einer festen Zahl oder einem Text, sonst None."""
    if not isinstance(v, list):
        return v
    n = g.get(str(v[0]))
    if not n or tiefe > 20:
        return None
    e, typ = n["inputs"], n["class_type"]
    if "Switch" in typ and "on_true" in e:
        s = schalter(g, e.get("switch"), tiefe + 1)
        return None if s is None else wert(g, e.get("on_true" if s else "on_false"), tiefe + 1)
    if "value" in e and "Math" not in typ:
        return wert(g, e["value"], tiefe + 1)
    # Eine Anzeige-Node an derselben Leitung hat den gerechneten Wert gespeichert
    return next((a["inputs"].get("text") for a in g.values() if "showAnything" in a["class_type"] and a["inputs"].get("anything") == v), None)


def schalter(g, v, tiefe):
    if isinstance(v, list) and g.get(str(v[0]), {}).get("class_type") == "ImpactIfNone":
        q = g[str(v[0])]["inputs"].get("any_input")
        return isinstance(q, list) and str(q[0]) in g
    v = wert(g, v, tiefe)
    return v if isinstance(v, bool) else None


def kette(g, v):
    """Alle Nodes, von denen eine Verbindung abhängt."""
    offen, aus = [v], {}
    while offen:
        x = offen.pop()
        if isinstance(x, list) and x and str(x[0]) in g and str(x[0]) not in aus:
            aus[str(x[0])] = g[str(x[0])]
            offen += list(g[str(x[0])]["inputs"].values())
    return aus


def lies_graph(datei):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format_tags:stream=codec_type,width,height,avg_frame_rate", "-of", "json", str(datei)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        mv.fehler(f"ffprobe kann {datei.name} nicht lesen: {r.stderr.strip()}")
    d = json.loads(r.stdout)
    tags = {a.lower(): b for a, b in d.get("format", {}).get("tags", {}).items()}
    graph = tags.get("prompt")
    if not graph and tags.get("comment", "").startswith("{"):
        try:
            graph = json.loads(tags["comment"]).get("prompt")
        except json.JSONDecodeError:
            pass
    try:
        g = json.loads(graph) if isinstance(graph, str) else graph
    except json.JSONDecodeError:
        g = None
    g = {i: n for i, n in g.items() if isinstance(n, dict) and "class_type" in n and isinstance(n.get("inputs"), dict)} if isinstance(g, dict) else {}
    return g, next((s for s in d.get("streams", []) if s["codec_type"] == "video"), {})


def auslesen(datei):
    g, v = lies_graph(datei)
    z, n = dict.fromkeys(SPALTEN, ""), v.get("avg_frame_rate", "0/1").split("/")
    z.update(clip=datei.relative_to(mv.ROOT / "Clips").with_suffix("").as_posix(), groesse_datei=f"{v.get('width')}x{v.get('height')}", fps=f"{int(n[0]) / max(1, int(n[1])):g}")
    h3 = next((i for i, x in g.items() if x["class_type"].startswith("MiniMaxH3") and "ToVideo" in x["class_type"]), None)
    # Der Sampler, der direkt am Videomodell hängt, nicht der eines Upscalers dahinter
    direkt = [x for x in g.values() if "Sampler" in x["class_type"] and isinstance(x["inputs"].get("latent_image"), list)]
    sampler = next((x for x in direkt if str(x["inputs"]["latent_image"][0]) == h3), None) or (direkt[0] if len(direkt) == 1 else None)
    if not sampler:
        return z
    e = sampler["inputs"]
    vor = kette(g, e.get("guider")) | kette(g, e.get("sigmas")) | kette(g, e.get("model"))
    rausch = g.get(str(e["noise"][0]), {"inputs": {}})["inputs"].get("noise_seed") if isinstance(e.get("noise"), list) else e.get("seed", e.get("noise_seed"))
    plan = g.get(str(e["sigmas"][0]), {"inputs": {}})["inputs"].get("steps") if isinstance(e.get("sigmas"), list) else e.get("steps")
    loras = [str(x["inputs"].get("lora_name", "")) for x in vor.values() if "lora" in x["class_type"].lower() and x["inputs"].get("strength_model", 1) != 0]
    gut = lambda x: "" if x is None else x
    z.update(seed=gut(wert(g, rausch)), schritte=gut(wert(g, plan)), turbo="ja" if any("turbo" in x.lower() for x in loras) else "nein",
             modell=" + ".join(str(x["inputs"].get("unet_name") or x["inputs"].get("ckpt_name")).removesuffix(".safetensors") for x in vor.values() if x["inputs"].get("unet_name") or x["class_type"].startswith("Checkpoint")),
             danach=", ".join(name for typ, name in DANACH if any(x["class_type"].startswith(typ) for x in g.values())))
    if h3:
        m = g[h3]["inputs"]
        b, h, text = wert(g, m.get("width")), wert(g, m.get("height")), wert(g, m.get("prompt"))
        z.update(groesse_modell=f"{b}x{h}" if b and h else "", referenzen=m.get("ref_image_size", ""))
        if isinstance(text, str) and text.strip():
            z["prompt_nr"], z["prompt_stand"] = kennung(text), stand(datei, text)
    return z


def kennung(text):
    return hashlib.sha1(" ".join(text.split()).encode()).hexdigest()[:8]


def stand(datei, text):
    nr = datei.name.split("_")[0]
    for name in (nr, nr + "_ohne-verbote"):
        p = mv.ROOT / f"Drehbuch/prompts/{name}.txt"
        if p.exists() and kennung(p.read_text(encoding="utf-8")) == kennung(text):
            return "aktuell" if name == nr else "ohne Verbote"
    return "anderer Text als in Drehbuch/prompts"


def alt():
    p = mv.ROOT / ZIEL
    if not p.exists():
        return {}
    roh = p.read_bytes()
    try:
        text = roh.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = roh.decode("cp1252", errors="replace")   # Excel speichert so
    zeilen = list(csv.DictReader(io.StringIO(text), delimiter=";"))
    if zeilen and "clip" not in zeilen[0]:
        mv.fehler(f"{ZIEL}: Spalte „clip“ fehlt. Die Datei muss mit Semikolon getrennt sein.")
    return {z["clip"]: z for z in zeilen}


def eintragen(clips):
    log, ohne = alt(), []
    for p in clips:
        z = auslesen(p)
        z.update({s: log.get(z["clip"], {}).get(s) or "" for s in VON_HAND})
        log[z["clip"]] = z
        if not z["seed"]:
            ohne.append(p.name)
    puffer = io.StringIO()
    w = csv.DictWriter(puffer, SPALTEN, delimiter=";", lineterminator="\n", extrasaction="ignore", restval="")
    w.writeheader()
    w.writerows(log[c] for c in sorted(log))
    p = mv.ROOT / ZIEL
    p.parent.mkdir(parents=True, exist_ok=True)
    try:
        p.write_text("\ufeff" + puffer.getvalue(), encoding="utf-8", newline="\n")
    except PermissionError:
        mv.fehler(f"{ZIEL} ist noch in einem anderen Programm offen. Dort schließen und noch einmal starten.")
    if ohne:
        print(f"Ohne lesbare Render-Daten: {', '.join(ohne)}. In ComfyUI beim Speichern die Metadaten einschalten.")
    print(f"{ZIEL}: {len(log)} Clips")


def main():
    from clip_pruefen import finde
    mv.konfig()
    eintragen(finde(sys.argv[1:]) if sys.argv[1:] else mv.clips())


if __name__ == "__main__":
    main()
