"""Schritt 5: Storyboard „Channel 350 + Sumpf-Rave“ (Fassung 2: MiniMax H3, Ref2Video, 10-s-Clips)
-> Storyboard/storyboard.json, Storyboard/SHOTLISTE.md, Audio/Sxx_audio.wav, Audio/Vocals/Sxx_vocals.wav

Regeln (übernommen aus dem Pop-Beispielprojekt):
- Jeder Clip wird 10 s lang gerendert (1920x1080, 48 fps). Im Schnitt wird ab Clipsekunde 0 genommen,
  höchstens 9 s, damit mindestens 1 s Spielraum bleibt.
- Shots ohne eigenen Clip nehmen einen Ausschnitt aus einem anderen Clip (clip = "Sxx", von/bis in Clipsekunden).
- Audio je Clip: 10 s ab Shotbeginn, ohne Vorlauf. Lipsync-Clips bekommen nur den Lead-Vocal-Stem, alle anderen eine Instrumentalspur
  (Summe aller Stems ohne Lead Vocals; S02–S07 wurden noch mit dem Mix gerendert). Grund: Mit Gesang im Audio bewegt H3 das Maul.
- Zeiten im Stem-Raster (127 BPM ab 0,15 s). Die MP3 des Mixes läuft 0,029 s später als die Stems (gemessen per
  Kreuzkorrelation Drums/Vocals gegen Mix); der Mix-Ausschnitt wird deshalb um diesen Versatz verschoben.
"""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__import__("os").environ.get("MV_PROJEKT", ".")).resolve()  # Projektordner (Umgebungsvariable MV_PROJEKT); OUT = ROOT / "Storyboard"; AUD = ROOT / "Audio"
MIX = ROOT / "Song" / "The Lonely Banjo Man.mp3"
STEMS = ROOT / "Song" / "The Lonely Banjo Man Stems (127BPM)"; VOC = STEMS / "0 Lead Vocals.wav"
INST = sorted(f for f in STEMS.glob("*.wav") if not f.name.startswith("0 "))  # alle Stems ohne Lead Vocals
MIX_RENDERED = {"S03", "S07"}  # schon mit dem Mix gerendert, Audio bleibt so (S04/S05 am 14.11., S02/S06 am 21.11.2026 neu mit Instrumentalspur)
BAR = 240 / 127.0; OFFSET = 0.15; END = 238.52; MIX_DELAY = 0.029; CLIP_LEN = 10.0; MAX_USE = 9.0
bar_t = lambda n: round(OFFSET + (n - 1) * BAR, 2)
fmt = lambda t: f"{int(t // 60)}:{t % 60:05.2f}"

