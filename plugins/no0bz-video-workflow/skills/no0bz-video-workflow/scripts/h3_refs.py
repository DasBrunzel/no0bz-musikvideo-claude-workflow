"""Die eine Stelle, an der steht, welche Bilder ein Clip in welcher Reihenfolge lädt.

Startbild, je Figur ihre Bilder aus projekt.json, Mund-offen-Bild nur für singende oder sprechende Figuren, Set, Requisiten.
Shots ohne Figur bekommen kein Figurenbild, sonst schiebt das Videomodell die Figur ins Bild."""
import mv


def bilder(k, s):
    """[(Pfad, Art, Figur oder None)] in Ladereihenfolge. Art: start, figur, mund, set, gegen, prop"""
    aus = [(mv.bilddatei(k, s["startbild"]), "start", None)]
    for f in s["figuren"]:
        d = k["figuren"][f]
        aus += [(mv.bilddatei(k, b), "figur", f) for b in d.get("bilder", [])]
        if (s["lipsync"] == f or f in mv.sprecher(s, sichtbar=True)) and d.get("mund_offen"):
            aus.append((mv.bilddatei(k, d["mund_offen"]), "mund", f))
    aus += [(mv.bilddatei(k, n), "set" if i == 0 else "gegen", None) for i, n in enumerate(mv.sets(s))]
    aus += [(mv.bilddatei(k, p), "prop", None) for p in s["props"]]
    if len(aus) > k["clip"]["max_bilder"]:
        mv.fehler(f"{s['nr']}: {len(aus)} Bilder, erlaubt sind {k['clip']['max_bilder']}. In projekt.json je Figur weniger Bilder nennen oder Requisiten streichen.")
    return aus
