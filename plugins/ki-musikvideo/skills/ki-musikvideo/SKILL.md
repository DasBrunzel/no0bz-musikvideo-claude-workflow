---
name: "ki-musikvideo"
description: "Workflow für KI-Musikvideos jeder Musikrichtung: Song-Analyse, Konzept, Storyboard, Referenz-/Startbilder, Video-Prompts, Clip-Abnahme, Schnitt, Doku. Nutzen bei neuem Musikvideo-Projekt oder jeder Phase darin, auch für die Bildprompt-Dokumente (je Bild ein Markdown-Dokument für Figuren, Sets, Requisiten und Startbilder)."
---

# KI-Musikvideo – Produktions-Workflow

Abgeleitet aus zwei Beispielprojekten: einem deutschen Pop-Song (zwei Sänger-Figuren, Tierschutz-Story) und „The Lonely Banjo Man“ (Swamp-Tech-House, Filzpuppe). Der Ablauf gilt für jede Musikrichtung und jede Figurenart. Was je Projekt anders ist, wird am Anfang in Schritt 0 festgelegt und in `CLAUDE.md` des Projekts notiert. Die Skripte in `scripts/` (neben dieser SKILL.md, Beschreibung in `scripts/README.md`) sind Vorlagen aus dem Banjo-Projekt: ins Projekt kopieren, `MV_PROJEKT` auf den Projektordner setzen und anpassen, nicht neu erfinden (z. B. `build_referenz_prompts.py`, `build_startbild_prompts.py` und `build_bildprompt_docs.py` für die Bildprompt-Dokumente).

## Rollen und feste Regeln

- **Sprache mit dem Nutzer: Deutsch**, einfach und klar. **Scene Briefs, Bild- und Video-Prompts: Englisch.**
- **Claude kann Audio nicht hören, nur messen.** Den Höreindruck (Stimmung, Instrumente, Stimme) liefert Gemini über den Nutzer, siehe Phase 1.
- **Der Nutzer bedient die Bild-KI (z. B. Gemini/Nano Banana) und ComfyUI selbst.** Claude startet keine Renderjobs und fasst Workflows nicht an. Claude liefert Analyse, Konzepte, Storyboard, Prompts, Audio-Schnitte, Scene Briefs, Video-Prompts, Abnahmen, Schnittplan, Doku.
- **Bild-Prompts immer vollständig und kopierfertig**, einer pro Bild, mit Dateiname, Ablageordner und Liste der hochzuladenden Bilder darüber. Nie Bausteine. **Pro Bild ein eigenes Markdown-Dokument** (Figur, Requisit, Set, Startbild) nach den Vorlagen in `references/`, siehe Abschnitt „Bildprompt-Dokumente“.
- **Nichts erfinden.** Unklares nachfragen. Fehlende Zahlen nicht schätzen.
- **Der Nutzer segnet jede Phase ab** (Konzept, Storyboard, Bilder, Clips, Schnittplan).
- **Nichts löschen.** Ersetztes nach `_alt/`, Rohantworten nach `_raw/`, Löschkandidaten nach `_to_delete/`. Misslungene Versuche sind Making-of-Material.
- **Nichts veröffentlichen ohne ausdrückliches Okay.** Keine privaten Daten in öffentliche Texte. Bei Songs anderer Urheber: Nennung und Erlaubnis klären.
- **Doku ab Tag 1**, nach jedem größeren Schritt unaufgefordert ergänzen.
- **Pro Phase ein neuer Chat.** `CLAUDE.md` ist die Übergabe: Regeln, Projektparameter, Pipeline, aktueller Stand.
- Windows-Skripte mit `PYTHONUTF8=1`.

## Schritt 0: Projektparameter festlegen (anpassen an Song, Figuren, Modell)

Vor allem anderen mit dem Nutzer klären und in `CLAUDE.md` eintragen:

**Song**
- Tempo fest (Elektro, Pop, Rock mit Click) → **Taktraster**: Shots in ganzen Takten, Phrasen von 4/8 Takten.
- Tempo schwankend (Ballade, Live, Rubato, freie Intros) → **Phrasenraster**: Shots an Zeilen- und Sektionsgrenzen aus der Transkription und an Pegelwechseln, kein starres BPM.
- Viel Gesang / Duett / Rap (dichte Silben) → Lipsync-Anteil hoch, Silben-Timing genau messen, Shots mit Gesang eher nah. Bei sehr schnellem Rap: Lipsync nur für Hook-Zeilen, Rest als Performance ohne sichtbaren Mund oder Schnitt auf Bewegung.
- Kaum oder kein Gesang (Instrumental, Ambient, Techno) → kein Lipsync, Story/Bewegung trägt, Schnitt nach Energie und Drops.
- Sprache des Songs für die Transkription (Whisper `language`).
- Schnittdichte grob nach Genre/Energie: ruhig = lange Einstellungen, Drops/Refrain = schneller.

