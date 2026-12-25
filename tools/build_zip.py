"""Packt Hauptversion und Beta als ZIP zum Hochladen in claude.ai (Einstellungen -> Skills).

Aufruf:  python tools/build_zip.py     ->  dist/ki-musikvideo_skill.zip und dist/ki-musikvideo-beta_skill.zip
"""
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent.parent
dist = root / "dist"
dist.mkdir(exist_ok=True)
for name in ("ki-musikvideo", "ki-musikvideo-beta"):
    skill, zpath = root / "plugins" / name / "skills" / name, dist / f"{name}_skill.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(skill.rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts:
                z.write(p, (Path(name) / p.relative_to(skill)).as_posix())
        print(zpath, len(z.namelist()), "Dateien")
