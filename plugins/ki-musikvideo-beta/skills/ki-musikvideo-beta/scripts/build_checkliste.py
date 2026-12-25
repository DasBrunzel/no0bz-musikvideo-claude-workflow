"""Checkliste zum Abarbeiten der Bildprompts: Checkliste/Checkliste.html, eine Datei ohne Internet, im Browser öffnen.

  python build_checkliste.py            Seite aus Bildprompts/ bauen (nach jeder Änderung an den Dokumenten wiederholen)
  python build_checkliste.py stand      Abnahmen aus Checkliste/stand.json in die Dokumente übernehmen, Notizen ausgeben
Der Stand des Nutzers liegt in stand.json und bleibt beim Neubau erhalten. Dokumente mit {{…}} im Prompt werden ausgelassen."""
import hashlib
import json
import re
import sys
from pathlib import Path

import mv
from bildprompts import alle, index, maengel, reihenfolge


def saetze(text):
    return [x.strip() for x in re.findall(r"^```\w*\n(.*?)^```", text, re.S | re.M) if "{{" not in x] + ["Keep everything identical, only … (genau eine Änderung auf Englisch ergänzen)"]


def bauen(k):
    docs, aus, weg = alle(), [], []
    ziele = {d["datei"] for d in docs.values()}
    for i in reihenfolge(docs)[0]:
        d = docs[i]
        if d["status"] == "ersetzt":
            continue
        if not d["prompt"] or "{{" in d["prompt"]:
            weg.append(i)
            continue
        f = re.match(r"(\d+):(\d+)", str(d["format"]))
        if not f:
            mv.fehler(f"{i}: format {d['format']!r}, erwartet zum Beispiel \"16:9\"")
        aus.append({"id": i, "typ": d["typ"], "name": str(d.get("name") or d.get("titel") or i), "clip": d.get("clip"), "datei": d["datei"], "format": [int(f[1]), int(f[2])],
                    "zweck": "" if "{{" in d["zweck"] else d["zweck"], "inputs": [{"datei": e["datei"], "rolle": e.get("rolle", "")} for e in d["inputs"]], "prompt": d["prompt"],
                    "checks": [c for c in d["checks"] if "{{" not in c], "saetze": saetze(d["nachbessern"]), "maengel": maengel(k, d, ziele),
                    "hash": hashlib.sha1(d["prompt"].encode()).hexdigest()[:10]})
    daten = json.dumps({"titel": k["titel"], "schritte": aus}, ensure_ascii=False).replace("<", "\\u003c")
    seite = (Path(__file__).resolve().parent.parent / "references/checkliste/Checkliste.html").read_text(encoding="utf-8")
    mv.schreib("Checkliste/Checkliste.html", seite.replace("/*DATEN*/", daten))
    print(f"Checkliste/Checkliste.html: {len(aus)} Bilder" + (f", noch ohne fertigen Prompt: {', '.join(weg)}" if weg else ""))


def uebernehmen(k):
    stand, docs = mv.lies_json("Checkliste/stand.json"), alle()
    for i, x in stand.items():
        if i not in docs:
            continue
        d, neu = docs[i], x["status"]
        if neu == "offen" and (mv.ROOT / d["datei"]).exists():
            neu = "generiert"
        if neu != d["status"] and d["status"] != "ersetzt":
            t = d["pfad"].read_text(encoding="utf-8")
            d["pfad"].write_text(re.sub(r"^status: \S+", f"status: {neu}", t, count=1, flags=re.M), encoding="utf-8", newline="\n")
            print(f"{i}: {d['status']} -> {neu}")
        if x.get("notiz", "").strip():
            print(f"{i}: Notiz: {x['notiz'].strip()}")
    index(k)


if __name__ == "__main__":
    k = mv.konfig()
    uebernehmen(k) if sys.argv[1:] == ["stand"] else bauen(k)
