---
typ: "set"
id: "SET_steg_disco"
name: "Steg als Club („Disco Bayou“)"
datei: "Referenzbilder/SET_steg_disco.png"
format: "16:9"
engine: "gemini"
status: "abgenommen"
version: 1
verwendet_in: ["S08", "S09", "S10", "S11", "S21", "S22", "S24", "S30", "S31", "S33", "S37", "S38"]
basis_set: "SET_steg_nacht"
inputs:
  - {datei: "Referenzbilder/SET_steg_nacht.png", rolle: "Basis-Set: Anordnung exakt übernehmen, nur das Licht ändern"}
  - {datei: "Konzepte/Konzept-2_Sumpf-Rave/testshots/shot2.jpg", rolle: "Testshot der Club-Stimmung: Licht und Farben als Vorbild"}
---

# SET_steg_disco – Set: Steg als Club („Disco Bayou“)

> **Regel:** Ein Schauplatz, ein Dokument, ein Bild. **Immer leer, ohne Figur**.

Dieses Set ist eine **Variante** von `SET_steg_nacht`: gleiche Anordnung, gleiche Kamera, nur das Licht ändert sich.

## 1. Zweck
Derselbe Steg als Club „Disco Bayou“ bei jedem Drop (S08–S11, S21–S38).

## 2. Inventar (bleibt in jedem Startbild gleich)
| Bereich | Festlegung |
|---|---|
| Hintergrund / Wand | wie Basis-Set (Nachthimmel, Mond, Zypressen), jetzt mit neonleuchtendem Moos wie ein Laservorhang in Pink und Grün |
| Möbel / Hauptobjekte | gleicher Steg, gleiche Hütte, gleiche Bäume, **ohne** Schaukelstuhl |
| Kleinteile | hunderte leuchtende gelbe Glühwürmchen als Discokugel, Seerosen leuchten wie Neon-Pads in Grün und Violett |
| Boden | nasse Planken, die die Farben spiegeln |
| Platz für die Figur | Stegmitte |
| Verboten | kein Text, keine Zahlen, keine Logos, keine Personen |

## 3. Licht und Farbe
| | Festlegung |
|---|---|
| Hauptlicht | harte farbige Lichtstrahlen in Grün, Violett und Gold von oben |
| Fülllicht | Farbreflexe vom Wasser |
| Atmosphäre | dicker Bühnennebel |
| Palette | Grün, Violett, Gold, Pink |

## 4. Kamera
Exakt dieselbe Kameraposition wie SET_steg_nacht.

## 5. Input
| Nr | Datei | Rolle |
|---|---|---|
| 1 | `Referenzbilder/SET_steg_nacht.png` | Basis-Set: Anordnung exakt übernehmen, nur das Licht ändern |
| 2 | `Konzepte/Konzept-2_Sumpf-Rave/testshots/shot2.jpg` | Testshot der Club-Stimmung: Licht und Farben als Vorbild |

## 6. Prompt (vollständig, kopierfertig)

```
Reference roles: Image 1 is the base set (keep its layout exactly); Image 2 is a test shot of the swamp as a club. Exactly the same swamp set as the first reference image, same jetty, same shack, same trees, same camera position, but now transformed into a club like the second reference image: hundreds of glowing yellow fireflies swirl in the air like a disco mirror ball, water lilies on the dark water glow like neon pads in green and violet, the Spanish moss is lit like a laser curtain in pink and green, hard colored stage light beams in green, violet and gold cut through thick fog from above, wet planks reflect the colors. The rocking chair is gone, the jetty is empty. Nobody in the scene. Practical TV studio swamp set built by hand, real materials, 35mm film grain, stage fog and colored theater lights, not CGI, not cartoon. No text, no letters, no logos anywhere. 16:9 widescreen.
```

## 7. Nachbesserung
```
Keep everything identical, only <eine einzige Änderung>.
```

## 8. Abnahme
- [ ] Niemand im Bild, auch keine Silhouetten
- [ ] Alle Teile aus Abschnitt 2 vorhanden und an ihrem Platz
- [ ] Kein Text, keine Zahlen, kein Logo (auch nicht auf Kleinteilen oder Bildschirmen)
- [ ] Licht und Palette wie in Abschnitt 3
- [ ] Platz für die Figur frei und groß genug
- [ ] Wirkt handgebaut und echt, nicht CGI
- [ ] Bei Variante: Anordnung deckungsgleich mit dem Basis-Set

## 9. Varianten dieses Sets
| id | Stimmung | Datei |
|---|---|---|
| SET_steg_disco | Variante von SET_steg_nacht | `SET_steg_disco.png` |

## 10. Versionen
| Version | Datei | Stand | Urteil |
|---|---|---|---|
| aktuell | `SET_steg_disco.png` | abgenommen | |

## 11. Notizen
Gleiche Anordnung wie 3.4, nur das Licht ändert sich.
