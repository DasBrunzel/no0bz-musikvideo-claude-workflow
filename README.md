# no0bz Musikvideo Claude Workflow

Ein Claude-Skill für **KI-Musikvideos** von der Song-Analyse bis zum Schnitt. Er führt dich Phase für Phase durch die Produktion: Claude analysiert, plant und schreibt die Prompts, du bedienst Bild-KI, Video-KI und Schnittprogramm und gibst jede Phase frei.

Der Skill ist auf Deutsch. Bild- und Video-Prompts darin sind englisch. Er gilt für jede Musikrichtung und jede Figurenart (Puppe, Mensch, Tier, Cartoon). Entstanden ist er aus zwei echten Projekten: einem deutschen Pop-Song mit zwei Sänger-Figuren und „The Lonely Banjo Man“ (Swamp-Tech-House, Filzpuppe).

## Zwei Fassungen

| | Hauptversion | Beta |
|---|---|---|
| Plugin | `ki-musikvideo` (1.1.0) | `ki-musikvideo-beta` (2.0) |
| Aufruf | `/ki-musikvideo:ki-musikvideo` | `/ki-musikvideo-beta:ki-musikvideo-beta` |
| Stand | bleibt vorerst unverändert | wird weiterentwickelt, kann noch Fehler haben |

Beide lassen sich nebeneinander installieren. Die Beta startet nur, wenn du sie ausdrücklich nennst oder das Projekt mit ihr angelegt wurde. **Ab hier beschreibt diese README die Beta.** Die Beschreibung der Hauptversion steht in der [README vom Stand 1.1.0](https://github.com/DasBrunzel/no0bz-musikvideo-claude-workflow/blob/3b03a31/README.md).

Bekannte Schwächen der Hauptversion: Die mitgelieferten Skripte stammen aus einem einzelnen Projekt, einige brechen sofort ab. `build_bildprompt_docs.py` löscht beim Neubau vorhandene Bildprompt-Dokumente. Die Skripte dort also nur als Muster nehmen.

## Der Workflow auf einen Blick

```mermaid
flowchart TD
    S0["Schritt 0: Projektparameter<br/>Song, Figuren, Modell"] --> P1["1. Song-Analyse<br/>Höreindruck + Messung"]
    P1 --> P2["2. Konzept<br/>mehrere Varianten, Testbilder"]
    P2 --> P3["3. Storyboard und Shotliste<br/>Animatic mit dem Song"]
    P3 --> P4["4. Set-Layout<br/>Raumplan, Layoutbilder"]
    P4 --> P5["5. Bildprompts und Checkliste<br/>Figuren, Requisiten, Sets, Startbilder"]
    P5 --> P6["6. Scene Briefs und Video-Prompts"]
    P6 --> P7["7. Render<br/>erst Pilot, dann Rest"]
    P7 --> P8["8. Clip-Abnahme<br/>Kontaktbogen, Sichtungsseite"]
    P8 -->|neu rendern| P7
    P8 --> P9["9. Schnitt, Farbe und Export<br/>DaVinci Resolve"]
    P9 --> P10["10. Doku und Website"]
```

Nach jeder Phase gibst **du** frei (Konzept, Storyboard mit Animatic, Set-Layout, Bilder, Clips, Schnittplan). Erst dann geht es weiter.

## Was den Workflow ausmacht

- **Erst der Raum, dann das Bild.** Aus einem Raumplan in Metern entsteht ein Klötzchenmodell mit Grundriss und einem Layoutbild je Kamera. Das Layoutbild geht mit in den Bildprompt, damit Möbel und Plätze in allen Ausschnitten gleich bleiben.
- **Checkliste statt Textdateien.** Eine Seite im Browser führt dich Bild für Bild durch: Eingabebilder, Prompt kopieren, Ergebnis ablegen, prüfen, abnehmen. Sie speichert die Bilder unter dem richtigen Namen im Projekt. Alles läuft auf deinem Rechner.
- **Flaches Ausgangsbild.** Bilder und Clips bleiben neutral und kontrastarm. Farbe und Effekte kommen in DaVinci Resolve.
- **Erst das ganze Video, dann die Details.** Ein Animatic zeigt den kompletten Song mit Texttafeln, Skizzen und später echten Clips. Langweilige Stellen fallen auf, solange sie nichts kosten.
- **Testen statt glauben.** Im Pilot werden Einstellungen mit gleichem Seed verglichen. Ein Protokoll liest Seed, Modell und Schritte direkt aus den Clips.
- **Fertige Skripte.** Die Projektdaten stehen in `projekt.json`, die Skripte bleiben unverändert.

## Wer macht was?

| | Claude | Du |
|---|---|---|
| Song | misst Pegel, Zeiten, Tempo, transkribiert den Gesang | lädst den Mix bei Gemini hoch und bringst den Höreindruck mit (Claude kann nicht hören) |
| Planung | Konzepte, Storyboard, Shotliste, Zeitleiste, Set-Layout | wählst das Konzept, segnest Storyboard und Raumplan ab |
| Bilder | schreibt vollständige, kopierfertige Prompts, ein Dokument pro Bild, und baut die Checkliste | arbeitest die Checkliste mit deiner Bild-KI ab und nimmst die Bilder ab |
| Clips | Scene Briefs, Video-Prompts, Abnahme-Berichte | renderst in ComfyUI und wählst die Variante |
| Schnitt | Schnittplan, Rohschnitt per Skript | machst Feinschnitt, Farbe und den finalen Export |
| Doku | führt das Logbuch (`WEBSITE-DOKU.md`) | entscheidest, was veröffentlicht wird |

Claude startet keine Renderjobs und fasst deine Workflows nicht an.

## So arbeitest du mit dem Skill

1. **Projektordner anlegen**, zum Beispiel `D:\MeinMusikvideo`. Lege Song (Mix, möglichst auch Stems), Lyrics und vorhandene Figurenbilder hinein.
2. **Skill starten** und das Projekt beschreiben, zum Beispiel: „Neues Musikvideo, Song liegt in `Song/`.“ Der Skill fragt, was fehlt.
3. **Schritt 0 klären:** Tempo (festes Taktraster oder freies Phrasenraster), Gesang und Lipsync, Figurenart, Video-Modell, Bildrate (24 oder 48 fps), Lizenzen der Modelle, Render-Rechner. Das Ergebnis landet in `projekt.json` und `CLAUDE.md` deines Projekts.
4. **Phase für Phase arbeiten.** Claude liefert, du prüfst und gibst frei. Die Phasen 1 bis 10 stehen oben im Diagramm.
5. **Pro Phase ein neuer Chat.** Die `CLAUDE.md` im Projekt ist die Übergabe: Regeln, Parameter, Pipeline und aktueller Stand. So bleibt jeder Chat kurz und nichts geht verloren.
6. **Skripte:** Claude legt das Projekt mit `projekt_anlegen.py` an und ruft die Skripte auf. Du kannst sie auch selbst starten, siehe [scripts/README.md](plugins/ki-musikvideo-beta/skills/ki-musikvideo-beta/scripts/README.md).

Feste Regeln im Skill: nichts erfinden, nichts löschen (Ersetztes nach `_alt/`, Löschkandidaten nach `_to_delete/`), nichts veröffentlichen ohne ausdrückliches Okay, Doku ab Tag 1.

## Installation

### Claude Code (Desktop-App oder Terminal)

```
/plugin marketplace add DasBrunzel/no0bz-musikvideo-claude-workflow
/plugin install ki-musikvideo-beta@no0bz-musikvideo
```

Für die Hauptversion stattdessen `/plugin install ki-musikvideo@no0bz-musikvideo`. Ist der Marketplace schon eingerichtet, zuerst den Befehl unten ausführen.

Aufruf danach mit `/ki-musikvideo-beta:ki-musikvideo-beta`. Updates holst du mit:

```
/plugin marketplace update no0bz-musikvideo
```

Git muss installiert sein. Ist das Repo privat, brauchst du außerdem eine GitHub-Anmeldung mit Zugriff.

### claude.ai im Browser

1. Repo herunterladen oder klonen und `python tools/build_zip.py` ausführen. Das baut `dist/ki-musikvideo-beta_skill.zip` und `dist/ki-musikvideo_skill.zip`.
2. Das ZIP unter Einstellungen → Skills hochladen. Eine vorhandene Fassung wird ersetzt.

Dort gibt es keine automatische Synchronisation mit GitHub. Für Updates das ZIP neu hochladen.

## Was du sonst noch brauchst

Der Skill funktioniert mit Claude allein, einige Phasen setzen eigene Werkzeuge voraus:

| Werkzeug | Wofür | Phase |
|---|---|---|
| Gemini (oder eine andere KI, die Audio hört) | Höreindruck zum Song | 1 |
| Python mit den Paketen aus `scripts/requirements.txt`, dazu ffmpeg | alle Skripte, Gesang transkribieren | 1 bis 9 |
| Chrome oder Edge | Checkliste mit direktem Speichern im Projektordner | 5 |
| Bild-KI (z. B. Gemini / Nano Banana) | Figuren, Sets, Startbilder | 5 |
| ComfyUI mit Video-Modell (bisher MiniMax H3 Ref2Video) | Clips rendern | 7 |
| Ollama (optional, H3 Prompt Writer) | Video-Prompts verfeinern | 6 |
| DaVinci Resolve | Schnitt, Farbe, Effekte | 9 |

Andere Video-Modelle gehen auch. Clip-Länge, Referenzlimit und Audio-Eingang dann nachschlagen und die Lehren im Skill mit einem Pilot neu prüfen.

### Lizenzen der KI-Modelle

Dieser Skill enthält keine Modelle. Prüfe selbst, ob du ein Modell in deinem Land nutzen und die Ergebnisse veröffentlichen darfst. Stand Dezember 2026: Die offenen Gewichte von [MiniMax H3](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE) und [H3-Image](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE) sind laut Lizenztext in EU, Großbritannien, Südkorea und USA nicht freigegeben. Dort brauchst du eine eigene Lizenz oder einen Dienst mit enthaltenen Rechten. Das ist keine Rechtsberatung.

## Inhalt des Repos

```
.claude-plugin/marketplace.json            Marketplace "no0bz-musikvideo"
plugins/ki-musikvideo/                     Hauptversion 1.1.0
plugins/ki-musikvideo-beta/                Beta
  .claude-plugin/plugin.json
  skills/ki-musikvideo-beta/
    SKILL.md                               der Skill
    references/                            Vorlagen für die Bildprompt-Dokumente (Figur, Prop, Set, Startbild),
                                           Set-Layout, Postproduktion, Checkliste, Sichtungsseite, Beispiele
    scripts/                               Werkzeuge für alle Phasen, Projektvorlage in vorlagen/
tools/build_zip.py                         baut die ZIPs für claude.ai
tools/test_skill.py                        testet alle Skripte der Beta an einem erfundenen Projekt
```

## Pflege

- Geändert wird nur die Beta. Läuft sie gut, wird ihr Inhalt zur neuen Hauptversion. Bei jeder Änderung die Version in `plugins/ki-musikvideo-beta/.claude-plugin/plugin.json` erhöhen.
- Die `SKILL.md` ist die Quelle der Wahrheit. Änderungen dort machen und committen, danach das ZIP neu bauen.
- Verweise in der `SKILL.md` sind relativ (`references/…`, `scripts/…`). Keine festen Laufwerkspfade eintragen.
- In die Skripte gehören keine Projektdaten. Nach jeder Änderung `python tools/test_skill.py` ausführen (unter einer Minute).
- Keine privaten Daten (Adressen, Zugangsdaten, lokale Pfade) ins Repo.

## Neu in der Beta (2.0)

- Set-Layout als eigene Phase vor den Bildprompts
- Checkliste im Browser für alle Bildprompts
- Regel für flache Bilder und Clips, mit Prüfung in Prompts, Bildern und Videos
- Skripte ohne Projektdaten, neue Prüfungen für Clips, Skript für die Sichtungsseite, Gesamttest
- Animatic in voller Songlänge, Hinweise zu Anschlüssen im Storyboard, Gegenansicht je Raum
- Pilot-Vergleiche: Tonsperre, Prompt ohne Verbote, Rendergröße, Ruckeln in festem Takt
- Render-Protokoll aus den Metadaten der Clips
- Anleitung für DaVinci Resolve, Messung der Exportdatei, Checkliste vor dem Veröffentlichen, Lizenzfelder
- Entfernt: die Prompt-Bauer mit den Daten aus „The Lonely Banjo Man“. In der Hauptversion sind sie noch enthalten.

Ein laufendes Projekt mit den alten Skripten arbeitet unverändert weiter, denn die Skripte liegen als Kopie im Projekt.
