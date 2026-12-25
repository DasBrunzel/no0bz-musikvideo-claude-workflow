"""Bildprompt-Dokumente anlegen, prüfen und auflisten. Ein Dokument je Bild in Bildprompts/{figuren,props,sets,startbilder}/.

  python bildprompts.py neu S08_Start SET_kueche PROP_topf LISA_portrait     Gerüst aus der Vorlage, überschreibt nichts
  python bildprompts.py neu --startbilder                                    alle fehlenden Startbilder des Storyboards
  python bildprompts.py pruefen                                              Regeln prüfen
  python bildprompts.py index                                                Bildprompts/INDEX.md schreiben
Das Gerüst enthält Eingabebilder, Rollen und Shot-Daten. Die {{…}} füllt Claude aus, dann „pruefen“."""
import heapq
import re
import sys
from pathlib import Path, PurePosixPath

import yaml

import mv
from h3_prompt_writer import stoerer
from h3_refs import bilder

TYPEN = {"figur": ("figuren", "FIGUR_VORLAGE.md"), "prop": ("props", "PROP_VORLAGE.md"), "set": ("sets", "SET_VORLAGE.md"), "startbild": ("startbilder", "Sxx_Start_VORLAGE.md")}
ROLLE_LAYOUT = ("a simple 3D block model of this shot, binding for the camera, the framing and the exact number and position of everything "
                "(do not copy its blocky look, its plain colours or its light)")
STATUS = ("offen", "generiert", "nachbessern", "abgenommen", "ersetzt")


# ---------------------------------------------------------------- lesen
def abschnitte(text):
    """{Überschrift ohne Nummer: Inhalt}"""
    teile = re.split(r"^## +(?:\d+\. *)?(.+)$", text, flags=re.M)
    return {teile[i].strip(): teile[i + 1].strip() for i in range(1, len(teile), 2)}


def codeblock(text):
    m = re.search(r"^```\w*\n(.*?)^```", text or "", re.S | re.M)
    return m[1].strip() if m else ""


def lies(pfad):
    m = re.match(r"---\n(.*?)\n---\n(.*)", pfad.read_text(encoding="utf-8-sig").replace("\r\n", "\n"), re.S)
    if not m:
        mv.fehler(f"{pfad.name}: Kopfblock zwischen --- fehlt")
    try:
        kopf = yaml.safe_load(m[1])
    except yaml.YAMLError as e:
        mv.fehler(f"{pfad.name}: Kopfblock ist kein gültiges YAML ({str(e).splitlines()[0]}). Noch {{{{…}}}} drin?")
    a = abschnitte(m[2])
    finde = lambda anfang: next((v for n, v in a.items() if n.startswith(anfang)), "")
    return {**kopf, "pfad": pfad, "inputs": kopf.get("inputs") or [], "text": m[2], "abschnitte": a, "prompt": codeblock(finde("Prompt")),
            "checks": re.findall(r"^- \[[ x]\] (.+)$", finde("Abnahme"), re.M), "nachbessern": finde("Nachbesserung"), "zweck": finde("Zweck"),
            "notizen": finde("Notizen")}


def alle():
    docs = {}
    for o, _ in TYPEN.values():
        for p in sorted((mv.ROOT / "Bildprompts" / o).glob("*.md")):
            d = lies(p)
            if d.get("id") in docs:
                mv.fehler(f"{p.name}: id {d['id']} gibt es zweimal")
            docs[d.get("id")] = d
    return docs


