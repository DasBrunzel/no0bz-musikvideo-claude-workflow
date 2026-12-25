"""Stellen mit Stimme über den Pegel der Gesangsspur finden und einzeln transkribieren -> Timeline/gesang.json.

Ohne initial_prompt und ohne VAD: Mit Lyrics als Vorgabe wiederholt Whisper die Vorgabe, statt zuzuhören.
  python transcribe_regions.py [--nur-stellen]     --nur-stellen misst nur, ohne Whisper"""
import sys

import numpy as np
import soundfile as sf

import mv

HOP, UNTER_MAX_DB, LUECKE, MIN, RAND = .05, 30, .4, .3, .3


def stellen(y, sr):
    h = int(sr * HOP)
    n, hop = len(y) // h, h / sr          # genaue Fensterlänge, sonst laufen die Zeiten bei 22 kHz weg
    if not n:
        mv.fehler("Gesangsspur ist leer")
    db = 20 * np.log10(np.sqrt((y[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
    if db.max() < -70:
        mv.fehler("Gesangsspur ist stumm")
    aus, start = [], None
    for i, an in enumerate([*(db > db.max() - UNTER_MAX_DB), False]):
        if an and start is None:
            start = i
        elif not an and start is not None:
            if aus and (start - aus[-1][1]) * hop < LUECKE:
                aus[-1][1] = i
            else:
                aus.append([start, i])
            start = None
    return [(a * hop, b * hop, float(db[a:b].max())) for a, b in aus if (b - a) * hop >= MIN]


def lade_modell(k):
    from faster_whisper import WhisperModel
    w = k["whisper"]
    lokal = mv.ROOT / w["modell"]
    return WhisperModel(str(lokal) if lokal.exists() else w["modell"], device=w["geraet"], compute_type="float16" if w["geraet"] == "cuda" else "int8")


def main():
    k = mv.konfig()
    datei = mv.projektdatei(k["song"]["gesang"], "song.gesang")
    y, sr = sf.read(datei, always_2d=True)
    y = y.mean(1)
    gefunden, modell = stellen(y, sr), None
    if "--nur-stellen" not in sys.argv:
        modell = lade_modell(k)
    res = []
    for a, b, spitze in gefunden:
        von, bis, worte = max(0, a - RAND), min(len(y) / sr, b + RAND), []
        if modell:
            segs, _ = modell.transcribe(str(datei), language=k["sprache"], beam_size=5, word_timestamps=True, vad_filter=False,
                                        condition_on_previous_text=False, clip_timestamps=[von, bis])
            worte = [{"start": round(x.start, 2), "ende": round(x.end, 2), "wort": x.word.strip(), "sicher": round(x.probability, 2)}
                     for s in segs for x in (s.words or []) if x.start < bis + .5]
        text = " ".join(x["wort"] for x in worte)
        res.append({"start": round(a, 2), "ende": round(b, 2), "spitze_db": round(spitze, 1), "text": text, "worte": worte})
        print(f"{a:7.2f}–{b:7.2f} ({spitze:6.1f} dB) {text}", flush=True)
    mv.schreib_json("Timeline/gesang.json", res)
    print(len(res), "Stellen. Gegen die echten Lyrics prüfen und in Timeline/sektionen.json unter „stimme“ eintragen.")


if __name__ == "__main__":
    main()
