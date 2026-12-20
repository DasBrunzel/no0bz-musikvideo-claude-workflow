"""Erzeugt Drehbuch/Referenzbild-Prompts.md. Jeder Prompt ist vollständig (nur Copy & Paste),
direkt darüber stehen Dateiname, Ordner und die Bilder, die in Gemini hochgeladen werden."""
from pathlib import Path

ROOT = Path(__import__("os").environ.get("MV_PROJEKT", ".")).resolve()  # Projektordner (Umgebungsvariable MV_PROJEKT)
SH = ["Sheet 1.jpg", "Sheet 2.jpg", "Sheet 3 mit Banjo.png"]
SHB = SH + ["Banjo sheet.jpg"]

FIG = ("the felt puppet from the reference images, 100% identical: warm yellow-orange fuzzy felt skin (not ochre, not brown), "
       "big white ping-pong-ball eyes with black pupils, thick dark felt eyebrows, a small round felt nose, a short shaggy salt-and-pepper "
       "beard and moustache, grey hair at the sides, a battered frayed black top hat with a torn brown leather band, olive-green work shirt "
       "with rolled-up sleeves, faded blue denim bib overalls with brass buckles and frayed burlap patches on both knees, rolled cuffs, "
       "scuffed brown leather work boots, soft felt hands shaped exactly as in the reference")
BAN = ("exactly the banjo from the banjo sheet: an old worn five-string resonator banjo, dark brown wooden resonator back, stained yellowed "
       "parchment-like head with darker smudges where it is played, dull worn nickel flange, tension hooks and armrest, plain nickel tailpiece "
       "without any logo or engraving, light wooden bridge, five strings, dark neck with small pearl dot inlays, dark scalloped headstock with "
       "four aged pegs and the fifth-string peg on the side of the neck")
REF = ("Product-style reference photo of a real handcrafted puppet, plain seamless light-grey studio background, soft even studio light "
       "from the front, no shadows on the background, sharp focus, real materials (felt, fake fur, denim, leather, wood, metal), 35mm photo. "
       "No text, no letters, no labels, no other objects. Not CGI, not cartoon.")
SETS = ("Practical 1970s TV studio set built by hand, real materials, slightly shabby and lived-in, 35mm film grain, cinematic but practical "
        "lighting, not CGI, not cartoon. No text, no letters, no numbers, no logos anywhere. 16:9 widescreen.")
SWAMP = ("Practical TV studio swamp set built by hand, real materials, 35mm film grain, atmospheric stage fog, not CGI, not cartoon. "
         "No text, no letters, no logos anywhere. 16:9 widescreen.")
PROP = ("Product-style reference photo, plain seamless light-grey studio background, soft even studio light, sharp focus, real materials, "
        "not CGI, not cartoon. No text, no letters, no labels, no logos. 16:9.")

