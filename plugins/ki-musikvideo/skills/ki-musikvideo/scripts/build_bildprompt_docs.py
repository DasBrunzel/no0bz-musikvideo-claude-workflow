"""Erzeugt die Bildprompt-Dokumente (je Bild eine Markdown-Datei) für das no0bz Production Studio.

Ausgabe: <Projektordner>/Bildprompts/{figuren,props,sets,startbilder}/ + INDEX.md
Quellen: build_referenz_prompts.py (Figuren, Sets, Requisiten), build_startbild_prompts.py (Startbilder),
Drehbuch/Startbild-Prompts-Neurender*.md (neuere Fassungen, jeweils Variante A = vollständig neu aufgebaut).
Figurenname in den Texten: Banjoe, Dateien: BANJOE_*. Aufruf: PYTHONUTF8=1 python build_bildprompt_docs.py
"""
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_referenz_prompts as BR
import build_startbild_prompts as BS

ROOT = Path(__import__("os").environ.get("MV_PROJEKT", ".")).resolve()  # Projektordner (Umgebungsvariable MV_PROJEKT)
OUT = ROOT / "Bildprompts"
REF = ROOT / "Referenzbilder"
CHAR = ROOT / "Charaktere"
NEU_FILES = [ROOT / "Drehbuch" / "Startbild-Prompts-Neurender.md", ROOT / "Drehbuch" / "Startbild-Prompts-Neurender-2.md"]
SHOTS = {s["nr"]: s for s in BS.SB["shots"]}


# ---------- Hilfen ----------
def ren(t):
    """Arbeitsname Joe -> Banjoe, Dateinamen BANJOE_* -> BANJOE_*, altes Senderlogo -> Channel 350."""
    t = re.sub(r"(?<![A-Z])BANJOE_", "BANJOE_", t)
    t = re.sub(r"\bBenjoe\b", "Banjoe", t)
    t = re.sub(r"\bJoe\b", "Banjoe", t)
    return t.replace("KANAL 127", "CHANNEL 350").replace("Kanal 127", "Channel 350")


def y(v):
    return json.dumps(v, ensure_ascii=False)


def fm(d, inputs):
    o = ["---"]
    for k, v in d.items():
        o.append(f"{k}: {'null' if v is None else y(v)}")
    if inputs:
        o.append("inputs:")
        o += [f"  - {{datei: {y(f)}, rolle: {y(r)}}}" for f, r in inputs]
    else:
        o.append("inputs: []")
    o.append("---")
    return "\n".join(o)


def norm(p):
    return p.replace("\\", "/")


def role_de(f):
    f = norm(f)
    base = f.split("/")[-1]
    m = {
        "BANJOE_portrait.png": "Identität von Gesicht, Kopf und Kostüm (Maul zu)",
        "BANJOE_mund.png": "Maul weit offen, nur Referenz für das Klappmaul",
        "BANJOE_ganzkoerper.png": "Ganzkörper von vorn: Proportionen und Kostüm",
        "BANJOE_ruecken.png": "Rückansicht: Hut, Haar, Rücken",
        "BANJOE_mit_banjo.png": "Haltung mit Banjo, Größe des Banjos zum Körper",
        "BANJOE_haende.png": "Filzhände am Banjo (Makro)",
        "BANJOE_profil.png": "Seitenprofil",
        "BANJO.png": "Banjo allein, Details",
        "Sheet 1.jpg": "Charakterbogen 1: Identität der Figur",
        "Sheet 2.jpg": "Charakterbogen 2: Identität der Figur",
        "Sheet 3 mit Banjo.png": "Charakterbogen 3 mit Banjo",
        "Banjo sheet.jpg": "Banjo-Bogen: Aufbau und Details des Banjos",
    }
    if base in m:
        return ren(m[base]) if False else m[base]
    if "Konzept-2" in f and base == "shot1.jpg":
        return "Testshot der Sumpf-Szene: Anordnung identisch übernehmen, aber ohne Figur"
    if "Konzept-2" in f and base == "shot2.jpg":
        return "Testshot der Club-Stimmung: Licht und Farben als Vorbild"
    if "Konzept-4" in f and base == "shot1.jpg":
        return "Testshot der Wetterkarte: Karte übernehmen, ohne Schrift"
    if "Konzept-4" in f and base == "shot3.jpg":
        return "Testshot des Wohnzimmers: Raum als Vorbild, aber leer"
    if base == "SET_steg_nacht.png":
        return "Basis-Set: Anordnung exakt übernehmen, nur das Licht ändern"
    if base.startswith("SET_"):
        return "Set: Anordnung, Möbel, Farben und Licht unverändert"
    if base.startswith("PROP_"):
        return "Requisit: Form, Material und Farbe unverändert"
    return "Referenz"


def role_en(f):
    f = norm(f)
    base = f.split("/")[-1]
    m = {
        "BANJOE_portrait.png": "the portrait of the puppet (identity of face, head and costume)",
        "BANJOE_mund.png": "the puppet with the mouth wide open (reference for the hinged mouth only)",
        "BANJOE_ganzkoerper.png": "the full-body view of the puppet",
        "BANJOE_ruecken.png": "the puppet seen from behind",
        "BANJOE_mit_banjo.png": "the puppet playing the banjo",
        "BANJOE_haende.png": "the macro view of the puppet's felt hands on the banjo",
        "BANJOE_profil.png": "the side profile of the puppet",
        "BANJO.png": "the banjo alone",
        "Sheet 1.jpg": "character sheet 1 of the puppet",
        "Sheet 2.jpg": "character sheet 2 of the puppet",
        "Sheet 3 mit Banjo.png": "character sheet 3 of the puppet with the banjo",
        "Banjo sheet.jpg": "the banjo sheet",
    }
    if base in m:
        return m[base]
    if "Konzept-2" in f and base == "shot1.jpg":
        return "a test shot of the swamp scene"
    if "Konzept-2" in f and base == "shot2.jpg":
        return "a test shot of the swamp as a club"
    if "Konzept-4" in f and base == "shot1.jpg":
        return "a test shot of the weather map"
    if "Konzept-4" in f and base == "shot3.jpg":
        return "a test shot of the swamp shack room"
    if base == "SET_steg_nacht.png":
        return "the base set (keep its layout exactly)"
    if base.startswith("SET_"):
        return "the empty set (keep it unchanged)"
    if base.startswith("PROP_"):
        return "the prop (keep it unchanged)"
    return "a reference"


