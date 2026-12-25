# Set-Layout – der Raum steht, bevor das erste Bild entsteht

Eine Bild-KI erfindet jeden Raum neu. In der Totale steht der Herd links, in der Nahaufnahme rechts, und aus vier Stühlen werden sechs. Das Set-Layout legt den Raum vorher fest. Es ist ein einfaches Klötzchenmodell mit echten Maßen. Daraus entsteht für jede Kamera ein Layoutbild, das als **Image 1** in den Bildprompt geht.

## Ablauf

1. Aus Konzept und Storyboard je Schauplatz eine Liste machen: Was steht im Raum, welche Shots spielen hier, was muss jeweils zu sehen sein?
2. `Set-Layout/<raum>.json` schreiben. Beispiel: [beispiele/set-layout_kueche.json](beispiele/set-layout_kueche.json). Alle Felder stehen im Kopf von `scripts/set_layout.py`.
3. `python set_layout.py` ausführen. Es entstehen `layoutbilder/LAYOUT_<Kamera>.png`, ein beschrifteter Grundriss und `RAUMPLAN_<raum>.md`. Meldungen mit PRÜFEN beheben.
4. Layoutbilder selbst ansehen, dann dem Nutzer Grundriss und Layoutbilder zur Freigabe zeigen.
5. Erst danach die Bildprompts anlegen. `bildprompts.py neu` trägt das passende Layoutbild automatisch als Image 1 ein.

## Kameras benennen

| Kamera | Layoutbild | Gehört zu |
|---|---|---|
| `SET_kueche` | `LAYOUT_SET_kueche.png` | leeres Set, Totale |
| `SET_kueche_herd` | `LAYOUT_SET_kueche_herd.png` | leeres Set, Ausschnitt am Herd |
| `SET_kueche_gegen` | `LAYOUT_SET_kueche_gegen.png` | leeres Set, Blick von der anderen Seite |
| `S08` | `LAYOUT_S08.png` | Startbild von Shot S08, mit grauer Attrappe an der Stelle der Figur |

## Gegenansicht

Das Startbild zeigt nur eine Seite des Raums. Dreht sich im Clip etwas, erfindet das Videomodell die Rückseite. Dagegen hilft ein zweites leeres Set-Bild aus demselben Raumplan.

- Nur nötig, wenn eine Kamera zurückschaut oder jemand durch den Raum geht.
- Im Storyboard beide eintragen: `"set": ["SET_kueche", "SET_kueche_gegen"]`. Die Hauptansicht steht vorn. Beide gehen in Startbild-Prompt und Clip, die Rollen schreiben die Skripte dazu.
- Höchstens 9 Bilder je Clip. Wird es zu viel, zuerst Requisiten weglassen.
- Im Text nur die Seite beschreiben, die zu sehen ist.
- In jeder Nahaufnahme steht ein fester Gegenstand des Raums neben der Figur, damit man den Ort erkennt.

## Regeln

- Maße in Metern, x von links nach rechts, z von der Rückwand zur Kamera. Echte Größen nehmen: Tisch 0,75 m, Sitzfläche 0,46 m, Tür 2 m.
- Je Kamera `sichtbar` und `unsichtbar` ausfüllen. Das Skript prüft beides und meldet verdeckte Dinge.
- Dinge, die zählen (Teller, Stühle, Gäste), einzeln eintragen, nicht als Gruppe.
- Figuren im Layout sind graue Attrappen, nie eingeklebte Figurenbilder. Die Nase zeigt die Blickrichtung.
- Wenn die Kamera außerhalb des Raums steht, sieht sie durch die Wand hindurch. Das ist Absicht.
- Die Kamera bleibt auf einer Seite der Handlungsachse, wenn zwei Figuren sich ansehen. Sonst springen die Blickrichtungen im Schnitt.
- Ändert sich der Raum, zuerst den Raumplan ändern, dann alle betroffenen Layoutbilder und Prompts prüfen.
- Bei Orten ohne Raum (Wiese, Straße) `"waende": []` setzen und die wichtigen Dinge als Klötze stellen.
