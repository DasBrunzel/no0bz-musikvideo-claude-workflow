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
  - {datei: "Referenzbilder/SET_steg_nacht.png", rolle: "Basis-Set: Anordnung exakt übernehmen, nur den Schaukelstuhl entfernen und Glühwürmchen ergänzen"}
---

# SET_steg_disco – Set: Steg als Club („Disco Bayou“)

> **Regel:** Ein Schauplatz, ein Dokument, ein Bild. **Immer leer, ohne Figur**.

Dieses Set ist eine **Variante** von `SET_steg_nacht`: gleiche Anordnung, gleiche Kamera, nur der Schaukelstuhl ist weg und Glühwürmchen kommen dazu.

## 1. Zweck
Derselbe Steg als Club „Disco Bayou“ bei jedem Drop (S08–S11, S21–S38).

## 2. Inventar (bleibt in jedem Startbild gleich)
| Bereich | Festlegung |
|---|---|
| Hintergrund / Wand | wie Basis-Set (Nachthimmel, Mond, Zypressen) |
| Möbel / Hauptobjekte | gleicher Steg, gleiche Hütte, gleiche Bäume, **ohne** Schaukelstuhl |
| Kleinteile | hunderte kleine gelbe Glühwürmchen, Seerosen auf dem Wasser |
| Boden | nasse Planken |
| Platz für die Figur | Stegmitte |
| Verboten | kein Text, keine Zahlen, keine Logos, keine Personen |

## 3. Licht und Farbe
| | Festlegung |
|---|---|
| Hauptlicht | weiches Licht wie im Basis-Set |
| Fülllicht | weich, neutral |
| Atmosphäre | Glühwürmchen |
| Für die Post | farbige Lichtstrahlen in Grün, Violett und Gold, Nebel, Leuchten von Moos und Seerosen |
| Palette | wie Basis-Set |

## 4. Kamera
Exakt dieselbe Kameraposition wie SET_steg_nacht.

## 5. Input
| Nr | Datei | Rolle |
|---|---|---|
| 1 | `Referenzbilder/SET_steg_nacht.png` | Basis-Set: Anordnung exakt übernehmen, nur den Schaukelstuhl entfernen und Glühwürmchen ergänzen |

## 6. Prompt (vollständig, kopierfertig)

```
Reference roles: Image 1 is the base set (keep its layout exactly). Exactly the same swamp set as in Image 1, same jetty, same shack, same trees, same camera position, same light, but now hundreds of small yellow fireflies hang in the air, water lilies lie on the dark water and the planks are wet. The rocking chair is gone, the jetty is empty. Nobody in the scene. Practical TV studio swamp set built by hand, real materials, not CGI, not cartoon. Flat, neutral, ungraded image: soft even light, low contrast, open shadows with visible detail, no blown-out highlights, natural colours that are not oversaturated, neutral white balance, soft contact shadows where things touch. No colour grading, no vignette, no film grain, no lens flare. No text, no letters, no logos anywhere. 16:9 widescreen.
```

## 7. Nachbesserung
```
Keep everything identical, only <eine einzige Änderung>.
```

## 8. Abnahme
- [ ] Bild ist flach: Schatten offen, Lichter nicht ausgefressen, keine Farbstimmung (die kommt in DaVinci Resolve)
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
Früher war die ganze Club-Beleuchtung Teil dieses Bilds. Farbiges Licht und Nebel lassen sich in Resolve besser steuern und bleiben über alle Clips gleich.
Prompt am 25.12.2026 an die Regel „flaches Bild“ angepasst. Das Bild im Projekt entstand noch mit der älteren Fassung.
