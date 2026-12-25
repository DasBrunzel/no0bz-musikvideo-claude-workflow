---
typ: "startbild"
id: "S03_Start"
clip: "S03"
titel: "Das Wort zum Sumpf – Close-up (Lipsync)"
datei: "Referenzbilder/S03_start.png"
format: "16:9"
engine: "gemini"
song_zeit: "Takt 7–8 (11.49–15.27 s)"
dauer_s: 10
lipsync: "ja"
stimme_ab_s: 1.4
maul: "zu"
figur_im_bild: "ja"
einstellung: "Nah"
status: "abgenommen"
version: 1
inputs:
  - {datei: "Charaktere/BANJOE_portrait.png", rolle: "Identität von Gesicht, Kopf und Kostüm (Maul zu)"}
  - {datei: "Charaktere/BANJOE_mund.png", rolle: "Maul weit offen, nur Referenz für das Klappmaul"}
  - {datei: "Referenzbilder/SET_wort.png", rolle: "Set: Anordnung, Möbel, Farben und Licht unverändert"}
---

# S03_Start – Das Wort zum Sumpf – Close-up (Lipsync)

> **Regel:** Das Startbild ist der **erste Frame** des Clips (im Videomodell „Picture 1“). Es zeigt genau die Ausgangslage: Ausschnitt, Pose, Licht und Maulstellung bei Sekunde 0.

## 1. Shot-Brief
| | |
|---|---|
| Handlung im Clip | Close-up: „I'm da' Lonely Banjo Man…“ (Clipsekunde 1,4) |
| Kamera | statisch |
| Bewegung später | statisch (gehört nicht in den Bildprompt) |
| Besonderheiten | Maul **zu**: Die Stimme setzt erst bei Clipsekunde 1,4 ein. |

## 2. Welche Bilder sind im Bild?
- Figur: ja (BANJOE_portrait.png, BANJOE_mund.png)
- Set: SET_wort.png
- Requisiten: keine
- Verboten im Bild: Text, Logos, Untertitel, fremde Figuren, Zusatzobjekte

## 3. Input (Upload-Reihenfolge)
| Nr | Datei | Rolle im Prompt |
|---|---|---|
| 1 | `Charaktere/BANJOE_portrait.png` | Image 1 = Identität von Gesicht, Kopf und Kostüm (Maul zu) |
| 2 | `Charaktere/BANJOE_mund.png` | Image 2 = Maul weit offen, nur Referenz für das Klappmaul |
| 3 | `Referenzbilder/SET_wort.png` | Image 3 = Set: Anordnung, Möbel, Farben und Licht unverändert |

## 4. Maulstellung
**Im Startbild: zu. Lipsync: Die Stimme setzt erst bei Clipsekunde 1,4 ein.**

## 5. Prompt (vollständig, kopierfertig)

```
Reference roles: Image 1 is the portrait of the puppet (identity of face, head and costume); Image 2 is the puppet with the mouth wide open (reference for the hinged mouth only); Image 3 is the empty set (keep it unchanged).
Use the felt puppet from the reference images, 100% identical: warm yellow-orange fuzzy felt skin (not ochre, not brown), big white ping-pong-ball eyes with black pupils, thick dark felt eyebrows, a small round felt nose, a short shaggy salt-and-pepper beard and moustache, grey hair at the sides, a battered frayed black top hat with a torn brown leather band, olive-green work shirt with rolled-up sleeves, faded blue denim bib overalls with brass buckles and frayed burlap patches on both knees, rolled cuffs, scuffed brown leather work boots.
The banjo is exactly the banjo from the reference: an old worn five-string resonator banjo, dark brown wooden resonator back, stained yellowed parchment-like head, dull worn nickel hooks and armrest, plain nickel tailpiece without any logo, dark neck with small pearl dots, dark scalloped headstock.
Keep the set exactly as in the set reference image: same furniture, same colors, same props, same light.
Frontal close-up from the chest up. The puppet sits in the green wingback armchair and looks straight into the camera with a slightly melancholic expression, mouth fully closed, ready to speak. The top of the banjo neck is just visible at the bottom edge of the frame. Soft light of the room, the fireplace softly blurred behind him. Face sharp and evenly lit, the whole face and the complete hat in frame.
This is the very first frame of a video clip. Real puppet on a practical 1970s TV studio set, real materials, not CGI, not cartoon. Flat, neutral, ungraded image: soft even light, low contrast, open shadows with visible detail, no blown-out highlights, natural colours that are not oversaturated, neutral white balance, soft contact shadows where things touch. No colour grading, no vignette, no film grain, no lens flare. No text, no letters, no logos, no captions anywhere in the image. 16:9 widescreen.
```

## 6. Nachbesserung
Figur driftet:
```
Keep the scene, only make the character identical to Image 1: same skin color, same nose, same beard, same costume.
```
Maul falsch:
```
Keep everything identical, only close the mouth completely.
```
Allgemein:
```
Keep everything identical, only <eine einzige Änderung>.
```

## 7. Abnahme
- [ ] Bild ist flach: Schatten offen, Lichter nicht ausgefressen, keine Farbstimmung (die kommt in DaVinci Resolve)
- [ ] Identität: Haut, Augen, Nase, Bart, Hut, Kostüm wie Referenz
- [ ] Maul wie festgelegt (zu)
- [ ] Ausschnitt und Pose passen zur Handlung
- [ ] Set deckungsgleich mit dem Set-Bild
- [ ] Requisiten vorhanden, richtig groß, richtig gehalten
- [ ] Kein Text, kein Logo, keine Zusatzfiguren
- [ ] Hände, Finger, Banjo anatomisch und mechanisch plausibel
- [ ] Licht so, dass Gesicht (bei Lipsync das Maul) klar zu sehen ist

## 8. Versionen
| Version | Datei | Stand | Urteil |
|---|---|---|---|
| aktuell | `S03_start.png` | abgenommen | |

## 9. Übergabe an das Videomodell
Startbild = **Picture 1**, danach Figur-Bilder, Banjo, Maul-Bild nur bei Lipsync, Set, Requisiten. Bewegung und Zeitstempel der Stimme stehen im Szenenbrief (`Drehbuch/szenen/S03.md`).

## 10. Notizen
Keine besonderen Vorkommnisse.

Prompt am 25.12.2026 an die Regel „flaches Bild“ angepasst. Das Bild im Projekt entstand noch mit der älteren Fassung.
