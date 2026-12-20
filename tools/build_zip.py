"""Packt den Skill als ZIP zum Hochladen in claude.ai (Einstellungen -> Skills).

Aufruf:  python tools/build_zip.py     ->  dist/ki-musikvideo_skill.zip   (Ordner ki-musikvideo/ an der Wurzel)
"""
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent.parent
skill = root / "plugins" / "ki-musikvideo" / "skills" / "ki-musikvideo"
dist = root / "dist"
dist.mkdir(exist_ok=True)
zpath = dist / "ki-musikvideo_skill.zip"
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(skill.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts:
            z.write(p, (Path("ki-musikvideo") / p.relative_to(skill)).as_posix())
print(zpath, len(zipfile.ZipFile(zpath).namelist()), "Dateien")
