---
typ: "prop"
id: "PROP_wetterkarte"
name: "Wetterkarte"
datei: "Referenzbilder/PROP_wetterkarte.png"
format: "16:9"
engine: "gemini"
status: "abgenommen"
version: 1
verwendet_in: ["S05", "S06", "S07"]
hintergrund: "hellgrau"
inputs:
  - {datei: "Konzepte/Konzept-4_Kanal-127/testshots/shot1.jpg", rolle: "Testshot der Wetterkarte: Karte übernehmen, ohne Schrift"}
---

# PROP_wetterkarte – Requisite: Wetterkarte

> **Regel:** Ein Requisit, ein Dokument, ein Bild.

## 1. Zweck
Handgemalte Sumpfkarte im Wetterstudio (S05–S07).

## 2. Merkmale (müssen im Bild stimmen)
| Merkmal | Festlegung |
|---|---|
| Objekt | Kartentafel auf einer Holzstaffelei, frontal |
| Material / Oberfläche | gemalte Karte, Filzwolken-Magnete, Filzblitz, Filzpfeil |
| Farben | grünes Land, blaue Flüsse und Seen, graue Wolken, gelber Blitz, großer lila Pfeil |
| Maßstab | Tafelgröße wie im 1970er-Wetterstudio |
| Besonderheit | gemalte Zypressen, **keine Schrift, keine Überschrift, kein Text auf dem Pfeil** |
| Verboten | kein Text, keine Buchstaben, keine Logos, keine Etiketten, keine zweiten Objekte |

## 3. Input
| Nr | Datei | Rolle |
|---|---|---|
| 1 | `Konzepte/Konzept-4_Kanal-127/testshots/shot1.jpg` | Testshot der Wetterkarte: Karte übernehmen, ohne Schrift |

## 4. Prompt (vollständig, kopierfertig)

```
Reference roles: Image 1 is a test shot of the weather map. Use the hand-painted swamp map from the reference image, but without any lettering: no title, no words on the arrow. Show only the map board on its wooden easel, straight frontal view: green land, blue winding rivers and lakes, painted cypress trees, grey felt cloud magnets, a yellow felt lightning bolt and a big purple felt arrow. Nobody in the image. Product-style reference photo, plain seamless light-grey studio background, soft even studio light, sharp focus, real materials, not CGI, not cartoon. Flat, neutral, ungraded image: soft even light, low contrast, open shadows with visible detail, no blown-out highlights, natural colours that are not oversaturated, neutral white balance, soft contact shadows where things touch. No colour grading, no vignette, no film grain, no lens flare. No text, no letters, no labels, no logos. 16:9.
```

## 5. Nachbesserung
```
Keep everything identical, only <eine einzige Änderung>.
```

## 6. Abnahme
- [ ] Bild ist flach: Schatten offen, Lichter nicht ausgefressen, keine Farbstimmung (die kommt in DaVinci Resolve)
- [ ] Objekt vollständig im Bild, mit Rand
- [ ] Material und Farbe wie in Abschnitt 2
- [ ] Kein Text, kein Logo, kein Etikett, keine Zusatzobjekte, keine Person
- [ ] Hintergrund glatt und einfarbig, keine harten Schatten
- [ ] Wirkt als echtes, handgemachtes Objekt (nicht glatt, nicht CGI)
- [ ] Leuchtende Teile sichtbar (nur bei dunklem Hintergrund)

## 7. Versionen
| Version | Datei | Stand | Urteil |
|---|---|---|---|
| aktuell | `PROP_wetterkarte.png` | abgenommen | |
| früher | `PROP_wetterkarte_alt.png` | ältere Fassung | ersetzt |

## 8. Notizen
Die Karte aus dem Testshot, aber ohne Überschrift und ohne „BASS FRONT“.

Prompt am 25.12.2026 an die Regel „flaches Bild“ angepasst. Das Bild im Projekt entstand noch mit der älteren Fassung.
