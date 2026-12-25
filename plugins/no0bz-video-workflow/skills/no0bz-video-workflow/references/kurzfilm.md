# Kurzfilm-Modus

Beim Musikvideo gibt der Song Zeit und Gefühl vor. Beim Kurzfilm tragen Handlung, Dialog und Geräusche. Alles, was hier nicht steht, läuft wie in der `SKILL.md`: Set-Layout, Bildprompts, Checkliste, flaches Bild, Rendern, Clip-Abnahme, Farbe.

Stand: neu. Der Ablauf stammt aus der Recherche und wurde noch mit keinem echten Film durchgespielt. Zeitwerte sind Startwerte und gehören in den Pilot.

## Was anders ist

| Phase | Musikvideo | Kurzfilm |
|---|---|---|
| Start | `projekt_anlegen.py <Ordner> "<Titel>"` | dasselbe mit `--kurzfilm`, in `projekt.json` steht `"art": "kurzfilm"` |
| 1 | Song-Analyse | **Geschichte und Drehbuch**, `Konzepte/GESCHICHTE.md` |
| 2 | Konzept entlang des Songs | Konzept entlang der Handlung, sonst gleich |
| 3 | Shots auf Takten oder Phrasen | Shots mit `dauer` und `dialog`, Animatic mit **Probestimmen** |
| 4, 5 | Set-Layout, Bildprompts | gleich, dazu Stimmproben je Figur |
| 6 | Lipsync zur Gesangsspur | Dialog als Text im Prompt, H3 erzeugt Bild und Stimme zusammen |
| 8 | Clipton gegen Gesangsspur | `dialog_pruefen.py`: Wurde der Text richtig gesprochen? |
| 9 | nur der Song läuft | Bildschnitt, dann **Tonbearbeitung** nach `Ton/TONPLAN.md`, dann Farbe |

`analyze_structure.py`, `transcribe_regions.py`, `build_timeline.py` und `build_storyboard.py --audio` werden nicht gebraucht.

## 1. Geschichte und Drehbuch

- Umfang für den ersten Film: 90 Sekunden bis 3 Minuten, 18 bis 30 Shots, ein bis zwei Orte, ein bis zwei Figuren.
- In einem Satz: Wer will was, was steht im Weg, was ist am Ende anders? **Das letzte Bild zuerst festlegen.**
- Jede Szene: Ort zeigen, Handlung, Reaktion. Jeder Shot zeigt eine neue Information.
- Schwere Stellen (Kampf, Übergabe, viele Personen) umschreiben: Reaktion zeigen, Geräusch hören lassen, danach das Ergebnis.
- Claude schlägt mehrere Fassungen vor und liest den Dialog auf Länge gegen. **Der Nutzer gibt Geschichte und Dialog frei**, bevor das Storyboard entsteht.

## 2. Storyboard

Ein Shot in `Storyboard/shots.json`:
```json
{"nr": "S03", "dauer": 6.5, "szene": "Küche", "bild": "Lisa sieht vom Topf auf", "kamera": "nah, statisch",
 "figuren": ["LISA", "OTTO"], "set": "SET_kueche", "zweck": "sie merkt, dass er lügt", "groesse": "nah", "blick": "rechts",
 "dialog": [{"figur": "LISA", "text": "Wo warst du?", "wie": "quietly, tired", "geste": "looks up from the pot"},
            {"figur": "OTTO", "text": "Nur kurz am See."}],
 "geraeusche": "Topf blubbert leise"}
```
- `dauer` ist die Länge im Schnitt. Fehlt sie bei einem Shot mit Dialog, wird sie geschätzt.
- `text` ist genau das, was gesprochen wird. Ein Satzzeichen am Ende, keine Auslassungspunkte. `wie` und `geste` auf Englisch, die Geste klein: Gefühl zuerst in den Augen, dann im Kopf.
- `"off": true` für eine Stimme aus dem Off. Alle sichtbaren Münder bleiben dabei zu.
- **Zeit für Dialog:** 0,5 s Anfang + 0,28 s je Wort + 1,2 s je Sprecherwechsel + 1 s Ende. Das Skript warnt, wenn der Clip nicht reicht. Die Werte stehen in `projekt.json` unter `sprechen`. Im Pilot mit `dialog_pruefen.py` nachstellen.
- Frage und Antwort möglichst im selben Clip. Höchstens zwei Sprecher.
- **Zuhörer einplanen:** eigene Shots ohne Text, in denen man nur die Reaktion sieht. Sie retten später den Schnitt.

**Animatic mit Probestimmen:** Der Nutzer spricht die Zeilen je Shot grob ein, das Handy reicht. Ablage als `Ton/probe/S03.wav`. `build_animatic.py` legt sie an die richtige Stelle und zeigt den Dialog als Untertitel. Hört sich etwas hölzern an, jetzt den Text ändern.

## 3. Stimmen

