---
typ: figur
id: {{FIGURNAME}}_{{ansicht}}      # z. B. LISA_portrait
figur: {{FIGURNAME}}
name: {{Anzeigename der Ansicht}}
datei: Charaktere/{{FIGURNAME}}_{{ansicht}}.png
format: "3:4"                      # 3:4 Porträt | 9:16 Ganzkörper | 16:9 Makro
ansicht: {{portrait | ganzkoerper | ruecken | profil | mit_requisit | makro}}
maul: zu                           # zu | offen (nur die Referenz fürs Klappmaul ist offen)
reihenfolge_im_video: null         # Platz in der Bildreihenfolge des Videomodells, null = nur bei Bedarf
engine: gemini                     # gemini | qwen | flux2 | h3image
status: offen                      # offen | generiert | nachbessern | abgenommen | ersetzt
version: 1
inputs: []                         # Charakterbögen und bereits fertige Ansichten, mit Rolle
---

# {{id}} – {{name}}

> **Regel:** Eine Ansicht, ein Dokument, ein Bild. Die Figur muss in allen Ansichten **100 % identisch** aussehen. Vor dem Speichern müssen alle Platzhalter in doppelten geschweiften Klammern ersetzt sein.

## 1. Zweck
{{Ein Satz: wofür wird diese Ansicht gebraucht, welche Szenen?}}

## 2. Merkmale (Identität, in jeder Ansicht gleich)
| Merkmal | Festlegung |
|---|---|
| Material / Haut | {{z. B. warmes gelb-oranges Filzfell, nicht ocker, nicht braun}} |
| Gesicht | {{Augen, Brauen, Nase, Bart}} |
| Kopfbedeckung / Haar | {{…}} |
| Kleidung | {{…}} |
| Schuhe / Hände | {{…}} |
| Ansicht und Pose | {{Blickrichtung, Haltung, Arme, Hände}} |
| Maul | {{zu / weit offen mit roter Innenseite und Zunge}} |
| Verboten | kein Text, keine Logos, keine anderen Figuren, kein Requisit außer genannt |

## 3. Input
| Nr | Datei | Rolle |
|---|---|---|
| 1 | {{Charakterbogen 1}} | Identität der Figur |
| 2 | {{fertige Ansicht}} | {{z. B. „Rahmen, Licht und Hintergrund exakt übernehmen, nur das Maul ändern“}} |

Fertige Ansichten immer **zuletzt** hochladen. Ohne Input: „keiner“, dann entfällt im Prompt die Zeile „Reference roles“.

## 4. Prompt (vollständig, kopierfertig)

```
Reference roles: Image 1 is {{…}}; Image 2 is {{…}}. Use the {{Figur}} from the reference images, 100% identical: {{vollständige Beschreibung ausgeschrieben}}. {{Ansicht, Pose, Blick, Maul}}. {{Format}}. Product-style reference photo of a real handcrafted {{Figur}}, plain seamless light-grey studio background, soft even studio light from the front, no shadows on the background, sharp focus, real materials. Flat, neutral, ungraded image: soft even light, low contrast, open shadows with visible detail, no blown-out highlights, natural colours that are not oversaturated, neutral white balance, soft contact shadows where things touch. No colour grading, no vignette, no film grain, no lens flare. No text, no letters, no labels, no other objects. Not CGI, not cartoon.
```

## 5. Nachbesserung
```
Keep everything identical, only {{eine einzige Änderung}}.
```

## 6. Abnahme
- [ ] Gesicht, Farbe, Material wie auf den Charakterbögen
- [ ] Kleidung und Kopfbedeckung vollständig, nichts abgeschnitten
- [ ] Ansicht und Format wie im Kopfblock
- [ ] Maul wie im Kopfblock (nur die Maul-Referenz ist offen)
- [ ] Hintergrund glatt, hellgrau, kein Boden-Schatten
- [ ] Kein Text, kein Logo, keine Zusatzobjekte
- [ ] Bild ist flach: Schatten offen, Lichter nicht ausgefressen, keine Farbstimmung (die kommt in DaVinci Resolve)
- [ ] Identisch zu den schon abgenommenen Ansichten

## 7. Versionen
| Version | Datei | Änderung | Urteil |
|---|---|---|---|
| 1 | `{{id}}_v1.png` | erster Wurf | {{ok / nachbessern}} |

## 8. Notizen
{{Probleme und Lehren.}}
