"""Storyboard/shots.json -> storyboard.json, SHOTLISTE.md; mit --audio auch die Audio-Schnitte je Clip.

Ein Shot:
 {"nr": "S01", "takt_von": 1, "takt_bis": 4,          oder "start": 0.0, "ende": 7.6 (Sekunden, geht immer)
  "sektion": "Intro", "szene": "Küche", "bild": "Was passiert", "kamera": "Totale, statisch",
  "art": "V",                                          V = eigener KI-Clip, K = Ausschnitt aus anderen Clips, G = Grafik im Schnitt
  "figuren": ["LISA"], "lipsync": "LISA",              lipsync: singende Figur, sonst weglassen
  "set": "SET_kueche", "props": ["PROP_topf"],         set auch als Liste: ["SET_kueche", "SET_kueche_gegen"] (Haupt- und Gegenansicht)
  "zweck": "zeigt, dass sie allein ist",               warum es den Shot gibt
  "groesse": "nah",                                    totale, halbtotale, halbnah, nah, gross, detail
  "blick": "rechts",                                   links, rechts, kamera, weg
  "bewegung": "links>rechts",                          Laufrichtung im Bild, sonst weglassen
  "nach": {"shot": "S07", "zustand": "Lampe ist aus"}, was aus einem früheren Shot sichtbar bleiben muss
  "stimme_ab_s": 1.4,                                  bei Lipsync: Stimmeinsatz in Clipsekunden
  "audio": "Song/stems/lisa.wav",                      optional: eigene Gesangsspur nur dieser Person
  "quelle": {"clip": "S03", "von": 2, "bis": 4},       nur bei K
  "post": "grünes Licht"}                              Effekt, der erst in Resolve kommt"""
import re
import subprocess
import sys

import mv


WERTE = {"groesse": ("totale", "halbtotale", "halbnah", "nah", "gross", "detail"), "blick": ("links", "rechts", "kamera", "weg"), "bewegung": ("links>rechts", "rechts>links")}


def anschluesse(rows):
    """Hinweise zu Zweck, Blick, Laufrichtung und Zustand. Nichts davon bricht ab, der Nutzer entscheidet."""
    m, platz = [], {r["nr"]: i for i, r in enumerate(rows)}
    if ohne := [r["nr"] for r in rows if r["art"] != "G" and not r["zweck"]]:
        m.append(f"ohne Zweck: {', '.join(ohne)}")
    for r in rows:
        n = r["nach"]
        if n and platz.get(n.get("shot"), len(rows)) >= platz[r["nr"]]:
            m.append(f"{r['nr']}: „nach“ nennt {n.get('shot')}, das ist kein früherer Shot")
        elif n and not n.get("zustand"):
            m.append(f"{r['nr']}: bei „nach“ fehlt der Zustand")
    for a, b in zip(rows, rows[1:]):
        if "G" in (a["art"], b["art"]) or a["szene"] != b["szene"]:
            continue
        paar = f"{a['nr']}/{b['nr']}"
        if a["groesse"] and a["groesse"] == b["groesse"] and a["figuren"] and a["figuren"] == b["figuren"]:
            m.append(f"{paar}: gleiche Figur und gleiche Einstellungsgröße ({a['groesse']}), das kann wie ein Sprung wirken")
        if a["bewegung"] and b["bewegung"] and a["bewegung"] != b["bewegung"]:
            m.append(f"{paar}: die Laufrichtung kehrt sich um, ein neutraler Shot dazwischen hilft")
        if len(a["figuren"]) == len(b["figuren"]) == 1 and a["figuren"] != b["figuren"] and a["blick"] == b["blick"] and a["blick"] in ("links", "rechts"):
            m.append(f"{paar}: zwei Figuren blicken beide nach {a['blick']}. Falls sie sich ansehen, muss eine nach {'rechts' if a['blick'] == 'links' else 'links'} blicken")
    return m


