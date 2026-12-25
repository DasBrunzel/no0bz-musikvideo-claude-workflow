---
typ: "startbild"
id: "S08_Start"
clip: "S08"
titel: "Disco Bayou – Licht-Explosion"
datei: "Referenzbilder/S08_start.png"
format: "16:9"
engine: "gemini"
song_zeit: "Takt 22–23 (39.84–43.61 s)"
dauer_s: 10
lipsync: "nein"
stimme_ab_s: null
maul: "zu"
figur_im_bild: "ja"
einstellung: "Totale"
status: "abgenommen"
version: 2
inputs:
  - {datei: "Charaktere/BANJOE_ganzkoerper.png", rolle: "Ganzkörper von vorn: Proportionen und Kostüm"}
  - {datei: "Charaktere/BANJOE_mit_banjo.png", rolle: "Haltung mit Banjo, Größe des Banjos zum Körper"}
  - {datei: "Charaktere/BANJO.png", rolle: "Banjo allein, Details"}
  - {datei: "Referenzbilder/SET_steg_disco.png", rolle: "Set: Anordnung, Möbel, Farben und Licht unverändert"}
  - {datei: "Referenzbilder/PROP_gluehwuermchen.png", rolle: "Requisit: Form, Material und Farbe unverändert"}
---

# S08_Start – Disco Bayou – Licht-Explosion

> **Regel:** Das Startbild ist der **erste Frame** des Clips (im Videomodell „Picture 1“). Es zeigt genau die Ausgangslage: Ausschnitt, Pose, Licht und Maulstellung bei Sekunde 0.

## 1. Shot-Brief
| | |
|---|---|
| Handlung im Clip | Licht-Explosion: Untersicht, Glühwürmchen-Wirbel, Banjoe spielt hart |
| Kamera | Untersicht, Shake auf der Kick |
| Bewegung später | Untersicht, Shake auf der Kick (gehört nicht in den Bildprompt) |
| Besonderheiten | keine |
| Für die Post | farbige Lichtstrahlen in Magenta, Grün und Violett, Nebel, Leuchten von Moos und Seerosen |

## 2. Welche Bilder sind im Bild?
- Figur: ja (BANJOE_ganzkoerper.png, BANJOE_mit_banjo.png, BANJO.png)
- Set: SET_steg_disco.png
- Requisiten: PROP_gluehwuermchen.png
- Verboten im Bild: Text, Logos, Untertitel, fremde Figuren, Zusatzobjekte

## 3. Input (Upload-Reihenfolge)
| Nr | Datei | Rolle im Prompt |
|---|---|---|
| 1 | `Charaktere/BANJOE_ganzkoerper.png` | Image 1 = Ganzkörper von vorn: Proportionen und Kostüm |
| 2 | `Charaktere/BANJOE_mit_banjo.png` | Image 2 = Haltung mit Banjo, Größe des Banjos zum Körper |
| 3 | `Charaktere/BANJO.png` | Image 3 = Banjo allein, Details |
| 4 | `Referenzbilder/SET_steg_disco.png` | Image 4 = Set: Anordnung, Möbel, Farben und Licht unverändert |
| 5 | `Referenzbilder/PROP_gluehwuermchen.png` | Image 5 = Requisit: Form, Material und Farbe unverändert |

## 4. Maulstellung
**Im Startbild: zu. Neu gerendert, weil das alte Startbild ein offenes Maul hatte: Das Videomodell klappert sonst das Maul ohne Stimme.**

## 5. Prompt (vollständig, kopierfertig)

```
Reference roles: Image 1 is the full-body view of the puppet; Image 2 is the puppet playing the banjo; Image 3 is the banjo alone; Image 4 is the empty set (keep it unchanged); Image 5 is the prop (keep it unchanged).
Use the felt puppet from the reference images, 100% identical: warm yellow-orange fuzzy felt skin (not ochre, not brown), big white ping-pong-ball eyes with black pupils, thick dark felt eyebrows, a small round felt nose, a short shaggy salt-and-pepper beard and moustache, grey hair at the sides, a battered frayed black top hat with a torn brown leather band, olive-green work shirt with rolled-up sleeves, faded blue denim bib overalls with brass buckles and frayed burlap patches on both knees, rolled cuffs, scuffed brown leather work boots.
The banjo is exactly the banjo from the reference: an old worn five-string resonator banjo, dark brown wooden resonator back, stained yellowed parchment-like head, dull worn nickel hooks and armrest, plain nickel tailpiece without any logo, dark neck with small pearl dots, dark scalloped headstock.
Keep the set exactly as in the set reference image: same jetty, same colors, same props, same light.
Worm's-eye view: the camera sits just above the wooden planks of the swamp jetty, a few steps in front of the puppet, and looks steeply up at him. The puppet towers over the frame like a rock star on a stage: legs wide apart, scuffed boots big in the foreground on the planks, the banjo held high across his chest in playing position, the right felt hand strumming hard, the left hand on the neck. His chin is raised proudly, the eyebrows are lifted high in pure joy and the ping-pong eyes look wide and bright. His mouth is firmly closed: the felt lips are pressed together in a broad closed-mouth grin, no teeth, no tongue, no red inside of the mouth visible. The top hat sits firmly on his head. Behind and above him hundreds of small fireflies hang in the air against the night sky and the big full moon, water lilies lie at the edges of the jetty. A slight motion blur on the strumming hand and the fireflies, as if the frame was caught on a kick drum.
This is the very first frame of a video clip. One single photograph: the light of the set falls on the puppet and the puppet casts soft contact shadows on the planks. Real puppet on a practical studio swamp set, real materials, not CGI, not cartoon. Flat, neutral, ungraded image: soft even light, low contrast, open shadows with visible detail, no blown-out highlights, natural colours that are not oversaturated, neutral white balance, soft contact shadows where things touch. No colour grading, no vignette, no film grain, no lens flare. No text, no letters, no logos anywhere. 16:9 widescreen.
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
| aktuell | `S08_start.png` | abgenommen | |
| früher | `S08_start_v1.png` | älteres Bild, siehe `_alt/` | ersetzt |

## 9. Übergabe an das Videomodell
Startbild = **Picture 1**, danach Figur-Bilder, Banjo, Maul-Bild nur bei Lipsync, Set, Requisiten. Bewegung und Zeitstempel der Stimme stehen im Szenenbrief (`Drehbuch/szenen/S08.md`).

## 10. Notizen
Nach der Sichtung vom 21./26.11.2026 neu aufgebaut (Variante A, vollständig neu), altes Bild in `Referenzbilder/_alt/`.

Prompt am 25.12.2026 an die Regel „flaches Bild“ angepasst. Das Bild im Projekt entstand noch mit der älteren Fassung.
