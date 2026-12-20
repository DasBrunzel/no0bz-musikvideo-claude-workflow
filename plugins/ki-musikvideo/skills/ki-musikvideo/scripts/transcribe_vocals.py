"""Transkribiert den Lead-Vocal-Stem mit faster-whisper (lokal, GPU) inkl. Wort-Timestamps."""
import json, sys, time
from pathlib import Path
from faster_whisper import WhisperModel

ROOT = Path(__import__("os").environ.get("MV_PROJEKT", ".")).resolve()  # Projektordner (Umgebungsvariable MV_PROJEKT)
MODEL = ROOT / "_tools" / "faster-whisper"
AUDIO = ROOT / "Song" / "The Lonely Banjo Man Stems (127BPM)" / "0 Lead Vocals.wav"
OUT = ROOT / "Timeline"

t0 = time.time()
DEVICE = sys.argv[1] if len(sys.argv) > 1 else "cpu"
model = WhisperModel(str(MODEL), device=DEVICE, compute_type="float16" if DEVICE == "cuda" else "int8", cpu_threads=8)
segments, info = model.transcribe(
    str(AUDIO),
    language="en",
    beam_size=5,
    word_timestamps=True,
    vad_filter=True,
    vad_parameters={"min_silence_duration_ms": 500},
    condition_on_previous_text=False,
    initial_prompt="I'm da' Lonely Banjo Man. Da' Lonely, Banjo Man! Lonely! Lonely! Banjo Man!",
)
segs = []
for s in segments:
    segs.append({
        "start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(),
        "avg_logprob": round(s.avg_logprob, 3), "no_speech_prob": round(s.no_speech_prob, 3),
        "words": [{"start": round(w.start, 2), "end": round(w.end, 2), "word": w.word.strip(),
                   "prob": round(w.probability, 3)} for w in (s.words or [])],
    })
    print(f"[{s.start:7.2f} -> {s.end:7.2f}] {s.text.strip()}")
(OUT / "vocals_transcript_raw.json").write_text(json.dumps(
    {"model_dir": str(MODEL), "language": info.language, "duration": info.duration,
     "segments": segs}, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"fertig in {time.time()-t0:.1f}s")