def bauen(k):
    ende, c, rows, vorher, namen = mv.songdauer(k), k["clip"], [], 0.0, set()
    liste = mv.lies_json("Storyboard/shots.json")["shots"]
    if not liste:
        mv.fehler("Storyboard/shots.json: noch keine Shots eingetragen")
    for i, s in enumerate(liste):
        nr, art = s["nr"], s.get("art", "V")
        if not re.fullmatch(r"[A-Z][A-Za-z0-9]*", nr) or nr in namen:
            mv.fehler(f"Shot-Nummer {nr!r}: nur Buchstaben und Ziffern, jede nur einmal")
        namen.add(nr)
        if art not in "VKG":
            mv.fehler(f"{nr}: art muss V, K oder G sein")
        if "start" in s:
            a, b = float(s["start"]), float(s["ende"])
        elif k["raster"]["art"] == "takt":
            a, b = mv.takt_zeit(k, s["takt_von"]), mv.takt_zeit(k, s["takt_bis"] + 1)
        else:
            mv.fehler(f"{nr}: start und ende in Sekunden fehlen")
        a = 0.0 if i == 0 and a < 1 else a
        if i == len(liste) - 1 and abs(b - ende) < 2.5:
            b = ende
        if abs(a - vorher) > .02:
            mv.fehler(f"{nr}: Lücke oder Überlappung, voriger Shot endet {mv.tc(vorher)}, dieser beginnt {mv.tc(a)}")
        vorher, d = b, round(b - a, 3)
        if d <= 0:
            mv.fehler(f"{nr}: Ende liegt nicht nach dem Start")
        lang = mv.cliplaenge(k, d) if art == "V" else None
        if art == "V" and d > lang - c["reserve_s"] + .001:
            mv.fehler(f"{nr}: {d} s Schnitt passen nicht in {lang} s Clip mit {c['reserve_s']} s Reserve. Shot teilen.")
        fig, lip = s.get("figuren", []), s.get("lipsync") or None
        for f in fig:
            if f not in k["figuren"]:
                mv.fehler(f"{nr}: Figur {f} steht nicht in projekt.json")
        if lip and lip not in fig:
            mv.fehler(f"{nr}: lipsync {lip!r} ist keine Figur dieses Shots")
        for feld, erlaubt in WERTE.items():
            if s.get(feld) and s[feld] not in erlaubt:
                mv.fehler(f"{nr}: {feld} {s[feld]!r} gibt es nicht. Erlaubt: {', '.join(erlaubt)}")
        if s.get("nach") and not isinstance(s["nach"], dict):
            mv.fehler(f"{nr}: nach muss so aussehen: {{\"shot\": \"S07\", \"zustand\": \"…\"}}")
        if art == "K" and not s.get("quelle"):
            mv.fehler(f"{nr}: Bei Art K fehlt quelle")
        rows.append({"nr": nr, "takt_von": s.get("takt_von"), "takt_bis": s.get("takt_bis"), "start": round(a, 3), "ende": round(b, 3), "dauer": d,
                     "clip_s": lang, "sektion": s.get("sektion", ""), "szene": s.get("szene", ""), "bild": s.get("bild", ""), "kamera": s.get("kamera", ""),
                     "art": art, "figuren": fig, "lipsync": lip, "stimme_ab_s": s.get("stimme_ab_s"), "set": s.get("set"), "props": s.get("props", []),
                     "startbild": f"{nr}_start" if art == "V" else None, "quelle": s.get("quelle"), "post": s.get("post", ""),
                     **{f: s.get(f) or None for f in ("zweck", "groesse", "blick", "bewegung", "nach")},
                     "audio_quelle": s.get("audio"), "audio": None if art != "V" else f"Audio/{'Gesang' if lip else 'Instrumental'}/{nr}.wav"})
    if abs(vorher - ende) > .06:
        mv.fehler(f"Die Shots enden bei {mv.tc(vorher)}, der Song bei {mv.tc(ende)}")
    for r in rows:
        for q in (r["quelle"] if isinstance(r["quelle"], list) else [r["quelle"]] if r["quelle"] else []):
            if q["clip"] not in namen:
                mv.fehler(f"{r['nr']}: Quelle {q['clip']} gibt es nicht")
    return rows


