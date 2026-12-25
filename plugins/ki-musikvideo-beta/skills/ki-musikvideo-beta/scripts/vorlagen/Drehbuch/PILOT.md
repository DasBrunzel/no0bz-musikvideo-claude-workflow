# Pilot-Vergleiche

Je Test gleicher Shot, gleicher Seed, nur eine Sache ändern. Seed und Schritte liest `renderlog.py` aus den Clips. Der Nutzer rendert und entscheidet.

| Test | A | B | C | Shot | Seed | Gewinner | Warum |
|---|---|---|---|---|---|---|---|
| Tonsperre | normal | Tonspur gesperrt (Audio Lock) | – | | | | |
| Verbote im Prompt | mit AVOID-Liste | `--ohne-verbote` | – | | | | |
| Größe und Schritte | bisheriger Weg | wie A, `ref_image_size` auf `max` | größer gerendert (z. B. 960×544), ohne Turbo, 20 Schritte | | | | |
| Ruckeln in festem Takt | bisherige Größe | andere Größe oder Modellfassung | – | | | | |

## Worauf achten
- **Tonsperre:** Geht der Mund zur richtigen Zeit auf und zu? Bleibt die Figur ähnlich? Bei gesperrter Tonspur ist der gemessene Versatz immer etwa 0, dann zählt nur der Blick auf den Mund.
- **Verbote:** Taucht etwas auf, das in der AVOID-Liste stand? Sind Schrift, zusätzliche Figuren oder Flackern weniger geworden?
- **Größe:** Gesicht, Mund, Stoff und Flimmern bei gleicher Endgröße nebeneinander legen. Renderzeit notieren. Eine andere Größe ergibt auch bei gleichem Seed einen anderen Clip, deshalb zwei bis drei Seeds vergleichen.
- **Ruckeln:** Meldet `clip_pruefen.py` noch „stockt alle … Bilder“?

## Was danach gilt
Ergebnis in `CLAUDE.md` eintragen und die Einstellung für alle weiteren Clips übernehmen. Ohne klaren Gewinner bleibt der bisherige Weg.
