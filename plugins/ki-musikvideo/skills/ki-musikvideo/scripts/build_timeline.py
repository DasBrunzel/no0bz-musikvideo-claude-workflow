"""Schritt 4: Song-Zeitleiste bauen -> Timeline/song_timeline.json, SONG-ZEITLEISTE.md, song_timeline.svg
Sektionen wurden aus bars_energy.json (Pegel je Stem und Takt) abgelesen und hier von Hand festgelegt."""
import json
from pathlib import Path

ROOT = Path(__import__("os").environ.get("MV_PROJEKT", ".")).resolve()  # Projektordner (Umgebungsvariable MV_PROJEKT); OUT = ROOT / "Timeline"
BPM = 127.0; BAR = 240 / BPM; OFFSET = 0.15; DUR = 238.52
bar_t = lambda n: round(OFFSET + (n - 1) * BAR, 2)          # Startzeit von Takt n (1-basiert)
fmt = lambda t: f"{int(t // 60)}:{t % 60:05.2f}"

# (Name, erster Takt, letzter Takt, Energie 1-5, Inhalt laut Stems)
SECTIONS = [
    ("Intro", 1, 12, 1, "Sumpf-Atmo, Banjo, Synth-Flächen; erste gesprochene Zeile"),
    ("Build-Up 1", 13, 21, 2, "Drums blenden ein, Bass ab Takt 18 (0:32), Synth steigt"),
    ("Drop 1", 22, 29, 5, "Kick + Sub-Bass voll, Vocal-Chops „Da' Lonely… Banjo Man!“, Bläser in T. 27-28"),
    ("Groove", 30, 44, 4, "Rollender Groove, Percussion/Waschbrett, Banjo-Riff; Fill in Takt 37 (1:08)"),
    ("Breakdown + Spoken", 45, 50, 3, "Bass zurück, Bluesharp (Woodwinds-Stem) 1:25-1:29, gesprochene Zeile 1:31"),
    ("Break", 51, 53, 1, "Drums und Bass ganz raus, nur Banjo + Synth"),
    ("Build-Up 2", 54, 57, 3, "Drums und Synth steigen, Spannung"),
    ("Drop 2", 58, 65, 5, "Volle Kick, verzerrter Bass"),
    ("Drop 2 – Variation", 66, 73, 4, "Bass reduziert, Banjo/Gitarre vorne, baut wieder auf"),
    ("Vocal-Chop-Break", 74, 81, 3, "„Lonely! Lonely! Banjo Man!“; Drums fast weg in T. 79-80 (2:27-2:31)"),
    ("Extended Instrumental A", 82, 89, 5, "Voller Groove ohne Stimme"),
    ("Extended Instrumental B", 90, 103, 5, "Groove + Bläser/Bluesharp-Stabs, Stimm-Effekte 2:55-3:00"),
    ("Break vor Final Drop", 104, 105, 2, "Bass raus, Snare/Drums allein"),
    ("Final Drop", 106, 118, 5, "Maximaler Bass, Bläser; kurzer Dip T. 112-113, ab T. 114 nur Bass+Drums"),
    ("Outro", 119, 126, 1, "Drums raus, letzte gesprochene Zeile 3:46, Banjo, Schlussakzent 3:52, Ausklang"),
]

# Stimm-Ereignisse (aus vocals_regions.json, Text manuell korrigiert)
VOCALS = [
    (12.85, 15.21, "spoken", "I'm da' Lonely Banjo Man…", "sicher"),
    (39.14, 40.26, "chop", "Da' Lonely…", "sicher"),
    (46.88, 47.78, "chop", "Banjo Man!", "sicher"),
    (47.78, 54.70, "chop", "Banjo Man (zerhackte Wiederholungen)", "Whisper: „BAND -O -MAN“"),
    (77.60, 79.15, "adlib", "„Ah“ (leise)", "unsicher, evtl. Übersprechen"),
    (81.40, 82.60, "adlib", "„Ah“ (leise)", "unsicher, evtl. Übersprechen"),
    (85.15, 90.15, "adlib", "„I…“ / Stimmlaut", "unsicher"),
    (90.86, 93.17, "spoken", "I'm da' Lonely Banjo Man…", "sicher"),
    (136.75, 140.20, "chop", "Lonely!", "sicher"),
    (141.70, 143.65, "chop", "Lonely!", "sicher"),
    (145.45, 154.35, "chop", "Lonely Banjo Man, Banjo Man", "Whisper: „Lone angel man, angel man“"),
    (175.15, 180.00, "fx", "Stimm-Effekt / Chop (nicht transkribierbar)", "unklar, reinhören"),
    (226.45, 228.85, "spoken", "I'm da' Lonely Banjo Man…", "sicher (steht nicht im Suno-Lyrics-Text)"),
]

sections = []
for name, a, b, e, desc in SECTIONS:
    s = 0.0 if a == 1 else bar_t(a); t = DUR if b == 126 else bar_t(b + 1)
    sections.append({"name": name, "bars": [a, b], "start": s, "end": t, "start_tc": fmt(s), "end_tc": fmt(t),
                     "length_s": round(t - s, 2), "energy": e, "content": desc})