**Figuren**
- Art: Puppe (Klappmaul: nur auf/zu im Silbentakt), Mensch/realistisch (Lippen, Mimik), Tier, Cartoon/Pixar-Stil. Mund- und Bewegungsbausteine danach wählen.
- Anzahl der Sänger: eine Person ist sicher, zwei gleichzeitig mit Lipsync ist riskant (siehe Lehren).
- Eigene Figuren, keine bekannten Marken/Figuren nachbauen, Markennamen nicht in Prompts.

**Modell und Technik**
- Video-KI (bisher MiniMax H3 Ref2Video in ComfyUI: 10-s-Clips, 1920×1080, 48 fps, bis 9 Referenzbilder + Audio). Bei einem anderen Modell: Clip-Länge, Referenzlimit, Audio-Eingang und Prompt-Format nachschlagen und die Lehren unten mit einem Pilot neu prüfen.
- Prompt-Werkzeug (bisher lokaler H3 Prompt Writer über Ollama).
- Render-Rechner und erwartete Zeit pro Clip.

## Projektstruktur (Vorlage Banjo_Man)

```
CLAUDE.md                 Regeln, Projektparameter, Pipeline, Stand
WEBSITE-DOKU.md           Logbuch, Entscheidungen, Probleme, Zwischenstände
Song/                     Mix, Stems, Lyrics, gemini-hoereindruck.md
Timeline/                 Song-Zeitleiste (md, json, svg), Rohdaten
Konzepte/                 KONZEPTE.md + Konzept-N_Name/testshots/
Storyboard/               storyboard.json (Quelle der Wahrheit), STORYBOARD.md, SHOTLISTE.md
Charaktere/ Referenzbilder/   Figur-, Set-, Requisiten-, Startbilder (Sxx_start.png)
Bildprompts/              je Bild ein Dokument: figuren/ props/ sets/ startbilder/ + INDEX.md (siehe „Bildprompt-Dokumente“)
Audio/                    Sxx_audio.wav (Lipsync: nur Gesang), Instrumental/Sxx_inst.wav
Drehbuch/                 DREHBUCH.md (generiert), szenen/, prompts/ (+_raw, _alt), Abnahme-*.md
Clips/                    Render-Ausgaben, Varianten je Clip; _Pruefung/ für Sichtung
_tools/scripts/           alle Skripte
```

Generiertes kommt aus Skripten und wird nicht von Hand bearbeitet.

## Phasen

### 1. Song-Analyse

**a) Höreindruck über Gemini (zuerst)**
Claude hört den Song nicht. Der Nutzer lädt den Mix bei Gemini hoch, gibt ihm den Prompt unten und bringt die Antwort mit. Claude speichert sie unverändert als `Song/gemini-hoereindruck.md`.

```
Analysiere diesen Song für ein Musikvideo:
1. Genre, Stimmung, Tempo-Eindruck
2. Instrumente und Gesang (Stimme, Stil, Emotion)
3. Ablauf mit ungefähren Zeitstempeln: Intro, Strophen, Refrain, Bridge, Outro – jeweils mit Energielevel (1–10) und Stimmung
4. Besondere Momente (Drops, Pausen, Breaks, Wechsel)
5. Liedtext mit ungefähren Zeitstempeln – markiere unsichere Stellen
6. Welche Bilder/Atmosphäre der Song bei dir auslöst
```

So wird die Antwort genutzt:
- **Stimmung, Instrumente, Stimme, Bilder:** übernehmen, als Grundlage für Konzept und Look.
- **Zeitstempel und Liedtext:** nur Orientierung. Gemini liegt bei Zeiten oft mehrere Sekunden daneben und erfindet manchmal Textzeilen. Verbindlich sind die gemessenen Zeiten (b) und die echten Lyrics.
- Abweichungen zwischen Gemini und Messung kurz in der Zeitleiste notieren. Wenn Gemini eine Sektion oder einen Break hört, den die Messung nicht zeigt: nochmal gezielt nachmessen und den Nutzer fragen.

