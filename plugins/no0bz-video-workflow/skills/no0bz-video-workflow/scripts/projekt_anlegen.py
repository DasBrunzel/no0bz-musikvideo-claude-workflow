"""Legt ein neues Projekt an: Ordner, projekt.json, Vorlagendateien, Skripte. Überschreibt nichts.

  python projekt_anlegen.py <Projektordner> "<Titel>" [--fps 24|48] [--kurzfilm]
--fps ist die Bildrate von Clips und Schnitt: 24 wirkt wie Kino, 48 sehr flüssig (Zwischenbilder werden berechnet). Ohne Angabe 48.
--kurzfilm: Film mit Handlung, Dialog und Geräuschen statt Song."""
import json
import shutil
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
ORDNER = ["Song", "Timeline", "Konzepte", "Storyboard", "Set-Layout", "Charaktere", "Referenzbilder", "Bildprompts/figuren", "Bildprompts/props",
          "Bildprompts/sets", "Bildprompts/startbilder", "Checkliste", "Audio", "Drehbuch/szenen", "Drehbuch/prompts", "Clips/_Pruefung", "Postproduktion"]
NUR_SONG, NUR_FILM = ("Song", "Timeline", "Audio"), ("Stimmen", "Ton/probe", "Ton/raumton", "Ton/geraeusche", "Ton/musik")


def main():
    args, fps = sys.argv[1:], None
    if "--fps" in args:
        i = args.index("--fps")
        fps = args[i + 1] if len(args) > i + 1 else ""
        del args[i:i + 2]
    film = "--kurzfilm" in args
    args = [a for a in args if a != "--kurzfilm"]
    if len(args) != 2 or fps not in (None, "24", "48"):
        sys.exit(__doc__)
    ziel, titel = Path(args[0]).resolve(), args[1]
    if fps and (ziel / "projekt.json").exists():
        sys.exit("FEHLER: projekt.json gibt es schon und wird nicht überschrieben. Die Bildrate dort bei clip.fps ändern.")
    if film and (ziel / "projekt.json").exists():
        sys.exit("FEHLER: projekt.json gibt es schon und wird nicht überschrieben. Dort „art“ auf „kurzfilm“ setzen.")
    for o in [o for o in ORDNER if not (film and o in NUR_SONG)] + list(NUR_FILM if film else ()):
        (ziel / o).mkdir(parents=True, exist_ok=True)
    neu = []
    for basis, quelle in [(b, q) for b in ([HIER / "vorlagen"] + ([HIER / "vorlagen_kurzfilm"] if film else [])) for q in sorted(b.rglob("*"))]:
        if quelle.is_file() and not (film and quelle.relative_to(basis).parts[0] in NUR_SONG):
            z = ziel / quelle.relative_to(basis)
            if not z.exists():
                z.parent.mkdir(parents=True, exist_ok=True)
                text = quelle.read_text(encoding="utf-8").replace("{{TITEL}}", json.dumps(titel, ensure_ascii=False)[1:-1])
                if fps and z.name == "projekt.json":
                    text = text.replace('"fps": 48,', f'"fps": {fps},')
                if film and z.name == "projekt.json":
                    text = text.replace('"art": "musikvideo"', '"art": "kurzfilm"')
                z.write_text(text, encoding="utf-8", newline="\n")
                neu.append(z.relative_to(ziel).as_posix())
    for unter, quelle in (("scripts", HIER), ("references", HIER.parent / "references")):
        z = ziel / "_tools" / unter
        if z.exists():
            print(f"_tools/{unter} gibt es schon, bleibt unverändert")
        else:
            shutil.copytree(quelle, z, ignore=shutil.ignore_patterns("__pycache__"))
            neu.append(f"_tools/{unter}/")
    print(f"Projekt: {ziel}\nNeu: {', '.join(neu) or 'nichts'}\nAls Nächstes projekt.json ausfüllen (Schritt 0).")


if __name__ == "__main__":
    main()
