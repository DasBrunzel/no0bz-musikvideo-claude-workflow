# Sichtungsseite

2×2-Vergleich von bis zu vier Varianten je Clip mit dem echten Song an der Shotposition, Befund und Empfehlung, Auswahl oder „neu rendern“, Export als `Auswahl.md`.

`scripts/build_sichtung.py` baut die Seite in `Clips/_Pruefung/Sichtung/`: Es schneidet die Vergleichsvideos, schreibt `shots.js` aus Storyboard und `Drehbuch/befunde.json` und kopiert `Sichtung.html` dazu. Den Aufbau von `befunde.json` zeigt der Kopf des Skripts.
