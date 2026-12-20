"""Schreibt die Szenenbeschreibungen (Creative Brief für den H3 Prompt Writer, Modus Reference) nach Drehbuch/szenen/Sxx.md.
Gemeinsame Abschnitte (Referenzbilder, Figur, Banjo, Puppen-Bewegung, Lipsync, AVOID) kommen aus diesem Skript, damit sie in allen
Szenen gleich sind. Pro Shot stehen hier nur Handlung, Kamera, Licht und Audio-Timing."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from h3_refs import pictures, MIX_RENDERED, NO_JOE
from szenen_s08_s42 import NEW

ROOT = Path(__import__("os").environ.get("MV_PROJEKT", ".")).resolve()  # Projektordner (Umgebungsvariable MV_PROJEKT); OUT = ROOT / "Drehbuch" / "szenen"
SB = {s["nr"]: s for s in json.loads((ROOT / "Storyboard" / "storyboard.json").read_text(encoding="utf-8"))["shots"]}
ROLE = {
 "BANJOE_portrait.png": "frontal head-and-shoulders portrait of the puppet Banjo Joe, mouth closed. Main reference for his face: felt colour, eyes, eyebrows, nose, beard, hat.",
 "BANJOE_ganzkoerper.png": "full-body front view of Banjo Joe without banjo. Reference for his body proportions and the complete costume down to the boots.",
 "BANJOE_mit_banjo.png": "Banjo Joe playing his banjo. Reference for how he holds the banjo and for the size of the banjo relative to his body.",
 "BANJO.png": "the banjo alone. Reference for the instrument in every detail.",
 "BANJOE_mund.png": "the same portrait with the hinged puppet mouth wide open (red felt inside, pink felt tongue). Reference for how the mouth looks when it opens.",
 "BANJOE_ruecken.png": "Banjo Joe seen from behind. Reference for the back of the hat, hair and overalls.",
 "BANJOE_haende.png": "macro of his felt hands on the banjo. Reference for the hands and how they touch the strings.",
 "PROP_wetterkarte.png": "the hand-painted weather map alone. Reference for the map, felt clouds, lightning bolt and purple arrow.",
 "PROP_frosch.png": "the swamp bullfrog alone: a warty brown-olive bullfrog, once with a normal throat and once with the throat inflated into a glowing balloon. Reference for the frog.",
 "PROP_gluehwuermchen.png": "a single firefly: small felt body, organza wings, glowing abdomen. Reference for every firefly in the clip.",
 "PROP_krebse.png": "the red felt crayfish alone. Reference for the crayfish: colour, claws, eyes, size.",
 "PROP_spraydose.png": "the striped, dented spray can alone, without any text. Reference for the can.",
 "PROP_kamm.png": "the giant golden comb with the ornate handle alone. Reference for the comb.",
 "PROP_fernseher.png": "the old wooden TV set with knobs and antennas alone. Reference for the TV.",
}
SET_ROLE = "the empty set without any character. Reference for the whole room, also the parts outside the start frame: furniture, props, colours and light."

IDENTITY = """IDENTITY – BANJO JOE (the only character, <Picture 2> to <Picture JOE_LAST>)
A handcrafted hand-and-rod puppet made of felt, a 1970s TV variety show puppet, NOT a human and NOT a CGI cartoon. Warm yellow-orange fuzzy felt skin (never ochre, brown or skin-coloured), two big white ping-pong-ball eyes with black pupils that do not blink, thick dark felt eyebrows, a small round felt nose, a short shaggy salt-and-pepper beard and moustache made of fake fur, grey hair at the sides, small felt ears. A battered, frayed black top hat with a torn brown leather band; the hat never falls off, never changes shape. Olive-green work shirt with rolled-up sleeves, faded blue denim bib overalls with brass buckles and frayed burlap patches on both knees, rolled cuffs, scuffed brown leather work boots. Soft mitten-like felt hands exactly as in the references. Same proportions as <Picture 3> in every frame."""

BANJO = """BANJO (<Picture 5>)
Exactly the banjo from <Picture 5> in every frame: an old worn five-string resonator banjo, dark brown wooden resonator back, stained yellowed parchment-like head, dull worn nickel hooks and armrest, light wooden bridge, dark neck with small pearl dots, dark scalloped headstock with four pegs and the fifth peg on the side of the neck. It keeps its size and shape, does not bend, does not multiply, does not turn into a guitar."""

PUPPET = """PUPPET MOTION
He moves like a real puppet operated by a puppeteer below the frame: slightly stiff, a little bouncy, head and torso move as one piece, arms swing from the shoulder, small natural wobbles. Felt and fur react softly to movement. No human facial muscles, no wrinkles, no lip shapes: the face itself never deforms, only the hinged mouth opens and closes. The eyes stay round and fixed; he looks around by turning the whole head. No puppeteer, no hands, no rods visible."""

LIP_SPEECH = """LIP SYNC – HINGED PUPPET MOUTH (<Audio 1>, <Picture 6>)
This is a classic hand puppet with a hinged mouth, not human lips. While the voice in <Audio 1> is audible, the lower jaw with the beard drops open and snaps closed in the rhythm of the syllables, about one open-close per syllable, wide open on stressed and held vowels, showing the red felt inside and the pink felt tongue as in <Picture 6>. The upper head stays steady. On a held last word the mouth stays open until the voice ends, then closes at once: it never stays open in silence and never starts before the voice. Whenever there is no voice, the mouth is fully closed and completely still – no chewing, no trembling, no silent mouthing."""

LIP_NONE = """MOUTH
There is no singing or speaking in this clip. The hinged puppet mouth stays fully closed and still for the whole clip, except for a tiny relaxed movement if he reacts. Never sing, never mouth words to the music."""

MOUTH_TXT = {
 "closed": "The hinged puppet mouth is closed in <Picture 1> and stays fully closed and still for the whole clip.",
 "open": "In <Picture 1> his hinged mouth is open in a happy cheer. It stays frozen in exactly this open position for the whole clip, like a puppet with a fixed grin.",
 "as_start": "The hinged puppet mouth keeps exactly the position it has in <Picture 1> for the whole clip and does not move.",
}

def mouth_block(kind):
    return ("MOUTH – NO LIP SYNC\nThere is no singing or speaking in this clip and <Audio 1> contains no voice at all. " + MOUTH_TXT[kind] +
            " It never snaps open and shut, never chews, never mouths words or sings along to the music. Expressions come only from the eyebrows, head and body.")

NO_JOE_BLOCK = """NO CHARACTER
Banjo Joe does not appear in this clip, not even partly: no puppet, no hands, no banjo, no person at the edge of the frame. Only the animal, the set and the props.

