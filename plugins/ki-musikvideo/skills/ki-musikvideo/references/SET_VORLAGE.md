---
typ: set
id: SET_{{kurzname}}             # klein, ohne Leerzeichen, z. B. SET_kueche
name: {{Anzeigename}}
datei: Referenzbilder/SET_{{kurzname}}.png
format: "16:9"
engine: gemini                   # gemini | qwen | flux2 | h3image
basis_set: null                  # bei Licht-/Stimmungsvariante: id des Basis-Sets, sonst null
status: offen                    # offen | generiert | abgenommen | ersetzt
version: 1
verwendet_in: []                 # Clips/Szenen
inputs: []                       # leer oder Liste {datei, rolle}
---

# {{id}} – {{name}}

> **Regel:** Ein Schauplatz, ein Dokument, ein Bild. **Immer leer, ohne Figur**, sonst schiebt das Videomodell die Figuren aus dem Set-Bild mit ins Bild. Vor dem Speichern müssen alle `{{…}}` ersetzt sein.

## 1. Zweck
{{Ein Satz: Welche Sendung / Szene spielt hier, welche Stimmung?}}

## 2. Inventar (bleibt in jedem Startbild gleich)
| Bereich | Festlegung |
|---|---|
| Hintergrund / Wand | {{Material, Farbe, Muster}} |
| Möbel / Hauptobjekte | {{z. B. grüner Ohrensessel Mitte, Kamin dahinter}} |
| Kleinteile | {{Lampe, Krug, Teppich, … mit Platz im Bild}} |
| Boden | {{Material}} |
| Platz für die Figur | {{wo steht oder sitzt sie später, damit der Bereich frei bleibt}} |
| Verboten | kein Text, keine Zahlen, keine Logos, keine Personen, keine Tiere (außer gewünscht) |

## 3. Licht und Farbe
| | Festlegung |
|---|---|
| Hauptlicht | {{Quelle, Richtung, Farbtemperatur}} |
| Fülllicht | {{weich, Farbe}} |
| Atmosphäre | {{Nebel, Staub, Dampf, Körnung}} |
| Palette | {{3–5 Hauptfarben}} |

## 4. Kamera
Standpunkt: {{z. B. Totale frontal, leicht erhöht}}. Gleicher Standpunkt wie in der Basis-Version, wenn dies eine Variante ist, damit die Anordnung übereinstimmt.

## 5. Input
| Nr | Datei | Rolle |
|---|---|---|
| 1 | {{datei}} | {{z. B. „Basis-Set, Anordnung exakt übernehmen, nur Licht ändern“}} |

Ohne Input: „keiner“. **Ortsreferenzen ohne Personen** verwenden, sonst werden Personen und Gegenstände mit übernommen.

## 6. Prompt (vollständig, kopierfertig)

```
An empty {{Art des Sets, Epoche}}: {{Hintergrund}}, {{Möbel und Hauptobjekte mit Position}}, {{Kleinteile}}, {{Boden}}. {{Hauptlicht}}, {{Fülllicht}}, {{Atmosphäre}}. {{Kameraposition und Ausschnitt}}, nobody in the scene, the area for the character is left free. Practical set built by hand, real materials, slightly shabby and lived-in, 35mm film grain, practical lighting, not CGI, not cartoon. No text, no letters, no numbers, no logos anywhere. 16:9 widescreen.
```

**Variante mit Basis-Set** (Licht oder Stimmung ändern, Anordnung bleibt):
```
Exactly the same set as in Image 1, same furniture, same props, same camera position, same layout, but now {{neue Lichtstimmung, was leuchtet, welche Farben, was entfernt wird}}. Nobody in the scene. {{Stilsatz wie oben}} No text, no letters, no logos anywhere. 16:9 widescreen.
```

## 7. Nachbesserung
```
Keep everything identical, only {{eine einzige Änderung}}.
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
| id | Stimmung | Datei | Status |
|---|---|---|---|
| {{id}} | Basis | `SET_{{kurzname}}.png` | {{Status}} |

## 10. Versionen
| Version | Datei | Änderung | Urteil |
|---|---|---|---|
| 1 | `SET_{{kurzname}}_v1.png` | erster Wurf | {{ok / nachbessern}} |

Beste Version am Ende ohne Zusatz speichern, ältere nach `_alt/`.

## 11. Notizen
{{Probleme und Lehren.}}