def role_line(inp):
    return "Reference roles: " + "; ".join(f"Image {i} is {role_en(f)}" for i, f in enumerate(inp, 1)) + "."


def path_of(f):
    """Projektrelativer Pfad der Eingangsdatei (für das Tool), mit neuem Namen."""
    f = norm(f)
    if "/" in f:
        return f
    if f.startswith("BANJOE_") or f == "BANJO.png":
        return "Charaktere/" + f
    if f.startswith(("Sheet", "Banjo sheet")):
        return "Main Character Image Reference/" + f
    return "Referenzbilder/" + f


def exists(rel):
    return (ROOT / rel).exists()


def abnahme(items):
    return "\n".join(f"- [ ] {i}" for i in items)


def write(folder, name, text):
    d = OUT / folder
    d.mkdir(parents=True, exist_ok=True)
    (d / name).write_text(ren_keep(text), encoding="utf-8", newline="\n")


def ren_keep(t):
    return t  # Umbenennung passiert vor dem Zusammenbau


# ---------- Neu-Render-Fassungen (Variante A) ----------
def parse_neu():
    res = {}
    for p in NEU_FILES:
        if not p.exists():
            continue
        txt = p.read_text(encoding="utf-8")
        for sec in re.split(r"\n## (?=S\d\d \u2013 )", txt)[1:]:
            shot = sec[:3]
            m = re.search(r"### Variante A[^\n]*\n(.*?)(?=\n### |\n---|\Z)", sec, re.S)
            if not m:
                continue
            blk = m.group(1)
            inp = re.search(r"\*\*Input in Gemini:\*\*(.*?)\n", blk).group(1)
            files = re.findall(r"`([^`]+\.png)`", inp)
            prompt = re.search(r"```\n(.*?)\n```", blk, re.S).group(1)
            res[shot] = (files, prompt)
    return res


NEU = parse_neu()

# ---------- Requisiten ----------
PROPS = {
    "PROP_krebse": dict(
        zweck="Drei rote Filz-Krebse tanzen im Topf und hauen ab (Kochen mit Banjoe, S12–S15).",
        rows=[("Objekt", "drei kleine Krebs-Puppen in einer Reihe, aufrecht wie eine Tanztruppe"),
              ("Material / Oberfläche", "knallrotes Filz, sichtbare Nähte an den Schwanzsegmenten"),
              ("Farben", "Rot, weiße Wackelaugen"),
              ("Maßstab", "klein, handgroß"),
              ("Besonderheit", "Augen auf Stielen, lange dünne Fühler, große Scheren erhoben, kleine fröhliche Mäuler")],
        bg="hellgrau"),
    "PROP_frosch": dict(
        zweck="Ochsenfrosch als lebender Subwoofer mit aufgeblasener Kehle (Disco Bayou, S09).",
        rows=[("Objekt", "ein Ochsenfrosch, zweimal nebeneinander: links normale Kehle, rechts riesig aufgeblasene Kehle"),
              ("Material / Oberfläche", "warzige Haut aus Strukturstoff und Latex, **kein glatter Filzfrosch**"),
              ("Farben", "braun-oliv, blasse gelbliche Kehle, goldene Augen mit waagerechten Pupillen"),
              ("Maßstab", "klein bis handgroß"),
              ("Besonderheit", "aufgeblasene Kehle leuchtet von innen violett")],
        bg="hellgrau"),
    "PROP_gluehwuermchen": dict(
        zweck="Leuchtende Glühwürmchen im Disco Bayou und das eine im Wohnzimmer (S08–S11, S21–S24, S31–S38, S42).",
        rows=[("Objekt", "ein einzelnes Glühwürmchen"),
              ("Material / Oberfläche", "kleiner dunkelbrauner Filzkörper, durchsichtige Organza-Flügel, zwei dünne Drahtfühler"),
              ("Farben", "dunkelbraun, warmgelbes Leuchten am Hinterteil"),
              ("Maßstab", "daumengroß, Makrofoto"),
              ("Besonderheit", "rundes warmgelbes Licht am Schwanzende, weicher Schein auf dem Hintergrund")],
        bg="dunkelgrau"),
    "PROP_spraydose": dict(
        zweck="Zylinder-Spray im Werbeblock (S28).",
        rows=[("Objekt", "eine Aerosol-Spraydose"),
              ("Material / Oberfläche", "Blech, gold-schwarz gestreift, rote Sprühkappe"),
              ("Farben", "Gold, Schwarz, Rot"),
              ("Maßstab", "handgroß"),
              ("Besonderheit", "Beulen und Kratzer, 1970er-Look, **ohne jede Beschriftung**")],
        bg="hellgrau"),
    "PROP_kamm": dict(
        zweck="Goldener Bart-Kamm im Werbeblock (S29).",
        rows=[("Objekt", "ein riesiger goldener Kamm"),
              ("Material / Oberfläche", "glänzendes, leicht abgenutztes Gold"),
              ("Farben", "Gold"),
              ("Maßstab", "etwa unterarmlang"),
              ("Besonderheit", "dicke runde Zinken, geschwungener verzierter Griff, ein Glitzerpunkt")],
        bg="hellgrau"),
    "PROP_wetterkarte": dict(
        zweck="Handgemalte Sumpfkarte im Wetterstudio (S05–S07).",
        rows=[("Objekt", "Kartentafel auf einer Holzstaffelei, frontal"),
              ("Material / Oberfläche", "gemalte Karte, Filzwolken-Magnete, Filzblitz, Filzpfeil"),
              ("Farben", "grünes Land, blaue Flüsse und Seen, graue Wolken, gelber Blitz, großer lila Pfeil"),
              ("Maßstab", "Tafelgröße wie im 1970er-Wetterstudio"),
              ("Besonderheit", "gemalte Zypressen, **keine Schrift, keine Überschrift, kein Text auf dem Pfeil**")],
        bg="hellgrau"),
    "PROP_fernseher": dict(
        zweck="Alter Röhrenfernseher in der Bude (S40–S42, Easter Egg).",
        rows=[("Objekt", "Röhrenfernseher im Holzgehäuse auf einer Holzkiste"),
              ("Material / Oberfläche", "Holzgehäuse, gewölbtes Glas, Lautsprechergitter"),
              ("Farben", "Holzbraun, Bildschirm blauweiß mit weichen bunten Disco-Farben"),
              ("Maßstab", "wie ein echter Fernseher der 1970er"),
              ("Besonderheit", "zwei große runde Drehknöpfe rechts, Hasenohr-Antenne oben, eingeschaltet, **kein Bild, kein Text**")],
        bg="dunkelgrau"),
}