def reihenfolge(docs):
    """Erzeugungs-Reihenfolge: was ein anderes Bild als Eingabe braucht, kommt zuerst. Dazwischen Figur, Requisit, Set, Startbild."""
    wer, rang = {d["datei"]: i for i, d in docs.items()}, list(TYPEN)
    braucht = {i: {wer[e["datei"]] for e in d["inputs"] if e["datei"] in wer and wer[e["datei"]] != i} for i, d in docs.items()}
    key = lambda i: (rang.index(docs[i]["typ"]), docs[i].get("basis_set") is not None, i)
    offen, heap, aus = {i: len(b) for i, b in braucht.items()}, [], []
    for i in docs:
        if not offen[i]:
            heapq.heappush(heap, (key(i), i))
    while heap:
        i = heapq.heappop(heap)[1]
        aus.append(i)
        for j in docs:
            if i in braucht[j]:
                offen[j] -= 1
                if not offen[j]:
                    heapq.heappush(heap, (key(j), j))
    if len(aus) < len(docs):
        mv.fehler("Eingabebilder verweisen im Kreis: " + ", ".join(sorted(set(docs) - set(aus))))
    return aus, braucht


# ---------------------------------------------------------------- prüfen
def maengel(k, d, ziele):
    m, p, e = [], d["prompt"], d["inputs"]
    if d.get("id") != d["pfad"].stem:
        m.append("id passt nicht zum Dateinamen")
    if TYPEN.get(d.get("typ"), ("",))[0] != d["pfad"].parent.name:
        m.append("typ passt nicht zum Ordner")
        return m
    m += [f"{f} fehlt" for f in ("datei", "format", "status") if not d.get(f)]
    if d.get("status") not in STATUS:
        m.append(f"status {d.get('status')!r} gibt es nicht")
    if not p:
        return m + ["Prompt-Codeblock fehlt"]
    rest = d["text"].replace(d["nachbessern"], "")
    if "{{" in rest:
        m.append("noch {{…}} im Text")
    for n in range(1, len(e) + 1):
        if not re.search(rf"\bImage {n}\b", p):
            m.append(f"Prompt nennt Image {n} nicht")
    if zuviel := {int(x) for x in re.findall(r"\bImage (\d+)\b", p) if int(x) > len(e)}:
        m.append(f"Prompt nennt Image {max(zuviel)}, es gibt nur {len(e)} Eingabebilder")
    if e and not re.match(r"(Reference roles: )?Image 1 is\b", p):
        m.append("Prompt beginnt nicht mit der Rolle von Image 1")
    m += [f"Eingabebild fehlt und wird nirgends erzeugt: {x['datei']}" for x in e if x["datei"] not in ziele and not (mv.ROOT / x["datei"]).exists()]
    if not re.search(r"\bno text\b", p, re.I):
        m.append("„No text“ fehlt")
    if d["typ"] == "set" and not re.search(r"nobody|no people|no characters?|empty set", p, re.I):
        m.append("Set ist nicht ausdrücklich leer")
    if d["typ"] == "set" and not d.get("basis_set") and not any("LAYOUT_" in x["datei"] for x in e):
        m.append("ohne Layoutbild (Set-Layout zuerst)")
    if k["look"]["flach"]:
        if not re.search(r"\bungraded\b", p, re.I):
            m.append("Satz zum flachen Bild fehlt")
        m += [f"nicht flach: „{w}“" for w in stoerer(p)]
    if not d["checks"]:
        m.append("Abnahme-Liste fehlt")
    return m


def pruefen(k):
    docs = alle()
    reihenfolge(docs)
    ziele, n = {d["datei"] for d in docs.values()}, 0
    for i, d in docs.items():
        for x in maengel(k, d, ziele):
            n += 1
            print(f"{i}: {x}")
    vorhanden = {d.get("clip") for d in docs.values()}
    if sb := mv.lies_json("Storyboard/storyboard.json", pflicht=False):
        fehlt = [s["nr"] for s in sb["shots"] if s["art"] == "V" and s["nr"] not in vorhanden]
        if fehlt:
            print("Noch ohne Startbild-Dokument:", ", ".join(fehlt))
    print(f"{len(docs)} Dokumente, {n} Mängel")
    return n


# ---------------------------------------------------------------- anlegen
def vorlage(name):
    hier = Path(__file__).resolve().parent.parent / "references" / name
    return hier.read_text(encoding="utf-8")


