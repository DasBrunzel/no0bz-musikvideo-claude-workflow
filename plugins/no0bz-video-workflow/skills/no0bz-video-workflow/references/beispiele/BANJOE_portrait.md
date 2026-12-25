---
typ: "figur"
id: "BANJOE_portrait"
figur: "BANJOE"
name: "Porträt, Maul zu"
datei: "Charaktere/BANJOE_portrait.png"
format: "3:4"
ansicht: "portrait"
maul: "zu"
reihenfolge_im_video: 2
engine: "gemini"
status: "abgenommen"
version: 1
inputs:
  - {datei: "Main Character Image Reference/Sheet 1.jpg", rolle: "Charakterbogen 1: Identität der Figur"}
  - {datei: "Main Character Image Reference/Sheet 2.jpg", rolle: "Charakterbogen 2: Identität der Figur"}
  - {datei: "Main Character Image Reference/Sheet 3 mit Banjo.png", rolle: "Charakterbogen 3 mit Banjo"}
---

# BANJOE_portrait – Porträt, Maul zu

> **Regel:** Eine Ansicht, ein Dokument, ein Bild. Die Figur muss in allen Ansichten **100 % identisch** aussehen.
>
> Format 3:4.

## 1. Zweck
Gesichtsreferenz für fast jeden Clip. Position im Video: Platz 2 in der Bildreihenfolge des Videomodells.

## 2. Merkmale (Identität, in jeder Ansicht gleich)
| Merkmal | Festlegung |
|---|---|
| Material / Haut | warmes gelb-oranges Filzfell (nicht ocker, nicht braun) |
| Gesicht | große weiße Ping-Pong-Augen mit schwarzen Pupillen, dicke dunkle Filz-Brauen, kleine runde Filznase, kurzer zotteliger Salz-und-Pfeffer-Bart mit Schnurrbart |
| Kopfbedeckung / Haar | zerschlissener schwarzer Zylinder mit gerissenem braunem Lederband, graues Haar an den Seiten |
| Kleidung | olivgrünes Arbeitshemd mit hochgekrempelten Ärmeln, verwaschene blaue Latzhose mit Messingschnallen und Sackleinen-Flicken an beiden Knien |
| Schuhe / Hände | abgeschabte braune Lederstiefel, weiche Filzhände |
| Ansicht und Pose | Kopf und Schultern, streng frontal, Blick in die Kamera, ruhig freundlich, Hut komplett sichtbar mit Platz darüber |
| Maul | geschlossen |
| Verboten | kein Text, keine Logos, keine anderen Figuren, kein Requisit außer genannt |

## 3. Input
| Nr | Datei | Rolle |
|---|---|---|
| 1 | `Main Character Image Reference/Sheet 1.jpg` | Charakterbogen 1: Identität der Figur |
| 2 | `Main Character Image Reference/Sheet 2.jpg` | Charakterbogen 2: Identität der Figur |
| 3 | `Main Character Image Reference/Sheet 3 mit Banjo.png` | Charakterbogen 3 mit Banjo |

Fertige Ansichten immer **zuletzt** hochladen und im Prompt als „last reference image“ benennen.

## 4. Prompt (vollständig, kopierfertig)

```
Reference roles: Image 1 is character sheet 1 of the puppet; Image 2 is character sheet 2 of the puppet; Image 3 is character sheet 3 of the puppet with the banjo. Use the felt puppet from the reference images, 100% identical: warm yellow-orange fuzzy felt skin (not ochre, not brown), big white ping-pong-ball eyes with black pupils, thick dark felt eyebrows, a small round felt nose, a short shaggy salt-and-pepper beard and moustache, grey hair at the sides, a battered frayed black top hat with a torn brown leather band, olive-green work shirt with rolled-up sleeves, faded blue denim bib overalls with brass buckles and frayed burlap patches on both knees, rolled cuffs, scuffed brown leather work boots, soft felt hands shaped exactly as in the reference. Head-and-shoulders portrait, straight frontal view, looking directly into the camera, calm neutral friendly expression, mouth fully closed, eyes open. The complete top hat is visible with some space above it. Vertical 3:4 format. Product-style reference photo of a real handcrafted puppet, plain seamless light-grey studio background, soft even studio light from the front, no shadows on the background, sharp focus, real materials (felt, fake fur, denim, leather, wood, metal). Flat, neutral, ungraded image: soft even light, low contrast, open shadows with visible detail, no blown-out highlights, natural colours that are not oversaturated, neutral white balance, soft contact shadows where things touch. No colour grading, no vignette, no film grain, no lens flare. No text, no letters, no labels, no other objects. Not CGI, not cartoon.
```

## 5. Nachbesserung
```
Keep everything identical, only <eine einzige Änderung>.
```

## 6. Abnahme
- [ ] Bild ist flach: Schatten offen, Lichter nicht ausgefressen, keine Farbstimmung (die kommt in DaVinci Resolve)
- [ ] Gesicht, Farbe, Material wie auf den Charakterbögen
- [ ] Kleidung und Hut vollständig, nichts abgeschnitten
- [ ] Ansicht und Format wie im Kopfblock
- [ ] Maul wie im Kopfblock
- [ ] Hintergrund glatt, hellgrau, kein Boden-Schatten
- [ ] Kein Text, kein Logo, keine Zusatzobjekte
- [ ] Identisch zu den schon abgenommenen Ansichten

## 7. Versionen
| Version | Datei | Stand | Urteil |
|---|---|---|---|
| aktuell | `BANJOE_portrait.png` | abgenommen | |

## 8. Notizen
Keine besonderen Vorkommnisse.

Prompt am 25.12.2026 an die Regel „flaches Bild“ angepasst. Das Bild im Projekt entstand noch mit der älteren Fassung.