ANIMAL MOTION
The animal is a real-looking handmade practical prop in a filmed puppet show: textured skin, wet sheen, small mechanical movements, no cartoon face, no human expressions."""

AUDIO_INST = """AUDIO
<Audio 1> = 10 seconds of the instrumental of the song (swamp country banjo over a tech house beat, 127 BPM). There is no voice in it. It is the soundtrack of the clip and gives the rhythm: movements follow the beat. Do not add new sounds, voices or music."""

AUDIO_MIX = """AUDIO
<Audio 1> = 10 seconds of the song mix (swamp country banjo over a tech house beat, 127 BPM, no vocals in this part). It is the soundtrack of the clip and gives the rhythm: small movements may follow the beat. Do not add new sounds, voices or music."""

def audio_vocal(timing):
    return ("AUDIO\n<Audio 1> = the clean lead vocal track only, no music: a deep, raspy Southern male voice. It is the complete soundtrack and the exact lip-sync reference. Do not add music, sounds or other voices.\n\n"
            "AUDIO TIMING (measured on <Audio 1>)\n" + timing)

STYLE_TV = "Practical 1970s TV studio set, flat warm TV lighting, real materials (felt, fur, denim, wood, stone), 35mm film grain, cinematic but real, like a filmed puppet show. 1920x1080, 48 fps, smooth motion."

def avoid(extra="", last=6, lip=True, nojoe=False):
    if nojoe:
        return ("AVOID\nany puppet or person, Banjo Joe, a banjo, hands, CGI or cartoon look, text, letters, logos, captions, flickering, morphing" + (", " + extra if extra else "") + ".")
    mouth = "mouth moving without voice" if lip else "the mouth opening and closing, talking, singing, chewing"
    return ("AVOID\nhuman skin or human face, CGI or cartoon look, ochre or brown felt, a bigger nose or longer beard than in <Picture 2>, blinking or changing eyes, "
            f"lip shapes or teeth, {mouth}, the hat falling off, a second banjo, a guitar instead of the banjo, extra fingers, visible puppeteer or rods, "
            f"text, letters, logos, captions, copying the grey studio background of <Picture 2> to <Picture {last}>, flickering, morphing" + (", " + extra if extra else "") + ".")

def refs(s):
    pics = [("start frame " + s["startbild"], None)]
    for _, n in pictures(s)[1:]:
        pics.append((n, SET_ROLE if n.startswith("SET_") else ROLE[n]))
    lines = ["REFERENCE IMAGES (always loaded in this order)"]
    for i, (name, role) in enumerate(pics, 1):
        if role is None:
            lines.append(f"<Picture {i}> = {name}: the opening frame of the video. Only source for framing, camera position, " + ("where the animal sits" if s["nr"] in NO_JOE else "where Banjo Joe sits or stands") + f", light, colours and background at the start.")
        else:
            lines.append(f"<Picture {i}> = {name}: {role}")
    who = "the set and the props" if s["nr"] in NO_JOE else "Joe, the banjo, the set and the props"
    lines.append(f"<Picture 2> to <Picture {len(pics)}> only define what {who} look like. They never change the framing of <Picture 1>; ignore their grey studio background, their flat light and their poses.")
    return "\n".join(lines)

S = {
 "S02": dict(title="DAS WORT ZUM SUMPF – WIDE SHOT, PLAYING WITH BOTH HANDS", lip=None,
   summary="Late at night on the shabby local TV station CHANNEL 350. A solemn little segment called „The Word from the Swamp“: Banjo Joe sits alone in a worn green wingback armchair in front of a crackling stone fireplace and plays a slow, lonely tune on his banjo with both hands, looking a little lonely into the camera. Calm, warm, slightly melancholic, a little funny in its seriousness.",
   action="0.0–4.0s: As in <Picture 1>, Joe sits upright in the armchair and plays: his left felt hand grips the banjo neck and clearly frets the strings, changing its grip once per bar; his right felt hand picks the strings near the bridge in slow, steady movements in time with the beat. Both hands stay on the banjo and keep playing. He looks into the camera.\n4.0–7.0s: He keeps playing with both hands, tilts his head slightly to one side and glances down at the left hand on the neck for a moment.\n7.0–10.0s: He looks back up into the camera with a calm, slightly sad expression while both hands keep playing softly. The fire keeps flickering, the oil lamp on the side table glows.",
   camera="Wide frontal shot as in <Picture 1>. Very slow, steady push-in, about 10 percent closer by the end. Eye-level, smooth, no shake, no cuts.",
   light="Warm firelight from the fireplace behind and to the right, soft amber fill from the front, the oil lamp glows. Fire flickers naturally and lights his felt from the side.",
   extra="the left hand lying flat on the banjo head, playing with only one hand, the hands resting still, fast strumming"),
 "S03": dict(title="DAS WORT ZUM SUMPF – CLOSE-UP, SPOKEN LINE (LIP SYNC)", lip="speech",
   timing="0.0–1.5s: silence, mouth fully closed, Joe looks into the camera.\n1.5–4.9s: Joe speaks slowly in a deep, raspy drawl: \"I'm da' Lonely Banjo Man…\" – roughly „I'm“ 1.5–1.85s, „da'“ 1.85–2.0s, „Lonely“ 2.0–2.45s, „Banjo“ 2.45–3.0s, „Man…“ 3.0–4.9s held and fading.\n4.9–10.0s: silence, mouth fully closed and still.",
   summary="The emotional first line of the song. Close-up of Banjo Joe in his green wingback armchair by the fireplace. He looks straight into the camera and speaks his line slowly and heavily, like a lonely old man telling the truth about himself.",
   action="0.0–1.5s: Joe looks into the camera exactly as in <Picture 1>, mouth closed, a tiny breath.\n1.5–3.0s: He speaks „I'm da' Lonely Banjo“ with slow, heavy jaw movements, his head lowers very slightly on „Lonely“.\n3.0–4.9s: On the long „Man…“ the mouth stays open and slowly closes as the voice fades; his eyebrows sink a little, he looks melancholic.\n4.9–10.0s: Mouth closed. He holds the look into the camera, then turns his head very slightly towards the fire and back. Small breathing wobble only.",
   camera="Frontal close-up from the chest up as in <Picture 1>, static, eye-level. The top of the banjo neck stays at the bottom edge of the frame. No zoom, no shake.",
   light="Warm firelight from the side, the fireplace softly blurred in the background, the face evenly lit so the mouth is always clearly visible.",
   extra="smiling or grinning while speaking, speaking before 1.5s or after 4.9s"),
 "S04": dict(title="DAS WORT ZUM SUMPF – PLAYING A FEW NOTES", lip=None,
   summary="After his line, Banjo Joe picks a few slow notes on his banjo in the armchair by the fireplace and sighs. A quiet, lonely moment before the beat kicks in.",
   action="0.0–2.0s: As in <Picture 1>, Joe sits in the armchair, banjo in playing position, looking down at the strings.\n2.0–6.0s: His right felt hand picks the strings near the bridge in slow, gentle movements in time with the music, his left hand rests on the neck. His head nods very slightly with the beat.\n6.0–8.0s: He stops, lifts his head and looks into the camera with a silent sigh: only his shoulders rise and drop, the mouth stays closed.\n8.0–10.0s: He looks back down at the banjo and starts picking again, slowly.",
   camera="Wide shot from a slight angle as in <Picture 1>. Very slow drift to the right, about 5 percent. Smooth, eye-level.",
   light="Warm firelight from the fireplace, the oil lamp glows on the side table, soft amber fill.",
   extra="fast strumming, the banjo changing position"),
 "S05": dict(title="SUMPF-WETTER – THE BASS FRONT, PLAYING", lip=None,
   summary="The cheap late-night weather report of CHANNEL 350. Banjo Joe is the weatherman. He stands next to a hand-painted swamp map on an easel and plays his banjo with both hands to the building beat, while he warns very seriously about the approaching „bass front“, the purple felt arrow, by nodding and turning towards it.",
   action="0.0–2.5s: As in <Picture 1>, Joe stands to the right of the map with the banjo in playing position and plays: his left felt hand frets the strings on the neck, his right felt hand strums near the bridge in time with the beat. He looks seriously into the camera.\n2.5–5.0s: Still playing with both hands, he turns his head and upper body towards the map and nods importantly at the purple felt arrow on the beat. The banjo stays in front of his body in playing position and never touches the map.\n5.0–7.5s: He turns back to the camera and strums a little harder as the beat builds, eyebrows raised, both hands keep playing.\n7.5–10.0s: One felt cloud on the map wobbles slightly; Joe glances at it from the corner of his eye while he keeps playing, then looks back to the camera.",
   camera="Medium-wide frontal shot as in <Picture 1>, static, eye-level, like a fixed 1970s TV studio camera.",
   light="Flat, bright studio light, wood-paneled wall, the floor lamp on the right glows.",
   extra="using the banjo as a pointer, touching the map with the banjo, playing with only one hand, the hands resting still, writing on the map, the map changing, the arrow moving by itself"),
 # 21.11.2026 neu: Joe darf am rechten Rand auftauchen, aber immer mit Zylinder (Sichtung: „Der Hut von Joe fehlt“)
 "S06": dict(title="SUMPF-WETTER – INSERT OF THE MAP", lip=None,
   summary="Close insert of the weather map. The bass is coming: in the rhythm of the music, the felt clouds wobble and the purple felt arrow slips down a little, while the tip of Joe's banjo neck taps it. The map fills almost the whole frame; Banjo Joe stands just outside it on the right and may lean into the right edge of the frame – always wearing his battered black top hat.",
   action="0.0–2.0s: As in <Picture 1>: the map fills the frame, the dark banjo headstock rests on the purple arrow at the right edge.\n2.0–3.8s: The banjo tip taps the arrow twice in time with the beat. The felt clouds start to tremble slightly.\n3.8–6.0s: With a deep bass hit the whole map jolts once, the arrow slips a few centimetres down at an angle, the lightning bolt tilts. Joe leans in from the right edge to look at the arrow: only his head with the black top hat and one shoulder are visible at the edge, the map stays in the centre.\n6.0–10.0s: The map keeps shaking softly in the rhythm of the bass, one small cloud slides a little; Joe nods seriously at the edge of the frame, his top hat firmly on his head, then the banjo tip pulls back to the right.",
   camera="Static close insert as in <Picture 1>, frontal. A tiny camera shake on each bass hit, otherwise no movement. The map stays the centre of the picture.",
   light="Flat bright studio light, even on the map.",
   extra="Joe without his top hat, a bare head, Joe covering the map, any text or letters on the map, the map tearing"),
 "S07": dict(title="SUMPF-WETTER – THE STUDIO SHAKES (LIP SYNC)", lip="speech",
   timing="0.0–4.8s: no voice, only silence on the vocal track. Joe's mouth is fully closed.\n4.8–6.6s: Joe sings/shouts the chopped line \"Da' Lonely…\" – „Da'“ 4.8–5.1s, „Lonely…“ 5.1–6.6s, wide open on „Lo-“ and held.\n6.6–10.0s: silence, mouth closed.",
   summary="The bass front reaches the studio. Banjo Joe holds his top hat with one hand while the studio shakes, the map tilts and a felt cloud falls off. The camera pushes in until he is in a close-up and he calls out „Da' Lonely…“ right before the first drop.",
   action="0.0–2.0s: As in <Picture 1>: Joe stands next to the weather map, one felt hand holds his top hat on his head, the banjo in the other hand, he looks up surprised. The studio shakes.\n2.0–4.8s: The shaking grows with the beat, dust trickles from above, the felt cloud keeps falling, Joe looks from the map to the camera, holding his hat tight. Mouth closed.\n4.8–6.6s: In close-up he calls out \"Da' Lonely…\" with the hinged mouth wide open on „Lonely“, eyebrows raised.\n6.6–10.0s: Mouth closes, he stares into the camera with wide eyes as everything shakes, the light flickers once.",
   camera="Starts as the medium shot of <Picture 1>, with a slightly tilted, shaking camera. From 2.0s a steady push-in, reaching a close-up of his head and shoulders at about 4.8s, then static close-up until the end.",
   light="Flat studio light that flickers once or twice, dust in the air.",
   extra="singing before 4.8s, the hat falling off, the easel collapsing on Joe"),
}

S.update(NEW)

def build(nr):
    s = SB[nr]; d = S[nr]; pics = pictures(s); old = nr in MIX_RENDERED; nojoe = nr in NO_JOE
    joe_last = max(i for i, (_, n) in enumerate(pics, 1) if n.startswith("BANJOE_") or n == "BANJO.png") if not nojoe else 0
    parts = [f"SHOT {nr} – {d['title']}", f"Start frame: {s['startbild']}", "Duration: 10 seconds.", "", refs(s), ""]
    parts += [audio_vocal(d["timing"]) if d["lip"] else (AUDIO_MIX if old else AUDIO_INST), ""]
    parts += ["SCENE SUMMARY", d["summary"], "", "ACTION (timed)", d["action"], "", "CAMERA", d["camera"] + " The whole clip is one continuous shot, no cuts.", ""]
    if nojoe:
        parts += [NO_JOE_BLOCK, ""]
    else:
        mouth = LIP_SPEECH if d["lip"] else (LIP_NONE if old else mouth_block(d.get("mouth", "closed")))
        # Bildnummern aus der echten Ladereihenfolge (S15 ohne Ganzkörper-Bild verschiebt sie)
        idx = {n: i for i, (_, n) in enumerate(pics, 1)}
        body = idx.get("BANJOE_ganzkoerper.png", idx.get("BANJOE_mit_banjo.png", 3))
        ident = IDENTITY.replace("JOE_LAST", str(joe_last)).replace("Same proportions as <Picture 3>", f"Same proportions as <Picture {body}>")
        banjo = BANJO.replace("<Picture 5>", f"<Picture {idx.get('BANJO.png', 5)}>")
        parts += [mouth, "", PUPPET, "", ident, "", banjo, ""]
    parts += ["LIGHT AND LOOK", d["light"] + " " + STYLE_TV, "", "SOUND", "The only sound is <Audio 1>. No added sound effects, no room tone, no foley.", "",
              avoid(d.get("extra", ""), joe_last if not old else 6, bool(d["lip"]) or old, nojoe)]
    return "\n".join(parts)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    # S02–S07 sind schon gerendert: ihre Szenen nur mit --all neu schreiben
    want = [a for a in sys.argv[1:] if not a.startswith("--")] or [n for n in S if "--all" in sys.argv or n not in MIX_RENDERED]
    for nr in want:
        t = build(nr); (OUT / f"{nr}.md").write_text(t, encoding="utf-8")
        print(nr, len(t), "Zeichen")