def schneiden(k, rows):
    """Lipsync: nur die Gesangsspur. Sonst: Stems ohne Gesang, damit das Videomodell keine Stimme hört und den Mund bewegt."""
    alle, stimme = mv.stems(k), k["song"]["gesang"]
    ohne = [p for p in alle if not stimme or p.resolve() != (mv.ROOT / stimme).resolve()]
    for r in rows:
        if not r["audio"]:
            continue
        ziel, lang, start = mv.ROOT / r["audio"], r["clip_s"], r["start"]
        ziel.parent.mkdir(parents=True, exist_ok=True)
        if r["lipsync"]:
            quellen = [mv.projektdatei(r["audio_quelle"] or stimme, f"Gesangsspur für {r['nr']}")]
        elif ohne:
            quellen = ohne
        else:
            quellen, start = [mv.projektdatei(k["song"]["mix"], "song.mix")], start + k["song"]["mix_versatz_s"]
            print(f"HINWEIS {r['nr']}: keine Stems, der Mix wird benutzt. Mit Gesang darin kann sich der Mund bewegen.")
        cmd = ["ffmpeg", "-v", "error", "-y"]
        for q in quellen:
            cmd += ["-ss", f"{max(0, start):.3f}", "-t", f"{lang:.3f}", "-i", str(q)]
        misch = f"amix=inputs={len(quellen)}:normalize=0,alimiter=limit=0.95:level=false," if len(quellen) > 1 else ""
        cmd += ["-filter_complex", f"{misch}apad=whole_dur={lang}", "-t", f"{lang:.3f}", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(ziel)]
        subprocess.run(cmd, check=True)
    print(sum(1 for r in rows if r["audio"]), "Audio-Schnitte in Audio/")


def main():
    k = mv.konfig()
    rows = bauen(k)
    mv.schreib_json("Storyboard/storyboard.json", {"titel": k["titel"], "raster": k["raster"], "clip": k["clip"], "shots": rows})
    n = {a: sum(r["art"] == a for r in rows) for a in "VKG"}
    lip = [r["nr"] for r in rows if r["lipsync"]]
    z = [f"# Shotliste – {k['titel']}", "", "Erzeugt von `build_storyboard.py` aus `Storyboard/shots.json`. Hier nichts von Hand ändern.", "",
         f"{len(rows)} Shots: {n['V']} Clips zu rendern (V), {n['K']} Ausschnitte (K), {n['G']} Grafiken (G). Lipsync: {', '.join(lip) or 'keiner'}.", "",
         "| Nr | Im Song | Schnitt | Clip | Szene | Bild | Kamera | Art | Lipsync | Set | Post |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    z += [f"| {r['nr']} | {mv.tc(r['start'])}–{mv.tc(r['ende'])} | {r['dauer']:.2f} s | {str(r['clip_s']) + ' s' if r['clip_s'] else '–'} | {r['szene']} | {r['bild']} | {r['kamera']} | {r['art']} | "
          f"{r['lipsync'] or '–'} | {', '.join(mv.sets(r)) or '–'} | {r['post'] or '–'} |" for r in rows]
    if hin := anschluesse(rows):
        z += ["", "## Hinweise zu den Anschlüssen", "", *(f"- {x}" for x in hin)]
        print("HINWEISE (kein Abbruch):", *hin, sep="\n- ")
    mv.schreib("Storyboard/SHOTLISTE.md", "\n".join(z))
    print(len(rows), "Shots,", n, "Lipsync:", lip)
    if "--audio" in sys.argv:
        schneiden(k, rows)


if __name__ == "__main__":
    main()
