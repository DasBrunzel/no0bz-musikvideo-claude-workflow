"""Erzeugt Drehbuch/Startbild-Prompts.md aus storyboard.json + den Szenen unten.
Jeder Prompt ist vollständig (Figur, Banjo, Szene, Stil) und kann direkt in Gemini kopiert werden."""
import json
from pathlib import Path

ROOT = Path(__import__("os").environ.get("MV_PROJEKT", ".")).resolve()  # Projektordner (Umgebungsvariable MV_PROJEKT)
SB = json.loads((ROOT / "Storyboard" / "storyboard.json").read_text(encoding="utf-8"))

FIG = ("Use the felt puppet from the reference images, 100% identical: warm yellow-orange fuzzy felt skin (not ochre, not brown), "
       "big white ping-pong-ball eyes with black pupils, thick dark felt eyebrows, a small round felt nose, a short shaggy salt-and-pepper "
       "beard and moustache, grey hair at the sides, a battered frayed black top hat with a torn brown leather band, olive-green work shirt "
       "with rolled-up sleeves, faded blue denim bib overalls with brass buckles and frayed burlap patches on both knees, rolled cuffs, "
       "scuffed brown leather work boots.")
BAN = ("The banjo is exactly the banjo from the reference: an old worn five-string resonator banjo, dark brown wooden resonator back, "
       "stained yellowed parchment-like head, dull worn nickel hooks and armrest, plain nickel tailpiece without any logo, dark neck with "
       "small pearl dots, dark scalloped headstock.")
SET = "Keep the set exactly as in the set reference image: same furniture, same colors, same props, same light."
STY_TV = ("This is the very first frame of a video clip. Real puppet on a practical 1970s TV studio set, flat warm TV lighting, real materials, "
          "35mm film grain, not CGI, not cartoon. No text, no letters, no logos, no captions anywhere in the image. 16:9 widescreen.")
STY_SWAMP = ("This is the very first frame of a video clip. Real puppet on a practical studio swamp set with stage fog and colored theater "
             "lights, real materials, 35mm film grain, cinematic, not CGI, not cartoon. No text, no letters, no logos anywhere. 16:9 widescreen.")
STY_ROOM = ("This is the very first frame of a video clip. Real puppet on a practical miniature set, moody low-key lighting, real materials, "
            "35mm film grain, not CGI, not cartoon. No text, no letters, no logos anywhere. 16:9 widescreen.")

