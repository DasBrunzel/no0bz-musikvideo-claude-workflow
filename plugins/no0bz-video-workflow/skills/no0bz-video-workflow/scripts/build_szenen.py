"""Scene Briefs (Englisch) nach Drehbuch/szenen/<Nr>.md. Feste Abschnitte kommen aus projekt.json, je Clip nur das Besondere.

Drehbuch/clipdaten.json:
 {"S03": {"ort": "The puppet sits in the left third, seen from the waist up.",     erster Satz: Ort und Größe der Figur
          "summary": "…", "action": "0.0–2.0s: …", "camera": "static close-up", "light": "…",
          "timing": "0.0–1.4s: silence …", "text": "gesungene Worte wörtlich",       nur bei Lipsync
          "sound": "quiet kitchen room tone, a softly boiling pot",                 nur Kurzfilm: Geräusche im Bild, keine Musik
          "avoid": ["…"],                                                           Verbote, je Clip
          "statt": ["The wall behind her is bare."]}}                                dasselbe positiv gesagt, für die Fassung ohne Verbote
Figuren in projekt.json:
 "LISA": {"beschreibung": "english character lock", "bewegung": "how she moves", "mund_art": "klappmaul" | "lippen" | "keiner",
          "bilder": ["LISA_portrait", "LISA_ganzkoerper"], "mund_offen": "LISA_mund",
          "stimme": {"datei": "Stimmen/LISA.wav", "beschreibung": "a warm low female voice in her fifties, slow"},   nur Kurzfilm
          "rollen": {"LISA_portrait": "frontal portrait, main reference for the face"}}

  python build_szenen.py [S03 S04 …] [--ohne-verbote]
--ohne-verbote schreibt zum Vergleich eine zweite Fassung <Nr>_ohne-verbote.md. Gewinnt sie im Pilot, in projekt.json prompt.verbotsliste auf false setzen."""
import sys
from pathlib import PurePosixPath

import mv
from h3_refs import bilder

MUND = {
    "klappmaul": ("The mouth is a hinged puppet mouth, not human lips: it only opens and closes, about once per syllable.", "hinged mouth"),
    "lippen": ("Natural lip and jaw movement that matches every syllable, relaxed face, no exaggerated mouth shapes.", "mouth"),
    "keiner": ("The character has no visible mouth.", "face"),
}


def rolle(k, art, fig, pfad):
    name = PurePosixPath(pfad).stem
    if art == "start":
        return "the opening frame. Only source for framing, camera position, placement, light and background at the start."
    if art == "mund":
        return f"{fig} with the mouth open. Reference only for how the mouth looks when it opens."
    if art == "figur":
        return k["figuren"][fig].get("rollen", {}).get(name, f"{fig}, reference for identity, proportions and costume.")
    if art == "set":
        return "the empty set. Reference for the room, also the parts outside the opening frame."
    if art == "gegen":
        return "the same empty room seen from the opposite side. Reference only for what is behind the camera of <Picture 1>."
    return f"prop {name.removeprefix('PROP_').replace('_', ' ')}. Reference for its shape, material, colour and size."


def dialog_teil(k, s):
    """Schreibweise nach der Anleitung von MiniMax: Sprecher-Kennung (S1), Text wörtlich in <d>[Sprache] …</d>."""
    wer, sprache = mv.sprecher(s), mv.SPRACHEN.get(k["sprache"])
    if not sprache:
        mv.fehler(f"projekt.json: Für Dialog mit H3 ist sprache „{k['sprache']}“ nicht vorgesehen. Möglich: {', '.join(mv.SPRACHEN)}")
    stimme = {f: k["figuren"][f].get("stimme") or {} for f in wer}
    if ohne := [f for f in wer if not stimme[f].get("beschreibung")]:
        mv.fehler(f"{s['nr']}: Stimme nicht beschrieben: {', '.join(ohne)}. In projekt.json figuren.<Name>.stimme.beschreibung auf Englisch eintragen")
    proben = [f for f in wer if stimme[f].get("datei")]
    T = ["", "AUDIO"] + [f"<Audio {i}>: reference - only the voice timbre of {f} (S{wer.index(f) + 1}). Do not copy its words, rhythm or background." for i, f in enumerate(proben, 1)]
    T += [] if proben else ["No audio file is loaded. The voices are described below."]
    T += ["", "VOICES"] + [f"{f} (S{i}): {stimme[f]['beschreibung'].rstrip('.')}." for i, f in enumerate(wer, 1)]
    T += ["", f"DIALOGUE (in this order, word for word in {sprache})"]
    for z in s["dialog"]:
        kenn, zeile = f"{z['figur']} (S{wer.index(z['figur']) + 1})", f"<d>[{sprache}] {z['text'].strip()}</d>"
        if z.get("off"):
            T.append(f"{kenn} says in an off-screen voiceover: {zeile} while all visible mouths remain completely closed.")
        else:
            T.append(f"{kenn} {z['geste'].strip().rstrip('.') + ' and ' if z.get('geste') else ''}says{' ' + z['wie'].strip() if z.get('wie') else ''}: {zeile}")
    T.append("There is a short natural pause between two speakers. After the last line every mouth closes and stays closed until the end.")
    sichtbar = mv.sprecher(s, sichtbar=True)
    T += ["", "MOUTH"] if s["figuren"] else []
    T += [f"{f}: {MUND[k['figuren'][f].get('mund_art', 'lippen')][0]} It moves only during the own lines." for f in sichtbar]
    if still := [f for f in s["figuren"] if f not in sichtbar]:
        T.append(f"{', '.join(still)}: listens, the mouth stays fully closed for the whole clip.")
    return T


