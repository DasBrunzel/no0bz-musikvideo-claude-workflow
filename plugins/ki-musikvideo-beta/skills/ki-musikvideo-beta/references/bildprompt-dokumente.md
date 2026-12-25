# Bildprompt-Dokumente – wofür die Vorlagen sind und wie sie funktionieren

Diese Dateien beschreiben **jedes einzelne Bild**, das für ein KI-Musikvideo (oder einen anderen Bildproduktions-Ablauf) erzeugt wird. Pro Bild gibt es **genau ein Markdown-Dokument**. Darin steht alles, was man zum Erzeugen, Prüfen und Weiterverwenden braucht, und zwar so, dass ein Mensch es lesen und ein Tool (z. B. das no0bz Production Studio) es einlesen kann.

## Die Vorlagen

| Vorlage | Dokumenttyp | Für welches Bild | Beispiel |
|---|---|---|---|
| [PROP_VORLAGE.md](PROP_VORLAGE.md) | `prop` | ein **Requisit**, frei auf neutralem Hintergrund | `PROP_wetterkarte.md` |
| [SET_VORLAGE.md](SET_VORLAGE.md) | `set` | ein **Schauplatz**, immer leer, ohne Figur | `SET_kueche.md` |
| [Sxx_Start_VORLAGE.md](Sxx_Start_VORLAGE.md) | `startbild` | das **erste Bild eines Clips** (Picture 1 im Videomodell) | `S08_Start.md` |
| [FIGUR_VORLAGE.md](FIGUR_VORLAGE.md) | `figur` | eine **Ansicht einer Figur** | `BANJOE_portrait.md` |

Die vierte Vorlage (Figur) gehört dazu, weil die anderen drei auf ihr aufbauen: Ohne fertige Figur-Ansichten lassen sich weder Startbilder noch Requisiten mit Figur erzeugen.

## Reihenfolge im Projekt

1. **Set-Layout**: Raumplan und Layoutbilder aus `scripts/set_layout.py`. Sie entstehen vor allen Bildprompts, siehe [set-layout.md](set-layout.md).
2. **Figur** (Porträt, Ganzkörper, mit Requisit, Rücken, Hände, Maul-Referenz)
3. **Set** und **Requisit** (unabhängig voneinander). Bei einem Raum mit mehreren Kameras zuerst die Totale abnehmen, dann die Ausschnitte.
4. **Startbild** pro Clip. Es nimmt Layout, Figur, Set und Requisit als Referenzen.
5. Danach erst das Video (Startbild = Picture 1, dann die übrigen Bilder in fester Reihenfolge).

Jede Stufe ist Input für die nächste. Deshalb steht in jedem Dokument, welche Dateien hochgeladen werden und welche **Rolle** sie spielen.

## Aufbau jedes Dokuments

Jede Datei besteht aus zwei Teilen:

**1. Kopfblock (YAML zwischen `---`)**: die Daten für das Tool.

| Feld | Bedeutung |
|---|---|
| `typ` | `figur`, `prop`, `set` oder `startbild` |
| `id` | eindeutiger Name, zugleich Dateiname des Dokuments (`PROP_krebse`, `S08_Start`) |
| `datei` | Pfad des fertigen Bilds im Projekt |
| `format` | Seitenverhältnis (`16:9`, `9:16`, `3:4`) |
| `engine` | Bildmodell: `gemini`, `qwen`, `flux2`, `h3image`. Vorher die Lizenz prüfen, siehe unten |
| `status` | `offen` → `generiert` → `abgenommen`, dazwischen `nachbessern`, bei Ablösung `ersetzt` |
| `version` | laufende Nummer des aktuellen Bilds |
| `inputs` | Liste der Referenzbilder in **Upload-Reihenfolge**, je mit `datei` und `rolle` |
| `verwendet_in` | (Prop/Set) Clips, die das Bild nutzen |
| `basis_set` | (Set) bei einer Licht-Variante das Basis-Set |
| `lipsync`, `stimme_ab_s`, `maul` | (Startbild) Lippensynchronität, Sekunde des Stimmeinsatzes, Maulstellung |
| `figur_im_bild`, `einstellung` | (Startbild) ist die Figur zu sehen, Einstellungsgröße |
| `hintergrund` | (Prop) `hellgrau` oder `dunkelgrau` (bei leuchtenden Dingen) |
| `reihenfolge_im_video` | (Figur) Platz in der Bildreihenfolge des Videomodells |

**Lizenz der Bildmodelle** (Stand 12/2026, keine Rechtsberatung, vor Gebrauch selbst nachlesen): MiniMax H3-Image ist laut [Lizenztext](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE) in EU, Großbritannien, Südkorea und USA ohne eigene Lizenz nicht freigegeben. [Qwen-Image-2.1](https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE) ist nur für Forschung und Tests frei. [FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) steht unter Apache 2.0. Das Ergebnis der Prüfung kommt in `projekt.json` unter `lizenzen`.

