# no0bz Musikvideo Claude Workflow

Claude-Skill **ki-musikvideo**: der Produktions-Workflow für KI-Musikvideos (Song-Analyse, Konzept, Storyboard, Referenz- und Startbilder,
Video-Prompts, Clip-Abnahme, Schnitt, Doku). Der Skill ist auf Deutsch, Bild- und Video-Prompts darin sind englisch.

## Inhalt

```
.claude-plugin/marketplace.json            Marketplace "no0bz-musikvideo"
plugins/ki-musikvideo/
  .claude-plugin/plugin.json
  skills/ki-musikvideo/
    SKILL.md                               der Skill
    references/                            Vorlagen für die Bildprompt-Dokumente (Figur, Prop, Set, Startbild),
                                           Erklärung, Beispiele, Sichtungsseite
    scripts/                               Beispielskripte aus dem Projekt "The Lonely Banjo Man" (zum Anpassen)
tools/build_zip.py                         baut das ZIP für claude.ai
```

## Installieren

**Claude Code** (Desktop-App oder Terminal), das Repo ist privat, GitHub-Anmeldung nötig:

```
/plugin marketplace add DasBrunzel/no0bz-musikvideo-claude-workflow
/plugin install ki-musikvideo@no0bz-musikvideo
```

Aufruf danach mit `/ki-musikvideo:ki-musikvideo`. Updates holt man mit `/plugin marketplace update no0bz-musikvideo`.

**claude.ai im Browser:** `python tools/build_zip.py` ausführen und `dist/ki-musikvideo_skill.zip` unter Einstellungen → Skills hochladen
(ersetzt die vorhandene Fassung). Dort gibt es keine automatische Synchronisation mit GitHub.

## Pflege

- Die `SKILL.md` ist die Quelle der Wahrheit, Änderungen hier machen und committen, danach ZIP neu bauen.
- Verweise in der `SKILL.md` sind relativ (`references/…`, `scripts/…`). Keine festen Laufwerkspfade eintragen.
- Die Skripte in `scripts/` sind Beispiele aus einem Projekt, siehe `scripts/README.md`.
- Keine privaten Daten (Adressen, Zugangsdaten, lokale Pfade) ins Repo.
