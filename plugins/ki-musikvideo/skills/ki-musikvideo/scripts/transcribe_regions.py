"""Schritt 2: Findet Stellen mit Stimme im Lead-Vocal-Stem (Pegel) und transkribiert jede einzeln.
Ohne VAD und ohne initial_prompt, damit Whisper nichts aus dem Prompt 'halluziniert'."""
import json
from pathlib import Path
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel

ROOT = Path(__import__("os").environ.get("MV_PROJEKT", ".")).resolve()  # Projektordner (Umgebungsvariable MV_PROJEKT)
AUDIO = ROOT / "Song" / "The Lonely Banjo Man Stems (127BPM)" / "0 Lead Vocals.wav"
OUT = ROOT / "Timeline"
HOP, THRESH_DB, MERGE_GAP, MIN_LEN, PAD = 0.05, 30, 0.4, 0.3, 0.3

y, sr = sf.read(AUDIO); y = y.mean(1)
h = int(sr * HOP); n = len(y) // h
db = 20 * np.log10(np.sqrt((y[:n*h].reshape(n, h) ** 2).mean(1)) + 1e-9)
act = db > db.max() - THRESH_DB
regions, start = [], None
for i, a in enumerate(np.append(act, False)):
    if a and start is None: start = i * HOP
    if not a and start is not None: regions.append([start, i * HOP]); start = None
merged = []
for r in regions:
    if merged and r[0] - merged[-1][1] < MERGE_GAP: merged[-1][1] = r[1]
    else: merged.append(r)
merged = [r for r in merged if r[1] - r[0] >= MIN_LEN]

model = WhisperModel(str(ROOT / "_tools" / "faster-whisper"), device="cpu", compute_type="int8", cpu_threads=8)
res = []
for a, b in merged:
    a0, b0 = max(0, a - PAD), min(len(y) / sr, b + PAD)
    segs, _ = model.transcribe(str(AUDIO), language="en", beam_size=5, word_timestamps=True,
                               vad_filter=False, condition_on_previous_text=False,
                               clip_timestamps=[a0, b0])
    words = [{"start": round(w.start, 2), "end": round(w.end, 2), "word": w.word.strip(), "prob": round(w.probability, 3)}
             for s in segs for w in (s.words or []) if w.start < b0 + 0.5]
    peak = float(db[int(a / HOP):int(b / HOP)].max())
    text = " ".join(w["word"] for w in words)
    res.append({"start": round(a, 2), "end": round(b, 2), "peak_db": round(peak, 1), "text": text, "words": words})
    print(f"{a:7.2f}-{b:7.2f} ({peak:6.1f} dB): {text}")
(OUT / "vocals_regions.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