**2. Text (Markdown)**: Zweck, Merkmale, Input-Tabelle, **vollständiger Prompt**, Nachbesserungs-Prompts, Abnahme-Checkliste, Versionen, Notizen.

## Der Prompt-Block

- Steht in einem eigenen Codeblock unter der Überschrift „Prompt (vollständig, kopierfertig)“. Ein Tool findet ihn dort eindeutig, ein Mensch kopiert ihn mit einem Klick.
- Der Prompt ist **immer vollständig**: Figurenbeschreibung, Set, Szene, Stil und Verbote sind ausgeschrieben. Es gibt keine Bausteine, die man erst zusammensetzen muss.
- Die erste Zeile jedes Prompts mit Referenzen sagt, was jedes Bild ist („Image 1 is the portrait of the puppet; Image 2 is the empty set …“). Ohne diese Rollen übernimmt das Modell gern Personen oder Hintergründe aus den Referenzen.
- Alle Prompts sind **englisch**, die Dokumente sonst deutsch.

## Regeln, die in den Vorlagen stecken

- **Sets sind leer.** Sonst schiebt das Videomodell die Figuren aus dem Set-Bild mit ins Video.
- **Das Bild ist flach und neutral.** Farbe, Kontrast, Korn, Nebel und Lichtstrahlen kommen in DaVinci Resolve. Der Satz „Flat, neutral, ungraded image …“ steht in jedem Prompt, Wörter wie „cinematic“ sind verboten.
- **Der Ausschnitt folgt dem ersten Input.** Mit Layoutbild steht dieses vorn. Ohne Layoutbild: Für ein Ganzkörper-Startbild zuerst ein Ganzkörperbild hochladen, für ein Close-up zuerst das Porträt.
- **Maulstellung im Startbild:** Ohne Lipsync immer zu. Bei Lipsync zu, wenn die Stimme später als ca. 0,5 s einsetzt, sonst leicht offen. Ein offenes Maul bringt das Videomodell zum Klappern ohne Stimme.
- **Kein Text im Bild:** keine Buchstaben, Zahlen, Logos oder Untertitel. Grafiken und Logos kommen später im Schnitt.
- **Nachbessern statt neu würfeln:** im selben Chat „Keep everything identical, only …“ mit genau einer Änderung.
- **Immer von den Originalen ausgehen.** Ein neues Startbild beginnt bei Layoutbild, leerem Set und Figur-Referenzen, nie bei einem anderen Startbild. Nach drei Nachbesserungen neu beginnen.
- **Nach jedem Nachbessern vergleichen.** Die Bild-KI ändert oft auch Dinge, die gleich bleiben sollten. Alte und neue Fassung nebeneinander ansehen.
- **Dateinamen:** `PROP_`, `SET_`, `Sxx_start.png`, `FIGUR_ansicht.png`. Beste Version ohne Zusatz, ältere nach `_alt/`.
- **Kein Platzhalter im fertigen Dokument:** In den Vorlagen stehen `{{…}}`. Ein fertig ausgefülltes Dokument enthält keine mehr (außer dem allgemeinen Nachbesserungs-Satz).

## Set-Variante

Nur wenn sich im Raum wirklich etwas ändert, z. B. Lampe aus oder Tisch gedeckt; reine Farbstimmungen kommen in die Post:
```
Image 1 is the approved set. Exactly the same set as in Image 1, same furniture, same props, same camera position, same layout, but now {{was sich im Raum ändert}}. Nobody in the scene. {{Stilsatz wie oben}} No text, no letters, no logos anywhere. 16:9 widescreen.
```

## Anlegen, prüfen, abarbeiten

```
python bildprompts.py neu LISA_portrait SET_kueche PROP_topf     Gerüste mit Eingabebildern und Rollen
python bildprompts.py neu --startbilder                          ein Gerüst je Clip aus dem Storyboard
python bildprompts.py pruefen                                    Platzhalter, Rollen, Dateien, flaches Bild
python build_checkliste.py                                       Seite zum Abarbeiten für den Nutzer
python build_checkliste.py stand                                 Abnahmen und Notizen zurück in die Dokumente
```

Die Gerüste füllt Claude vollständig aus. Vorhandene Dokumente überschreibt kein Skript.

## Beispiele

In `beispiele/` liegen ausgefüllte Dokumente aus dem Projekt „The Lonely Banjo Man“: ein Requisit, ein Set (als Variante), zwei Startbilder (eines mit Lipsync, eines mit geschlossenem Maul) und eine Figur-Ansicht. Die Prompts wurden später an die Regel „flaches Bild“ angepasst. `set-layout_kueche.json` ist ein erfundener Raumplan zum Abschauen.