- Jede sprechende Figur bekommt in `projekt.json` eine feste Stimme:
```json
"LISA": {"beschreibung": "…", "mund_offen": "LISA_mund",
         "stimme": {"datei": "Stimmen/LISA.wav", "beschreibung": "a warm low female voice in her fifties, slow and dry"}}
```
- `datei` ist eine **Stimmprobe**: 3 bis 10 s, sauber, ohne Musik und Hall. Im Prompt steht sie als `reference`: nur die Klangfarbe, nicht die Worte. Ohne Stimmprobe klingt dieselbe Figur oft in jedem Clip anders.
- `beschreibung` auf Englisch: Alter, Stimmhöhe, Klang, Tempo. Sie bleibt in jedem Clip gleich.
- **Nur eigene Stimmen oder Stimmen mit Erlaubnis.** Keine bekannte Stimme nachahmen.

## 4. Briefs und Prompts

`build_szenen.py` schreibt Dialog, Stimmen und Mund-Regeln selbst in den Brief. In `Drehbuch/clipdaten.json` kommen `ort`, `summary`, `action`, `camera` und `sound` (Geräusche im Bild, englisch).

- Schreibweise nach der Anleitung von MiniMax: `LISA (S1) says quietly: <d>[German] Wo warst du?</d>`. Die Kennung `(S1)` bleibt im ganzen Clip gleich.
- MiniMax nennt Deutsch unter den elf stabil unterstützten Dialogsprachen. Die Sprache kommt aus `sprache` in `projekt.json`.
- In `summary` stehen weder Text noch Sprechhinweise, sie wurden schon mit vorgelesen.
- **Keine Musik im Clip.** Sie kommt in der Post, sonst springt sie an jedem Schnitt.
- `h3_prompt_writer.py --check` vergleicht jede Zeile Wort für Wort mit dem Storyboard.
- **Laden:** Bilder wie gewohnt, dazu die Stimmproben in der Reihenfolge der Sprecher. Die Liste steht in `DREHBUCH.md`. Clips ohne Dialog bekommen keine Audiodatei.

**Im Pilot testen:** eine kurze Zeile, ein Zwiegespräch, ein stummer Shot. Bei nicht menschlichen Figuren (Puppe, Tier) besonders auf den Mund achten.

## 5. Clip-Abnahme

1. `clip_pruefen.py` für Bild und Technik.
2. `dialog_pruefen.py S03`: Whisper hört den Clip ab und meldet fehlende, abgeschnittene und erfundene Wörter. Whisper verhört sich auch, Auffälliges selbst anhören.
3. Bei zwei Sprechern prüfen, ob der richtige Mund sich bewegt. Das kann das Skript nicht sehen.
4. Klingt die Figur wie in den anderen Clips? Zwei Clips nacheinander hören. Das entscheidet der Nutzer.
5. Zeile abgeschnitten → kürzer schreiben oder auf zwei Clips teilen, nicht nur den Seed wechseln.

## 6. Bildschnitt

- Schnitt etwa 0,3 s nach dem letzten Wort. `dialog_pruefen.py` nennt die Stelle.
- Zwischen zwei Sprechern 1 bis 1,5 s lassen. Nach einer schweren Zeile 2 bis 3 s beim Zuhörer bleiben.
- **Ton und Bild versetzt schneiden:** Der Ton der nächsten Einstellung beginnt früher (J-Schnitt), oder der alte läuft unter dem neuen Bild weiter (L-Schnitt). Wer immer am Satzende schneidet, erzeugt ein Pingpong.
- Zuhörer zeigen, nicht nur den, der spricht.
- Bei der Wahl zwischen zwei Schnitten zählt zuerst das Gefühl, dann die Geschichte, dann der Rhythmus. Ein perfekter Anschluss kommt danach.
- Erst wenn der Bildschnitt freigegeben ist, beginnen Ton und Farbe.

## 7. Ton in Fairlight

Vorlage zum Abhaken: `Ton/TONPLAN.md`. Spuren: Dialog je Figur, Raumton je Ort, Geräusche, Effekte, Musik. Drei Busse: Dialog, Musik, Effekte.

1. **Dialog:** säubern (Voice Isolation sparsam), Lautstärke angleichen (Dialogue Leveler).
2. **Raumton:** je Ort ohne Lücke unter die ganze Szene legen, an den Clipgrenzen kurz überblenden. Jeder KI-Clip rauscht anders, der Raumton verbindet sie.
3. **Geräusche, die man sieht:** Schritte, Tür, Stoff. Ein bis zwei je Shot reichen.
4. **Musik zuletzt**, unter Dialog absenken (Ducker). Stille ist erlaubt.
5. **Ganze Länge messen:** `schnitt_pruefen.py film.mp4 --export`. Web: um −14 LUFS, höchstens −1 dBTP. TV und Festival: Vorgabe des Empfängers.

- H3 liefert Ton mit 32 kHz, das Projekt läuft mit 48 kHz. Nach dem Import Tonhöhe und Länge prüfen.
- Zum Aufheben: Gesamtmischung und die drei Busse einzeln.
- Untertitel aus dem Drehbuch erstellen, nicht aus der Whisper-Abschrift.
