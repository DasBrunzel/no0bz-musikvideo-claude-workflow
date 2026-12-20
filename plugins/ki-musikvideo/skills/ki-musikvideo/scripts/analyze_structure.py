"""Schritt 3: Taktraster (127 BPM) finden und Pegel jeder Stem-Spur pro Takt messen."""
import json
from pathlib import Path
import numpy as np, soundfile as sf, librosa

ROOT = Path(__import__("os").environ.get("MV_PROJEKT", ".")).resolve()  # Projektordner (Umgebungsvariable MV_PROJEKT); STEMS = ROOT / "Song" / "The Lonely Banjo Man Stems (127BPM)"
OUT = ROOT / "Timeline"; BPM = 127.0; BEAT = 60 / BPM; BAR = 4 * BEAT

names = ["0 Lead Vocals", "1 Drums", "2 Bass", "3 Guitar", "4 Keyboard", "5 Percussion", "6 Synth", "7 Other", "8 Brass", "9 Woodwinds"]
audio = {}
for nm in names:
    y, sr = sf.read(STEMS / f"{nm}.wav"); audio[nm] = y.mean(1)
dur = len(audio[names[0]]) / sr

# Raster-Offset: Kick-Onsets im Drum-Stem, Phase auf Beat-Raster schätzen
d = librosa.resample(audio["1 Drums"], orig_sr=sr, target_sr=22050)
env = librosa.onset.onset_strength(y=d, sr=22050, hop_length=256)
_, beats = librosa.beat.beat_track(onset_envelope=env, sr=22050, hop_length=256, start_bpm=BPM, tightness=400)
bt = librosa.frames_to_time(beats, sr=22050, hop_length=256)
bpm_est = 60 / np.median(np.diff(bt))
phase = np.angle(np.mean(np.exp(2j * np.pi * (bt % BEAT) / BEAT))) / (2 * np.pi) * BEAT % BEAT
print(f"BPM geschätzt {bpm_est:.2f}, Beat-Phase {phase:.3f}s, erster Beat bei {bt[0]:.3f}s")

# Downbeat: Phase (0..3 Beats), bei der Kick-Energie auf Takt-1 maximal ist -> erst grob, wird manuell geprüft
n_bars = int(np.ceil((dur - phase) / BAR))
rows = []
for nm in names:
    y = audio[nm]; vals = []
    for b in range(n_bars):
        a = int((phase + b * BAR) * sr); e = int(min(len(y), (phase + (b + 1) * BAR) * sr))
        seg = y[a:e]; vals.append(20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-9) if len(seg) else -120)
    rows.append(vals)
M = np.array(rows)
json.dump({"bpm": BPM, "bpm_est": round(float(bpm_est), 3), "phase": round(float(phase), 4), "bar_sec": BAR,
           "stems": names, "bar_db": M.round(1).tolist()}, open(OUT / "bars_energy.json", "w"), indent=1)
short = ["Voc", "Drm", "Bas", "Gtr", "Key", "Prc", "Syn", "Oth", "Brs", "Wwd"]
print("Takt  Zeit   " + " ".join(f"{s:>4}" for s in short))
for b in range(n_bars):
    t = phase + b * BAR
    print(f"{b+1:4d} {int(t//60)}:{t%60:05.2f} " + " ".join(f"{(v if v>-60 else -99):4.0f}" for v in M[:, b]))