# ---------- Sets ----------
SETS = {
    "SET_wort": dict(
        zweck="Besinnliches Nachtprogramm „Das Wort zum Sumpf“ (S02–S04).",
        inv=[("Hintergrund / Wand", "dunkle Holzvertäfelung mit gerahmter Zypressen-Stickerei"),
             ("Möbel / Hauptobjekte", "abgenutzter grüner Samt-Ohrensessel in der Mitte, dahinter ein rauer Steinkamin mit Feuer"),
             ("Kleinteile", "kleiner Holz-Beistelltisch mit alter Messing-Öllampe und Glaskrug mit Moonshine"),
             ("Boden", "Holzdielen mit geflochtenem Teppich"),
             ("Platz für die Figur", "die Sitzfläche des Ohrensessels")],
        licht=[("Hauptlicht", "warmes Kaminfeuer von hinten und von der Seite"), ("Fülllicht", "weiches Bernstein"),
               ("Atmosphäre", "ruhig, leichte Körnung"), ("Palette", "Grün, Braun, Bernstein, Gold")],
        kamera="Totale frontal auf Augenhöhe, Sessel, Kamin und Beistelltisch im Bild."),
    "SET_wetter": dict(
        zweck="Billiges lokales Wetterstudio „Sumpf-Wetter“ (S05–S07).",
        inv=[("Hintergrund / Wand", "holzvertäfelte Rückwand"),
             ("Möbel / Hauptobjekte", "Holzstaffelei mit großer handgemalter Sumpfkarte (grünes Land, blaue Flüsse, gemalte Zypressen, ohne Schrift), darauf graue Filzwolken, gelber Filzblitz, großer lila Filzpfeil"),
             ("Kleinteile", "kleiner Holz-Zeigestock an der Staffelei, Stehlampe am Bildrand"),
             ("Boden", "schlichter Studioboden"),
             ("Platz für die Figur", "rechts neben der Karte")],
        licht=[("Hauptlicht", "flaches, helles Studiolicht"), ("Fülllicht", "gleichmäßig"),
               ("Atmosphäre", "klar, keine Effekte"), ("Palette", "Holzbraun, Grün, Blau, Lila, Gelb")],
        kamera="Frontale Totale wie eine feste Studiokamera."),
    "SET_kueche": dict(
        zweck="Kochsendung „Kochen mit Banjoe“ in der Sumpf-Hütte (S12–S15).",
        inv=[("Hintergrund / Wand", "orange Fliesenwand"),
             ("Möbel / Hauptobjekte", "alter schwarzer Holzofen mit Ofenrohr, darauf ein großer schwarzer Gusseisen-Topf mit Deckel und aufsteigendem Dampf"),
             ("Kleinteile", "rustikale Holzregale mit Gläsern (Bohnen, Reis, Gewürze), Gusseisenpfanne an der Wand, Holztheke mit Schneidebrett, Zwiebeln, Sellerie, Holzlöffel"),
             ("Boden", "Holzboden, unter der Theke ein rot-weiß karierter Vorhang"),
             ("Platz für die Figur", "neben dem Herd")],
        licht=[("Hauptlicht", "warmes, gesättigtes Orange"), ("Fülllicht", "weich, warm"),
               ("Atmosphäre", "Dampf vom Topf"), ("Palette", "Orange, Schwarz, Rot-Weiß, Holzbraun")],
        kamera="Frontale Totale auf Augenhöhe."),
    "SET_steg_nacht": dict(
        zweck="Ruhiger Steg im Mondnebel für den Spätfilm (S16–S18).",
        inv=[("Hintergrund / Wand", "bemalter Nachthimmel mit großem Mond, Zypressen mit langem Spanischem Moos"),
             ("Möbel / Hauptobjekte", "wackliger Holzsteg, am Ende ein leerer alter Holzschaukelstuhl"),
             ("Kleinteile", "Holzkiste mit brennender Petroleumlaterne, kleine Blechdach-Hütte rechts mit warm leuchtender Tür"),
             ("Boden", "Stegplanken, darunter dunkles stilles Wasser mit tiefem Nebel"),
             ("Platz für die Figur", "Stegkante und Schaukelstuhl")],
        licht=[("Hauptlicht", "kaltes Mondlicht in Blau"), ("Fülllicht", "warmes Laternenorange"),
               ("Atmosphäre", "tiefer Nebel über dem Wasser"), ("Palette", "Mondblau, Dunkelgrün, Laternenorange")],
        kamera="Weite Ansicht, Steg von der Seite, Mond hinter dem Steg."),
    "SET_steg_disco": dict(
        zweck="Derselbe Steg als Club „Disco Bayou“ bei jedem Drop (S08–S11, S21–S38).",
        inv=[("Hintergrund / Wand", "wie Basis-Set (Nachthimmel, Mond, Zypressen), jetzt mit neonleuchtendem Moos wie ein Laservorhang in Pink und Grün"),
             ("Möbel / Hauptobjekte", "gleicher Steg, gleiche Hütte, gleiche Bäume, **ohne** Schaukelstuhl"),
             ("Kleinteile", "hunderte leuchtende gelbe Glühwürmchen als Discokugel, Seerosen leuchten wie Neon-Pads in Grün und Violett"),
             ("Boden", "nasse Planken, die die Farben spiegeln"),
             ("Platz für die Figur", "Stegmitte")],
        licht=[("Hauptlicht", "harte farbige Lichtstrahlen in Grün, Violett und Gold von oben"), ("Fülllicht", "Farbreflexe vom Wasser"),
               ("Atmosphäre", "dicker Bühnennebel"), ("Palette", "Grün, Violett, Gold, Pink")],
        kamera="Exakt dieselbe Kameraposition wie SET_steg_nacht.", basis="SET_steg_nacht"),
    "SET_teleshop": dict(
        zweck="Grelles Teleshopping-Studio (S19).",
        inv=[("Hintergrund / Wand", "knalliges Pink und Zitronengelb mit großen glitzernden Sternen"),
             ("Möbel / Hauptobjekte", "rundes drehbares Präsentier-Podest mit kleinem Samtkissen"),
             ("Kleinteile", "billiger Lamettavorhang, zwei **leere** Präsentiertafeln auf Ständern"),
             ("Boden", "glatter Studioboden"),
             ("Platz für die Figur", "hinter dem Podest")],
        licht=[("Hauptlicht", "helles flaches Studiolicht mit leicht überstrahltem Glanz"), ("Fülllicht", "gleichmäßig"),
               ("Atmosphäre", "Glitzer"), ("Palette", "Pink, Zitronengelb, Silber")],
        kamera="Frontale Totale."),
    "SET_news": dict(
        zweck="Nachrichtenstudio (S25–S27).",
        inv=[("Hintergrund / Wand", "dunkelblaue Rückwand mit **leerem** rundem Emblem (keine Buchstaben)"),
             ("Möbel / Hauptobjekte", "Nachrichtenpult aus Holzfurnier mit Papierstapel und altem Mikrofon, dahinter ein Drehstuhl"),
             ("Kleinteile", "großer **leerer** Monitorrahmen an der Wand, runde uhrähnliche Form ohne Zahlen"),
             ("Boden", "schlichter Studioboden"),
             ("Platz für die Figur", "hinter dem Pult")],
        licht=[("Hauptlicht", "flach, leicht kalt"), ("Fülllicht", "gleichmäßig"),
               ("Atmosphäre", "nüchtern"), ("Palette", "Dunkelblau, Holzbraun, Grau")],
        kamera="Frontale Ansicht."),
    "SET_jingle": dict(
        zweck="Sender-Jingle-Bühne (S32).",
        inv=[("Hintergrund / Wand", "tiefblaue Studio-Rückwand mit weichem kreisrunden Spot in der Mitte"),
             ("Möbel / Hauptobjekte", "niedrige runde Plattform mit silbernem Glitter"),
             ("Kleinteile", "gemalte Schilfrohre und eine Mondsichel-Ausschnitt an den Seiten"),
             ("Boden", "Glitterplattform"),
             ("Platz für die Figur", "Mitte der Plattform im Spot")],
        licht=[("Hauptlicht", "weicher runder Spot"), ("Fülllicht", "blau, gedämpft"),
               ("Atmosphäre", "leichter Dunst"), ("Palette", "Tiefblau, Silber")],
        kamera="Frontale Ansicht."),
    "SET_wohnzimmer": dict(
        zweck="Dunkle Sumpf-Bude bei Nacht, in der Banjoe fernsieht (S40–S42).",
        inv=[("Hintergrund / Wand", "raue Holzwände mit Fischernetzen, Käfigen und Seilrollen, kleines Fenster mit dunklem Sumpf und ein paar Glühwürmchen"),
             ("Möbel / Hauptobjekte", "durchgesessenes Blumensofa in der Mitte, davor auf einer Holzkiste der Röhrenfernseher mit Hasenohr-Antenne"),
             ("Kleinteile", "Blechdosen auf Regalen"),
             ("Boden", "Holzboden"),
             ("Platz für die Figur", "auf dem Sofa, gesehen von hinten")],
        licht=[("Hauptlicht", "der blauweiße Fernseher ist die einzige Lichtquelle"), ("Fülllicht", "keins"),
               ("Atmosphäre", "dunkel, Low-Key"), ("Palette", "Blauweiß, Dunkelbraun, Schwarz")],
        kamera="Weite Ansicht von hinter dem Sofa."),
}

