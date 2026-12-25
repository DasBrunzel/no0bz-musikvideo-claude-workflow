# Postproduktion in DaVinci Resolve

## Grundeinstellung (vor dem ersten Import)

- Bildrate der Timeline festlegen, 24 oder 48 wie in `projekt.json`. Nach dem ersten Import lässt sie sich nicht mehr ändern.
- Farbverwaltung für ein normales Video: Rec.709 (SDR). Den Timeline-Farbraum nach Beginn der Korrektur nicht mehr ändern. Wide Gamut oder HDR lohnt nur bei echtem HDR-Ziel oder Kameramaterial im Mix.
- **Einen Clip mit seinem Startbild vergleichen.** Wirkt er heller, dunkler oder sind Rot und Haut verschoben, zuerst die Clip-Attribute prüfen: Eingangsfarbraum und Datenpegel (Video/Full).
- **Fehlt die Farbkennzeichnung im Clip**, liest das Programm HD-Material als BT.709. Wurde es mit BT.601 geschrieben, verschieben sich die Farben leicht: Rot (180, 40, 40) wird zu etwa (189, 53, 38). Abhilfe ist ein Export mit Kennzeichnung BT.709 oder die richtige Matrix im Eingang.
- Gut sind echte 10 Bit, am besten ProRes 422 HQ. `clip_pruefen.py` zeigt das Pixelformat. Die Angabe „10 Bit“ allein beweist nichts: Rechnet eine Node vorher auf 8 Bit herunter, bleibt es bei 8 Bit im größeren Behälter.

## Farbe

- Reihenfolge: jeden Clip neutral, dann Clips einer Szene aneinander, dann der gemeinsame Look, zuletzt Korn.
- Abgleich zwischen Clips: Shot Match auf unkorrigierte Clips als Startpunkt, danach von Hand.
- Schwankt ein Clip in sich, helfen Color Stabilizer oder Deflicker besser als Keyframes.
- Streifen in Himmel oder Wand: Deband nur auf die betroffene Fläche. Kräftige Kontraste vermeiden, leichtes Korn am Ende verdeckt Reste.
- Den Look zuerst an drei Clips prüfen: dem hellsten, dem dunkelsten und einer Nahaufnahme.

## Wer macht was

| Aufgabe | Ort |
|---|---|
| Handlung, Kontaktschatten, Dampf am Topf, Licht einer sichtbaren Lampe | Video-KI |
| Farbe, Lichtstimmung, Vignette, Korn, einfache Masken, Nebel über das ganze Bild | Resolve, Color |
| Effekt hängt am Bild: Tracking, Schild ersetzen, Text hinter der Figur, etwas entfernen | Resolve, Fusion |
| Eigenständige Grafik: Titel, Intro, Partikel, Audio-Spektrum, Animationen zum Wiederverwenden | EffectCraft oder Fusion |

Die Aufteilung ist ein Vorschlag. In `POST-LISTE.md` steht je Shot, welches Werkzeug gilt.

## Übergabe mit Alpha

- Gleiche Größe und Bildrate wie die Timeline, 1 s Überstand vorn und hinten.
- ProRes 4444 mit Alpha oder EXR-Folge. Im Dateinamen steht die Alpha-Art: `TITEL_S01_straight.mov` oder `TITEL_S01_premult.mov`.
- In Resolve die passende Alpha-Art in den Clip-Attributen wählen. Ein heller oder dunkler Rand kommt meist von der falschen Alpha-Art.
- Erst einen Test mit weicher Kante über hellem und dunklem Bild, dann alle Grafiken.
- Projektdatei und Export zusammen ablegen. EffectCraft ist noch jung: Projekte oft sichern.

## Optionen in ComfyUI vor dem Schnitt

Nur testen, wenn der übliche Weg nicht reicht, und immer nur eine Sache auf einmal: andere Upscaler, Glätten von Mustern (De-rope) bei einzelnen Problemclips, andere Zwischenbild-Berechnung. Mit dem Original vergleichen, die Fassung der Node notieren. Installieren tut nur der Nutzer.
