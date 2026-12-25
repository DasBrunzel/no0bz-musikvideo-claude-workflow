"""Drehbuch/DREHBUCH.md: je Clip alles, was zum Rendern nötig ist (Bilder in Ladereihenfolge, Audio, Brief, Prompt, Status).

Abnahmen stehen in Drehbuch/status.json, zum Beispiel {"S03": {"status": "abgenommen", "variante": "V2", "notiz": "ab 0,4 s"}}"""
import mv
from h3_refs import bilder


def status(nr, st):
    if nr in st:
        x = st[nr]
        return " ".join(t for t in (x["status"], x.get("variante", ""), f"({x['notiz']})" if x.get("notiz") else "") if t)
    clips = mv.clips(nr)
    if clips:
        return f"gerendert ({len(clips)} Dateien)"
    if (mv.ROOT / f"Drehbuch/prompts/{nr}.txt").exists():
        return "Prompt da"
    return "Brief da" if (mv.ROOT / f"Drehbuch/szenen/{nr}.md").exists() else "offen"


def main():
    k, alle = mv.konfig(), mv.shots()
    st, clips, c = mv.lies_json("Drehbuch/status.json", pflicht=False, sonst={}), [s for s in alle if s["art"] == "V"], k["clip"]
    offen = mv.lizenz_hinweise(k)
    z = [f"# Drehbuch – {k['titel']}", "", "Erzeugt von `build_drehbuch.py`. Briefs stehen in `Drehbuch/szenen/`, Prompts in `Drehbuch/prompts/`, Abnahmen in `Drehbuch/status.json`.", "",
         f"Clips mit {c['breite']}×{c['hoehe']}, {c['fps']} fps. Dateiname beginnt mit der Shotnummer, Ablage in `Clips/`. " + ("Der Clipton ist der Dialog, Musik kommt erst in der Post." if mv.film(k) else "Im Schnitt läuft nur der Song.")
         + (" Alle Clips bleiben flach und neutral, die Farbe kommt in DaVinci Resolve." if k["look"]["flach"] else ""), "",
         *(["**Lizenzen, noch zu klären:**", "", *(f"- {x}" for x in offen), ""] if offen else []),
         f"| Clip | {'Zeit' if mv.film(k) else 'Im Song'} | Schnitt | Render | Bilder | {'Spricht' if mv.film(k) else 'Lipsync'} | Status |", "|---|---|---|---|---|---|---|"]
    z += [f"| {s['nr']} | {mv.tc(s['start'])}–{mv.tc(s['ende'])} | {s['dauer']:.2f} s | {s['clip_s']} s | {len(bilder(k, s))} | {s['lipsync'] or ', '.join(mv.sprecher(s)) or '–'} | {status(s['nr'], st)} |" for s in clips]
    for s in clips:
        nr = s["nr"]
        z += ["", f"## {nr} – {s['szene']}", "", s["bild"], "", f"Kamera: {s['kamera'] or '–'}. Status: {status(nr, st)}." + (f" In der Post: {s['post']}." if s["post"] else ""),
              "", "Bilder in dieser Reihenfolge laden:", ""]
        z += [f"{i}. `{p}`" + ("" if (mv.ROOT / p).exists() else " (fehlt noch)") for i, (p, _, _) in enumerate(bilder(k, s), 1)] + ["", "Audio: " + (", ".join(f"`{a}`" for a in mv.tonspuren(k, s)) or "keine Datei laden")]
        z += ["", *(f"> **{x['figur']}{' (Off)' if x.get('off') else ''}:** {x['text']}  " for x in s["dialog"])] if s["dialog"] else []
        for titel, datei in (("Scene Brief", f"Drehbuch/szenen/{nr}.md"), ("Video-Prompt", f"Drehbuch/prompts/{nr}.txt")):
            p = mv.ROOT / datei
            z += ["", f"### {titel}", ""] + (["```", p.read_text(encoding="utf-8").strip(), "```"] if p.exists() else ["offen"])
    mv.schreib("Drehbuch/DREHBUCH.md", "\n".join(z))
    print(len(clips), "Clips")
    if offen:
        print("LIZENZEN, noch zu klären:", *offen, sep="\n- ")


if __name__ == "__main__":
    main()
