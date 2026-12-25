"""Song-Zeitleiste aus Timeline/sektionen.json -> song_timeline.json, SONG-ZEITLEISTE.md, song_timeline.svg

sektionen.json:
 "sektionen": [{"name": "Intro", "takt_von": 1, "takt_bis": 8, "energie": 1, "inhalt": "…"}]      Taktraster
              [{"name": "Strophe 1", "start": 12.4, "ende": 31.0, "energie": 2, "inhalt": "…"}]   Phrasenraster (geht auch beim Taktraster)
 "stimme":    [{"start": 12.8, "ende": 15.2, "art": "gesang", "text": "…", "sicher": "ja"}]"""
from html import escape

import mv


def main():
    k, d = mv.konfig(), mv.lies_json("Timeline/sektionen.json")
    ende, takt = mv.songdauer(k), k["raster"]["art"] == "takt"
    if not d["sektionen"]:
        mv.fehler("Timeline/sektionen.json: noch keine Sektionen eingetragen")
    sek, vorher = [], 0.0
    for i, s in enumerate(d["sektionen"]):
        if "start" in s:
            a, b = float(s["start"]), float(s["ende"])
        elif takt:
            a, b = mv.takt_zeit(k, s["takt_von"]), mv.takt_zeit(k, s["takt_bis"] + 1)
        else:
            mv.fehler(f"Sektion {s['name']}: beim Phrasenraster start und ende in Sekunden angeben")
        if i == 0:
            a = 0.0
        if i == len(d["sektionen"]) - 1 and abs(b - ende) < 2.5:
            b = ende
        if abs(a - vorher) > .06:
            mv.fehler(f"Sektion {s['name']}: Lücke oder Überlappung bei {mv.tc(vorher)} / {mv.tc(a)}")
        if not (b > a and 1 <= s["energie"] <= 5):
            mv.fehler(f"Sektion {s['name']}: Ende muss nach dem Start liegen, Energie 1 bis 5")
        sek.append({**s, "start": round(a, 3), "ende": round(b, 3), "dauer": round(b - a, 3)})
        vorher = b
    if abs(vorher - ende) > .06:
        print(f"HINWEIS: Die Sektionen enden bei {mv.tc(vorher)}, der Song bei {mv.tc(ende)}")
    stimme = d.get("stimme", [])
    aus = {"song": k["titel"], "dauer_s": round(ende, 3), "raster": k["raster"], "sektionen": sek, "stimme": stimme}
    if takt:
        n = int((ende - k["raster"]["offset_s"]) / mv.takt_s(k)) + 1
        aus["taktanfaenge"] = [mv.takt_zeit(k, i) for i in range(1, n + 1)]
    mv.schreib_json("Timeline/song_timeline.json", aus)

    r = k["raster"]
    kopf = f"{r['bpm']} BPM, {r['schlaege']}/4, ein Takt = {mv.takt_s(k):.3f} s, Raster ab {r['offset_s']} s" if takt else "Freies Phrasenraster"
    z = [f"# Song-Zeitleiste – {k['titel']}", "", f"{kopf}. Länge {mv.tc(ende)}. Energie von 1 (ruhig) bis 5 (Höhepunkt).", "",
         "| Start | Ende | Dauer | Sektion | Energie | Inhalt |", "|---|---|---|---|---|---|"]
    z += [f"| {mv.tc(s['start'])} | {mv.tc(s['ende'])} | {s['dauer']:.1f} s | **{s['name']}** | {'█' * s['energie']}{'░' * (5 - s['energie'])} | {s.get('inhalt', '')} |" for s in sek]
    if stimme:
        z += ["", "## Stimme", "", "| Start | Ende | Art | Text | Sicher |", "|---|---|---|---|---|"]
        z += [f"| {mv.tc(v['start'])} | {mv.tc(v['ende'])} | {v.get('art', 'gesang')} | {v.get('text', '')} | {v.get('sicher', '')} |" for v in stimme]
    mv.schreib("Timeline/SONG-ZEITLEISTE.md", "\n".join(z))

    B, R, G = 1600, 20, 200
    f, farben = (B - 2 * R) / ende, ["#7d8b91", "#8fa3a0", "#c2a94e", "#cf7d3c", "#b8402f"]
    g = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {B} 270" font-family="Segoe UI, sans-serif" font-size="12"><rect width="{B}" height="270" fill="#26282a"/>',
         f'<text x="{R}" y="24" fill="#eee" font-size="17">{escape(k["titel"])}</text>']
    for s in sek:
        x, w, h = R + s["start"] * f, s["dauer"] * f, 26 + s["energie"] * 26
        g.append(f'<rect x="{x:.1f}" y="{G - h}" width="{max(1, w - 1):.1f}" height="{h}" fill="{farben[s["energie"] - 1]}"><title>{escape(s["name"])}</title></rect>')
        if w > 8 * len(s["name"]):
            g.append(f'<text x="{x + 5:.1f}" y="{G - h + 16}" fill="#111">{escape(s["name"])}</text>')
    for v in stimme:
        g.append(f'<rect x="{R + v["start"] * f:.1f}" y="{G + 6}" width="{max(2, (v["ende"] - v["start"]) * f):.1f}" height="12" fill="#e8e8e8"><title>{escape(v.get("text", ""))}</title></rect>')
    for t in range(0, int(ende) + 1, 15 if ende < 120 else 30):
        g.append(f'<text x="{R + t * f:.1f}" y="{G + 42}" fill="#b5babd">{t // 60}:{t % 60:02d}</text>')
    mv.schreib("Timeline/song_timeline.svg", "\n".join(g + ["</svg>"]))
    print(len(sek), "Sektionen,", len(stimme), "Stimm-Stellen")


if __name__ == "__main__":
    main()