# ---------- Figuren ----------
FIGS = {
    "BANJOE_portrait": dict(zweck="Gesichtsreferenz für fast jeden Clip.", ansicht="portrait", maul="zu", reihe=2,
                         pose="Kopf und Schultern, streng frontal, Blick in die Kamera, ruhig freundlich, Hut komplett sichtbar mit Platz darüber"),
    "BANJOE_mund": dict(zweck="Referenz fürs Klappmaul bei Lipsync-Clips.", ansicht="portrait", maul="offen", reihe=6,
                     pose="wie das Porträt (gleicher Ausschnitt, gleiches Licht), nur das Maul ist weit offen wie bei einer singenden Handpuppe, rote Innenseite und rosa Zunge, der Unterkiefer mit Bart klappt nach unten"),
    "BANJOE_ganzkoerper": dict(zweck="Proportionen und Kostüm in Ganzkörper-Einstellungen.", ansicht="ganzkoerper", maul="zu", reihe=3,
                            pose="Ganzkörper vom Hut bis zu den Stiefeln, aufrecht, frontal, Arme locker, Filzhände leicht offen, Füße leicht auseinander, **kein Banjo**, Platz über dem Hut und unter den Stiefeln"),
    "BANJOE_ruecken": dict(zweck="Rückansichten (Sofa, Steg).", ansicht="ruecken", maul="zu", reihe=None,
                        pose="Ganzkörper exakt von hinten, aufrecht, Arme locker, kein Gesicht sichtbar, **kein Banjo**"),
    "BANJOE_mit_banjo": dict(zweck="Haltung und Größenverhältnis mit Banjo.", ansicht="mit_requisit", maul="zu", reihe=4,
                          pose="Ganzkörper, leicht gedreht (Dreiviertel nach links), Banjokorpus am Bauch, Hals diagonal nach links oben, linke Hand am Hals, rechte Hand zupft am Steg, Banjo im richtigen Maßstab, glückliche Augen"),
    "BANJO": dict(zweck="Das Banjo allein als Detailreferenz.", ansicht="mit_requisit", maul="entfaellt", reihe=5,
                  pose="steht allein aufrecht, frontal, komplett vom Kopf bis zum Resonator, niemand hält es"),
    "BANJOE_haende": dict(zweck="Makro der Filzhände am Banjo (S13, S18).", ansicht="makro", maul="entfaellt", reihe=None,
                       pose="Makro nur der Filzhände am Banjo: rechte Hand zupft am hellen Steg, linke Hand am dunklen Hals mit Perlmutt-Punkten, olivgrüne hochgekrempelte Ärmel am Rand"),
    "BANJOE_profil": dict(zweck="Optional: Seitenprofil, falls das Gesicht im Profil abdriftet.", ansicht="profil", maul="zu", reihe=None,
                       pose="Kopf und Schultern im exakten Profil nach rechts, Maul zu"),
}
FIG_FMT = {"2.1": "3:4", "2.2": "3:4", "2.3": "9:16", "2.4": "9:16", "2.5": "9:16", "2.6": "9:16", "2.7": "16:9", "2.8": "3:4"}