def brief(k, s, d, verbote=True):
    pics, flach = bilder(k, s), k["look"]["flach"]
    fehlt = [f for f in ("ort", "summary", "action", "camera") + (("timing", "text") if s["lipsync"] else ()) if not d.get(f)]
    if fehlt:
        mv.fehler(f"{s['nr']}: in Drehbuch/clipdaten.json fehlt {', '.join(fehlt)}")
    T = [d["ort"], "", "REFERENCE IMAGES (loaded in this order)"]
    T += [f"<Picture {i}> = {rolle(k, a, f, p)}" for i, (p, a, f) in enumerate(pics, 1)]
    if len(pics) > 1:
        T.append(f"<Picture 2> to <Picture {len(pics)}> only define what things look like. They never change the framing of <Picture 1>; ignore their backgrounds, light and poses.")
    film = mv.film(k)
    if film:
        T += dialog_teil(k, s) if s["dialog"] else []
    elif s["lipsync"]:
        T += ["", "AUDIO", f"<Audio 1> = the clean vocal track of {s['lipsync']} only. It is the complete soundtrack and the exact lip-sync reference.",
              "", "AUDIO TIMING (measured)", d["timing"]]
    else:
        T += ["", "AUDIO", "<Audio 1> = the instrumental of the song. There is no voice in it. Movements may follow the beat."]
    T += ["", "SCENE SUMMARY", d["summary"], "", "ACTION", d["action"], "", "CAMERA", d["camera"].rstrip(".") + ". One continuous shot, no cuts."]
    if s["lipsync"]:
        art, wort = MUND[k["figuren"][s["lipsync"]].get("mund_art", "lippen")]
        T += ["", f"LIP SYNC – {s['lipsync']}", f"{art} The {wort} moves only while the voice in <Audio 1> is audible, stays open on held vowels and closes at once when the voice ends.",
              f'Exact words: "{d["text"]}"']
        andere = [f for f in s["figuren"] if f != s["lipsync"]]
        if andere:
            T.append(f"{', '.join(andere)}: the mouth stays fully closed for the whole clip.")
    elif s["figuren"] and not s["dialog"]:
        T += ["", "MOUTH", "Nobody sings or speaks. Every mouth keeps exactly the position it has in <Picture 1> for the whole clip. Expression comes from eyes, head and body."]
    for f in s["figuren"]:
        fd = k["figuren"][f]
        T += ["", f"IDENTITY – {f}", fd["beschreibung"].rstrip(".") + ". Keep the character 100% identical to the reference images."]
        if fd.get("bewegung"):
            T += ["", f"MOTION – {f}", fd["bewegung"]]
    if not s["figuren"]:
        T += ["", "NO CHARACTER", "No character, no person and no hands appear in this clip, not even at the edge of the frame." if verbote else "The room is empty and stays empty for the whole clip."]
    licht = [d.get("light", "Same light as in <Picture 1>."), k["stil"], (mv.FLACH_VIDEO if verbote else mv.FLACH_VIDEO_POSITIV) if flach else "", f"{k['clip']['breite']}x{k['clip']['hoehe']}, smooth natural motion."]
    T += ["", "LIGHT AND LOOK", " ".join(x for x in licht if x), "", "SOUND"]
    if film:
        ton = f"{d.get('sound', 'Quiet natural room tone of this place').rstrip('.')}. "
        T.append(ton + ("No music, no extra voices." if verbote else "The place is heard only through these sounds" + (" and the dialogue." if s["dialog"] else ".")) + " non_diegetic_music: N/A.")
    else:
        T += ["Only <Audio 1>, no added sounds, no foley, no other voices." if verbote else "<Audio 1> is the complete and only soundtrack."]
    if not verbote:
        n = len(s["figuren"])
        zahl = [f"Exactly {('one character is', 'two characters are', 'three characters are')[n - 1] if n < 4 else f'{n} characters are'} in the frame for the whole clip."] if n else []
        T += ["", "WHAT STAYS TRUE", " ".join(["Every surface is plain and unlettered.", "Shapes, light and colours stay steady from the first to the last frame.", *zahl, *d.get("statt", [])])]
        return "\n".join(T)
    vermeiden = ["text, letters, logos, captions", "flickering, morphing, sudden light changes", "extra characters or limbs"]
    vermeiden += ["colour grading, crushed blacks, blown-out highlights"] if flach else []
    T += ["", "AVOID", "; ".join(vermeiden + d.get("avoid", [])) + "."]
    return "\n".join(T)


def main():
    k, daten = mv.konfig(), mv.lies_json("Drehbuch/clipdaten.json")
    clips = {s["nr"]: s for s in mv.shots() if s["art"] == "V"}
    zweite = "--ohne-verbote" in sys.argv
    verbote = k["prompt"]["verbotsliste"] and not zweite
    wahl = [a for a in sys.argv[1:] if not a.startswith("--")] or [n for n in clips if n in daten]
    for nr in wahl:
        if nr not in clips or nr not in daten:
            mv.fehler(f"{nr}: nicht als V-Clip im Storyboard oder nicht in Drehbuch/clipdaten.json")
        t = brief(k, clips[nr], daten[nr], verbote)
        mv.schreib(f"Drehbuch/szenen/{nr}{'_ohne-verbote' if zweite else ''}.md", t)
        if not verbote and daten[nr].get("avoid") and not daten[nr].get("statt"):
            print(f"HINWEIS {nr}: „avoid“ entfällt in dieser Fassung. Unter „statt“ positiv beschreiben, was zu sehen ist.")
        print(nr, len(t), "Zeichen" + ("  ZU LANG für den H3 Prompt Writer (8000)" if len(t) > 8000 else ""))
    print("Noch ohne Clipdaten:", ", ".join(n for n in clips if n not in daten) or "keine")


if __name__ == "__main__":
    main()
