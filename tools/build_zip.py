"""Packt den Skill als ZIP zum Hochladen in claude.ai (Einstellungen -> Skills).

Aufruf:  python tools/build_zip.py     ->  dist/no0bz-video-workflow_skill.zip   (Ordner no0bz-video-workflow/ an der Wurzel)
"""
import zipfile
from pathlib import Path

NAME = "no0bz-video-workflow"
root = Path(__file__).resolve().parent.parent
skill = root / "plugins" / NAME / "skills" / NAME
dist = root / "dist"
dist.mkdir(exist_ok=True)
zpath = dist / f"{NAME}_skill.zip"
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(skill.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts:
            z.write(p, (Path(NAME) / p.relative_to(skill)).as_posix())
    print(zpath, len(z.namelist()), "Dateien")