def versions_rows(stem, folder, is_start=False):
    rows = []
    alt = REF / "_alt"
    if alt.exists():
        for p in sorted(alt.glob(f"{stem}*")):
            rows.append((p.stem, "ersetzt", "älteres Bild, siehe `_alt/`"))
    for extra in (f"{stem}_alt",):
        if (REF / f"{extra}.png").exists():
            rows.append((extra, "ersetzt", "ältere Fassung"))
    return rows


def versions_table(file_rel, stem, folder):
    cur = ROOT / file_rel
    rows = [f"| aktuell | `{ren(Path(file_rel).name)}` | " + ("abgenommen" if cur.exists() else "noch nicht erzeugt") + " | |"]
    for s, st, note in versions_rows(stem, folder):
        rows.append(f"| früher | `{ren(s)}.png` | {note} | {st} |")
    return "| Version | Datei | Stand | Urteil |\n|---|---|---|---|\n" + "\n".join(rows)


# ---------- Dokument-Bauer ----------
INDEX = {"figuren": [], "props": [], "sets": [], "startbilder": []}


def build_fig():
    for n, title, f, d, inp, hint, prompt in BR.R:
        if not n.startswith("2."):
            continue
        stem = f[:-4]
        info = FIGS[stem]
        nid = ren(stem)
        paths = [path_of(i) for i in inp]
        prompt_full = ren(role_line(inp) + " " + prompt)
        inputs = [(ren(p), ren(role_de(i))) for p, i in zip(paths, inp)]
        status = "abgenommen" if exists(f"Charaktere/{f}") else "offen"
        head = fm(dict(typ="figur", id=nid, figur="BANJOE", name=ren(title), datei=ren(f"Charaktere/{f}"), format=FIG_FMT[n],
                       ansicht=info["ansicht"], maul=info["maul"], reihenfolge_im_video=info["reihe"], engine="gemini",
                       status=status, version=1), inputs)
        rows = [("Material / Haut", "warmes gelb-oranges Filzfell (nicht ocker, nicht braun)"),
                ("Gesicht", "große weiße Ping-Pong-Augen mit schwarzen Pupillen, dicke dunkle Filz-Brauen, kleine runde Filznase, kurzer zotteliger Salz-und-Pfeffer-Bart mit Schnurrbart"),
                ("Kopfbedeckung / Haar", "zerschlissener schwarzer Zylinder mit gerissenem braunem Lederband, graues Haar an den Seiten"),
                ("Kleidung", "olivgrünes Arbeitshemd mit hochgekrempelten Ärmeln, verwaschene blaue Latzhose mit Messingschnallen und Sackleinen-Flicken an beiden Knien"),
                ("Schuhe / Hände", "abgeschabte braune Lederstiefel, weiche Filzhände"),
                ("Ansicht und Pose", info["pose"]),
                ("Maul", {"zu": "geschlossen", "offen": "weit offen mit roter Innenseite und rosa Zunge", "entfaellt": "nicht sichtbar"}[info["maul"]]),
                ("Verboten", "kein Text, keine Logos, keine anderen Figuren, kein Requisit außer genannt")]
        if stem == "BANJO":
            rows = [("Objekt", "altes, abgenutztes Fünfsaiter-Resonator-Banjo"),
                    ("Material", "dunkelbraune Holz-Rückseite, vergilbtes pergamentartiges Fell mit dunklen Spielspuren, matter Nickel-Rand, Haken und Armauflage, schlichter Nickel-Saitenhalter ohne Logo, heller Holzsteg"),
                    ("Hals / Kopf", "dunkler Hals mit kleinen Perlmutt-Punkten, dunkler Kopf mit vier gealterten Wirbeln, Wirbel der fünften Saite seitlich am Hals"),
                    ("Ansicht und Pose", info["pose"]),
                    ("Verboten", "kein Text, kein Logo, keine Gravur, keine Hand")]
        tbl = "| Merkmal | Festlegung |\n|---|---|\n" + "\n".join(f"| {a} | {b} |" for a, b in rows)
        inp_tbl = "| Nr | Datei | Rolle |\n|---|---|---|\n" + "\n".join(
            f"| {i} | `{p}` | {r} |" for i, (p, r) in enumerate(inputs, 1))
        reihe_txt = (f"Platz {info['reihe']} in der Bildreihenfolge des Videomodells" +
                     (" (nur bei Lipsync-Clips)" if info["reihe"] == 6 else "")) if info["reihe"] else "nur bei Bedarf (Szenen mit dieser Ansicht)"
        nach = "```\nKeep everything identical, only <eine einzige Änderung>.\n```"
        body = "\n".join([
            f"\n# {nid} – {ren(title)}", "",
            "> **Regel:** Eine Ansicht, ein Dokument, ein Bild. Die Figur muss in allen Ansichten **100 % identisch** aussehen." + (f"\n>\n> {ren(hint)}" if hint else ""), "",
            "## 1. Zweck", f"{ren(info['zweck'])} Position im Video: {reihe_txt}.", "",
            "## 2. Merkmale (Identität, in jeder Ansicht gleich)", ren(tbl), "",
            "## 3. Input", inp_tbl, "",
            "Fertige Ansichten immer **zuletzt** hochladen und im Prompt als „last reference image“ benennen.", "",
            "## 4. Prompt (vollständig, kopierfertig)", "", "```", prompt_full, "```", "",
            "## 5. Nachbesserung", nach, "",
            "## 6. Abnahme", abnahme(["Gesicht, Farbe, Material wie auf den Charakterbögen", "Kleidung und Hut vollständig, nichts abgeschnitten",
                                      "Ansicht und Format wie im Kopfblock", "Maul wie im Kopfblock", "Hintergrund glatt, hellgrau, kein Boden-Schatten",
                                      "Kein Text, kein Logo, keine Zusatzobjekte", "Identisch zu den schon abgenommenen Ansichten"]), "",
            "## 7. Versionen", versions_table(f"Charaktere/{f}", stem, "Charaktere"), "",
            "## 8. Notizen",
            "Das Ganzkörper-Bild hat einen weißen Grund, der in Clips (S15) ins Bild schlug. Dort die Ganzkörper-Referenz weglassen." if stem == "BANJOE_ganzkoerper" else "Keine besonderen Vorkommnisse.", ""])
        write("figuren", f"{nid}.md", head + "\n" + body)
        INDEX["figuren"].append((nid, ren(title), status, info["ansicht"]))


