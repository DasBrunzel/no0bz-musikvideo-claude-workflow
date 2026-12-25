---
name: "no0bz-video-workflow"
description: "Workflow von no0bz für KI-Musikvideos und KI-Kurzfilme (Beta). Nur nutzen, wenn no0bz-video-workflow ausdrücklich genannt wird oder das Projekt schon damit angelegt wurde (projekt.json und _tools/scripts/mv.py vorhanden). Ablauf: Song-Analyse oder Drehbuch, Konzept, Storyboard, Set-Layout, Bildprompts mit Checkliste, Video-Prompts, Clip-Abnahme, Schnitt, Ton, Doku. Deckt neue Projekte und jede Phase darin ab, auch das Anlegen oder Überarbeiten von Bildprompt-Dokumenten für Figuren, Sets, Requisiten und Startbilder."
---

# no0bz Video-Workflow (Beta)

In die `CLAUDE.md` jedes Projekts gehört die Zeile „Skill: no0bz-video-workflow“, damit neue Chats denselben Skill benutzen.

**Zwei Arten:** Musikvideo und Kurzfilm. Dieser Text beschreibt das Musikvideo. **Beim Kurzfilm zuerst `references/kurzfilm.md` lesen**: Dort steht, welche Phasen anders laufen. Alles andere gilt für beide. Der Kurzfilm-Modus ist neu und noch mit keinem echten Film durchgespielt, das dem Nutzer am Anfang sagen.

Abgeleitet aus zwei Beispielprojekten: einem deutschen Pop-Song (zwei Sänger-Figuren, Tierschutz-Story) und „The Lonely Banjo Man“ (Swamp-Tech-House, Filzpuppe). Der Ablauf gilt für jede Musikrichtung und jede Figurenart. Was je Projekt anders ist, wird am Anfang in Schritt 0 festgelegt und in `CLAUDE.md` des Projekts notiert. Die Skripte in `scripts/` sind fertige Werkzeuge ohne Projektdaten (Übersicht: `scripts/README.md`). Alles, was zum Projekt gehört, steht in `projekt.json` und wenigen JSON-Dateien. Skripte nicht umschreiben, sondern die Daten pflegen.

## Reihenfolge

1 Song-Analyse · 2 Konzept · 3 Storyboard · **4 Set-Layout** · 5 Bildprompts und Checkliste · 6 Scene Briefs und Video-Prompts · 7 Rendern · 8 Clip-Abnahme · 9 Schnitt und Farbe · 10 Doku

## Rollen und feste Regeln

- **Sprache mit dem Nutzer: Deutsch**, einfach und klar. **Scene Briefs, Bild- und Video-Prompts: Englisch.**
- **Claude kann Audio nicht hören, nur messen.** Den Höreindruck (Stimmung, Instrumente, Stimme) liefert Gemini über den Nutzer, siehe Phase 1.
- **Der Nutzer bedient die Bild-KI (z. B. Gemini/Nano Banana) und ComfyUI selbst.** Claude startet keine Renderjobs und fasst Workflows nicht an. Claude liefert Analyse, Konzepte, Storyboard, Prompts, Audio-Schnitte, Scene Briefs, Video-Prompts, Abnahmen, Schnittplan, Doku.
- **Bild-Prompts immer vollständig und kopierfertig**, einer pro Bild, mit Dateiname, Ablageordner und Liste der hochzuladenden Bilder darüber. Nie Bausteine. **Pro Bild ein eigenes Markdown-Dokument** (Figur, Requisit, Set, Startbild) nach den Vorlagen in `references/`, siehe Abschnitt „Bildprompt-Dokumente“.
- **Bilder und Clips bleiben flach.** Neutrales, weiches Licht, wenig Kontrast, offene Schatten, keine Farbstimmung. Farbe, Kontrast, Korn, Nebel, Lichtstrahlen und Blitze kommen in DaVinci Resolve. Siehe Abschnitt „Flaches Bild“.
- **Erst der Raum, dann das Bild.** Kein Set- und kein Startbild-Prompt ohne freigegebenes Set-Layout (Phase 4). Ausnahme: reine Studio-Hintergründe.
- **Zu jedem Satz Bildprompts gehört die Checkliste** (Phase 5). Der Nutzer arbeitet dort ab, nicht in den Markdown-Dateien.
- **Nichts erfinden.** Unklares nachfragen. Fehlende Zahlen nicht schätzen.
- **Der Nutzer segnet jede Phase ab** (Konzept, Storyboard, Animatic, Bilder, Clips, Schnittplan).
- **KI-Urteile über Clips sind Hinweise.** Gemessen wird mit Skripten, entschieden wird vom Nutzer.
- **Nichts löschen.** Ersetztes nach `_alt/`, Rohantworten nach `_raw/`, Löschkandidaten nach `_to_delete/`. Misslungene Versuche sind Making-of-Material.
- **Nichts veröffentlichen ohne ausdrückliches Okay.** Keine privaten Daten in öffentliche Texte. Bei Songs anderer Urheber: Nennung und Erlaubnis klären.
- **Doku ab Tag 1**, nach jedem größeren Schritt unaufgefordert ergänzen.
- **Pro Phase ein neuer Chat.** `CLAUDE.md` ist die Übergabe: Regeln, Projektparameter, Pipeline, aktueller Stand.