# Nr: (Titel, Gemini-Input, mit Banjo?, Stil, Szene, Hinweis)
P = {
 "S02": ("Das Wort zum Sumpf – Totale", ["BANJOE_portrait.png", "BANJOE_mit_banjo.png", "SET_wort.png"], True, STY_TV,
   "Wide frontal shot of the solemn late-night set. The puppet sits upright in the worn green wingback armchair in front of the crackling stone fireplace, the banjo resting flat on his lap, both felt hands folded on the banjo head. He looks calmly and a little sadly straight into the camera, mouth closed. The oil lamp and the moonshine jug on the side table, warm firelight from behind and the side.", ""),
 "S03": ("Das Wort zum Sumpf – Close-up (Lipsync)", ["BANJOE_portrait.png", "BANJOE_mund.png", "SET_wort.png"], True, STY_TV,
   "Frontal close-up from the chest up. The puppet sits in the green wingback armchair and looks straight into the camera with a slightly melancholic expression, mouth fully closed, ready to speak. The top of the banjo neck is just visible at the bottom edge of the frame. Warm firelight from the side, the fireplace softly blurred behind him. Face sharp and evenly lit, the whole face and the complete hat in frame.", "Maul **zu**: Die Stimme setzt erst bei Clipsekunde 1,4 ein."),
 "S04": ("Das Wort zum Sumpf – Halbnah", ["BANJOE_portrait.png", "BANJOE_mit_banjo.png", "SET_wort.png"], True, STY_TV,
   "Medium shot from a slight angle to the left. The puppet sits in the green wingback armchair and holds the banjo in playing position, right felt hand ready to pick, left hand on the neck, and looks down at the strings with a small sigh, mouth closed. Fireplace and side table with oil lamp visible behind him, warm firelight.", ""),
 "S05": ("Sumpf-Wetter", ["BANJOE_ganzkoerper.png", "BANJOE_mit_banjo.png", "SET_wetter.png", "PROP_wetterkarte.png"], True, STY_TV,
   "Medium-wide shot of the 1970s weather studio. The puppet stands to the right of the hand-painted swamp map on the easel, holds the banjo by its body under one arm and points with the end of the banjo neck at the big purple felt arrow on the map, looking seriously into the camera like a weatherman, mouth closed. Grey felt clouds and the yellow lightning bolt on the map. Flat bright studio light, wood-paneled wall.", "Karte **ohne Schrift**."),
 "S06": ("Sumpf-Wetter – Insert Karte", ["SET_wetter.png", "PROP_wetterkarte.png"], False, STY_TV,
   "Close-up insert of the hand-painted swamp map on the easel, filling the frame: the big purple felt arrow, the grey felt cloud magnets and the yellow felt lightning bolt, all slightly crooked as if the studio just started to shake. At the right edge the tip of a dark banjo neck with pearl dots touches the arrow. Nobody else in the frame.", "Kein Joe im Bild, nur die Banjo-Spitze."),
 "S07": ("Sumpf-Wetter – Studio bebt (Lipsync)", ["BANJOE_portrait.png", "BANJOE_mit_banjo.png", "SET_wetter.png", "PROP_wetterkarte.png"], True, STY_TV,
   "Medium shot, slightly tilted camera as if shaken. The puppet stands next to the weather map and holds his top hat on his head with one felt hand, the banjo pressed under his other arm, looking up surprised with wide eyes, mouth closed. The map on the easel is tilting, a felt cloud is falling off, dust trickles from above.", "Maul zu, „Da' Lonely…“ kommt erst bei Clipsekunde 5,0. Am Ende der Fahrt ist er im Close-up."),
 "S08": ("Disco Bayou – Licht-Explosion", ["BANJOE_ganzkoerper.png", "BANJOE_mit_banjo.png", "SET_steg_disco.png", "PROP_gluehwuermchen.png"], True, STY_SWAMP,
   "Low-angle full shot on the wooden swamp jetty at night. The puppet stands with legs apart and plays the banjo hard, head thrown back, mouth wide open in joy showing the red felt mouth and pink tongue. Around him hundreds of glowing fireflies explode outward like a disco mirror ball, water lilies glow in green and violet, hard colored light beams cut through thick fog, Spanish moss glows like a laser curtain.", ""),
 "S09": ("Disco Bayou – Frosch-Subwoofer", ["PROP_frosch.png", "SET_steg_disco.png", "PROP_gluehwuermchen.png"], False, STY_SWAMP,
   "Macro shot at water level: the brown-olive warty bullfrog puppet from the reference sits on a glowing lily pad next to the jetty and has puffed its throat up into a huge round balloon glowing violet and green from inside like a subwoofer. Fog, fireflies, colored stage lights. In the blurred background the colorful jetty.", "Kein Joe im Bild. Der Frosch darf **nicht** wie ein glatter grüner Filzfrosch aussehen."),
 "S10": ("Disco Bayou – Close-up „Banjo Man!“ (Lipsync)", ["BANJOE_portrait.png", "BANJOE_mund.png", "SET_steg_disco.png", "PROP_gluehwuermchen.png"], True, STY_SWAMP,
   "Frontal close-up from the chest up on the jetty at night, the puppet plays the banjo (neck visible at the edge) and looks into the camera with excited wide eyes, mouth closed and ready to shout. Fireflies all around his head, hard green, violet and gold beams through the fog behind him, lens flares. The face is well lit by a warm front light so the mouth is clearly visible.", "Maul **zu**: „Banjo Man!“ kommt bei Clipsekunde 1,4."),
 "S11": ("Disco Bayou – Totale Steg", ["BANJOE_ganzkoerper.png", "BANJOE_mit_banjo.png", "SET_steg_disco.png", "PROP_gluehwuermchen.png"], True, STY_SWAMP,
   "Wide side view of the whole jetty in club light. The puppet stands in the middle of the jetty, one boot raised mid-stomp, playing the banjo. The glowing water lilies, the shack on the right, the cypress trees with lit moss, fog on the water, fireflies everywhere, colored beams from above. The puppet is small in the frame but clearly recognizable.", ""),
 "S12": ("Kochen mit Benjoe – Halbtotale", ["BANJOE_portrait.png", "BANJOE_mit_banjo.png", "SET_kueche.png", "PROP_krebse.png"], True, STY_TV,
   "Medium-wide frontal shot of the 1970s TV swamp kitchen. The puppet wears a stained white cooking apron over his overalls and stands next to the wood stove, holding the banjo and smiling into the camera with mouth closed. In the big black cast-iron pot on the stove the three red felt crawfish puppets from the reference peek over the rim and wave their claws. Steam rising, orange tiles, shelves with jars.", "Ohne Bauchbinde."),
 "S13": ("Kochen mit Benjoe – Topf von oben", ["SET_kueche.png", "PROP_krebse.png", "BANJOE_haende.png"], False, STY_TV,
   "Top-down shot straight into the big black cast-iron pot on the wood stove: a steaming brown stew, the three red felt crawfish puppets from the reference dance in a row in the middle, claws raised. The lid of the pot lies half on the rim. At the upper edge the end of a dark banjo neck held by a yellow-orange felt hand dips into the frame. Warm orange kitchen light, steam.", "Joe nur als Hand am Rand."),
 "S14": ("Kochen mit Benjoe – Rühren", ["BANJOE_portrait.png", "BANJOE_mit_banjo.png", "SET_kueche.png", "PROP_krebse.png"], True, STY_TV,
   "Medium shot in the TV swamp kitchen. The puppet wears the stained white apron over his overalls, holds the banjo by its body and stirs the steaming pot on the stove with the end of the banjo neck. In his other felt hand he holds a wooden spoon close to his mouth, about to taste, eyebrows raised. One crawfish puppet peeks over the rim of the pot.", ""),
 "S15": ("Kochen mit Benjoe – Krebse hauen ab", ["BANJOE_ganzkoerper.png", "SET_kueche.png", "PROP_krebse.png"], True, STY_TV,
   "Wide shot of the TV swamp kitchen. The three red felt crawfish puppets from the reference jump out of the pot onto the counter and the floor, mid-air, claws up. The puppet in his stained white apron rushes after them with both arms reaching out, the banjo hanging on his back by its strap, eyes wide, mouth open in surprise. Steam and a few drops of stew in the air.", "Banjo auf dem Rücken. Für H3 ist die Bewegung später wichtig, das Startbild darf schon Action zeigen."),
 "S16": ("Spätfilm – Steg im Mondnebel", ["BANJOE_ganzkoerper.png", "BANJOE_mit_banjo.png", "SET_steg_nacht.png"], True, STY_SWAMP,
   "Wide shot on the wooden jetty at night in cold moonlight. The puppet sits alone on the edge of the jetty, his boots dangling over the dark water, the banjo resting on his knees, his head lowered. Fog drifts over the water, Spanish moss hangs from the cypress trees, the big moon behind him, the lantern on the crate casts a small warm glow. High contrast, lonely mood, suitable for a black-and-white grade.", "In Farbe erzeugen, S/W kommt in Resolve. Testshot 2.1 ist eine gute Alternative."),
 "S17": ("Spätfilm – Close-up (Lipsync)", ["BANJOE_portrait.png", "BANJOE_mund.png", "SET_steg_nacht.png"], True, STY_SWAMP,
   "Close-up at night on the jetty, cold moonlight from the side, fog and blurred Spanish moss behind him. The puppet looks past the camera into the distance like a lonely hero in an old film noir, mouth slightly open, about to speak. Hard side light with deep shadows but the mouth clearly visible. The top of the banjo neck at the edge of the frame.", "Maul **leicht offen**: Die Zeile beginnt sofort bei Clipsekunde 0,0. Farbe, S/W kommt in Resolve."),
 "S18": ("Sendestörung – Hände am Banjo", ["BANJOE_haende.png", "BANJO.png", "SET_steg_nacht.png"], False, STY_SWAMP,
   "Macro close-up of the puppet's fuzzy yellow-orange felt hands on the banjo exactly as in the hands reference: right hand picking near the bridge, left hand on the dark neck with the pearl dots. Cold moonlight, a little fog, the dark water softly blurred behind. Felt fibers and the stained head in sharp focus.", "Nur Hände und Banjo."),
 "S19": ("Teleshopping", ["BANJOE_portrait.png", "BANJOE_mit_banjo.png", "SET_teleshop.png"], True, STY_TV,
   "Medium shot on the garish pink and lemon-yellow home-shopping set. The puppet stands behind the round rotating display podium and presents the banjo with both felt hands like a precious product, an exaggerated salesman grin with eyebrows raised, mouth half open mid-pitch. Glittering stars on the backdrop, tinsel curtain, bright flat studio light. The display boards are blank.", ""),
 "S21": ("Disco Bayou – Auf dem Dach", ["BANJOE_ganzkoerper.png", "BANJOE_mit_banjo.png", "SET_steg_disco.png", "PROP_gluehwuermchen.png"], True, STY_SWAMP,
   "Low-angle shot from the jetty up to the corrugated tin roof of the swamp shack. The puppet stands on the roof and raises the banjo high above his head with one felt hand, the other fist in the air, mouth wide open cheering. Behind him the big moon, around him fireflies and colored light beams through thick fog, the lit moss of the cypress trees.", ""),
 "S22": ("Disco Bayou – Tanz auf dem Steg", ["BANJOE_ganzkoerper.png", "BANJOE_mit_banjo.png", "SET_steg_disco.png", "PROP_gluehwuermchen.png"], True, STY_SWAMP,
   "Frontal full shot on the wooden jetty in club light, very close to testshot 2.2: the puppet stands on the jetty with legs apart, playing the banjo, mouth open in joy. Fireflies swirl like a disco mirror ball, glowing water lilies to the left and right, colored beams from above, fog.", "Alternative: Testshot `Konzept-2_Sumpf-Rave/testshots/shot2.jpg` direkt als `S22_start.png` verwenden."),
 "S24": ("Disco Bayou – Stiefel und Hut", ["BANJOE_ganzkoerper.png", "SET_steg_disco.png", "PROP_gluehwuermchen.png"], False, STY_SWAMP,
   "Low macro shot at plank level on the wet jetty: the puppet's scuffed brown leather work boots and rolled denim cuffs mid-stomp, one boot lifted, splashes of water flying, the planks reflecting green and violet light, fireflies in the air, fog.", "Nur Stiefel und Beine."),
 "S25": ("Nachrichten – „Lonely!“ (Lipsync)", ["BANJOE_portrait.png", "BANJOE_mund.png", "SET_news.png"], False, STY_TV,
   "Frontal medium close-up at the wood-veneer news desk. The puppet sits behind the desk with a stack of papers in his felt hands and a brown tie clumsily knotted over his olive shirt, looking very seriously straight into the camera, mouth slightly open. Dark blue backdrop with the blank round emblem, flat news lighting. No banjo in this shot.", "Maul **leicht offen**: Das erste „Lonely!“ kommt schon bei Clipsekunde 0,5."),
 "S26": ("Nachrichten – „Lonely Banjo Man…“ (Lipsync)", ["BANJOE_portrait.png", "BANJOE_mund.png", "SET_news.png"], False, STY_TV,
   "Frontal close-up at the news desk, a little closer than the previous shot. The puppet with the clumsy brown tie looks straight into the camera, deeply serious, eyebrows lowered, mouth closed. The big blank monitor frame on the wall behind him is visible over his shoulder (it will later show archive photos).", "Maul zu, die Zeile kommt bei Clipsekunde 1,7. Der Monitor muss **leer** sein."),
 "S27": ("Nachrichten – Licht aus (Lipsync)", ["BANJOE_portrait.png", "BANJOE_mund.png", "SET_news.png"], False, STY_TV,
   "Medium shot at the news desk, the studio lights are switched off: only a single hard white spotlight from above falls on the puppet with the brown tie, everything around him almost black. He looks into the camera, mouth closed, hands flat on the desk.", "Maul zu, die Chops laufen später weiter."),
 "S28": ("Werbeblock – Zylinder-Spray", ["BANJOE_portrait.png", "BANJOE_ganzkoerper.png", "PROP_spraydose.png"], False, STY_TV,
   "A cheesy 1970s TV commercial: soft-focus golden backdrop with sparkles and a slight vignette. Medium shot, the puppet holds the dented gold-and-black spray can from the reference up to his battered top hat, ready to spray, smiling proudly at the camera with one eyebrow raised, mouth closed. Glamour lighting.", "Dose ohne Etikett."),
 "S29": ("Werbeblock – Bart-Kamm", ["BANJOE_portrait.png", "BANJOE_ganzkoerper.png", "PROP_kamm.png"], False, STY_TV,
   "A cheesy 1970s TV commercial in front of a sky-blue backdrop with painted fluffy clouds. Medium close-up, the puppet combs his shaggy salt-and-pepper beard with the huge golden comb from the reference, eyes closed in bliss, mouth closed, a single sparkle on the comb. Soft glamour lighting.", ""),
 "S30": ("Disco Bayou – Silhouette", ["BANJOE_ganzkoerper.png", "BANJOE_mit_banjo.png", "SET_steg_disco.png"], True, STY_SWAMP,
   "Wide shot at water level. The puppet stands at the end of the wooden jetty as a dark silhouette against the huge glowing moon, playing the banjo, the top hat and the banjo clearly recognizable in the silhouette. Water fountains shoot up on both sides of the jetty, backlit in gold and violet, fireflies everywhere, fog on the water.", ""),
 "S31": ("Disco Bayou – Totale des Sumpf-Clubs", ["BANJOE_ganzkoerper.png", "SET_steg_disco.png", "PROP_gluehwuermchen.png"], True, STY_SWAMP,
   "High wide shot like from a crane above the swamp: the whole swamp glows like an outdoor club, glowing water lilies across the water, thousands of fireflies in swirling streams, colored beams through the fog, the lit shack. Tiny in the middle of the frame the puppet on the jetty with his banjo raised.", "Joe nur klein, aber erkennbar (Zylinder)."),
 "S32": ("Senderjingle (Lipsync fx)", ["BANJOE_portrait.png", "BANJOE_mund.png", "SET_jingle.png"], True, STY_TV,
   "Medium shot on the blue station-ident set: the puppet stands on the round glitter platform in the soft circular spotlight, holds the banjo in one hand and waves into the camera with the other felt hand, a big friendly grin, mouth slightly open. Painted reeds and the crescent moon cut-out at the sides, soft haze.", "Logo „CHANNEL 350“ kommt in Resolve."),
 "S33": ("Disco Bayou – Tanz im Seerosen-Licht", ["BANJOE_ganzkoerper.png", "BANJOE_mit_banjo.png", "SET_steg_disco.png", "PROP_gluehwuermchen.png"], True, STY_SWAMP,
   "Full shot from a three-quarter angle: the puppet dances on the jetty with one knee raised, playing the banjo, mouth open, the glowing water lilies right next to the jetty light him from below in green and violet. Water fountains behind him, fireflies, fog, colored beams.", ""),
 "S37": ("Disco Bayou – Sprung ins Wasser", ["BANJOE_ganzkoerper.png", "BANJOE_mit_banjo.png", "SET_steg_disco.png", "PROP_gluehwuermchen.png"], True, STY_SWAMP,
   "Full shot from the side: the puppet jumps off the end of the jetty, mid-air above the shallow glowing water, knees pulled up, holding the banjo high above his head with both hands, mouth wide open in joy, the top hat lifting a little. Fireflies, colored beams, fog, the glowing water lilies below him.", ""),
 "S38": ("Disco Bayou – Im Wasser", ["BANJOE_portrait.png", "BANJOE_mit_banjo.png", "SET_steg_disco.png", "PROP_gluehwuermchen.png"], True, STY_SWAMP,
   "Low-angle medium shot: the puppet stands hip-deep in the shallow swamp water next to the jetty, his felt and beard soaking wet, still playing the banjo held high above the water, laughing with mouth wide open. Splashes and water fountains around him, glowing water lilies, fireflies, green and violet beams through fog.", ""),
 "S40": ("Wohnzimmer – aus dem Fernseher heraus", ["BANJOE_ruecken.png", "SET_wohnzimmer.png", "PROP_fernseher.png"], True, STY_ROOM,
   "Close shot of the old wooden-cabinet CRT television in the dark swamp shack, the curved glowing screen fills most of the frame and shows only blurred green, violet and gold disco lights. In the lower left foreground, out of focus and seen from behind, the dark silhouette of the puppet's battered top hat and shoulders as he sits on the sofa watching. The blue-white TV glow is the only light.", "Im Clip fährt die Kamera vom Bildschirm zurück, bis man Joe von hinten auf dem Sofa sieht (wie Testshot 4.3). Gegen Ende drückt er die Fernbedienung, der Fernseher geht aus (wird in S43 genutzt)."),
 "S41": ("Wohnzimmer – spricht mit (Lipsync)", ["BANJOE_portrait.png", "BANJOE_mund.png", "SET_wohnzimmer.png", "PROP_fernseher.png"], True, STY_ROOM,
   "Medium side shot in the dark swamp shack at night. The puppet sits alone on the worn floral sofa, the remote control limp in his lap, the banjo leaning next to him. The blue-white flicker of the CRT television from the right lights his face. He looks at the TV, mouth closed, with the hint of a small smile. Melancholic and warm.", "Maul zu, die Zeile kommt bei Clipsekunde 1,4."),
 "S42": ("Wohnzimmer – Glühwürmchen", ["BANJOE_portrait.png", "SET_wohnzimmer.png", "PROP_gluehwuermchen.png"], False, STY_ROOM,
   "Intimate close-up on the sofa in the dark shack, lit by the blue TV flicker from the side. The puppet looks up with a small gentle smile, mouth closed, at a single glowing firefly from the reference that is just landing on the brim of his top hat; its warm glow lights his face. Same face colour, same small nose and same short beard as the reference. Shallow depth of field.", ""),
}