def used_in(fname):
    out = []
    for n, (title, inp, *_r) in BS.P.items():
        files = NEU[n][0] if n in NEU else inp
        if fname in files:
            out.append(n)
    return out


def build_prop_set(kind):
    for n, title, f, d, inp, hint, prompt in BR.R:
        stem = f[:-4]
        if kind == "prop" and not stem.startswith("PROP_"):
            continue
        if kind == "set" and not stem.startswith("SET_"):
            continue
        info = (PROPS if kind == "prop" else SETS)[stem]
        shortname = stem.split("_", 1)[1]
        paths = [path_of(i) for i in inp]
        inputs = [(ren(p), ren(role_de(i))) for p, i in zip(paths, inp)]
        status = "abgenommen" if exists(f"Referenzbilder/{f}") else "offen"
        uses = used_in(f)
        prompt_full = ren((role_line(inp) + " " if inp else "") + prompt)
        inp_tbl = ("| Nr | Datei | Rolle |\n|---|---|---|\n" + "\n".join(f"| {i} | `{p}` | {r} |" for i, (p, r) in enumerate(inputs, 1))) if inputs else "keiner"
        common = dict(typ=kind, id=stem, name=ren(title.split(": ", 1)[-1]), datei=f"Referenzbilder/{f}",
                      format="16:9", engine="gemini", status=status, version=1, verwendet_in=uses)
        if kind == "prop":
            common = {**common, "hintergrund": info["bg"]}
            head = fm(common, inputs)
            tbl = "| Merkmal | Festlegung |\n|---|---|\n" + "\n".join(f"| {a} | {b} |" for a, b in info["rows"]) + \
                  "\n| Verboten | kein Text, keine Buchstaben, keine Logos, keine Etiketten, keine zweiten Objekte |"
            body = ["", f"# {stem} – {ren(title)}", "",
                    "> **Regel:** Ein Requisit, ein Dokument, ein Bild.", "",
                    "## 1. Zweck", ren(info["zweck"]), "",
                    "## 2. Merkmale (müssen im Bild stimmen)", tbl, "",
                    "## 3. Input", inp_tbl, "",
                    "## 4. Prompt (vollständig, kopierfertig)", "", "```", prompt_full, "```", "",
                    "## 5. Nachbesserung", "```\nKeep everything identical, only <eine einzige Änderung>.\n```", "",
                    "## 6. Abnahme", abnahme(["Objekt vollständig im Bild, mit Rand", "Material und Farbe wie in Abschnitt 2",
                                              "Kein Text, kein Logo, kein Etikett, keine Zusatzobjekte, keine Person",
                                              "Hintergrund glatt und einfarbig, keine harten Schatten",
                                              "Wirkt als echtes, handgemachtes Objekt (nicht glatt, nicht CGI)",
                                              "Leuchtende Teile sichtbar (nur bei dunklem Hintergrund)"]), "",
                    "## 7. Versionen", versions_table(f"Referenzbilder/{f}", stem, "Referenzbilder"), "",
                    "## 8. Notizen", ren(hint) if hint else "Keine besonderen Vorkommnisse.", ""]
            write("props", f"{stem}.md", head + "\n" + "\n".join(body))
            INDEX["props"].append((stem, ren(title), status, ", ".join(uses)))
        else:
            common = {**common, "basis_set": info.get("basis")}
            head = fm(common, inputs)
            inv = "| Bereich | Festlegung |\n|---|---|\n" + "\n".join(f"| {a} | {b} |" for a, b in info["inv"]) + \
                  "\n| Verboten | kein Text, keine Zahlen, keine Logos, keine Personen |"
            licht = "| | Festlegung |\n|---|---|\n" + "\n".join(f"| {a} | {b} |" for a, b in info["licht"])
            variant = ""
            if info.get("basis"):
                variant = "\n\nDieses Set ist eine **Variante** von `" + info["basis"] + "`: gleiche Anordnung, gleiche Kamera, nur das Licht ändert sich."
            body = ["", f"# {stem} – {ren(title)}", "",
                    "> **Regel:** Ein Schauplatz, ein Dokument, ein Bild. **Immer leer, ohne Figur**." + variant, "",
                    "## 1. Zweck", ren(info["zweck"]), "",
                    "## 2. Inventar (bleibt in jedem Startbild gleich)", inv, "",
                    "## 3. Licht und Farbe", licht, "",
                    "## 4. Kamera", info["kamera"], "",
                    "## 5. Input", inp_tbl, "",
                    "## 6. Prompt (vollständig, kopierfertig)", "", "```", prompt_full, "```", "",
                    "## 7. Nachbesserung", "```\nKeep everything identical, only <eine einzige Änderung>.\n```", "",
                    "## 8. Abnahme", abnahme(["Niemand im Bild, auch keine Silhouetten", "Alle Teile aus Abschnitt 2 vorhanden und an ihrem Platz",
                                              "Kein Text, keine Zahlen, kein Logo (auch nicht auf Kleinteilen oder Bildschirmen)",
                                              "Licht und Palette wie in Abschnitt 3", "Platz für die Figur frei und groß genug",
                                              "Wirkt handgebaut und echt, nicht CGI",
                                              "Bei Variante: Anordnung deckungsgleich mit dem Basis-Set"]), "",
                    "## 9. Varianten dieses Sets",
                    "| id | Stimmung | Datei |\n|---|---|---|\n" + (f"| {stem} | {'Variante von ' + info['basis'] if info.get('basis') else 'Basis'} | `{f}` |"), "",
                    "## 10. Versionen", versions_table(f"Referenzbilder/{f}", stem, "Referenzbilder"), "",
                    "## 11. Notizen", ren(hint) if hint else "Keine besonderen Vorkommnisse.", ""]
            write("sets", f"{stem}.md", head + "\n" + "\n".join(body))
            INDEX["sets"].append((stem, ren(title), status, ", ".join(uses)))