**b) Messung aus der Datei (Claude)**
- Stems nutzen, wenn vorhanden. Sonst Gesang mit einem Stem-Trenner herauslösen.
- Transkription aus der **Gesangsspur** mit faster-whisper (lokal, CPU int8 reicht). **Keine Lyrics als `initial_prompt`, kein VAD** (sonst wiederholt Whisper den Prompt). Stimm-Stellen über den Pegel finden (ca. −30 dB unter Max, Lücken < 0,4 s zusammenfassen), einzeln transkribieren, gegen die Lyrics korrigieren. Sehr leise Stellen verwerfen (Halluzinationen wie „Thanks for watching!“).
- Bei festem Tempo: BPM nicht blind dem Beat-Tracker glauben, Kick-Onsets gegen feste Raster testen, Rasterbeginn bestimmen. Bei freiem Tempo: Sektionen aus Pegel je Sekunde und Zeilengrenzen.
- Versatz zwischen Mix-Datei und Stems per Kreuzkorrelation messen.
- Sektionen von Hand aus der Pegeltabelle festlegen, Geminis Ablauf als Gegenprobe. Ergebnis: Zeitleiste als md, json, svg, mit Stimmung und Energielevel je Sektion aus dem Höreindruck.

### 2. Konzept
- Geminis Höreindruck (Stimmung, Bilder, Energieverlauf) als Ausgangspunkt nehmen.
- Mehrere klar verschiedene Konzepte entlang der Songsektionen, je mit Schlüsselbildern, Anforderungen an die Video-KI und **Aufwand/Risiko für die Video-KI**.
- Je Konzept 3 Testbild-Prompts. Der Nutzer erstellt sie, Claude bewertet (Figurtreue, Look, Eignung als Startbild, 1–5) und schlägt Ranking oder Mischung vor. Der Nutzer entscheidet.
- Risiko klein halten: wenige Figuren pro Bild, ruhige Kamera, wenige Orte, keine komplexe Objektlogik (Tier in Box, Türen, Übergaben).

### 3. Figur und Referenzen
- Referenz-Sheet je Figur. Oft vorkommende Requisiten (Instrument, Halsband) bekommen eigene Referenzen.
- **Character-Lock-Block**: fester englischer Absatz mit allen Merkmalen + „keep … 100% identical“ vor jedem Bild-Prompt, plus feste Stil-Zeile passend zum Look.
- Referenzen: Porträt Mund zu, **Porträt Mund offen** (nur für Lipsync), Ganzkörper, mit Requisite, weitere Ansichten; **leere Sets**; Requisiten. Sets zuerst, sie sind Input für die Startbilder.
- **Keine Schrift in Bildern**, Titel und Grafik kommen in den Schnitt.
- Pro Figur-Ansicht, Set und Requisit ein Dokument aus den Vorlagen (`references/FIGUR_VORLAGE.md`, `SET_VORLAGE.md`, `PROP_VORLAGE.md`). Reihenfolge: Figur → Set/Requisit → Startbild.
- Schriftliche Abnahme aller Bilder (abgenommen / Hinweis / nachbessern), die Checkliste steht im jeweiligen Dokument. Kleines per Bearbeitungs-Prompt oder Retusche beheben, Original als `_alt`.

### 4. Storyboard und Shotliste
- Als Skript mit `storyboard.json`: Zeiten aus dem Raster (Schritt 0), Lipsync-Flag, Startbild, Set, Requisiten, Audio.
- Clips in der vollen Modell-Länge rendern, im Schnitt mindestens ca. 1 s Reserve lassen. Kurze Shots zusammenlegen oder aus Ausschnitten anderer Clips schneiden. Grafik-Shots kennzeichnen.
- Audioclips je Shot ab Shotbeginn ohne Vorlauf schneiden.

### 5. Startbilder
- Ein Startbild pro Clip = erstes Bild: Ausschnitt, Pose, Licht und **Mundstellung am Clipbeginn**.
- Ein Bild-KI-Chat pro Set. Drift-Satz zum Nachschieben bereithalten.
- Gegen Storyboard prüfen (Kostüm, Augen, Kopfbedeckung, Mund).
- **Kein offener Mund im Startbild**, wenn am Clipbeginn niemand singt.
- Pro Startbild ein Dokument aus `references/Sxx_Start_VORLAGE.md` mit Shot-Brief, Maulstellung, Input-Tabelle mit Rollen und vollständigem Prompt. Der Prompt beginnt mit einer Zeile „Reference roles: Image 1 is …“.
- Der Ausschnitt folgt dem ersten hochgeladenen Bild: Ganzkörper-Startbild → zuerst ein Ganzkörperbild, Close-up → zuerst das Porträt.
- Nach einer Sichtung neu aufgebaute Startbilder: neue Fassung im Dokument eintragen (Version erhöhen), altes Bild nach `_alt/`.

