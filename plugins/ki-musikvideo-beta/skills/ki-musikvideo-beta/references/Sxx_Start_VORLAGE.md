---
typ: startbild
id: S{{xx}}_Start                # z. B. S08_Start
clip: S{{xx}}
titel: {{Sendung – Einstellung}}
datei: Referenzbilder/S{{xx}}_start.png
format: "16:9"
engine: gemini                   # gemini | qwen | flux2 | h3image
song_zeit: {{Takt oder mm:ss–mm:ss}}
dauer_s: 10                      # Renderlänge des Clips
lipsync: nein                    # ja | nein
stimme_ab_s: null                # Sekunde im Clip, an der die Stimme einsetzt (nur bei lipsync: ja)
maul: zu                         # zu | leicht offen | offen (siehe Regeltabelle in Abschnitt 4)
figur_im_bild: ja                # ja | nein | teilweise (Hände, Stiefel, Rücken)
einstellung: {{Totale | Halbtotale | Halbnah | Nah | Makro | Insert}}
status: offen                    # offen | generiert | nachbessern | abgenommen | ersetzt
version: 1
inputs: []                       # {datei, rolle} in der Upload-Reihenfolge, siehe Abschnitt 3
---

# {{id}} – {{titel}}

> **Regel:** Das Startbild ist der **erste Frame** des Clips (im Videomodell „Picture 1“). Es zeigt genau die Ausgangslage: Ausschnitt, Pose, Licht und Maulstellung bei Sekunde 0. Der Prompt unten ist vollständig und wird 1:1 kopiert, vor dem Speichern müssen alle Platzhalter in doppelten geschweiften Klammern ersetzt sein.

## 1. Shot-Brief
| | |
|---|---|
| Handlung im Clip | {{was passiert im Clip, damit das Startbild dazu passt}} |
| Position der Figur | {{wo im Bild, wie groß}} |
| Blick / Ausdruck | {{Blickrichtung, Mimik}} |
| Kamera | {{Winkel, Höhe, Abstand}} |
| Bewegung später | {{Fahrt, Schwenk, Shake: gehört **nicht** in den Bildprompt, nur hier notieren}} |
| Besonderheiten | {{Kostüm, Requisit in der Hand, Details}} |
| Für die Post | {{Effekte und Farbstimmung, die erst in DaVinci Resolve entstehen}} |

## 2. Welche Bilder sind im Bild?
- Figur: {{ja/nein, welche Ansicht}}
- Set: {{SET_… }}
- Requisiten: {{PROP_… oder keine}}
- Verboten im Bild: Text, Logos, Untertitel, fremde Figuren, Zusatzobjekte

## 3. Input (Upload-Reihenfolge, Rolle immer benennen)
| Nr | Datei | Rolle im Prompt |
|---|---|---|
| 1 | {{LAYOUT_Sxx.png, wenn vorhanden}} | Image 1 = Klötzchenmodell: Kamera, Plätze, Größe der Figur |
| 2 | {{FIGUR_portrait.png}} | Image 2 = Identität von Gesicht und Kostüm |
| 3 | {{SET_….png}} | Image 3 = Set, Anordnung und Licht unverändert |
| 4 | {{PROP_….png}} | Image 4 = Requisit |

Regeln: **Der Ausschnitt folgt dem ersten Input.** Mit Layoutbild steht dieses vorn. Ohne Layoutbild bei Ganzkörper zuerst ein Ganzkörperbild, bei Nahaufnahme zuerst das Porträt. Danach Personen, Objekt, Ort. Bei Inserts ohne Figur **keine** Figurenbilder hochladen. Bei Lipsync zusätzlich das Maul-Referenzbild nur dann, wenn das Maul im Startbild sichtbar offen sein soll.

## 4. Maulstellung festlegen
| Fall | Maul im Startbild |
|---|---|
| Clip ohne Lipsync | **zu** (offenes Maul bringt das Videomodell zum Klappern) |
| Lipsync, Stimme setzt nach ca. 1 s oder später ein | zu |
| Lipsync, Stimme setzt bei 0,0 – 0,5 s ein | leicht offen |
| Jubel / Gesang im Bild (ohne Lipsync) | nur wenn die Handlung es verlangt, sonst zu |