# (Nr, Titel, Datei, Ordner, Input, Hinweis, Prompt)
R = [
 ("2.1", "Porträt, Maul zu", "BANJOE_portrait.png", "Charaktere", SH, "Format 3:4.",
  f"Use {FIG}. Head-and-shoulders portrait, straight frontal view, looking directly into the camera, calm neutral friendly expression, mouth fully closed, eyes open. The complete top hat is visible with some space above it. Vertical 3:4 format. {REF}"),
 ("2.2", "Porträt, Maul weit offen", "BANJOE_mund.png", "Charaktere", SH + ["BANJOE_portrait.png"], "Format 3:4. Das ist die Referenz für das Klappmaul. Das fertige `BANJOE_portrait.png` als viertes Bild mit hochladen.",
  f"Use {FIG}. Recreate the head-and-shoulders portrait from the last reference image exactly: same straight frontal view, same framing, same light, same background, looking into the camera. Only the mouth changes: the puppet's hinged mouth is opened wide like a hand puppet singing loudly, showing the red felt inside of the mouth and the pink felt tongue, the lower jaw with the beard drops down, the upper head stays in place. Eyes, eyebrows, nose, hat and beard exactly as in the closed-mouth portrait. Vertical 3:4 format. {REF}"),
 ("2.3", "Ganzkörper von vorn", "BANJOE_ganzkoerper.png", "Charaktere", SH, "Format 9:16.",
  f"Use {FIG}. Full body from hat to boots, standing upright, straight frontal view, arms relaxed at the sides, the felt hands slightly open, feet slightly apart, mouth closed, looking into the camera. No banjo. Space above the hat and below the boots. Vertical 9:16 format. {REF}"),
 ("2.4", "Ganzkörper von hinten", "BANJOE_ruecken.png", "Charaktere", SH, "Format 9:16. Für Rückenansichten (Sofa, Steg).",
  f"Use {FIG}. Full body seen exactly from behind, standing upright, arms relaxed: the battered frayed black top hat with the torn brown leather band seen from behind, grey hair at the back and sides, the olive-green work shirt, the crossed denim straps of the bib overalls on the back, the back pockets, rolled cuffs and the heels of the scuffed brown leather work boots. No face visible. No banjo. Vertical 9:16 format. {REF}"),
 ("2.5", "Ganzkörper mit Banjo", "BANJOE_mit_banjo.png", "Charaktere", SHB, "Format 9:16.",
  f"Use {FIG}. He plays {BAN}. Full body, slightly turned three-quarter view to the left, the banjo drum rests at his belly, the neck points diagonally up to his left, left felt hand on the neck, right felt hand picking near the bridge, like a real banjo player, the banjo scaled correctly to his body. Mouth closed, happy eyes. Vertical 9:16 format. {REF}"),
 ("2.6", "Banjo allein", "BANJO.png", "Charaktere", ["Banjo sheet.jpg"], "Format 9:16.",
  f"Show {BAN}. The banjo stands alone and upright, straight front view, the complete instrument from the headstock to the bottom of the resonator, nobody holding it. Vertical 9:16 format. Product-style reference photo, plain seamless light-grey studio background, soft even studio light, sharp focus, real materials, 35mm photo. No text, no letters, no logos. Not CGI."),
 ("2.7", "Hände am Banjo (Makro)", "BANJOE_haende.png", "Charaktere", SHB, "Format 16:9.",
  f"Use {FIG}, and {BAN}. Macro close-up of only the puppet's fuzzy yellow-orange felt hands on the banjo: the right hand picking the strings near the light wooden bridge, the left hand fretting the dark neck with the small pearl dots, the olive-green rolled-up shirt sleeves at the edge of the frame. The stained yellowed head, worn nickel hooks and armrest are clearly visible. Felt fibers in sharp focus. 16:9. {REF}"),
 ("2.8", "Profil (optional)", "BANJOE_profil.png", "Charaktere", SH, "Format 3:4. Nur wenn das Gesicht im Profil in den ersten Clips wegrutscht. Dann statt einer Requisite als Picture 8 dazunehmen.",
  f"Use {FIG}. Head-and-shoulders portrait in exact side profile looking to the right, mouth closed: the round felt nose sticks out, the white ping-pong-ball eye seen from the side, the thick dark eyebrow, the short salt-and-pepper beard, the frayed black top hat with the torn brown leather band in profile. Vertical 3:4 format. {REF}"),

 ("3.1", "Set: Das Wort zum Sumpf", "SET_wort.png", "Referenzbilder", [], "",
  f"An empty, solemn late-night TV set: a worn green velvet wingback armchair in the center, behind it a crackling rough stone fireplace with a warm fire, a small wooden side table with an old brass oil lamp and a glass jug of moonshine, dark wood-paneled walls with a framed embroidery of a cypress tree, a worn braided rug on wooden floorboards. Warm firelight as the main light, soft amber fill. Wide frontal view, nobody in the scene. {SETS}"),
 ("3.2", "Set: Sumpf-Wetter", "SET_wetter.png", "Referenzbilder", [], "",
  f"An empty cheap local TV weather studio from the 1970s: wood-paneled back wall, a wooden easel with a big hand-painted map of a swamp region (green land, blue winding rivers and lakes, painted cypress trees, no lettering), on the map grey felt cloud magnets, a yellow felt lightning bolt and a big purple felt arrow without any writing. A small wooden pointer stick leaning against the easel, a studio floor lamp at the edge. Flat bright studio light, frontal wide view, nobody in the scene. {SETS}"),
 ("3.3", "Set: Kochen mit Benjoe", "SET_kueche.png", "Referenzbilder", [], "",
  f"An empty 1970s TV cooking show set in a swamp shack kitchen: orange tiled wall, rustic wooden shelves with glass jars of beans, rice and spices, a cast-iron skillet hanging on the wall, an old black wood-burning stove with a stove pipe, on it a big black cast-iron pot with a lid, steam rising, a wooden counter with a cutting board, onions, celery and a wooden spoon, a red-and-white checkered curtain under the counter. Warm saturated orange light. Wide frontal view, nobody in the scene. {SETS}"),
 ("3.4", "Set: Steg bei Nacht (ruhig)", "SET_steg_nacht.png", "Referenzbilder", ["Konzepte\\Konzept-2_Sumpf-Rave\\testshots\\shot1.jpg"], "",
  f"Use the swamp scene from the reference image and keep it identical, but without any character: a rickety wooden jetty, at its end an empty old wooden rocking chair and a wooden crate with a lit kerosene lantern, a small tin-roofed swamp shack with a warm glowing door on the right, cypress trees with long Spanish moss, low fog on dark still water, a big moon on a painted night-sky backdrop. Cool moonlight blue, warm lantern orange. Wide view, nobody in the scene. {SWAMP}"),
 ("3.5", "Set: Steg als Club („Disco Bayou“)", "SET_steg_disco.png", "Referenzbilder", ["SET_steg_nacht.png", "Konzepte\\Konzept-2_Sumpf-Rave\\testshots\\shot2.jpg"], "Gleiche Anordnung wie 3.4, nur das Licht ändert sich.",
  f"Exactly the same swamp set as the first reference image, same jetty, same shack, same trees, same camera position, but now transformed into a club like the second reference image: hundreds of glowing yellow fireflies swirl in the air like a disco mirror ball, water lilies on the dark water glow like neon pads in green and violet, the Spanish moss is lit like a laser curtain in pink and green, hard colored stage light beams in green, violet and gold cut through thick fog from above, wet planks reflect the colors. The rocking chair is gone, the jetty is empty. Nobody in the scene. Practical TV studio swamp set built by hand, real materials, 35mm film grain, stage fog and colored theater lights, not CGI, not cartoon. No text, no letters, no logos anywhere. 16:9 widescreen."),
 ("3.6", "Set: Teleshopping", "SET_teleshop.png", "Referenzbilder", [], "",
  f"An empty, garish 1970s TV home-shopping set: hot pink and lemon-yellow backdrop with big glittering stars, a cheap tinsel curtain, a round rotating display podium with a small velvet cushion on top, two blank display boards on stands, bright flat studio lighting with a slight overexposed glow. Wide frontal view, nobody in the scene. {SETS}"),
 ("3.7", "Set: Nachrichten", "SET_news.png", "Referenzbilder", [], "",
  f"An empty 1970s TV news studio: a wood-veneer news desk with a stack of papers and an old microphone, a swivel chair behind it, a dark blue backdrop with a blank round emblem shape (no letters), a big blank monitor frame on the wall behind the desk, a round clock-like shape without numbers. Flat, slightly cold news lighting. Frontal view, nobody in the scene. {SETS}"),
 ("3.8", "Set: Senderjingle", "SET_jingle.png", "Referenzbilder", [], "",
  f"An empty 1970s TV station ident set: a deep blue studio backdrop with a soft circular spotlight in the center, a low round platform covered in silver glitter, painted swamp reeds and a crescent moon cut-out at the sides, soft haze. Frontal view, nobody in the scene. {SETS}"),
 ("3.9", "Set: Wohnzimmer", "SET_wohnzimmer.png", "Referenzbilder", ["Konzepte\\Konzept-4_Kanal-127\\testshots\\shot3.jpg"], "",
  "Use the room from the reference image as inspiration, but empty: the inside of a dark, cluttered swamp shack at night, rough wooden walls with fishing nets, cages and coils of rope, tin cans on shelves, a worn sagging floral sofa in the middle of the room, in front of it on a wooden crate an old wooden-cabinet CRT television with rabbit-ear antennas, the screen glowing blue-white with soft blurred colors. A small window in the back wall showing the dark swamp with a few fireflies. The TV glow is the only light. Wide view from behind the sofa, nobody in the scene. Practical miniature set built by hand, real materials, 35mm film grain, moody low-key lighting, not CGI, not cartoon. No text, no letters, no logos anywhere. 16:9 widescreen."),

 ("4.1", "Requisite: Flusskrebse", "PROP_krebse.png", "Referenzbilder", [], "",
  f"Three small handmade crawfish puppets made of bright red felt, standing upright in a row like a little dance troupe: big white googly eyes on stalks, long thin felt antennae, big rounded felt claws raised, segmented felt tails with visible stitching, small happy open mouths. {PROP}"),
 ("4.2", "Requisite: Ochsenfrosch", "PROP_frosch.png", "Referenzbilder", [], "Der Frosch darf nicht wie ein glatter grüner Filzfrosch aussehen.",
  f"A handmade bullfrog puppet that looks like a real American bullfrog, not like a smooth green felt frog: brown-olive warty skin made of textured fabric and latex, golden eyes with horizontal black pupils, a wide mouth closed in a grumpy line, a pale yellowish throat. Shown twice side by side: on the left with a normal throat, on the right with the throat puffed up into a huge round balloon glowing violet from inside. {PROP}"),
 ("4.3", "Requisite: Glühwürmchen", "PROP_gluehwuermchen.png", "Referenzbilder", [], "",
  "Macro product-style photo of a single handmade firefly puppet the size of a thumb: a small dark brown felt body, delicate translucent wings made of organza, two thin wire antennae with tiny felt tips, and a round glowing warm-yellow light at the end of its tail, a soft glow on the background. Plain seamless dark grey background so the glow is visible, sharp focus, real materials, not CGI, not cartoon. No text, no letters. 16:9."),
 ("4.4", "Requisite: Spraydose", "PROP_spraydose.png", "Referenzbilder", [], "",
  f"A dented vintage 1970s aerosol spray can in gold and black stripes with a red nozzle cap, completely without any label text or letters, a few scratches. {PROP}"),
 ("4.5", "Requisite: Goldener Bart-Kamm", "PROP_kamm.png", "Referenzbilder", [], "",
  f"A huge oversized golden comb, about as long as a forearm, with thick rounded teeth and a curly ornamental handle, shiny but slightly worn, a single sparkle on it. {PROP}"),
 ("4.6", "Requisite: Wetterkarte", "PROP_wetterkarte.png", "Referenzbilder", ["Konzepte\\Konzept-4_Kanal-127\\testshots\\shot1.jpg"], "Die Karte aus dem Testshot, aber ohne Überschrift und ohne „BASS FRONT“.",
  f"Use the hand-painted swamp map from the reference image, but without any lettering: no title, no words on the arrow. Show only the map board on its wooden easel, straight frontal view: green land, blue winding rivers and lakes, painted cypress trees, grey felt cloud magnets, a yellow felt lightning bolt and a big purple felt arrow. Nobody in the image. {PROP}"),
 ("4.7", "Requisite: Fernseher", "PROP_fernseher.png", "Referenzbilder", [], "",
  "An old 1970s wooden-cabinet CRT television with a curved glass screen, two big round knobs on the right, a speaker grille, rabbit-ear antennas on top, standing on a wooden crate. The screen is switched on and glows blue-white with soft blurred disco colors, no picture, no text. Product-style reference photo, plain seamless dark grey background, sharp focus, real materials, not CGI. No text, no letters, no logos. 16:9."),
]

