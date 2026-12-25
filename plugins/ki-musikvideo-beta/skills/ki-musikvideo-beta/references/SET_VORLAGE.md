---
typ: set
id: SET_{{kurzname}}             # klein, ohne Leerzeichen, z. B. SET_kueche
name: {{Anzeigename}}
datei: Referenzbilder/SET_{{kurzname}}.png
format: "16:9"
engine: gemini                   # gemini | qwen | flux2 | h3image
basis_set: null                  # bei Licht-/Stimmungsvariante: id des Basis-Sets, sonst null
status: offen                    # offen | generiert | nachbessern | abgenommen | ersetzt
version: 1
verwendet_in: []                 # Clips/Szenen
inputs: []                       # leer oder Liste {datei, rolle}
---

# {{id}} – {{name}}

> **Regel:** Ein Schauplatz, ein Dokument, ein Bild. **Immer leer, ohne Figur**, sonst schiebt das Videomodell die Figuren aus dem Set-Bild mit ins Bild. Vor dem Speichern müssen alle Platzhalter in doppelten geschweiften Klammern ersetzt sein.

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
| Atmosphäre | {{nur was wirklich im Raum ist, z. B. Dampf über dem Topf; Nebel und Lichtstrahlen kommen in der Post}} |
| Für die Post | {{Farbstimmung und Effekte, die erst in DaVinci Resolve entstehen, siehe Postproduktion/POST-LISTE.md}} |
| Palette | {{3–5 Hauptfarben}} |

## 4. Kamera und Raumplan
Layoutbild: `Set-Layout/layoutbilder/LAYOUT_SET_{{kurzname}}.png` aus `set_layout.py`. Es entsteht **vor** diesem Dokument und wird als Image 1 hochgeladen. Bei Räumen mit mehreren Kameras zuerst die Totale erzeugen und abnehmen, dann die Ausschnitte mit der Totale als weiterem Input.

Standpunkt: {{z. B. Totale frontal, leicht erhöht}}. Gleicher Standpunkt wie in der Basis-Version, wenn dies eine Variante ist, damit die Anordnung übereinstimmt.

## 5. Input
| Nr | Datei | Rolle |
|---|---|---|
| 1 | {{datei}} | {{z. B. „Basis-Set, Anordnung exakt übernehmen, nur Licht ändern“}} |

Ohne Input: „keiner“. **Ortsreferenzen ohne Personen** verwenden, sonst werden Personen und Gegenstände mit übernommen.

## 6. Prompt (vollständig, kopierfertig)

```
Reference roles: Image 1 is {{Rolle}}. An empty {{Art des Sets, Epoche}}: {{Hintergrund}}, {{Möbel und Hauptobjekte mit Position}}, {{Kleinteile}}, {{Boden}}. {{Hauptlicht}}, {{Fülllicht}}, {{Atmosphäre}}. {{Kameraposition und Ausschnitt}}, nobody in the scene, the area for the character is left free. Practical set built by hand, real materials, slightly shabby and lived-in, not CGI, not cartoon. Flat, neutral, ungraded image: soft even light, low contrast, open shadows with visible detail, no blown-out highlights, natural colours that are not oversaturated, neutral white balance, soft contact shadows where things touch. No colour grading, no vignette, no film grain, no lens flare. No text, no letters, no numbers, no logos anywhere. 16:9 widescreen.
```

Für eine Variante eines fertigen Sets den Prompt aus `references/bildprompt-dokumente.md`, Abschnitt „Set-Variante“ nehmen.

## 7. Nachbesserung
```
Keep everything identical, only {{eine einzige Änderung}}.
```

## 8. Abnahme
- [ ] Bild ist flach: Schatten offen, Lichter nicht ausgefressen, keine Farbstimmung (die kommt in DaVinci Resolve)
- [ ] Anzahl und Plätze der Dinge wie im Layoutbild (durchzählen)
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
