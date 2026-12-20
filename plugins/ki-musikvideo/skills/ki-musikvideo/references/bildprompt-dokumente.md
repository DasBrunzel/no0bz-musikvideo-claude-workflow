# Bildprompt-Dokumente – wofür die Vorlagen sind und wie sie funktionieren

Diese Dateien beschreiben **jedes einzelne Bild**, das für ein KI-Musikvideo (oder einen anderen Bildproduktions-Ablauf) erzeugt wird. Pro Bild gibt es **genau ein Markdown-Dokument**. Darin steht alles, was man zum Erzeugen, Prüfen und Weiterverwenden braucht, und zwar so, dass ein Mensch es lesen und ein Tool (z. B. das no0bz Production Studio) es einlesen kann.

## Die Vorlagen

| Vorlage | Dokumenttyp | Für welches Bild | Beispiel |
|---|---|---|---|
| [PROP_VORLAGE.md](PROP_VORLAGE.md) | `prop` | ein **Requisit**, frei auf neutralem Hintergrund | `PROP_wetterkarte.md` |
| [SET_VORLAGE.md](SET_VORLAGE.md) | `set` | ein **Schauplatz**, immer leer, ohne Figur | `SET_kueche.md` |
| [Sxx_Start_VORLAGE.md](Sxx_Start_VORLAGE.md) | `startbild` | das **erste Bild eines Clips** (Picture 1 im Videomodell) | `S08_Start.md` |
| [FIGUR_VORLAGE.md](FIGUR_VORLAGE.md) | `figur` | eine **Ansicht der Hauptfigur** oder des Banjos | `BANJOE_portrait.md` |

Die vierte Vorlage (Figur) gehört dazu, weil die anderen drei auf ihr aufbauen: Ohne fertige Figur-Ansichten lassen sich weder Startbilder noch Requisiten mit Figur erzeugen.

## Reihenfolge im Projekt

1. **Figur** (Porträt, Ganzkörper, mit Banjo, Rücken, Hände, Maul-Referenz)
2. **Set** und **Requisit** (unabhängig voneinander)
3. **Startbild** pro Clip. Es nimmt Figur, Set und Requisit als Referenzen.
4. Danach erst das Video (Startbild = Picture 1, dann die übrigen Bilder in fester Reihenfolge).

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
| `engine` | Bildmodell: `gemini`, `qwen`, `flux2`, `h3image` |
| `status` | `offen` → `generiert` → `abgenommen` (oder `ersetzt`) |
| `version` | laufende Nummer des aktuellen Bilds |
| `inputs` | Liste der Referenzbilder in **Upload-Reihenfolge**, je mit `datei` und `rolle` |
| `verwendet_in` | (Prop/Set) Clips, die das Bild nutzen |
| `basis_set` | (Set) bei einer Licht-Variante das Basis-Set |
| `lipsync`, `stimme_ab_s`, `maul` | (Startbild) Lippensynchronität, Sekunde des Stimmeinsatzes, Maulstellung |
| `figur_im_bild`, `einstellung` | (Startbild) ist die Figur zu sehen, Einstellungsgröße |
| `hintergrund` | (Prop) `hellgrau` oder `dunkelgrau` (bei leuchtenden Dingen) |
| `reihenfolge_im_video` | (Figur) Platz in der Bildreihenfolge des Videomodells |

**2. Text (Markdown)**: Zweck, Merkmale, Input-Tabelle, **vollständiger Prompt**, Nachbesserungs-Prompts, Abnahme-Checkliste, Versionen, Notizen.

## Der Prompt-Block

- Steht in einem eigenen Codeblock unter der Überschrift „Prompt (vollständig, kopierfertig)“. Ein Tool findet ihn dort eindeutig, ein Mensch kopiert ihn mit einem Klick.
- Der Prompt ist **immer vollständig**: Figurenbeschreibung, Set, Szene, Stil und Verbote sind ausgeschrieben. Es gibt keine Bausteine, die man erst zusammensetzen muss.
- Die erste Zeile jedes Prompts mit Referenzen sagt, was jedes Bild ist („Image 1 is the portrait of the puppet; Image 2 is the empty set …“). Ohne diese Rollen übernimmt das Modell gern Personen oder Hintergründe aus den Referenzen.
- Alle Prompts sind **englisch**, die Dokumente sonst deutsch.

## Regeln, die in den Vorlagen stecken

- **Sets sind leer.** Sonst schiebt das Videomodell die Figuren aus dem Set-Bild mit ins Video.
- **Der Ausschnitt folgt dem ersten Input.** Für ein Ganzkörper-Startbild zuerst ein Ganzkörperbild hochladen, für ein Close-up zuerst das Porträt.
- **Maulstellung im Startbild:** Ohne Lipsync immer zu. Bei Lipsync zu, wenn die Stimme später als ca. 0,5 s einsetzt, sonst leicht offen. Ein offenes Maul bringt das Videomodell zum Klappern ohne Stimme.
- **Kein Text im Bild:** keine Buchstaben, Zahlen, Logos oder Untertitel. Grafiken und Logos kommen später im Schnitt.
- **Nachbessern statt neu würfeln:** im selben Chat „Keep everything identical, only …“ mit genau einer Änderung.
- **Dateinamen:** `PROP_`, `SET_`, `Sxx_start.png`, `FIGUR_ansicht.png`. Beste Version ohne Zusatz, ältere nach `_alt/`.
- **Kein Platzhalter im fertigen Dokument:** In den Vorlagen stehen `{{…}}`. Ein fertig ausgefülltes Dokument enthält keine mehr (außer dem allgemeinen Nachbesserungs-Satz).

## Beispiele

Ausgefüllte Beispiele aus dem Projekt „The Lonely Banjo Man“ liegen in `beispiele/`: ein Requisit, ein Set (als Licht-Variante), zwei Startbilder (eines mit Lipsync, eines nach dem Neu-Render mit geschlossenem Maul) und eine Figur-Ansicht. Das Skript `scripts/build_bildprompt_docs.py` hat im Banjo-Projekt alle 59 Dokumente aus den Prompt-Daten und dem Storyboard erzeugt; es ist die Vorlage für ein neues Projekt.
