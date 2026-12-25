# Skripte

Werkzeuge ohne Projektdaten. Alles Projektbezogene steht im Projektordner, vor allem in `projekt.json`.

```powershell
pip install -r requirements.txt
python projekt_anlegen.py D:\MeinMusikvideo "Mein Song" --fps 48
cd D:\MeinMusikvideo
python _tools/scripts/analyze_structure.py
```

ffmpeg und ffprobe müssen installiert sein. Der Projektordner ist der Ordner mit `projekt.json`, in dem du gerade bist, oder der Pfad in der Umgebungsvariable `MV_PROJEKT`. Jedes Skript erklärt seine Eingaben im Kopf der Datei.

| Phase | Skript | Zweck |
|---|---|---|
| Start | `projekt_anlegen.py` | Ordner, Vorlagen und Skripte ins Projekt, Bildrate 24 oder 48 mit `--fps`, Film mit Dialog mit `--kurzfilm`, überschreibt nichts |
| 1 | `analyze_structure.py` | Pegel je Spur, Tempo, Versatz zwischen Mix und Stems |
| 1 | `transcribe_regions.py` | Stellen mit Stimme finden und einzeln transkribieren (faster-whisper) |
| 1 | `build_timeline.py` | Song-Zeitleiste aus `Timeline/sektionen.json` |
| 3 | `build_storyboard.py` | Storyboard und Shotliste aus `Storyboard/shots.json`, mit `--audio` die Audio-Schnitte |
| 3 bis 8 | `build_animatic.py` | der ganze Song als grobe Vorschau aus Clips, Startbildern, Skizzen, Layoutbildern oder Texttafeln |
| 4 | `set_layout.py` | Klötzchenmodell, Grundriss, Layoutbilder und Raumplan |
| 5 | `bildprompts.py` | Bildprompt-Dokumente anlegen, prüfen, auflisten |
| 5 | `build_checkliste.py` | Checkliste zum Abarbeiten, mit `stand` die Abnahmen zurückholen |
| 5, 8 | `flach_pruefen.py` | misst, ob Bilder und Clips flach genug für die Farbkorrektur sind |
| 6 | `build_szenen.py` | Scene Briefs aus `Drehbuch/clipdaten.json`, mit `--ohne-verbote` eine Vergleichsfassung |
| 6 | `h3_prompt_writer.py` | Video-Prompts über den lokalen H3 Prompt Writer, mit `--check` prüfen, `--ohne-verbote` für die Vergleichsfassung |
| 6 | `build_drehbuch.py` | Übersicht `DREHBUCH.md` |
| 8 | `clip_pruefen.py` | Messung und Kontaktbogen je Clip, auch Ruckeln in festem Takt und Tonversatz |
| 8 | `dialog_pruefen.py` | Kurzfilm: hört den Clip mit Whisper ab und vergleicht den Text mit dem Drehbuch |
| 8 | `renderlog.py` | Seed, Modell, Schritte und Größe aus den Clips in eine Tabelle |
| 8 | `build_sichtung.py` | Sichtungsseite mit Vergleichsvideos |
| 9 | `schnitt_pruefen.py` | Proberender gegen das Storyboard prüfen, mit `--export` die fertige Datei messen (Datenrate, Lautheit) |
| | `mv.py`, `h3_refs.py` | gemeinsame Grundlage, Bildreihenfolge je Clip |