vocals = [{"start": a, "end": b, "type": k, "text": x, "confidence": c, "bar": int((a - OFFSET) // BAR) + 1}
          for a, b, k, x, c in VOCALS]
data = {"song": "The Lonely Banjo Man", "bpm": BPM, "bar_sec": round(BAR, 5), "beat_sec": round(BAR / 4, 5),
        "grid_offset_sec": OFFSET, "duration_sec": DUR, "bars_total": 126,
        "bar_starts": [bar_t(n) for n in range(1, 127)], "sections": sections, "vocals": vocals}
(OUT / "song_timeline.json").write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

# ---------- Markdown ----------
L = ["# Song-Zeitleiste – The Lonely Banjo Man", "",
     f"127 BPM · 4/4 · 1 Takt = {BAR:.3f} s · 1 Beat = {BAR/4:.3f} s · Raster-Start 0:00.15 · Länge 3:58.5 (126 Takte)", "",
     "Energie: 1 = ruhig … 5 = voller Drop. Erzeugt von `_tools/scripts/build_timeline.py`.", "",
     "## Sektionen", "", "| # | Start | Ende | Dauer | Takte | Sektion | Energie | Inhalt |", "|---|---|---|---|---|---|---|---|"]
for i, s in enumerate(sections, 1):
    L.append(f"| {i} | {s['start_tc']} | {s['end_tc']} | {s['length_s']:.1f} s | {s['bars'][0]}–{s['bars'][1]} | **{s['name']}** | {'█'*s['energy']}{'░'*(5-s['energy'])} | {s['content']} |")
L += ["", "## Stimme (Lead-Vocal-Stem)", "", "| Start | Ende | Takt | Art | Text | Sicherheit |", "|---|---|---|---|---|---|"]
for v in vocals:
    L.append(f"| {fmt(v['start'])} | {fmt(v['end'])} | {v['bar']} | {v['type']} | {v['text']} | {v['confidence']} |")
L += ["", "Art: *spoken* = gesprochene Zeile (Lipsync-Kandidat), *chop* = zerhacktes Vocal-Sample, *adlib*/*fx* = Laute/Effekte.", "",
      "## Schnitt-Hilfen", "",
      "- Harte Wechsel liegen immer auf einem Taktanfang: Zeit = 0,15 s + (Takt − 1) × 1,8898 s.",
      "- Phrasen sind 4 bzw. 8 Takte lang (7,56 s / 15,12 s). Das ergibt natürliche Shot-Längen.",
      "- Die drei gesprochenen Zeilen (0:12.9, 1:30.9, 3:46.5) sind die Stellen für Lipsync-Close-ups.",
      "- Alle Taktanfänge stehen maschinenlesbar in `song_timeline.json` → `bar_starts`.", ""]
(OUT / "SONG-ZEITLEISTE.md").write_text("\n".join(L), encoding="utf-8")

# ---------- SVG-Grafik ----------
W, H, PADL, TOP = 1600, 320, 20, 40; sx = (W - 2 * PADL) / DUR
col = {1: "#6b8f71", 2: "#9cae6b", 3: "#d9b44a", 4: "#e07b39", 5: "#c0392b"}
g = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Segoe UI, sans-serif">',
     f'<rect width="{W}" height="{H}" fill="#1e1a16"/>',
     f'<text x="{PADL}" y="26" fill="#f2e6c9" font-size="18" font-weight="600">The Lonely Banjo Man · Song-Zeitleiste · 127 BPM · 3:58</text>']
base = TOP + 170
for s in sections:
    x = PADL + s["start"] * sx; w = s["length_s"] * sx; h = 30 + s["energy"] * 26
    g.append(f'<rect x="{x:.1f}" y="{base-h}" width="{w-1:.1f}" height="{h}" fill="{col[s["energy"]]}" rx="3"/>')
    g.append(f'<text x="{x+4:.1f}" y="{base-h+16}" fill="#1e1a16" font-size="11" font-weight="600" '
             f'transform="rotate(0)">{s["name"] if w > 70 else ""}</text>')
for v in vocals:
    x = PADL + v["start"] * sx; w = max(3, (v["end"] - v["start"]) * sx)
    c = {"spoken": "#f2e6c9", "chop": "#7fb3d5", "adlib": "#888", "fx": "#888"}[v["type"]]
    g.append(f'<rect x="{x:.1f}" y="{base+10}" width="{w:.1f}" height="14" fill="{c}" rx="2"/>')
g.append(f'<text x="{PADL}" y="{base+90}" fill="#f2e6c9" font-size="12">Stimme: hell = gesprochen · blau = Vocal-Chop · grau = Laute</text>')
for m in range(0, 4):
    for sec in range(0, 60, 30):
        t = m * 60 + sec
        if t <= DUR:
            x = PADL + t * sx
            g.append(f'<line x1="{x:.1f}" y1="{base+28}" x2="{x:.1f}" y2="{base+34}" stroke="#f2e6c9"/>')
            g.append(f'<text x="{x+3:.1f}" y="{base+62}" fill="#b8ab90" font-size="11">{m}:{sec:02d}</text>')
g.append("</svg>")
(OUT / "song_timeline.svg").write_text("\n".join(g), encoding="utf-8")
print("ok", len(sections), "Sektionen,", len(vocals), "Stimm-Ereignisse")