### 6. Scene Briefs und Video-Prompts
Brief je Clip (Englisch, bis zum Limit des Prompt-Werkzeugs) mit: REFERENCE IMAGES (Rolle jedes Bildes; Bilder ab 2 ändern nie den Ausschnitt) · AUDIO · AUDIO TIMING (gemessen) · SCENE SUMMARY · ACTION (timed) · CAMERA („one continuous shot, no cuts“) · LIP SYNC bzw. Mund-zu-Baustein · MOTION · IDENTITY · Requisiten · LIGHT AND LOOK · SOUND („only <Audio 1>, no foley“) · AVOID.

**Lehren (mit H3 belegt, bei anderen Modellen im Pilot prüfen):**
- Bildreihenfolge zentral in einer Datei (`h3_refs.py`): Startbild, Figur, Mund-offen-Bild **nur bei Lipsync**, dann Set und Requisiten.
- Shots ohne Figur: **keine Figur-Bilder laden** und „no character, not even at the edge“.
- Ohne Lipsync: **Instrumentalspur** (Stems ohne Gesang), kein Mund-offen-Bild, **keine Ausnahme fürs Maul/den Mund** im Text.
- Mit Lipsync: **nur die Gesangsspur der singenden Person**, fremde Stimmen und Echos stumm.
- Mund öffnet ca. 0,5 s zu spät und schließt bis 1,5 s zu spät → Zeiten messen, mit Zeitstempeln schreiben, „closes at once when the voice ends“.
- **Zwei Sänger gleichzeitig mit Lipsync klappt nicht** (beide bewegen den Mund) → in Solo-Clips plus Totale ohne Lipsync zerlegen.
- Kleine Gesichter in der Totale verlieren Ähnlichkeit → bei Gesang nah ran, Porträt + Ganzkörper als Referenz.
- Kamerabewegungen setzt das Modell kaum um → im Schnitt bauen.
- Referenzbilder mit weißem Grund können am Clipende durchschlagen. Kostümteile halten bei schneller Bewegung nicht.

**Prompt-Werkzeug** (Vorlage `h3_prompt_writer.py`):
- Läuft lokal über Ollama: wenn es nicht läuft, den Nutzer bitten zu starten. Kontextfehler mit Thinking → ohne Thinking wiederholen.
- Automatische Refine-Runden: nur ein Shot, keine erfundenen Geräusche, keine Mund-Ausnahme, Figurmerkmale erhalten, AVOID-Liste drin.
- Danach **jeden Prompt selbst lesen** (Shots, Geräusche, Mund-Sätze, Zeitstempel, Logikfehler) und gezielt korrigieren. Drehbuch-Übersicht neu bauen.

### 7. Render-Reihenfolge
Erst **Pilot** (ca. 6 Clips), abnehmen, Lehren einbauen, dann der Rest: ohne Lipsync → Lipsync eine Person → schwierige Fälle. 4 Varianten je Clip, Präfix = Shotnummer. Renderzeiten notieren.

### 8. Clip-Abnahme
1. Technik mit ffprobe.
2. **Kontaktbogen** je Variante (alle 0,5 s, an Timing-Stellen 0,1–0,25 s), ohne drawtext.
3. **Mund gegen gemessene Stimme**. Clipton mit der Gesangsspur korrelieren (niedrig = Modell hat eigenen Ton erzeugt).
4. Identität, Requisiten, Set/Licht, Sprünge/Zooms, Figur in Inserts, Kostüm – nur im Teil, der in den Schnitt kommt.
5. Bericht `Abnahme-Clips-Sxx-Syy.md`: Clip | im Schnitt | Ergebnis | Empfehlung (Variante, Quellsekunde, Dehnung) + „neu rendern“ + **Lehren für die nächsten Clips**.
6. **Sichtungsseite** (Vorlage `references/sichtungsseite/`): 2×2-Vergleich mit dem echten Song an der Shotposition, nur Schnittlänge, Befund + Empfehlung, Auswahl V1–V4/neu rendern, ankreuzbare Änderungen, Export `Auswahl.md`. **Der Nutzer wählt endgültig.**
7. Auswahl übernehmen, Lehren in Briefs und `CLAUDE.md` einbauen.

### 9. Schnitt (DaVinci Resolve)
- Kurze Recherche und Schnittplan zur Abnahme: Schnittdichte folgt der Energie des Songs, harte Schnitte als Normalfall, Blenden nur in ruhigen Stellen, Farbgruppen angleichen, dann gemeinsamer Look passend zum Genre.
- Rohschnitt per Skript (FCPXML) oder Resolve-MCP. Neue Fassungen als neue Timeline.
- **Lipsync: Clip-Quellzeit = Songzeit − Shotbeginn.** Blenden in Lipsync-Clips verlängern den vorigen Clip.
- Ton: nur der Song; Clip-Ton als deaktivierte Kontrollspur.
- Titel/Grafik extern mit Alpha. Vorschau: Bild aus Resolve, Song per ffmpeg anlegen.
- Finalen Export macht der Nutzer.