# Art: V = eigener KI-Clip · K = Komposit/Ausschnitt aus anderen Clips + Resolve · G = nur Grafik in Resolve
# lip: "" | spoken | chop | fx   ·   clip: None = eigener Clip; sonst (Clip-Nr, von, bis) in Clipsekunden
# start = Startbild (Picture 1), set/props = weitere Referenzbilder (Picture 7 ff.)
S = [
 # Nr,  T0, T1, Sektion, Sendung, Bild, Kamera, Art, lip, clip, start, set, props
 ("S01", 1, 4, "Intro", "Testbild", "Testbild CHANNEL 350 mit Banjo-Silhouette, leises Brummen, Sumpf-Atmo", "statisch, Röhrenflimmern", "G", "", None, None, None, []),
 ("S02", 5, 6, "Intro", "Das Wort zum Sumpf", "Bildrauschen, dann Totale: Joe im Ohrensessel vor dem Kamin, Banjo auf dem Schoß", "langsamer Push-in", "V", "", None, "S02_start.png", "SET_wort.png", []),
 ("S03", 7, 8, "Intro", "Das Wort zum Sumpf", "Close-up: „I'm da' Lonely Banjo Man…“ (Clipsekunde 1,4)", "statisch", "V", "spoken", None, "S03_start.png", "SET_wort.png", []),
 ("S04", 9, 12, "Intro", "Das Wort zum Sumpf", "Halbnah: Joe zupft ein paar Töne, schaut seufzend in die Kamera", "leichter Drift", "V", "", None, "S04_start.png", "SET_wort.png", []),
 ("S05", 13, 16, "Build-Up 1", "Sumpf-Wetter", "Joe vor der Bayou-Karte, zeigt mit dem Banjo-Hals auf die Bass-Front", "statisch", "V", "", None, "S05_start.png", "SET_wetter.png", ["PROP_wetterkarte.png"]),
 ("S06", 17, 18, "Build-Up 1", "Sumpf-Wetter", "Insert Karte: Pfeil rutscht, Filzwolken wackeln, ab Takt 18 (Bass) ruckt alles", "Ruck im Takt", "V", "", None, "S06_start.png", "SET_wetter.png", ["PROP_wetterkarte.png"]),
 ("S07", 19, 21, "Build-Up 1", "Sumpf-Wetter", "Studio bebt, Joe hält den Zylinder fest, Push-in bis Close-up: „Da' Lonely…“ (Clipsekunde 5,0)", "Push-in", "V", "chop", None, "S07_start.png", "SET_wetter.png", ["PROP_wetterkarte.png"]),
 ("S08", 22, 23, "Drop 1", "Disco Bayou", "Licht-Explosion: Untersicht, Glühwürmchen-Wirbel, Joe spielt hart", "Untersicht, Shake auf der Kick", "V", "", None, "S08_start.png", "SET_steg_disco.png", ["PROP_gluehwuermchen.png"]),
 ("S09", 24, 24, "Drop 1", "Disco Bayou", "Insert: Ochsenfrosch bläht die Kehle wie eine Bassbox", "Makro", "V", "", None, "S09_start.png", "SET_steg_disco.png", ["PROP_frosch.png"]),
 ("S10", 25, 26, "Drop 1", "Disco Bayou", "Close-up: „Banjo Man!“ (Clipsekunde 1,4) und die zerhackten Wiederholungen", "statisch, Licht pulsiert", "V", "chop", None, "S10_start.png", "SET_steg_disco.png", ["PROP_gluehwuermchen.png"]),
 ("S11", 27, 29, "Drop 1", "Disco Bayou", "Totale Steg: Joe stampft im Takt, Seerosen leuchten, Bläser-Stabs", "seitliche Fahrt", "V", "", None, "S11_start.png", "SET_steg_disco.png", ["PROP_gluehwuermchen.png"]),
 ("S12", 30, 33, "Groove", "Kochen mit Benjoe", "Halbtotale Küche: Joe am Herd spielt, Krebse winken aus dem Topf", "statisch", "V", "", None, "S12_start.png", "SET_kueche.png", ["PROP_krebse.png"]),
 ("S13", 34, 37, "Groove", "Kochen mit Benjoe", "Topf von oben: Krebse tanzen; Takt 37 (Fill, Clipsekunde 5,7): Deckel fliegt, Dampfwolke", "Draufsicht", "V", "", None, "S13_start.png", "SET_kueche.png", ["PROP_krebse.png"]),
 ("S14", 38, 41, "Groove", "Kochen mit Benjoe", "Joe rührt mit dem Banjo-Hals, probiert vom Holzlöffel, verzieht das Gesicht", "Halbnah", "V", "", None, "S14_start.png", "SET_kueche.png", ["PROP_krebse.png"]),
 ("S15", 42, 44, "Groove", "Kochen mit Benjoe", "Krebse springen aus dem Topf, Joe jagt sie um den Herd", "Totale", "V", "", None, "S15_start.png", "SET_kueche.png", ["PROP_krebse.png"]),
 ("S16", 45, 48, "Breakdown + Spoken", "Spätfilm (S/W)", "Joe allein auf dem Steg im Mondnebel, Bluesharp (wird in Resolve S/W)", "langsame Fahrt auf ihn zu", "V", "", None, "S16_start.png", "SET_steg_nacht.png", []),
 ("S17", 49, 50, "Breakdown + Spoken", "Spätfilm (S/W)", "Close-up: „I'm da' Lonely Banjo Man…“ (ab Clipsekunde 0,0), wird S/W", "statisch", "V", "spoken", None, "S17_start.png", "SET_steg_nacht.png", []),
 ("S18", 51, 53, "Break", "Sendestörung", "Makro der Filzhände am Banjo, Bild zerfällt in Rauschen und Testbild (Resolve)", "Makro", "V", "", None, "S18_start.png", "SET_steg_nacht.png", ["BANJOE_haende.png"]),
 ("S19", 54, 55, "Build-Up 2", "Teleshopping", "Joe präsentiert das „Einsamkeits-Banjo, nur 3 Dollar!“", "statisch", "V", "", None, "S19_start.png", "SET_teleshop.png", []),
 ("S20", 56, 57, "Build-Up 2", "Teleshopping", "Countdown 8 … 4 … 2 … 1 (Resolve) über dem weiterlaufenden Teleshopping-Clip", "Schnitte im Takt", "K", "", ("S19", 3.78, 7.56), None, None, []),
 ("S21", 58, 61, "Drop 2", "Disco Bayou", "Joe auf dem Wellblechdach der Bude, darunter pulsiert der Sumpf", "Kranfahrt nach oben", "V", "", None, "S21_start.png", "SET_steg_disco.png", ["PROP_gluehwuermchen.png"]),
 ("S22", 62, 65, "Drop 2", "Disco Bayou", "Tanz auf dem Steg, Moos zuckt als Laser-Vorhang", "frontal, leichtes Kreisen", "V", "", None, "S22_start.png", "SET_steg_disco.png", ["PROP_gluehwuermchen.png"]),
 ("S23", 66, 69, "Drop 2 – Variation", "Zapping", "Je 1 Takt aus Wetter, Küche, Teleshopping, Disco Bayou, dazwischen Rauschen", "Zapping", "K", "", ("S05+S12+S19+S22", 7.56, 9.0), None, None, []),
 ("S24", 70, 72, "Drop 2 – Variation", "Disco Bayou", "Close-ups im Takt: Stiefel stampfen auf den Planken, Hutkrempe wippt", "Makro", "V", "", None, "S24_start.png", "SET_steg_disco.png", ["PROP_gluehwuermchen.png"]),
 ("S25", 73, 76, "Drop 2 – Var. / Chop-Break", "Nachrichten", "Joe am Nachrichtenpult: „Lonely!“ (Clipsekunde 0,5) … „Lonely!“ (5,5), Laufschrift in Resolve", "statisch", "V", "chop", None, "S25_start.png", "SET_news.png", []),
 ("S26", 77, 78, "Vocal-Chop-Break", "Nachrichten", "„Lonely Banjo Man…“ (Clipsekunde 1,7): ernst in die Kamera, Archivfotos in Resolve", "Push-in", "V", "chop", None, "S26_start.png", "SET_news.png", []),
 ("S27", 79, 81, "Vocal-Chop-Break", "Nachrichten", "Drums weg: Studiolicht geht aus, nur Spot auf Joe, dann Crash-Zoom auf „Banjo Man“", "statisch → Crash-Zoom", "V", "chop", None, "S27_start.png", "SET_news.png", []),
 ("S28", 82, 83, "Extended Instrumental A", "Werbeblock", "Spot „Zylinder-Spray“: Joe sprüht seinen Hut glänzend", "Werbe-Look", "V", "", None, "S28_start.png", None, ["PROP_spraydose.png"]),
 ("S29", 84, 85, "Extended Instrumental A", "Werbeblock", "Spot „Bart-Kamm deluxe“: Joe kämmt den Bart mit einem riesigen goldenen Kamm", "Werbe-Look", "V", "", None, "S29_start.png", None, ["PROP_kamm.png"]),
 ("S30", 86, 89, "Extended Instrumental A", "Disco Bayou", "Silhouette gegen den Mond, Wasserfontänen im Takt", "Gegenlicht", "V", "", None, "S30_start.png", "SET_steg_disco.png", []),
 ("S31", 90, 92, "Extended Instrumental B", "Disco Bayou", "Totale: der ganze Sumpf als Club, Glühwürmchen-Wirbel, Joe klein auf dem Steg", "Drohnen-artige Fahrt", "V", "", None, "S31_start.png", "SET_steg_disco.png", ["PROP_gluehwuermchen.png"]),
 ("S32", 93, 95, "Extended Instrumental B", "Senderjingle", "Stimm-Effekte (2:55–3:00) als Jingle: Joe winkt im Takt vor blauem Studiohintergrund, Maul bleibt zu (Sichtung 21.11.), Logo in Resolve", "statisch", "V", "", None, "S32_start.png", "SET_jingle.png", []),
 ("S33", 96, 99, "Extended Instrumental B", "Disco Bayou", "Joe tanzt durch das Seerosen-Licht, Fontänen, Bläser-Stabs", "Kreisfahrt", "V", "", None, "S33_start.png", "SET_steg_disco.png", ["PROP_gluehwuermchen.png"]),
 ("S34", 100, 103, "Extended Instrumental B", "Disco Bayou", "Close-up-Montage je 1 Takt: Maul (S10), Frosch (S09), Hände (S18), Stiefel (S24)", "Schnitte im Takt", "K", "", ("S10+S09+S18+S24", 3.78, 5.67), None, None, []),
 ("S35", 104, 105, "Break vor Final Drop", "Sendestörung", "Bild fällt auf einen weißen Punkt zusammen", "Grafik", "G", "", None, None, None, []),
 ("S36", 106, 109, "Final Drop", "Alle Kanäle", "3×3-Fernseherwand: alle Sendungen gleichzeitig", "statisch", "K", "", ("alle", 0, 7.56), None, None, []),
 ("S37", 110, 113, "Final Drop", "Disco Bayou", "Joe springt vom Steg ins seichte Wasser, steht bis zur Hüfte drin und spielt weiter (Dip ab Clipsekunde 3,8)", "Zeitlupe → Echtzeit", "V", "", None, "S37_start.png", "SET_steg_disco.png", ["PROP_gluehwuermchen.png"]),
 ("S38", 114, 116, "Final Drop", "Disco Bayou", "Nur Bass + Drums: Joe im Wasser, Fontänen, Glühwürmchen, der Sumpf tobt", "Untersicht, Schnitte im Takt", "V", "", None, "S38_start.png", "SET_steg_disco.png", ["PROP_gluehwuermchen.png"]),
 ("S39", 117, 118, "Final Drop", "Disco Bayou", "Letzte Totale aus dem Sumpf-Club (Ausschnitt aus S31)", "Fahrt", "K", "", ("S31", 5.67, 7.56), None, None, []),
 ("S40", 119, 119, "Outro", "Wohnzimmer", "Rückfahrt vom Fernsehbild: wir sind in der Bude, Joe von hinten auf dem Sofa; am Clipende drückt er die Fernbedienung, der Fernseher geht aus", "Zoom-out", "V", "", None, "S40_start.png", "SET_wohnzimmer.png", ["BANJOE_ruecken.png", "PROP_fernseher.png"]),
 ("S41", 120, 122, "Outro", "Wohnzimmer", "Joe auf dem Sofa spricht leise mit: „I'm da' Lonely Banjo Man…“ (Clipsekunde 1,4)", "Halbnah von der Seite", "V", "spoken", None, "S41_start.png", "SET_wohnzimmer.png", ["PROP_fernseher.png"]),
 ("S42", 123, 123, "Outro", "Wohnzimmer", "Ein Glühwürmchen landet auf der Hutkrempe, kleines Lächeln (Schnitt bei 3:52,0)", "Close-up", "V", "", None, "S42_start.png", "SET_wohnzimmer.png", ["PROP_gluehwuermchen.png"]),
 ("S43", 124, 126, "Outro", "Sendeschluss", "Schlussakzent 3:52,0: Joe schaltet aus, weißer Punkt erlischt (Ausschnitt aus S40 + Resolve)", "statisch", "K", "", ("S40", 3.0, 9.0), None, None, []),
]
CUT_AT = {"S43": 232.0}   # Sonderschnitt: Schlussakzent liegt nicht auf einem Taktanfang

