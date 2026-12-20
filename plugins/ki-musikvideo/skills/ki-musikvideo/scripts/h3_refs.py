"""Gemeinsame Regel für die Referenzbilder pro Clip (benutzt von build_szenen.py, h3_prompt_writer.py, build_drehbuch.py).
Reihenfolge: 1 Startbild · Figur (Porträt, Ganzkörper, mit Banjo, Banjo, [Maul offen]) · Set · Requisiten.
Lehre aus S02–S07 (14.11.2026): Mit BANJOE_mund.png geladen öffnet H3 das Maul auch ohne Stimme. Deshalb bekommen nur
Lipsync-Clips das Maul-Bild. Inserts ohne Joe (NO_JOE) bekommen gar keine Joe-Bilder, sonst schiebt H3 ihn ins Bild (S06)."""
CORE = ["BANJOE_portrait.png", "BANJOE_ganzkoerper.png", "BANJOE_mit_banjo.png", "BANJO.png"]
MOUTH = "BANJOE_mund.png"
MIX_RENDERED = {"S03", "S07"}  # gerendert mit der alten Regel (immer mit BANJOE_mund); S04/S05 am 14.11., S02/S06 am 21.11.2026 neu aufgesetzt
NO_JOE = {"S09"}
NO_FULLBODY = {"S15"}  # 21.11.2026: BANJOE_ganzkoerper (weißer Grund) schlug in S15 V1 als ganzes Bild durch

def pictures(s):
    """Liste (Ordner, Datei) in Ladereihenfolge."""
    nr = s["nr"]
    core = [] if nr in NO_JOE else [c for c in CORE if not (nr in NO_FULLBODY and c == "BANJOE_ganzkoerper.png")] + ([MOUTH] if (s["lipsync"] or nr in MIX_RENDERED) else [])
    pics = [("Referenzbilder", s["startbild"])] + [("Charaktere", c) for c in core]
    if s["set"]: pics.append(("Referenzbilder", s["set"]))
    for p in s["props"]:
        pics.append(("Charaktere" if p.startswith("BANJOE_") else "Referenzbilder", p))
    assert len(pics) <= 9, nr
    return pics