def main():
    o = ["# The Lonely Banjo Man – Referenzbild-Prompts (Gemini / Nano Banana)", "",
         "Stand: 13.11.2026 · erzeugt von `_tools/scripts/build_referenz_prompts.py` · Video mit **MiniMax H3, Ref2Video**, bis zu 9 Bilder pro Clip.", "",
         "**Jeder Prompt ist vollständig: Bilder hochladen, den grauen Block kopieren, einfügen, fertig.**", "",
         "## So arbeitest du damit", "",
         "1. **Reihenfolge:** erst die Figur (2.x), dann Sets (3.x) und Requisiten (4.x), danach die Startbilder aus `Startbild-Prompts.md`. Jede Stufe ist Input für die nächste.",
         "2. **Hochladen:** die Bilder bei „Input“. Die Sheets liegen in `Main Character Image Reference\\`, die fertigen Bilder in `Charaktere\\` bzw. `Referenzbilder\\`.",
         "3. **Speichern** unter dem angegebenen Namen im angegebenen Ordner. Nachbesserungen als `_v2`, `_v3`, die beste Version am Ende ohne Zusatz.",
         "4. **Nachbessern statt neu würfeln:** im selben Chat *„Keep everything identical, only …“*.", "",
         "**Bildreihenfolge später in jedem Clip:** 1 Startbild · 2 `BANJOE_portrait` · 3 `BANJOE_ganzkoerper` · 4 `BANJOE_mit_banjo` · 5 `BANJO` · 6 `BANJOE_mund` · 7 Set · 8–9 Requisiten. Steht pro Clip auch in `DREHBUCH.md`.", "",
         "| Nr | Datei | Ordner | erledigt |", "|---|---|---|---|"]
    o += [f"| {n} | `{f}` | {d} | [ ] |" for n, _, f, d, *_ in R]
    o.append("")
    sec = {"2": "Figur und Banjo", "3": "Sets (leer, ohne Figur)", "4": "Requisiten"}
    cur = None
    for n, title, f, d, inp, hint, prompt in R:
        if n[0] != cur:
            cur = n[0]; o += ["---", "", f"## {cur}. {sec[cur]}", ""]
        o += [f"### {n} – {title}", "",
              f"**Speichern als:** `{d}\\{f}` · **Input:** " + (", ".join(f"`{i}`" for i in inp) if inp else "keins"), ""]
        if hint: o += [f"> {hint}", ""]
        o += ["```", prompt, "```", ""]
    (ROOT / "Drehbuch" / "Referenzbild-Prompts.md").write_text("\n".join(o), encoding="utf-8")
    print(len(R), "Prompts")

if __name__ == "__main__":
    main()