def yaml_inputs(e):
    return "inputs:\n" + "\n".join(f"  - {{datei: \"{d}\", rolle: \"{r}\"}}" for d, r in e) if e else "inputs: []"


def eingaben(k, ident, typ):
    layout = f"Set-Layout/layoutbilder/LAYOUT_{ident.removesuffix('_Start')}.png"
    e = [(layout, ROLLE_LAYOUT)] if (mv.ROOT / layout).exists() else []
    if typ == "startbild":
        s = next((s for s in mv.shots() if f"{s['nr']}_Start" == ident and s["art"] == "V"), None)
        if not s:
            mv.fehler(f"{ident}: kein V-Shot im Storyboard")
        for p, art, f in bilder(k, s)[1:]:
            name = PurePosixPath(p).stem
            if art == "figur":
                e.append((p, k["figuren"][f].get("rollen", {}).get(name, f"{f}, identity, proportions and costume")))
            elif art == "set":
                e.append((p, "the empty set: room, furniture, colours and light stay unchanged"))
            elif art == "gegen":
                e.append((p, "the same empty room seen from the opposite side, only for orientation"))
            elif art == "prop":
                e.append((p, f"the prop {name.removeprefix('PROP_').replace('_', ' ')}: shape, material, colour"))
        return e, s
    return e, None