## Schritt 0: Projektparameter festlegen (anpassen an Song, Figuren, Modell)

Vor allem anderen mit dem Nutzer klären und in `projekt.json` und `CLAUDE.md` eintragen:

**Art:** Musikvideo oder Kurzfilm? Steht in `projekt.json` als `art`. Beim Kurzfilm entfällt der Block „Song“, dafür kommen Geschichte, Sprache des Dialogs und Stimmen dazu.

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
- Video-KI (bisher MiniMax H3 Ref2Video in ComfyUI: 10-s-Clips, 24 fps vom Modell, danach hochskaliert auf 1920×1080, bis 9 Referenzbilder + Audio). Bei einem anderen Modell: Clip-Länge, Referenzlimit, Audio-Eingang und Prompt-Format nachschlagen und die Lehren unten mit einem Pilot neu prüfen.
- **Bildrate: den Nutzer wählen lassen, 24 oder 48 fps.** 24 wirkt wie Kino und rendert schneller. 48 wirkt sehr flüssig, dafür berechnet ein Interpolator (z. B. RIFE) jedes zweite Bild dazu. Die Wahl gilt für Render, Vorschau und Resolve-Timeline und wird vor dem ersten Import festgelegt. Eintragen als `clip.fps` oder gleich beim Anlegen mit `--fps 24`. `clip.fps_modell` ist die echte Bildrate des Modells.
- **Lizenz je Modell prüfen, bevor gerendert wird.** Für Video-KI, Bild-KI und Musik in `projekt.json` unter `lizenzen` eintragen: Name, Fassung, Link, gilt sie im eigenen Land, ist Veröffentlichen und Geldverdienen erlaubt, Datum der Prüfung. `build_drehbuch.py` zeigt, was offen ist.
  - Die offenen Gewichte von MiniMax H3 und H3-Image sind laut Lizenztext in EU, Großbritannien, Südkorea und USA nicht freigegeben, auch nicht die Nutzung der Ergebnisse dort (Stand 12/2026). Wer dort arbeitet, braucht eine eigene Lizenz von MiniMax oder einen Dienst mit enthaltenen Rechten. Qwen-Image-2.1 ist nur für Forschung und Tests frei, FLUX.2 klein 4B steht unter Apache 2.0.
  - Claude weist nur darauf hin. Das ist keine Rechtsberatung, die Entscheidung trifft der Nutzer. Sagt der Nutzer, dass er eine Lizenz hat, wird das eingetragen und nicht weiter hinterfragt.
- **Zusatz-Nodes in ComfyUI:** je Problem ein Paket, einzeln testen, Fassung notieren, vorher eine Kopie der ComfyUI-Umgebung anlegen. Installieren tut nur der Nutzer.
- Prompt-Werkzeug (bisher lokaler H3 Prompt Writer über Ollama).
- Render-Rechner und erwartete Zeit pro Clip.
- Clip-Länge: Im Clip bleibt oft Zeit übrig, in der das Modell wiederholt oder plappert. Wenn das Modell freie Längen kann, `clip.zugabe_s` auf 2 setzen: Clip = Schnittlänge + 2 s, höchstens `laenge_s`. Mit `null` rendern alle Clips in voller Länge.

