---
typ: prop
id: PROP_{{kurzname}}            # klein, ohne Leerzeichen, z. B. PROP_wetterkarte
name: {{Anzeigename}}
datei: Referenzbilder/PROP_{{kurzname}}.png
format: "16:9"                   # 16:9 | 9:16 | 3:4 | 1:1
hintergrund: hellgrau            # hellgrau | dunkelgrau (bei leuchtenden Requisiten)
engine: gemini                   # gemini | qwen | flux2 | h3image
status: offen                    # offen | generiert | nachbessern | abgenommen | ersetzt
version: 1
verwendet_in: []                 # Clips/Szenen, z. B. [S05, S06]
inputs: []                       # leer oder Liste {datei, rolle}, siehe Abschnitt Input
---

# {{id}} – {{name}}

> **Regel:** Ein Requisit, ein Dokument, ein Bild. Der Prompt unten ist vollständig und wird 1:1 kopiert. Vor dem Speichern müssen alle Platzhalter in doppelten geschweiften Klammern ersetzt sein.

## 1. Zweck
{{Ein Satz: Was ist das Requisit und wo taucht es im Video auf?}}

## 2. Merkmale (müssen im Bild stimmen)
| Merkmal | Festlegung |
|---|---|
| Objekt | {{Was genau, Anzahl, Pose}} |
| Material / Oberfläche | {{z. B. rotes Filz, Messing, Holz, Latex}} |
| Farben | {{Hauptfarben}} |
| Maßstab | {{z. B. daumengroß, unterarmlang, lebensgroß; bei Puppen-Welt: „tiny scale, macro photo of a handmade miniature prop“}} |
| Besonderheit | {{Kratzer, Beule, Leuchten, Zustand}} |
| Verboten | kein Text, keine Buchstaben, keine Logos, keine Etiketten, keine zweiten Objekte |

## 3. Input (nur wenn nötig)
| Nr | Datei | Rolle |
|---|---|---|
| 1 | {{datei}} | {{z. B. „Vorlage fürs Objekt, nur Form übernehmen“}} |

Ohne Input: „keiner“. Rolle immer benennen, sonst übernimmt das Modell auch Personen oder Hintergrund der Vorlage.

## 4. Prompt (vollständig, kopierfertig)

```
{{Objekt in einem Satz mit allen Merkmalen aus Abschnitt 2.}} Single object, centered, the complete object fully in frame with a margin on all sides, straight frontal view, nothing else in the image. Product-style reference photo, plain seamless {{hellgrau|dunkelgrau}} studio background, soft even studio light from the front, no shadows on the background, sharp focus, real materials, not CGI, not cartoon. Flat, neutral, ungraded image: soft even light, low contrast, open shadows with visible detail, no blown-out highlights, natural colours that are not oversaturated, neutral white balance, soft contact shadows where things touch. No colour grading, no vignette, no film grain, no lens flare. No text, no letters, no labels, no logos. {{Format}}.
```

Aufbau, falls du den Prompt anpasst: Objekt und Material → Stellung im Bild (zentriert, komplett, mit Rand) → Foto-Stil → Hintergrund und Licht → Verbote → Format. Mit Input-Bild vorne anfügen: „Use the object from Image 1 as shape reference, but …“.

## 5. Nachbesserung (im selben Chat, statt neu zu würfeln)
```
Keep everything identical, only {{eine einzige Änderung}}.
```

## 6. Abnahme
- [ ] Objekt vollständig im Bild, mit Rand, nichts abgeschnitten
- [ ] Material und Farbe wie in Abschnitt 2
- [ ] Kein Text, kein Logo, kein Etikett, keine Zusatzobjekte, keine Person
- [ ] Hintergrund glatt und einfarbig, keine harten Schatten
- [ ] Bild ist flach: Schatten offen, Lichter nicht ausgefressen, keine Farbstimmung (die kommt in DaVinci Resolve)
- [ ] Wirkt als echtes, handgemachtes Objekt (nicht glatt, nicht CGI)
- [ ] Leuchtende Teile sichtbar (nur bei dunklem Hintergrund)

## 7. Versionen
| Version | Datei | Änderung | Urteil |
|---|---|---|---|
| 1 | `PROP_{{kurzname}}_v1.png` | erster Wurf | {{ok / nachbessern}} |

Beste Version am Ende ohne Zusatz speichern: `PROP_{{kurzname}}.png`. Ältere Fassungen nach `_alt/`.

## 8. Notizen
{{Besonderheiten, Probleme, Lehren, z. B. „Frosch wirkte wie glatter Filzfrosch, Hautstruktur im Prompt betonen“.}}