def build():
    rows, last = [], 0
    for nr, b0, b1, sec, send, bild, kam, art, lip, clip, start, setp, props in S:
        assert b0 == last + 1, f"Lücke oder Überlappung vor {nr}"; last = b1
        t0 = CUT_AT.get(nr, bar_t(b0)); t1 = END if b1 == 126 else bar_t(b1 + 1)
        nxt = next((n for n, *_ in S if n > nr), None)
        if nxt in CUT_AT: t1 = CUT_AT[nxt]
        d = round(t1 - t0, 2)
        if art == "V": assert d <= MAX_USE, f"{nr} zu lang ({d} s)"
        rows.append(dict(nr=nr, takt_von=b0, takt_bis=b1, start=round(t0, 2), ende=round(t1, 2), dauer=d, sektion=sec,
                         sendung=send, bild=bild, kamera=kam, art=art, lipsync=lip,
                         quelle=None if clip is None else dict(clip=clip[0], von=clip[1], bis=clip[2]),
                         startbild=start, set=setp, props=props,
                         audio=None if art != "V" else (f"Audio/Vocals/{nr}_vocals.wav" if lip else f"Audio/{nr}_audio.wav" if nr in MIX_RENDERED
                                                               else f"Audio/Instrumental/{nr}_inst.wav")))
    assert last == 126
    return rows

