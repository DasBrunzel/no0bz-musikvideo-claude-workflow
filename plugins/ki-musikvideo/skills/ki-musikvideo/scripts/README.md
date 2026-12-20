# Beispielskripte aus dem Projekt „The Lonely Banjo Man“

Das sind **Vorlagen zum Kopieren und Anpassen**, keine fertigen Werkzeuge. Songdaten, Szenen, Figurbeschreibungen und Dateinamen (`BANJOE_*`, `SET_*`, `PROP_*`) gehören zum Banjo-Projekt und müssen ersetzt werden.

**Projektordner:** Alle Skripte lesen den Projektordner aus der Umgebungsvariable `MV_PROJEKT` (sonst der aktuelle Ordner).

```powershell
$env:MV_PROJEKT = "D:\MeinMusikvideo"; $env:PYTHONUTF8 = 1
python build_storyboard.py
```

| Skript | Zweck |
|---|---|
| `analyze_structure.py`, `build_timeline.py` | Song-Zeitleiste (Raster, Sektionen, Pegel) |
| `transcribe_vocals.py`, `transcribe_regions.py` | Gesang transkribieren (faster-whisper) |
| `build_storyboard.py` | `storyboard.json`, mit `--audio` auch die Audio-Schnitte |
| `build_referenz_prompts.py`, `build_startbild_prompts.py` | Gemini-Prompts als eine Sammeldatei |
| `build_bildprompt_docs.py` | je Bild ein Dokument (Figuren, Props, Sets, Startbilder) nach den Vorlagen in `references/` |
| `build_szenen.py`, `szenen_s08_s42.py` | Scene Briefs (Englisch); die Szenendaten sind Beispieldaten |
| `h3_refs.py` | Bildreihenfolge je Clip |
| `h3_prompt_writer.py` | Prompts über den lokalen H3 Prompt Writer (Ollama) |
| `build_drehbuch.py` | Übersicht `DREHBUCH.md` aus den Dateien |
| `schnitt_pruefen.py` | Schnitt gegen Abnahmeliste prüfen |