Alle Werte stehen maschinenlesbar in **`projekt.json`** (Song, Raster, Clip, Figuren, Stil, Ordner, Prompt Writer). In `CLAUDE.md` steht nur, warum sie so sind.

## Projektstruktur

`python scripts/projekt_anlegen.py <Ordner> "<Titel>" [--fps 24|48] [--kurzfilm]` legt alles an und überschreibt nichts.

```
projekt.json              alle Projektdaten für die Skripte
CLAUDE.md                 Regeln, Entscheidungen, Pipeline, Stand
WEBSITE-DOKU.md           Logbuch, Entscheidungen, Probleme, Zwischenstände
Song/                     Mix, Stems, Lyrics, gemini-hoereindruck.md
Timeline/                 sektionen.json (von Hand), daraus Zeitleiste (md, json, svg), pegel.json, gesang.json
Konzepte/                 KONZEPTE.md + Konzept-N_Name/testshots/
Storyboard/               shots.json (von Hand), daraus storyboard.json, SHOTLISTE.md und Animatic.mp4; skizzen/ für eigene Skizzen
Set-Layout/               je Raum eine JSON, daraus RAUMPLAN_*.md und layoutbilder/
Charaktere/ Referenzbilder/   Figur-, Set-, Requisiten-, Startbilder (Sxx_start.png)
Bildprompts/              je Bild ein Dokument: figuren/ props/ sets/ startbilder/ + INDEX.md
Checkliste/               Checkliste.html zum Abarbeiten, stand.json mit den Abnahmen
Audio/                    Gesang/Sxx.wav (Lipsync), Instrumental/Sxx.wav
Drehbuch/                 PILOT.md (Vergleiche), renderlog.csv, clipdaten.json, status.json, befunde.json (von Hand), szenen/, prompts/ (+_raw, _alt), DREHBUCH.md
Clips/                    Render-Ausgaben Sxx_*.mp4 oder .mov, _Pruefung/ für Messung, Kontaktbögen, Sichtung
Postproduktion/           POST-LISTE.md: was erst in DaVinci Resolve entsteht; VEROEFFENTLICHUNG.md: Checkliste vor dem Hochladen
_tools/                   scripts/ und references/ aus dem Skill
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
- Skripte: `analyze_structure.py` (Pegel, Tempo, Versatz), `transcribe_regions.py` (Gesang), dann `sektionen.json` füllen und `build_timeline.py`.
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

### 3. Storyboard und Shotliste
- `Storyboard/shots.json` füllen, dann `build_storyboard.py`. Es prüft Lücken, Clip-Länge, Figuren und Quellen. Die Felder stehen im Kopf des Skripts.
- Im Schnitt mindestens ca. 1 s Reserve lassen (`clip.reserve_s`). Kurze Shots zusammenlegen oder aus Ausschnitten anderer Clips schneiden (Art K). Grafik-Shots kennzeichnen (Art G).
- Je Shot `zweck` (warum gibt es ihn?), `groesse`, `blick`, `bewegung` und bei Folgen `nach` eintragen. Das Skript gibt Hinweise ohne Abbruch: gleiche Einstellungsgröße hintereinander, umgekehrte Laufrichtung, zwei Figuren mit gleichem Blick, unbekannter Vorgänger.
- Der Zustand unter `nach` gehört ins Startbild. Ändert sich der frühere Clip, alle abhängigen Startbilder prüfen.
- **Höchstens eine nötige Berührung je Clip**, von der Seite gezeigt. Kämpfe und schnelle Übergaben erzählen Schnitt und Reaktion.
- Alles, was nur mit Farbe oder Effekt funktioniert, ins Feld `post` und in `Postproduktion/POST-LISTE.md`.
- Nach der Freigabe `build_storyboard.py --audio`: schneidet je Clip ab Shotbeginn ohne Vorlauf, bei Lipsync nur den Gesang, sonst nur die Instrumente.
- **Animatic:** `build_animatic.py` baut ein Video in voller Songlänge. Je Shot das Beste, was es gibt: Clip, Startbild, Skizze, Layoutbild oder eine Texttafel. Der Nutzer sieht es einmal ohne Pause an. Fragen: Wo wird es langweilig? Wo ist es zu hektisch? Versteht man die Geschichte ohne Erklärung? Ist der letzte Refrain der Höhepunkt?
- **Erst nach dieser Freigabe entstehen Bildprompts.** Das Animatic nach dem Set-Layout, nach dem Pilot und nach jeder Renderrunde neu bauen.

### 4. Set-Layout
Der Raum steht fest, bevor der erste Bildprompt entsteht. Anleitung: `references/set-layout.md`.
- Je Schauplatz `Set-Layout/<raum>.json` mit Raum, Gegenständen und Kameras in Metern. `set_layout.py` baut daraus Grundriss, Raumplan und je Kamera ein Layoutbild.
- Kameras für die Totale, für jeden Ausschnitt und für jedes Startbild, in dem Plätze wichtig sind. Figuren stehen dort als graue Attrappen.
- **Gegenansicht:** Schaut eine Kamera zurück oder bewegt sich jemand durch den Raum, bekommt er zwei leere Set-Bilder aus demselben Plan, zum Beispiel `SET_kueche` und `SET_kueche_gegen`. Im Shot dann `"set": ["SET_kueche", "SET_kueche_gegen"]`. Höchstens 9 Bilder je Clip.
- Das Skript prüft, was zu sehen sein muss und was nicht. Danach Layoutbilder selbst ansehen.
- **Der Nutzer gibt Grundriss und Layoutbilder frei.** Änderungen kosten hier Minuten, später ganze Bildserien.

### 5. Bildprompts und Checkliste
**Vorbereiten**
- Referenz-Sheet je Figur. Oft vorkommende Requisiten (Instrument, Halsband) bekommen eigene Referenzen.
- **Character-Lock-Block**: fester englischer Absatz mit allen Merkmalen, in `projekt.json` unter `figuren.<NAME>.beschreibung`. Er steht in jedem Bildprompt und Brief gleich.
- Referenzen: Porträt Mund zu, **Porträt Mund offen** (nur für Lipsync), Ganzkörper, mit Requisite, weitere Ansichten; **leere Sets**; Requisiten.
- Hintergrund der Figur- und Requisitenbilder hellgrau, nicht weiß. Weißer Grund kann im Clip durchschlagen.

**Schreiben**
- `bildprompts.py neu …` legt je Bild ein Gerüst mit Eingabebildern, Rollen und Shot-Daten an. Claude füllt es vollständig aus, dann `bildprompts.py pruefen`, bis keine Mängel mehr da sind.
- Reihenfolge: Figur → Requisit und Set-Totale → Set-Ausschnitte → Startbild. Ausschnitte erst schreiben, wenn die Totale abgenommen ist.
- **Startbild** = erstes Bild des Clips: Ausschnitt, Pose, Licht und **Mundstellung am Clipbeginn**. Kein offener Mund, wenn am Clipbeginn niemand singt.
- Ort und Größe der Figur stehen am Anfang. Blickrichtung immer mit Ziel nennen („looks at the pot on the left“).
- Wenn etwas an einer Stelle nicht sein soll, sagen, was stattdessen dort ist („the wall behind the table is bare“).
- Gegen eingeklebt wirkende Figuren: „One single photograph“, Licht des Raums auf der Figur, Kontaktschatten.
- **Jedes neue Startbild beginnt bei Layoutbild, leerem Set und Figur-Referenzen**, nie bei einem anderen Startbild. Nach drei Nachbesserungen neu beginnen.
- Kein LOG, S-Log oder C-Log im Prompt. Mäßig flach reicht.
- **Keine Schrift in Bildern**, Titel und Grafik kommen in den Schnitt.

**Abarbeiten**
- `build_checkliste.py` baut `Checkliste/Checkliste.html`. Der Nutzer öffnet sie in Chrome oder Edge, verbindet einmal den Projektordner und arbeitet Bild für Bild ab: Eingabebilder hochladen, Prompt kopieren, Ergebnis ablegen, Punkte abhaken, abnehmen. Die Seite speichert jedes Bild unter dem richtigen Namen und legt alte Fassungen nach `_alt/`.
- Danach `build_checkliste.py stand`: übernimmt Abnahmen in die Dokumente und zeigt die Notizen des Nutzers. Bilder mit „nachbessern“ zuerst bearbeiten.
- Nach jeder Prompt-Änderung die Checkliste neu bauen. Der Stand bleibt erhalten.
- Claude sieht jedes Bild selbst an und prüft gegen Layoutbild, Storyboard und Abnahmeliste, dazu `flach_pruefen.py`. Dinge durchzählen.
- Ein Bild-KI-Chat pro Set. **Nachbessern** im selben Chat mit genau einer Änderung und danach mit der alten Fassung vergleichen. Hat sich mehr geändert, nur die gewünschte Stelle übernehmen.

### 6. Scene Briefs und Video-Prompts
Je Clip nur das Besondere in `Drehbuch/clipdaten.json` schreiben, `build_szenen.py` setzt die festen Abschnitte aus `projekt.json` dazu. Der erste Satz sagt, wo die Figur steht und wie groß sie ist.

Brief je Clip (Englisch, bis zum Limit des Prompt-Werkzeugs) mit: REFERENCE IMAGES (Rolle jedes Bildes; Bilder ab 2 ändern nie den Ausschnitt) · AUDIO · AUDIO TIMING (gemessen) · SCENE SUMMARY · ACTION (timed) · CAMERA („one continuous shot, no cuts“) · LIP SYNC bzw. Mund-zu-Baustein · MOTION · IDENTITY · Requisiten · LIGHT AND LOOK · SOUND („only <Audio 1>, no foley“) · AVOID.

**Lehren (mit H3 belegt, bei anderen Modellen im Pilot prüfen):**
- Beschreiben, was gleich bleibt, statt Verbote zu häufen. Nichts nennen, was im Startbild nicht zu sehen ist, sonst taucht es auf.
- Keine Auslassungspunkte in gesungenen oder gesprochenen Zeilen.
- Bleibt nach der Handlung Zeit übrig, wiederholt das Modell sie oder plappert. Ein ruhiges Ende beschreiben oder den Clip kürzer rendern.
- Bildreihenfolge zentral in einer Datei (`h3_refs.py`): Startbild, Figur, Mund-offen-Bild **nur bei Lipsync**, dann Set und Requisiten.
- Shots ohne Figur: **keine Figur-Bilder laden** und „no character, not even at the edge“.
- Ohne Lipsync: **Instrumentalspur** (Stems ohne Gesang), kein Mund-offen-Bild, **keine Ausnahme fürs Maul/den Mund** im Text.
- Mit Lipsync: **nur die Gesangsspur der singenden Person**, fremde Stimmen und Echos stumm.
- Mund öffnet ca. 0,5 s zu spät und schließt bis 1,5 s zu spät → Zeiten messen, mit Zeitstempeln schreiben, „closes at once when the voice ends“.
- **Zwei Sänger gleichzeitig mit Lipsync klappt nicht** (beide bewegen den Mund) → in Solo-Clips plus Totale ohne Lipsync zerlegen.
- Kleine Gesichter in der Totale verlieren Ähnlichkeit → bei Gesang nah ran, Porträt + Ganzkörper als Referenz.
- Kamerabewegungen setzt das Modell kaum um → im Schnitt bauen.
- **Clips nicht verketten.** Jeder Clip startet mit einem eigenen Startbild aus den Originalreferenzen, nicht mit dem letzten Bild des vorigen.
- Referenzbilder mit weißem Grund können am Clipende durchschlagen. Kostümteile halten bei schneller Bewegung nicht.

**Prompt-Werkzeug** (`h3_prompt_writer.py`, Adresse und Modell in `projekt.json`):
- Läuft lokal über Ollama: wenn es nicht läuft, den Nutzer bitten zu starten. Kontextfehler mit Thinking → `writer.thinking` auf `false` setzen und wiederholen.
- Automatische Refine-Runden: nur ein Shot, keine erfundenen Geräusche, keine Mund-Ausnahme, Figurmerkmale erhalten, AVOID-Liste drin, Satz zum flachen Bild drin. `--check` prüft alle fertigen Prompts noch einmal. Dabei gibt es auch Hinweise zum Aufbau (sechs Abschnitte, `<Audio 1>` als `fully_copy`).
- Danach **jeden Prompt selbst lesen** (Shots, Geräusche, Mund-Sätze, Zeitstempel, Logikfehler) und gezielt korrigieren. Drehbuch-Übersicht mit `build_drehbuch.py` neu bauen.

### 7. Render-Reihenfolge
Erst **Pilot** (ca. 6 Clips), abnehmen, Lehren einbauen, dann der Rest: ohne Lipsync → Lipsync eine Person → schwierige Fälle. 4 Varianten je Clip, Dateiname beginnt mit Shotnummer und Unterstrich (`S08_00001.mp4`). Im Pilot auch das flache Bild prüfen und die Grenzen in `flach_pruefen.py` an abgenommenen Clips nachstellen. Renderzeiten notieren.

**Im Pilot vergleichen** (Vorlage `Drehbuch/PILOT.md`). Je Test gleicher Shot und gleicher Seed, nur eine Sache ändern. Erst was gewinnt, gilt für den Rest:
1. **Tonsperre:** Gesangszeile normal und mit gesperrter Tonspur (Audio Lock). Vergleichen: Mund, Versatz, Ähnlichkeit.
2. **Prompt ohne Verbote:** `build_szenen.py S08 --ohne-verbote`, dann `h3_prompt_writer.py S08 --ohne-verbote`. Gewinnt er: `prompt.verbotsliste` in `projekt.json` auf `false`.
3. **Rendergröße und Schritte:** der bisherige Weg gegen größere Referenzbilder (`ref_image_size` `max`) und gegen größer gerendert ohne Turbo mit 20 Schritten.
4. **Ruckeln:** Zeigt `clip_pruefen.py` Stocken alle 17 oder 24 Bilder, eine andere Größe oder Modellfassung testen.

**Turbo:** Mit 4 Schritten hält es sich laut ComfyUI-Doku schwächer an Referenzen und Ton, also nur für Probeläufe. Mit mehr Schritten (zum Beispiel 10) ist es schneller als ohne Turbo und kann reichen. Das entscheidet Vergleich 3.

**Hochskalieren** nur die gewählte Variante, danach neben das Original legen: Gesicht, Mund, Stoff, Flimmern. Eine andere Rendergröße ergibt auch bei gleichem Seed einen anderen Clip. Wer Rohfassungen vor dem Hochskalieren prüfen will, trägt ihre Größe als `clip.roh_groesse` ein, zum Beispiel `[960, 544]`.

**Ausgabe für die Farbkorrektur:** echte 10 Bit, am besten ProRes 422 HQ (`.mov`), sonst H.265 10 Bit. In ComfyUI liefern das die eingebauten Nodes „Create Video“ (`bit_depth` 10) und „Save Video“ (`prores`). Die mitgelieferten VHS-Formate ProRes und h265 bekommen nur 8-Bit-Bilder, auch wenn die Datei 10 Bit anzeigt.

**Bildrate:** bei 24 fps den Interpolator ausschalten, bei 48 fps verdoppeln. Vor dem ersten Import festlegen, nicht mehr ändern. Bei 48 fps auf gekreuzte Arme und schnelle Hände achten, dort verschmieren berechnete Bilder am ehesten. **Länge:** Läuft ein LTX-Upscaler mit, behält er nur 8n+1 Bilder und schneidet hinten ab. Vorher 8 Bilder anhängen (letztes Bild wiederholen), danach auf die Cliplänge kürzen.

### 8. Clip-Abnahme
1. `clip_pruefen.py S08`: misst Technik, Ruckeln, ob das Bild vor dem Ton endet, Bildsprünge, Ruckeln in festem Takt, helle Randstreifen, Abstand zum Startbild, flaches Bild, Clipton gegen Gesangsspur und den Versatz. Danach `renderlog.py`: schreibt Seed, Modell, Schritte und Größe aus den Clips nach `Drehbuch/renderlog.csv`. Auffälliges ansehen, die Messung allein entscheidet nicht.
2. **Kontaktbogen** je Variante (kommt aus demselben Skript, alle 0,5 s). An Timing-Stellen feiner nachsehen, 0,1–0,25 s.
3. **Mund gegen gemessene Stimme**. Passt der Clipton schlecht zur Gesangsspur, hat das Modell eigenen Ton erzeugt. Öffnet sich in einem stummen Clip am Ende der Mund, vorher schneiden.
4. Identität, Requisiten, Set/Licht, Sprünge/Zooms, Figur in Inserts, Kostüm – nur im Teil, der in den Schnitt kommt.
5. Bei Ruckeln oder Randstreifen zuerst mit neuem Seed neu rendern lassen, erst danach den Prompt ändern. **Ruckeln in festem Takt** (alle 17 oder 24 Bilder) bleibt oft auch mit neuem Seed: ruhige Kamera nehmen und die Fahrt im Schnitt bauen, dann Modellfassung, dann Bildgröße testen.
   **Lipsync daneben:** Überall gleicher Versatz → im Schnitt verschieben. Wachsender Versatz → Clip leicht dehnen oder neu rendern. Passt der Mund an keiner Stelle → neu rendern, die Zeile kürzen oder anders teilen. Der Messwert gilt für den Ton, den Mund immer selbst ansehen.
6. Bericht `Abnahme-Clips-Sxx-Syy.md`: Clip | im Schnitt | Ergebnis | Empfehlung (Variante, Quellsekunde, Dehnung) + „neu rendern“ + **Lehren für die nächsten Clips**.
7. **Sichtungsseite** (`build_sichtung.py`, Befunde aus `Drehbuch/befunde.json`): 2×2-Vergleich mit dem echten Song an der Shotposition, nur Schnittlänge, Befund + Empfehlung, Auswahl V1–V4/neu rendern, ankreuzbare Änderungen, Export `Auswahl.md`. **Der Nutzer wählt endgültig.**
8. Auswahl in `Drehbuch/status.json` übernehmen, Lehren in Briefs und `CLAUDE.md` einbauen.

### 9. Schnitt und Farbe (DaVinci Resolve)
Einstellungen, Aufteilung zwischen Color, Fusion und EffectCraft und die Übergabe mit Alpha: `references/postproduktion.md`. Vor dem ersten Import lesen.
- Kurze Recherche und Schnittplan zur Abnahme: Schnittdichte folgt der Energie des Songs, harte Schnitte als Normalfall, Blenden nur in ruhigen Stellen. Schnitte sitzen auf Phrasen und Akzenten, nicht auf jedem Schlag. Je Refrain ein bis zwei bewusste Ausnahmen.
- **Farbe in dieser Reihenfolge:** jeden Clip neutral abgleichen (Weiß, Belichtung), Clips einer Szene aneinander angleichen, dann ein gemeinsamer Look für das ganze Video, zuletzt Korn. Effekte aus `POST-LISTE.md` abhaken.
- Rohschnitt per Skript (FCPXML) oder Resolve-MCP. Neue Fassungen als neue Timeline.
- **Lipsync: Clip-Quellzeit = Songzeit − Shotbeginn.** Blenden in Lipsync-Clips verlängern den vorigen Clip.
- Ton: nur der Song; Clip-Ton als deaktivierte Kontrollspur.
- Titel/Grafik extern mit Alpha.
- Proberender mit `schnitt_pruefen.py` gegen das Storyboard prüfen (Schnittpunkte, Kontaktbogen, Tonlänge). Vorschau: Bild aus Resolve, Song per ffmpeg anlegen.
- Finalen Export macht der Nutzer.

**Export**
- Zum Aufheben: ProRes 422 HQ oder besser, dazu eine Fassung ohne Schrift.
- Für YouTube: MP4, H.264 High, Bildrate wie im Schnitt, Rec.709, AAC 48 kHz mit 384 kbit/s. Empfohlene Datenrate in Mbit/s:

| Größe | 24 bis 30 fps | 48 bis 60 fps |
|---|---|---|
| 1080p | 8 | 12 |
| 1440p | 16 | 24 |
| 2160p (4K) | 35 bis 45 | 53 bis 68 |

- Der fertige Song-Master bleibt, wie er ist. Nur messen, nicht noch einmal komprimieren. Richtwert −14 LUFS, Spitzen höchstens −1 dBTP. Ist er lauter, regelt YouTube ihn herunter; das ist kein Fehler.
- `schnitt_pruefen.py final.mp4 --export` misst Format, Datenrate, Farbkennzeichnung, Länge und Lautheit.
- Die fertige Datei einmal ganz ansehen, auf dem Handy und mit Kopfhörern. Danach `Postproduktion/VEROEFFENTLICHUNG.md` mit dem Nutzer durchgehen (Rechte, KI-Angaben, Lichtblitze, Untertitel). Hochgeladen wird erst nach seinem ausdrücklichen Okay.

### 10. Doku, Website, Aufwand
- `WEBSITE-DOKU.md`: Kurzfassung, Idee, Song, Figuren, Tools/Hardware mit Versionen, Workflow, wichtige Prompts, **Entscheidungen mit Datum und Begründung**, **Probleme → Lösung**, Zwischenstände, Logbuch je Tag, Blog-Notizen.
- Bei Meilensteinen Website-Update anbieten → Skill `brunzel-website`.
- Claude-Kosten: `npx --yes ccusage@latest session --json | Out-File -Encoding utf8 ccusage-export_<datum>.json`, nur Projekt-Sitzungen übernehmen, Euro per EZB-Kurs.

## Flaches Bild

Die KI liefert 8-Bit-Bilder. Was dort schwarz zugelaufen oder weiß ausgefressen ist, lässt sich später nicht zurückholen. Eingebackene Farbstimmungen passen außerdem nie genau zum Nachbarclip.

- Die festen Sätze stehen in `scripts/mv.py` (`FLACH_BILD`, `FLACH_VIDEO`). Vorlagen, Briefs und Refine-Regeln benutzen sie automatisch, solange `look.flach` in `projekt.json` auf `true` steht.
- **SDR-Projekt in Rec.709.** Großer Farbraum oder HDR lohnt nur bei echtem HDR-Ziel oder Kameramaterial im Mix.
- Flach heißt nicht milchig und nicht LOG: Farben bleiben natürlich, Kontaktschatten bleiben, sonst wirkt die Figur eingeklebt.
- Echte Lichtquellen im Raum (Lampe, Feuer, Fenster) dürfen leuchten, färben aber nicht das ganze Bild.
- Verbotene Wörter findet die Prüfung: cinematic, dramatic, moody, HDR, film grain, vignette, lens flare und ähnliche.
- Stimmungen je Shot in `Postproduktion/POST-LISTE.md` notieren, damit sie in Resolve nicht vergessen werden.
- `flach_pruefen.py` misst Bilder und Clips. Die Grenzwerte sind Startwerte.

## Bildprompt-Dokumente

Jedes Bild, das mit einer Bild-KI erzeugt wird, bekommt **ein eigenes Markdown-Dokument**. Es ist für Menschen lesbar und für Werkzeuge einlesbar (z. B. das no0bz Production Studio). Vorlagen und Erklärung liegen im Skill unter `references/`:

| Vorlage | Typ | Bild |
|---|---|---|
| `references/FIGUR_VORLAGE.md` | `figur` | eine Ansicht der Hauptfigur oder des Requisits in der Hand (Porträt, Mund offen, Ganzkörper, Rücken, Hände) |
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

**Anlegen:** `scripts/bildprompts.py neu <id> …`, Ablage in `Bildprompts/{figuren,props,sets,startbilder}/`, Dateiname = `id` + `.md`. Figurnamen vorher in `projekt.json` festlegen, die Bilddateien beginnen mit diesem Namen (`LISA_portrait.png`).

## Start eines neuen Projekts
0. Fragen: Musikvideo oder Kurzfilm? Beim Kurzfilm statt Song und Höreindruck nach der Geschichte fragen.
1. Bestand aufnehmen (Song, Stems, Lyrics, Figurenbilder) und fragen, was fehlt. Den Nutzer um den Gemini-Höreindruck bitten (Prompt in Phase 1a).
2. `projekt_anlegen.py` ausführen (Kurzfilm: mit `--kurzfilm`), Dateien einsortieren.
3. Schritt 0 mit dem Nutzer klären und `projekt.json` füllen.
4. `CLAUDE.md` und `WEBSITE-DOKU.md` anlegen, dann Phase 1.

Bei einem älteren Projekt ohne `projekt.json`: `projekt_anlegen.py` auf den vorhandenen Ordner anwenden. Es ergänzt nur, was fehlt. Vorhandene Skripte in `_tools/scripts/` bleiben stehen.