def neu(k, ident):
    typ = "startbild" if ident.endswith("_Start") else "set" if ident.startswith("SET_") else "prop" if ident.startswith("PROP_") else "figur"
    if not re.fullmatch(r"\w+", ident):
        mv.fehler(f"{ident!r}: nur Buchstaben, Ziffern und _")
    ordner, vor = TYPEN[typ]
    ziel = mv.ROOT / "Bildprompts" / ordner / f"{ident}.md"
    if ziel.exists():
        print(f"{ident}: gibt es schon, bleibt unverändert")
        return
    e, s = eingaben(k, ident, typ)
    t = vorlage(vor)
    datei = mv.bilddatei(k, ident.replace("_Start", "_start"))
    if typ == "startbild":
        t = t.replace("S{{xx}}", s["nr"])
        t = t.replace("{{Sendung – Einstellung}}", s["szene"] or s["nr"]).replace("{{Takt oder mm:ss–mm:ss}}", f'"{mv.tc(s["start"])}–{mv.tc(s["ende"])}"')
        t = re.sub(r"^dauer_s: .*$", f"dauer_s: {s['clip_s']}", t, flags=re.M)
        t = re.sub(r"^lipsync: nein", f"lipsync: {'ja' if s['lipsync'] or mv.sprecher(s, sichtbar=True) else 'nein'}", t, flags=re.M)
        if s["lipsync"] and s["stimme_ab_s"] is not None:
            t = re.sub(r"^stimme_ab_s: null", f"stimme_ab_s: {s['stimme_ab_s']}", t, flags=re.M)
            if s["stimme_ab_s"] <= .5:
                t = re.sub(r"^maul: zu ", "maul: leicht offen ", t, flags=re.M)
        t = re.sub(r"^figur_im_bild: ja", f"figur_im_bild: {'ja' if s['figuren'] else 'nein'}", t, flags=re.M)
        t = t.replace("{{was passiert im Clip, damit das Startbild dazu passt}}", (s["bild"] or "{{was passiert}}") + (f". Zustand nach {s['nach']['shot']}: {s['nach']['zustand']}" if s.get("nach") else ""))
    else:
        kurz = ident.split("_", 1)[-1]
        t = t.replace("{{kurzname}}", kurz).replace("{{FIGURNAME}}_{{ansicht}}", ident).replace("{{FIGURNAME}}", ident.split("_")[0])
        name = f"{ident.split('_')[0]} {kurz}" if typ == "figur" else kurz[:1].upper() + kurz[1:]
        t = re.sub(r"^name: .*$", f"name: {name.replace('_', ' ')}", t, count=1, flags=re.M)
        t = t.replace("ansicht: {{portrait | ganzkoerper | ruecken | profil | mit_requisit | makro}}", f"ansicht: {kurz}")
        if typ != "figur" and (sb := mv.lies_json("Storyboard/storyboard.json", pflicht=False)):
            t = re.sub(r"^verwendet_in: \[\]", "verwendet_in: [" + ", ".join(x["nr"] for x in sb["shots"] if ident in mv.sets(x) or ident in x["props"]) + "]", t, flags=re.M)
        if typ == "figur":
            t = t.replace("{{vollständige Beschreibung ausgeschrieben}}", k["figuren"].get(ident.split("_")[0], {}).get("beschreibung") or "{{vollständige Beschreibung ausgeschrieben}}")
    t = re.sub(r"^datei: .*$", f"datei: {datei}", t, count=1, flags=re.M)
    t = re.sub(r"^inputs: \[\].*$", lambda _: yaml_inputs(e), t, count=1, flags=re.M)
    t = re.sub(r"^einstellung: \{\{.*\}\}$", 'einstellung: "offen"', t, flags=re.M)
    kopf, rumpf = t.split("\n---\n", 1)
    ident_name = re.search(r"^(?:name|titel): (.*)$", kopf, re.M)[1]
    rumpf = rumpf.replace("{{id}}", ident).replace("{{name}}", ident_name).replace("{{titel}}", ident_name).replace("{{Anzeigename}}", ident_name)
    if e:
        tab = "| Nr | Datei | Rolle |\n|---|---|---|\n" + "\n".join(f"| {i} | `{d}` | {r} |" for i, (d, r) in enumerate(e, 1))
        rumpf = re.sub(r"(^## \d+\. Input.*\n)\|(?:.*\n)+?(?=\n)", lambda m: m[1] + tab + "\n", rumpf, count=1, flags=re.M)
        rollen = "Reference roles: " + "; ".join(f"Image {i} is {r}" for i, (_, r) in enumerate(e, 1)) + ".\n"
        rumpf = re.sub(r"(^## \d+\. Prompt \(vollständig, kopierfertig\)\n(?:(?!```).*\n)*```\n)(?:Reference roles:[^\n]*?\}\}\. )?", lambda m: m[1] + rollen, rumpf, count=1, flags=re.M)
    if typ == "startbild" and s["figuren"]:
        rumpf = rumpf.replace("{{vollständige Figurenbeschreibung ausgeschrieben, nicht verkürzt}}",
                              " ".join(f"{f}: {k['figuren'][f]['beschreibung'].rstrip('.')}." for f in s["figuren"]).rstrip("."))
    mv.schreib(ziel.relative_to(mv.ROOT), kopf + "\n---\n" + rumpf)
    lies(ziel)
    print(f"{ident}: angelegt mit {len(e)} Eingabebildern")


def index(k):
    docs = alle()
    folge, _ = reihenfolge(docs)
    z = [f"# Bildprompt-Dokumente – {k['titel']}", "", "Erzeugt von `bildprompts.py index`, sortiert nach Erzeugungs-Reihenfolge.", "", "| Nr | Bild | Typ | Name | Status |", "|---|---|---|---|---|"]
    z += [f"| {n} | [{i}]({TYPEN[docs[i]['typ']][0]}/{i}.md) | {docs[i]['typ']} | {docs[i].get('name') or docs[i].get('titel', '')} | {docs[i]['status']} |" for n, i in enumerate(folge, 1)]
    mv.schreib("Bildprompts/INDEX.md", "\n".join(z))
    print(len(docs), "Dokumente im INDEX")


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("neu", "pruefen", "index"):
        sys.exit(__doc__)
    k = mv.konfig()
    if a[0] == "neu":
        for i in ([f"{s['nr']}_Start" for s in mv.shots() if s["art"] == "V"] if "--startbilder" in a else a[1:]):
            neu(k, i)
    elif a[0] == "index":
        index(k)
    elif pruefen(k):
        sys.exit(1)


if __name__ == "__main__":
    main()
