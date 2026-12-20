# no0bz Musikvideo Claude Workflow

Ein Claude-Skill für **KI-Musikvideos** von der Song-Analyse bis zum Schnitt. Er führt dich Phase für Phase durch die Produktion: Claude analysiert, plant und schreibt die Prompts, du bedienst Bild-KI, Video-KI und Schnittprogramm und gibst jede Phase frei.

Der Skill ist auf Deutsch. Bild- und Video-Prompts darin sind englisch. Er gilt für jede Musikrichtung und jede Figurenart (Puppe, Mensch, Tier, Cartoon). Entstanden ist er aus zwei echten Projekten: einem deutschen Pop-Song mit zwei Sänger-Figuren und „The Lonely Banjo Man“ (Swamp-Tech-House, Filzpuppe).

## Der Workflow auf einen Blick

```mermaid
flowchart TD
    S0["Schritt 0: Projektparameter<br/>Song, Figuren, Modell"] --> P1["1. Song-Analyse<br/>Höreindruck + Messung"]
    P1 --> P2["2. Konzept<br/>mehrere Varianten, Testbilder"]
    P2 --> P3["3. Figur und Referenzen<br/>Figuren, Sets, Requisiten"]
    P3 --> P4["4. Storyboard und Shotliste"]
    P4 --> P5["5. Startbilder<br/>ein Bild pro Clip"]
    P5 --> P6["6. Scene Briefs und Video-Prompts"]
    P6 --> P7["7. Render<br/>erst Pilot, dann Rest"]
    P7 --> P8["8. Clip-Abnahme<br/>Kontaktbogen, Sichtungsseite"]
    P8 -->|neu rendern| P7
    P8 --> P9["9. Schnitt<br/>DaVinci Resolve"]
    P9 --> P10["10. Doku und Website"]
```

Nach jeder Phase gibst **du** frei (Konzept, Storyboard, Bilder, Clips, Schnittplan). Erst dann geht es weiter.

## Wer macht was?

| | Claude | Du |
|---|---|---|
| Song | misst Pegel, Zeiten, Tempo, transkribiert den Gesang | lädst den Mix bei Gemini hoch und bringst den Höreindruck mit (Claude kann nicht hören) |
| Planung | Konzepte, Storyboard, Shotliste, Zeitleiste | wählst das Konzept, segnest das Storyboard ab |
| Bilder | schreibt vollständige, kopierfertige Prompts, ein Dokument pro Bild | erzeugst die Bilder in deiner Bild-KI und gibst sie frei |
| Clips | Scene Briefs, Video-Prompts, Abnahme-Berichte | renderst in ComfyUI und wählst die Variante |
| Schnitt | Schnittplan, Rohschnitt per Skript | machst den Feinschnitt und den finalen Export |
| Doku | führt das Logbuch (`WEBSITE-DOKU.md`) | entscheidest, was veröffentlicht wird |

Claude startet keine Renderjobs und fasst deine Workflows nicht an.

## So arbeitest du mit dem Skill

1. **Projektordner anlegen**, zum Beispiel `D:\MeinMusikvideo`. Lege Song (Mix, möglichst auch Stems), Lyrics und vorhandene Figurenbilder hinein.
2. **Skill starten** und das Projekt beschreiben, zum Beispiel: „Neues Musikvideo, Song liegt in `Song/`.“ Der Skill fragt, was fehlt.
3. **Schritt 0 klären:** Tempo (festes Taktraster oder freies Phrasenraster), Gesang und Lipsync, Figurenart, Video-Modell, Render-Rechner. Das Ergebnis landet in der `CLAUDE.md` deines Projekts.
4. **Phase für Phase arbeiten.** Claude liefert, du prüfst und gibst frei. Die Phasen 1 bis 10 stehen oben im Diagramm.
5. **Pro Phase ein neuer Chat.** Die `CLAUDE.md` im Projekt ist die Übergabe: Regeln, Parameter, Pipeline und aktueller Stand. So bleibt jeder Chat kurz und nichts geht verloren.
6. **Skripte nutzen:** Kopiere die Beispielskripte aus `scripts/` in `_tools/scripts/` deines Projekts, setze `MV_PROJEKT` auf deinen Projektordner und passe Figuren, Szenen und Dateinamen an (siehe `scripts/README.md`).

Feste Regeln im Skill: nichts erfinden, nichts löschen (Ersetztes nach `_alt/`, Löschkandidaten nach `_to_delete/`), nichts veröffentlichen ohne ausdrückliches Okay, Doku ab Tag 1.

## Installation

### Claude Code (Desktop-App oder Terminal)

```
/plugin marketplace add DasBrunzel/no0bz-musikvideo-claude-workflow
/plugin install ki-musikvideo@no0bz-musikvideo
```

Aufruf danach mit `/ki-musikvideo:ki-musikvideo`. Updates holst du mit:

```
/plugin marketplace update no0bz-musikvideo
```

Git muss installiert sein. Ist das Repo privat, brauchst du außerdem eine GitHub-Anmeldung mit Zugriff.

### claude.ai im Browser

1. Repo herunterladen oder klonen und `python tools/build_zip.py` ausführen. Das baut `dist/ki-musikvideo_skill.zip`.
2. Das ZIP unter Einstellungen → Skills hochladen. Eine vorhandene Fassung wird ersetzt.

Dort gibt es keine automatische Synchronisation mit GitHub. Für Updates das ZIP neu hochladen.

## Was du sonst noch brauchst

Der Skill funktioniert mit Claude allein, einige Phasen setzen eigene Werkzeuge voraus:

| Werkzeug | Wofür | Phase |
|---|---|---|
| Gemini (oder eine andere KI, die Audio hört) | Höreindruck zum Song | 1 |
| Python mit faster-whisper | Gesang transkribieren, Zeitleiste | 1 |
| Bild-KI (z. B. Gemini / Nano Banana) | Figuren, Sets, Startbilder | 3, 5 |
| ComfyUI mit Video-Modell (bisher MiniMax H3 Ref2Video) | Clips rendern | 7 |
| Ollama (optional, H3 Prompt Writer) | Video-Prompts verfeinern | 6 |
| DaVinci Resolve | Schnitt | 9 |

Andere Video-Modelle gehen auch. Clip-Länge, Referenzlimit und Audio-Eingang dann nachschlagen und die Lehren im Skill mit einem Pilot neu prüfen.

## Inhalt des Repos

```
.claude-plugin/marketplace.json            Marketplace "no0bz-musikvideo"
plugins/ki-musikvideo/
  .claude-plugin/plugin.json
  skills/ki-musikvideo/
    SKILL.md                               der Skill
    references/                            Vorlagen für die Bildprompt-Dokumente (Figur, Prop, Set, Startbild),
                                           Erklärung, Beispiele, Sichtungsseite
    scripts/                               Beispielskripte aus „The Lonely Banjo Man“ (zum Anpassen)
tools/build_zip.py                         baut das ZIP für claude.ai
```

## Pflege

- Die `SKILL.md` ist die Quelle der Wahrheit. Änderungen dort machen und committen, danach das ZIP neu bauen.
- Verweise in der `SKILL.md` sind relativ (`references/…`, `scripts/…`). Keine festen Laufwerkspfade eintragen.
- Die Skripte in `scripts/` sind Beispiele aus einem Projekt, siehe `scripts/README.md`.
- Keine privaten Daten (Adressen, Zugangsdaten, lokale Pfade) ins Repo.