### 10. Doku, Website, Aufwand
- `WEBSITE-DOKU.md`: Kurzfassung, Idee, Song, Figuren, Tools/Hardware mit Versionen, Workflow, wichtige Prompts, **Entscheidungen mit Datum und Begründung**, **Probleme → Lösung**, Zwischenstände, Logbuch je Tag, Blog-Notizen.
- Bei Meilensteinen Website-Update anbieten → Skill `brunzel-website`.
- Claude-Kosten: `npx --yes ccusage@latest session --json | Out-File -Encoding utf8 ccusage-export_<datum>.json`, nur Projekt-Sitzungen übernehmen, Euro per EZB-Kurs.

## Bildprompt-Dokumente

Jedes Bild, das mit einer Bild-KI erzeugt wird, bekommt **ein eigenes Markdown-Dokument**. Es ist für Menschen lesbar und für Werkzeuge einlesbar (z. B. das no0bz Production Studio). Vorlagen und Erklärung liegen im Skill unter `references/`:

| Vorlage | Typ | Bild |
|---|---|---|
| `references/FIGUR_VORLAGE.md` | `figur` | eine Ansicht der Hauptfigur oder des Requisits in der Hand (Porträt, Mund offen, Ganzkörper, Rücken, mit Banjo, Hände) |
| `references/PROP_VORLAGE.md` | `prop` | ein Requisit auf neutralem Hintergrund |
| `references/SET_VORLAGE.md` | `set` | ein leerer Schauplatz, auch als Licht-Variante eines Basis-Sets |
| `references/Sxx_Start_VORLAGE.md` | `startbild` | das erste Bild eines Clips |

Vollständige Erklärung (Felder, Prompt-Block, Regeln): `references/bildprompt-dokumente.md`. Ausgefüllte Beispiele: `references/beispiele/`.

**Aufbau:** YAML-Kopfblock (`typ`, `id`, `datei`, `format`, `engine`, `status`, `version`, `inputs` mit Datei und Rolle in Upload-Reihenfolge, je Typ weitere Felder) plus Text: Zweck, Merkmale, Input, **vollständiger Prompt in einem eigenen Codeblock**, Nachbesserung, Abnahme-Checkliste, Versionen, Notizen.

**Regeln, die in den Vorlagen stecken:**
- Der Prompt ist vollständig ausgeschrieben, ohne Platzhalter. Die erste Zeile nennt die Rolle jedes hochgeladenen Bildes („Image 1 is …“).
- Sets sind immer leer, ohne Figur (sonst schiebt das Video-Modell die Figuren aus dem Set-Bild mit ins Video).
- Startbilder zeigen die Ausgangslage bei Sekunde 0. Maulstellung: ohne Lipsync zu; bei Lipsync zu, wenn die Stimme erst nach ca. 0,5 s einsetzt, sonst leicht offen.
- Kein Text, keine Logos, keine Untertitel im Bild.
- Nachbessern im selben Chat mit „Keep everything identical, only …“ und genau einer Änderung.
- Beste Version ohne Zusatz speichern, ältere Fassungen nach `_alt/`.

**Anlegen:** Ablage in `Bildprompts/{figuren,props,sets,startbilder}/`, Dateiname = `id` + `.md`. Bei einem Projekt mit Storyboard erzeugt ein Skript die Dokumente aus den Prompt-Daten (Vorlage: `scripts/build_bildprompt_docs.py`), sonst von Hand nach der Vorlage. Dateien und Figurnamen im Projekt einheitlich benennen, bevor die Dokumente entstehen (im Banjo-Projekt wurden `JOE_*.png` später auf `BANJOE_*.png` umbenannt).

## Start eines neuen Projekts
1. Bestand aufnehmen (Song, Stems, Lyrics, Figurenbilder) und fragen, was fehlt. Den Nutzer um den Gemini-Höreindruck bitten (Prompt in Phase 1a).
2. Schritt 0 mit dem Nutzer klären.
3. Ordner anlegen, Skripte aus `scripts/` kopieren und anpassen (Pfade, Raster, Figurbausteine). Vorlagen für die Bildprompt-Dokumente aus `references/` übernehmen.
4. `CLAUDE.md` und `WEBSITE-DOKU.md` anlegen, dann Phase 1.