def main():
    shots = {s["nr"]: s for s in SB["shots"]}
    missing = [n for n, s in shots.items() if s["art"] == "V" and n not in P]
    assert not missing, f"Kein Prompt für {missing}"
    out = ["# The Lonely Banjo Man – Startbild-Prompts (Gemini / Nano Banana)", "",
           "Stand: 13.11.2026 · erzeugt von `_tools/scripts/build_startbild_prompts.py` aus `Storyboard/storyboard.json`.",
           "", "Ein Startbild pro Clip (**35 Stück**). Es wird in Ref2Video zu **Picture 1**, dem ersten Bild des Clips. Deshalb zeigt es genau die Ausgangslage: Ausschnitt, Pose, Licht und Maulstellung am Clipbeginn.",
           "", "**Voraussetzung:** Die Figur, Sets und Requisiten aus `Referenzbild-Prompts.md` sind fertig. Die Dateien bei „Input“ in Gemini hochladen (aus `Charaktere\\` bzw. `Referenzbilder\\`).",
           "", "**Ablage:** `<Projektordner>\\Referenzbilder\\Sxx_start.png`. Bei Nachbesserung `_v2`, `_v3`, die beste Version zum Schluss ohne Zusatz.",
           "", "**Tipps:**",
           "- Ein Chat pro Sendung (Wort zum Sumpf, Wetter, Küche, Disco Bayou, …). Dann bleibt das Set von Bild zu Bild gleich.",
           "- Driftet die Figur, nachschieben: *„Keep the scene, only make the puppet identical to the portrait reference: same yellow-orange felt colour, same small nose, same short beard.“*",
           "- Startbilder ohne Joe: S06, S09, S13 (nur Hand), S18 (nur Hände), S24 (nur Stiefel).", ""]
    out += ["| Clip | Startbild | Sendung | Input für Gemini |", "|---|---|---|---|"]
    for n, (title, inp, *_r) in P.items():
        out.append(f"| {n} | `{n}_start.png` | {shots[n]['sendung']} | {', '.join(inp)} |")
    out.append("")
    for n, (title, inp, banjo, sty, scene, note) in P.items():
        s = shots[n]
        parts = []
        if any(i.startswith("BANJOE_") for i in inp) and n not in ("S06", "S09", "S13", "S18", "S24"):
            parts.append(FIG)
        if banjo or n in ("S18",):
            parts.append(BAN)
        if any(i.startswith("SET_") for i in inp):
            parts.append(SET)
        parts += [scene, sty]
        out += ["---", "", f"## {n} – {title}", "",
                f"**Datei:** `{n}_start.png` · **Im Song:** Takt {s['takt_von']}–{s['takt_bis']} · **Input:** {', '.join('`'+i+'`' for i in inp)}", ""]
        if note:
            out += [f"> {note}", ""]
        out += ["```", "\n".join(parts), "```", ""]
    (ROOT / "Drehbuch" / "Startbild-Prompts.md").write_text("\n".join(out), encoding="utf-8")
    print(len(P), "Prompts")

if __name__ == "__main__":
    main()