def einstellung(scene):
    s = scene[:140].lower()
    if "macro" in s:
        return "Makro"
    if "insert" in s:
        return "Insert"
    if "top-down" in s:
        return "Draufsicht"
    if "close-up" in s or "close shot" in s or "medium close-up" in s:
        return "Nah"
    if "medium-wide" in s or "medium wide" in s:
        return "Halbtotale"
    if "medium" in s:
        return "Halbnah"
    if "wide" in s or "full shot" in s or "high wide" in s:
        return "Totale"
    return "Halbnah"


def maul_of(scene, n):
    s = scene.lower()
    if n in NEU:
        return "zu"
    if re.search(r"mouth wide open|mouth open|open in joy|mouth (half|wide) open|half open", s):
        return "offen"
    if "slightly open" in s:
        return "leicht offen"
    return "zu"


def build_start():
    for n, (title, inp, banjo, sty, scene, note) in BS.P.items():
        s = SHOTS[n]
        neu = n in NEU
        if n == "S32":
            title = "Senderjingle"
        short = title.split(" – ", 1)[-1]
        titel = short if short.startswith(s["sendung"]) else f"{s['sendung']} – {short}"
        if neu:
            inp, body = NEU[n]
        else:
            parts = []
            if any(i.startswith("BANJOE_") for i in inp) and n not in ("S06", "S09", "S13", "S18", "S24"):
                parts.append(BS.FIG)
            if banjo or n in ("S18",):
                parts.append(BS.BAN)
            if any(i.startswith("SET_") for i in inp):
                parts.append(BS.SET)
            parts += [scene, sty]
            body = "\n".join(parts)
        prompt_full = ren(role_line(inp) + "\n" + body)
        lip = "ja" if (s["lipsync"] in ("spoken", "chop") and n != "S32") else "nein"
        m = re.search(r"Clipsekunde (\d+),(\d)", note + " " + s["bild"])
        voice = float(f"{m.group(1)}.{m.group(2)}") if (m and lip == "ja") else None
        maul = maul_of(scene, n)
        if lip == "ja" and voice is not None and voice <= 0.5 and not neu:
            maul = "leicht offen" if maul != "offen" else maul
        figur = "nein" if n in ("S06", "S09") else ("teilweise" if n in ("S13", "S18", "S24", "S40") else "ja")
        ein = einstellung(scene)
        if n == "S06":
            ein = "Insert"
        status = "abgenommen" if exists(f"Referenzbilder/{n}_start.png") else "offen"
        paths = [path_of(i) for i in inp]
        inputs = [(ren(p), ren(role_de(i))) for p, i in zip(paths, inp)]
        head = fm(dict(typ="startbild", id=f"{n}_Start", clip=n, titel=ren(titel),
                       datei=f"Referenzbilder/{n}_start.png", format="16:9", engine="gemini",
                       song_zeit=f"Takt {s['takt_von']}–{s['takt_bis']} ({s['start']:.2f}–{s['ende']:.2f} s)", dauer_s=10,
                       lipsync=lip, stimme_ab_s=voice, maul=maul, figur_im_bild=figur, einstellung=ein,
                       status=status, version=2 if neu else 1), inputs)
        set_f = [i for i in inp if i.startswith("SET_")]
        prop_f = [i for i in inp if i.startswith("PROP_")]
        fig_f = [i for i in inp if i.startswith(("BANJOE_", "BANJO"))]
        maul_regel = {
            "zu": "zu. " + ("Neu gerendert, weil das alte Startbild ein offenes Maul hatte: Das Videomodell klappert sonst das Maul ohne Stimme." if neu else
                            ("Lipsync: Die Stimme setzt erst bei Clipsekunde %s ein." % str(voice).replace(".", ",") if (lip == "ja" and voice is not None) else
                             "Clip ohne Lipsync, offenes Maul bringt das Videomodell zum Klappern." if figur != "nein" else "Keine Figur im Bild.")),
            "leicht offen": "leicht offen, weil die Stimme sofort bei Clipsekunde %s einsetzt." % (str(voice).replace(".", ",") if voice is not None else "0,0"),
            "offen": "offen, weil die Handlung es verlangt (Jubel, Gesang im Bild). Nur so lassen, wenn der Clip nicht bei Sekunde 0 klappern soll.",
        }[maul]
        brief = [("Handlung im Clip", ren(s["bild"])), ("Kamera", ren(s["kamera"])),
                 ("Bewegung später", ren(s["kamera"]) + " (gehört nicht in den Bildprompt)"),
                 ("Besonderheiten", ren(note) if note else "keine")]
        brief_t = "| | |\n|---|---|\n" + "\n".join(f"| {a} | {b} |" for a, b in brief)
        inp_tbl = "| Nr | Datei | Rolle im Prompt |\n|---|---|---|\n" + "\n".join(
            f"| {i} | `{p}` | Image {i} = {r} |" for i, (p, r) in enumerate(inputs, 1))
        body_md = "\n".join([
            "", f"# {n}_Start – {ren(title)}", "",
            "> **Regel:** Das Startbild ist der **erste Frame** des Clips (im Videomodell „Picture 1“). Es zeigt genau die Ausgangslage: Ausschnitt, Pose, Licht und Maulstellung bei Sekunde 0.", "",
            "## 1. Shot-Brief", brief_t, "",
            "## 2. Welche Bilder sind im Bild?",
            f"- Figur: {'ja (' + ', '.join(ren(f) for f in fig_f) + ')' if fig_f and figur != 'nein' else 'nein'}",
            f"- Set: {', '.join(set_f) if set_f else 'keins (Werbe-Look)' if n in ('S28', 'S29') else 'keins'}",
            f"- Requisiten: {', '.join(prop_f) if prop_f else 'keine'}",
            "- Verboten im Bild: Text, Logos, Untertitel, fremde Figuren, Zusatzobjekte", "",
            "## 3. Input (Upload-Reihenfolge)", inp_tbl, "",
            "## 4. Maulstellung", f"**Im Startbild: {maul_regel}**", "",
            "## 5. Prompt (vollständig, kopierfertig)", "", "```", prompt_full, "```", "",
            "## 6. Nachbesserung",
            "Figur driftet:", "```\nKeep the scene, only make the character identical to Image 1: same skin color, same nose, same beard, same costume.\n```",
            "Maul falsch:", "```\nKeep everything identical, only close the mouth completely.\n```",
            "Allgemein:", "```\nKeep everything identical, only <eine einzige Änderung>.\n```", "",
            "## 7. Abnahme", abnahme(["Identität: Haut, Augen, Nase, Bart, Hut, Kostüm wie Referenz", f"Maul wie festgelegt ({maul})",
                                      "Ausschnitt und Pose passen zur Handlung", "Set deckungsgleich mit dem Set-Bild",
                                      "Requisiten vorhanden, richtig groß, richtig gehalten", "Kein Text, kein Logo, keine Zusatzfiguren",
                                      "Hände, Finger, Banjo anatomisch und mechanisch plausibel",
                                      "Licht so, dass Gesicht (bei Lipsync das Maul) klar zu sehen ist"]), "",
            "## 8. Versionen", versions_table(f"Referenzbilder/{n}_start.png", f"{n}_start", "Referenzbilder"), "",
            "## 9. Übergabe an das Videomodell",
            "Startbild = **Picture 1**, danach Figur-Bilder, Banjo, Maul-Bild nur bei Lipsync, Set, Requisiten. Bewegung und Zeitstempel der Stimme stehen im Szenenbrief (`Drehbuch/szenen/%s.md`)." % n, "",
            "## 10. Notizen",
            ("Nach der Sichtung vom 21./26.11.2026 neu aufgebaut (Variante A, vollständig neu), altes Bild in `Referenzbilder/_alt/`." if neu else "Keine besonderen Vorkommnisse."), ""])
        write("startbilder", f"{n}_Start.md", head + "\n" + body_md)
        INDEX["startbilder"].append((f"{n}_Start", ren(titel), status, f"{lip}, Maul {maul}"))


