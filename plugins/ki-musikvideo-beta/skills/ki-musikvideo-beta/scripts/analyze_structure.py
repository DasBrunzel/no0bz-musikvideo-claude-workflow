"""Song messen: Pegel je Spur und Takt (Taktraster) oder je Sekunde (Phrasenraster), Tempo und Rasterbeginn, Versatz Mix gegen Stems.

  python analyze_structure.py            schreibt Timeline/pegel.json und Timeline/PEGEL.md
Das Tempo aus projekt.json wird nur geprüft, nie automatisch ersetzt. Der Taktbeginn (die Eins) muss nach Gehör bestätigt werden."""
import librosa
import numpy as np

import mv

HOP = 256


def lade(p, sr=22050):
    return librosa.load(str(p), sr=sr, mono=True)[0]


def db(x):
    return round(float(20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)), 1) if len(x) else -120.0


def raster_guete(env, sr, bpm):
    """Wie gut Anschläge auf ein festes Raster fallen: (Güte, Phase in s)."""
    t = np.arange(len(env)) * HOP / sr
    z = np.sum(env * np.exp(2j * np.pi * t * bpm / 60)) / (env.sum() + 1e-9)
    schlag = 60 / bpm
    return abs(z), float(np.angle(z) / (2 * np.pi) * schlag % schlag)


def tempo(y, sr, vorgabe):
    env = librosa.onset.onset_strength(y=y, sr=sr, hop_length=HOP)
    env = np.maximum(env - np.median(env), 0)
    grob = float(np.atleast_1d(librosa.beat.beat_track(onset_envelope=env, sr=sr, hop_length=HOP)[0])[0])
    basis = {grob, grob * 2, grob / 2} | ({float(vorgabe)} if vorgabe else set())
    kand = sorted({round(b + d, 2) for b in basis if 50 <= b <= 220 for d in np.arange(-3, 3.01, .05)} | ({float(vorgabe)} if vorgabe else set()))
    if not kand:
        return None
    werte = [(raster_guete(env, sr, b)[0], b) for b in kand]
    best = max(werte)[1]
    b = float(vorgabe or best)
    g, phase = raster_guete(env, sr, b)
    return {"beat_tracker_bpm": round(grob, 2), "bestes_raster_bpm": best, "benutzt_bpm": b, "guete": round(float(g), 3), "phase_s": round(phase, 3)}


def versatz(mix, summe, sr):
    """Sekunden, um die der Mix später läuft als die Stems (Kreuzkorrelation der Hüllkurven, dann der Welle)."""
    n = min(len(mix), len(summe), sr * 90)
    a, b = mix[:n] - mix[:n].mean(), summe[:n] - summe[:n].mean()
    m = 1 << (2 * n - 1).bit_length()
    k = np.fft.irfft(np.fft.rfft(a, m) * np.conj(np.fft.rfft(b, m)), m)
    grenze = sr * 2
    lags = np.concatenate([np.arange(0, grenze), np.arange(-grenze, 0)])
    w = np.concatenate([k[:grenze], k[-grenze:]])
    i = int(np.argmax(w))
    return round(lags[i] / sr, 4), round(float(w[i] / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9)), 3)


def main():
    k, sr = mv.konfig(), 22050
    mix = lade(mv.projektdatei(k["song"]["mix"], "song.mix"))
    spuren = {p.stem: lade(p) for p in mv.stems(k)}
    trommel = lade(mv.projektdatei(k["song"]["drums"], "song.drums")) if k["song"]["drums"] else mix
    aus = {"dauer_s": round(len(mix) / sr, 3), "tempo": tempo(trommel, sr, k["raster"]["bpm"])}
    if spuren:
        laenge = max(map(len, spuren.values()))
        summe = sum(np.pad(y, (0, laenge - len(y))) for y in spuren.values())
        aus["mix_versatz_s"], aus["versatz_sicherheit"] = versatz(mix, summe, sr)
    spuren = {"Mix": mix, **spuren}
    if k["raster"]["art"] == "takt":
        schritt, start, einheit = mv.takt_s(k), k["raster"]["offset_s"], "Takt"
    else:
        schritt, start, einheit = 1.0, 0.0, "Sekunde"
    n = int(np.ceil((aus["dauer_s"] - start) / schritt - 1e-6))
    aus |= {"einheit": einheit, "schritt_s": round(schritt, 5), "start_s": start,
            "pegel_db": {name: [db(y[int((start + i * schritt) * sr):int((start + (i + 1) * schritt) * sr)]) for i in range(n)] for name, y in spuren.items()}}
    mv.schreib_json("Timeline/pegel.json", aus)
    z = [f"# Pegel – {k['titel']}", "", f"Gemessen von `analyze_structure.py`. dB RMS je {einheit}.", "",
         f"| {einheit} | Beginn | " + " | ".join(spuren) + " |", "|---|---|" + "---|" * len(spuren)]
    z += [f"| {i + 1 if einheit == 'Takt' else i} | {mv.tc(start + i * schritt)} | " + " | ".join(f"{aus['pegel_db'][s][i]:.0f}" for s in spuren) + " |" for i in range(n)]
    mv.schreib("Timeline/PEGEL.md", "\n".join(z))
    print("Tempo:", aus["tempo"])
    t = aus["tempo"]
    if t and k["raster"]["bpm"] and abs(t["bestes_raster_bpm"] - k["raster"]["bpm"]) > .3:
        print(f"HINWEIS: projekt.json sagt {k['raster']['bpm']} BPM, am besten passt {t['bestes_raster_bpm']} BPM. Bitte nach Gehör prüfen.")
    if "mix_versatz_s" in aus:
        print(f"Mix läuft {aus['mix_versatz_s']} s später als die Stems (Sicherheit {aus['versatz_sicherheit']}) -> song.mix_versatz_s"
              + ("" if aus["versatz_sicherheit"] > .3 else "  UNSICHER, nicht übernehmen"))


if __name__ == "__main__":
    main()