## 5. Prompt (vollständig, kopierfertig)

```
Reference roles: Image 1 is {{Rolle}}. {{Einstellung, Ort und Größe der Figur im Bild.}} Keep the characters 100% identical to their reference images: {{vollständige Figurenbeschreibung ausgeschrieben, nicht verkürzt}}. {{Requisit ausgeschrieben, falls vorhanden.}} Keep the set exactly as in the set image: same furniture, same colours, same props, same light. {{Szene: Pose, Blickrichtung mit Ziel, Mund (zu / leicht offen), was die Hände tun, was im Hintergrund zu sehen ist.}} This is the very first frame of a video clip. One single photograph: the light of the room falls on the character and the character casts soft contact shadows on what it touches. {{Machart, z. B. Real handmade puppet on a practical set}}, real materials, not CGI, not cartoon. Flat, neutral, ungraded image: soft even light, low contrast, open shadows with visible detail, no blown-out highlights, natural colours that are not oversaturated, neutral white balance, soft contact shadows where things touch. No colour grading, no vignette, no film grain, no lens flare. No text, no letters, no logos, no captions anywhere in the image. 16:9 widescreen.
```

Aufbau, falls du anpasst: Rollen → Ort und Größe → Identität → Requisit → Set unverändert → Szene, Pose, Mund → „first frame“ → ein Foto statt Montage → flaches Bild → Verbote → Format. Keine Kamerabewegung im Bildprompt. Wörter wie cinematic, dramatic, HDR, 8k, film grain oder moody verlangen einen fertigen Look und sind verboten; `bildprompts.py pruefen` findet sie.

**Variante Insert ohne Figur:** Identitätsblock weglassen, stattdessen „Nobody else in the frame“. Bei Teilen (Hände, Stiefel): nur diese Teile beschreiben und „no face visible“.

## 6. Nachbesserung (im selben Chat)
Figur driftet:
```
Keep the scene, only make the character identical to the character reference: same skin color, same nose, same beard, same costume.
```
Mund falsch:
```
Keep everything identical, only close the mouth completely.
```
Allgemein:
```
Keep everything identical, only {{eine einzige Änderung}}.
```

## 7. Abnahme
- [ ] Bild ist flach: Schatten offen, Lichter nicht ausgefressen, keine Farbstimmung (die kommt in DaVinci Resolve)
- [ ] Figur steht im Raum: gleiches Licht, Kontaktschatten, nicht eingeklebt
- [ ] Identität: Haut, Augen, Nase, Bart, Hut, Kostüm wie Referenz
- [ ] Maul wie in Abschnitt 4 festgelegt
- [ ] Ausschnitt und Pose passen zur Handlung in Abschnitt 1
- [ ] Set deckungsgleich mit dem Set-Bild (Möbel, Farben, Licht)
- [ ] Requisiten vorhanden, richtig groß, richtig gehalten
- [ ] Kein Text, kein Logo, keine Zusatzfiguren
- [ ] Hände, Finger, Requisit anatomisch und mechanisch plausibel
- [ ] Licht so, dass das Gesicht (bei Lipsync das Maul) klar zu sehen ist
- [ ] Ist ein „erster Frame“: keine Bewegungsunschärfe, die schon mitten in der Aktion steht (außer gewollt)

## 8. Versionen
| Version | Datei | Änderung | Urteil |
|---|---|---|---|
| 1 | `S{{xx}}_start_v1.png` | erster Wurf | {{ok / nachbessern}} |

Beste Version am Ende ohne Zusatz speichern: `S{{xx}}_start.png`. Ältere Fassungen nach `_alt/`.

## 9. Übergabe an das Videomodell
Startbild = **Picture 1**, danach die Bilder in der festgelegten Reihenfolge des Projekts (Figur, Maul nur bei Lipsync, Set, Requisiten), siehe `h3_refs.py`. Die Bewegung und die Zeitstempel der Stimme stehen im Szenenbrief, nicht hier.

## 10. Notizen
{{Probleme und Lehren, z. B. „Startbild mit offenem Maul → Klappern, neu mit geschlossenem Maul“.}}