def build_index():
    o = ["# Bildprompt-Dokumente – The Lonely Banjo Man (Banjoe)", "",
         "Erzeugt von `_tools/scripts/build_bildprompt_docs.py`. Eine Markdown-Datei pro Bild, jeweils mit Kopfblock (YAML), vollständigem Prompt, Abnahme und Versionen. "
         "Erklärung der Formate: [../README.md](../README.md).", ""]
    names = {"figuren": "Figuren und Banjo", "props": "Requisiten", "sets": "Sets", "startbilder": "Startbilder"}
    for k in ("figuren", "props", "sets", "startbilder"):
        o += [f"## {names[k]} ({len(INDEX[k])})", "", "| id | Titel | Status | Hinweis |", "|---|---|---|---|"]
        o += [f"| [{i}]({k}/{i}.md) | {t} | {s} | {h} |" for i, t, s, h in INDEX[k]]
        o.append("")
    (OUT / "INDEX.md").write_text("\n".join(o), encoding="utf-8", newline="\n")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for sub in ("figuren", "props", "sets", "startbilder"):
        shutil.rmtree(OUT / sub, ignore_errors=True)
    build_fig()
    build_prop_set("prop")
    build_prop_set("set")
    build_start()
    build_index()
    print({k: len(v) for k, v in INDEX.items()})


if __name__ == "__main__":
    main()