def cut_audio(rows):
    (AUD / "Vocals").mkdir(parents=True, exist_ok=True)
    for r in rows:
        if not r["audio"]: continue
        if "Instrumental" in r["audio"]:  # Stems ohne Gesang summieren, damit H3 keinen Gesang „sieht“
            (AUD / "Instrumental").mkdir(exist_ok=True); cmd = ["ffmpeg", "-v", "error", "-y"]
            for f in INST: cmd += ["-ss", f"{r['start']:.3f}", "-t", f"{CLIP_LEN:.3f}", "-i", str(f)]
            cmd += ["-filter_complex", f"amix=inputs={len(INST)}:normalize=0,alimiter=limit=0.95,apad=whole_dur={CLIP_LEN}",
                    "-t", f"{CLIP_LEN:.3f}", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(ROOT / r["audio"])]
            subprocess.run(cmd, check=True); continue
        src, ss = (VOC, r["start"]) if r["lipsync"] else (MIX, r["start"] + MIX_DELAY)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", str(src), "-t", f"{CLIP_LEN:.3f}",
                        "-af", f"apad=whole_dur={CLIP_LEN}", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le",
                        str(ROOT / r["audio"])], check=True)

def write(rows):
    OUT.mkdir(exist_ok=True)
    (OUT / "storyboard.json").write_text(json.dumps({"konzept": "Channel 350 + Sumpf-Rave", "fassung": 2, "bpm": 127,
        "clip": {"laenge_s": CLIP_LEN, "max_nutzung_s": MAX_USE, "fps": 48, "aufloesung": "1920x1080"},
        "mix_versatz_s": MIX_DELAY, "shots": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    md = ["# Shotliste – Channel 350 + Sumpf-Rave (Fassung 2: MiniMax H3, Ref2Video)", "",
          "Erzeugt von `_tools/scripts/build_storyboard.py`. Schnitte auf Taktanfängen (127 BPM, Raster ab 0,15 s, Stem-Zeit).",
          "Jeder eigene Clip wird **10 s** gerendert (1920×1080, 48 fps); genutzt wird ab Clipsekunde 0, höchstens 9 s.",
          "Art: **V** = eigener KI-Clip · **K** = Ausschnitt/Komposit aus anderen Clips · **G** = Grafik in Resolve.", "",
          "| Nr | Takte | Im Song | Dauer | Sendung | Bild | Kamera | Art | Lipsync | Quelle / Audio |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        src = r["audio"].split("/")[-1] if r["audio"] else (f"{r['quelle']['clip']} {r['quelle']['von']}–{r['quelle']['bis']} s" if r["quelle"] else "–")
        md.append(f"| {r['nr']} | {r['takt_von']}–{r['takt_bis']} | {fmt(r['start'])}–{fmt(r['ende'])} | {r['dauer']:.2f} s | {r['sendung']} | {r['bild']} | {r['kamera']} | {r['art']} | {r['lipsync']} | {src} |")
    n = {a: sum(1 for r in rows if r['art'] == a) for a in "VKG"}
    lips = [r['nr'] for r in rows if r['lipsync']]
    md += ["", f"**Summe:** {len(rows)} Shots · **{n['V']} Clips zu rendern** · {n['K']} Ausschnitte/Komposits · {n['G']} Grafiken · Lipsync in {len(lips)} Clips ({', '.join(lips)})"]
    (OUT / "SHOTLISTE.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(len(rows), n, lips, max(r['dauer'] for r in rows if r['art'] == 'V'))

if __name__ == "__main__":
    rows = build(); write(rows)
    if "--audio" in sys.argv: cut_audio(rows); print("Audio geschnitten")
