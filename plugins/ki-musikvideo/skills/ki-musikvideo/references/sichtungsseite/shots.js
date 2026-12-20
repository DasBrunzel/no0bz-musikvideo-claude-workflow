// Sichtung aller Clips S02–S42 · Befund und Vorschläge von Claude
// S02–S07: Abnahme 14.11.2026 (RTX 3060 Ti, CachyOS) · S08–S15: Abnahme 20.11.2026 · S16–S42: Abnahme 21.11.2026 (ab S08 RTX 5070 Ti, Windows 11)
// Berichte: Drehbuch/Abnahme-Clips-S02-S07.md, -S08-S15.md, -S16-S42.md
window.SHOTS = [
 {
  id: "S02", a: 7.71, b: 11.49, abschnitt: "Intro · Das Wort zum Sumpf", lip: false,
  bild: "Bildrauschen, dann Totale: Joe im Ohrensessel vor dem Kamin, Banjo auf dem Schoß",
  kamera: "langsamer Push-in",
  stimme: "Keine Stimme im Shot. Gerendert nach den alten Regeln mit Mix-Audio.",
  befund: [
   "Abgenommen am 14.11.2026 (Abnahme-Clips-S02-S07.md).",
   "Alle vier gut: ruhiger Push-in, das Feuer flackert, Maul zu. Kaum Unterschiede."
  ],
  varianten: { V1: "Gut.", V2: "Gut.", V3: "Gut.", V4: "Gut." },
  empf: "V1", start: 0, empfText: "V1 ab 0 (jede Variante geht).", ampel: "gruen",
  aenderungen: [ { id: "ok", text: "Nichts ändern", on: true } ]
 },
 {
  id: "S03", a: 11.49, b: 15.27, abschnitt: "Intro · Das Wort zum Sumpf", lip: true,
  bild: "Close-up: „I'm da' Lonely Banjo Man…“ (Clipsekunde 1,4)",
  kamera: "statisch",
  stimme: "Gesprochene Zeile ab ca. 1,4 s, klingt bei ca. 4,5 s aus.",
  befund: [
   "Abgenommen am 14.11.2026.",
   "Lipsync gut: Das Maul geht bei 1,5 s mit der Stimme auf. Es bleibt bis ca. 6 s offen, das liegt aber hinter dem Schnitt (3,78 s)."
  ],
  varianten: {
   V1: "Weiterer Bildausschnitt als V2–V4.",
   V2: "Gut.",
   V3: "Gut.",
   V4: "Schließt bei 8 s die Augen (hinter dem Schnitt)."
  },
  empf: "V3", start: 0, empfText: "V3 ab 0 (V2 geht auch).", ampel: "gruen",
  aenderungen: [ { id: "ok", text: "Nichts ändern", on: true } ]
 },
 {
  id: "S04", a: 15.27, b: 22.83, abschnitt: "Intro · Das Wort zum Sumpf", lip: false,
  bild: "Halbnah: Joe zupft ein paar Töne, schaut seufzend in die Kamera",
  kamera: "leichter Drift",
  stimme: "Keine Stimme.",
  befund: [
   "Das sind noch die ALTEN Varianten vom 13./14.11. Neue Szene und neuer Prompt liegen bereit, das Neu-Rendern steht aus.",
   "In allen vier geht das Maul bei ca. 5,5–7 s auf (der „Seufzer“), obwohl keine Stimme da ist. Ursache: Maul-Bild als Referenz und Maul-Ausnahme im alten Prompt."
  ],
  varianten: { V1: "Maul ohne Stimme ab ca. 5,5 s.", V2: "Wie V1.", V3: "Wie V1.", V4: "Wie V1." },
  empf: "neu", start: 0, empfText: "Neu rendern mit dem neuen Prompt. Notlösung: nur 0–5,3 s nutzen.", ampel: "rot",
  aenderungen: [
   { id: "neu", text: "Mit dem neuen Prompt (ohne Maul-Bild, Instrumentalspur) neu rendern", on: true },
   { id: "not", text: "Notlösung: nur Quellsekunde 0–5,3 nutzen und auf 7,56 s dehnen" }
  ]
 },
 {
  id: "S05", a: 22.83, b: 30.39, abschnitt: "Build-Up 1 · Sumpf-Wetter", lip: false,
  bild: "Joe vor der Bayou-Karte, zeigt mit dem Banjo-Hals auf die Bass-Front",
  kamera: "statisch",
  stimme: "Keine Stimme.",
  befund: [
   "Das sind noch die ALTEN Varianten vom 14.11. Neue Szene und neuer Prompt liegen bereit, das Neu-Rendern steht aus.",
   "Das Maul klappt in allen vier ab ca. 5 s ohne Stimme (V3 fast durchgehend). Sonst sehr schön: Karte, Banjo als Zeigestock."
  ],
  varianten: { V1: "Maul ab ca. 5 s.", V2: "Maul ab ca. 5 s.", V3: "Maul fast durchgehend.", V4: "Maul ab ca. 5 s." },
  empf: "neu", start: 0, empfText: "Neu rendern mit dem neuen Prompt.", ampel: "rot",
  aenderungen: [
   { id: "neu", text: "Mit dem neuen Prompt (ohne Maul-Bild, Instrumentalspur) neu rendern", on: true },
   { id: "not", text: "Notlösung: nur Quellsekunde 0–4,5 nutzen und auf 7,56 s dehnen" }
  ]
 },
 {
  id: "S06", a: 30.39, b: 34.17, abschnitt: "Build-Up 1 · Sumpf-Wetter", lip: false,
  bild: "Insert Karte: Pfeil rutscht, Filzwolken wackeln, ab Takt 18 (Bass) ruckt alles",
  kamera: "Ruck im Takt",
  stimme: "Keine Stimme. Gerendert mit Mix-Audio (alte Regeln).",
  befund: [
   "Abgenommen am 14.11.2026.",
   "Insert der Karte gut, das Banjo zeigt auf den Pfeil. Aber Joe schiebt sich in allen vier an den rechten Rand."
  ],
  varianten: {
   V1: "Joe mit Gesicht am Rand.",
   V2: "Joe nur kurz angeschnitten.",
   V3: "Joe mit Gesicht am Rand.",
   V4: "Joe mit Gesicht am Rand."
  },
  empf: "V2", start: 0, empfText: "V2 ab 0.", ampel: "gelb",
  aenderungen: [
   { id: "ok", text: "Nichts ändern", on: true },
   { id: "crop", text: "In Resolve leicht einzoomen, damit Joe aus dem Rand fällt" }
  ]
 },
 {
  id: "S07", a: 34.17, b: 39.84, abschnitt: "Build-Up 1 · Sumpf-Wetter", lip: true,
  bild: "Studio bebt, Joe hält den Zylinder fest, Push-in bis Close-up: „Da' Lonely…“ (Clipsekunde 5,0)",
  kamera: "Push-in",
  stimme: "Stimme 4,5–5,5 s.",
  befund: [
   "Abgenommen am 14.11.2026.",
   "Sehr gut: Push-in bis ins Close-up, Hand am Zylinder, Licht flackert.",
   "Das Maul geht erst bei ca. 5,0 s auf und schließt erst bei ca. 6,5 s, also etwa 0,5 s zu spät. Bei 0,5–1 s ist das Maul leicht offen."
  ],
  varianten: { V1: "Brauchbar.", V2: "Beste Variante.", V3: "Brauchbar.", V4: "Brauchbar." },
  empf: "V2", start: 0.5, empfText: "V2 ab Quellsekunde 0,5 – dann sitzt der Lipsync.", ampel: "gruen",
  aenderungen: [ { id: "offset", text: "Clip ab Quellsekunde 0,5 anlegen", on: true } ]
 },
 {
  id: "S08", a: 39.84, b: 43.61, abschnitt: "Drop 1 · Disco Bayou", lip: false,
  bild: "Licht-Explosion: Untersicht, Glühwürmchen-Wirbel, Joe spielt hart",
  kamera: "Untersicht, Shake auf der Kick",
  stimme: "Keine Stimme im Shot (Vocal-Spur leer).",
  befund: [
   "Alle vier gleich gebaut: Totale auf dem Steg auf Augenhöhe, Glühwürmchen, Nebel, bunte Lichtkegel. Look und Puppe sehr gut.",
   "Maul: Das Startbild hat das offene Jubel-Maul. H3 schließt es nach 0,5 s und klappt es ab ca. 3–3,5 s immer wieder auf und zu, obwohl keine Stimme da ist. Das „bleibt starr“ im Prompt hat nicht gewirkt.",
   "Untersicht und Shake auf der Kick fehlen in allen vier."
  ],
  varianten: {
   V1: "Maul 0,5–3,0 s zu, ab 3,5 s auf/zu.",
   V2: "Erstes Bild offen, 0,5–2,5 s zu, ab 3,0 s auf/zu.",
   V3: "Wie V1, dazu die stärksten Lichtwechsel (grün/blau bei 2 s und 5 s) – am meisten „Licht-Explosion“.",
   V4: "Wie V2."
  },
  empf: "V3", start: 0.5,
  empfText: "V3, im Schnitt nur Quellsekunde 0,5–3,0 nutzen und auf 3,77 s dehnen (66 % Tempo). Sonst neu rendern.",
  ampel: "gelb",
  aenderungen: [
   { id: "dehnen", text: "Im Schnitt nur Quellsekunde 0,5–3,0 nutzen und auf 3,77 s dehnen (66 % Tempo, bei 48 fps unauffällig)", on: true },
   { id: "startbild", text: "Neu rendern mit neuem Startbild mit geschlossenem Maul (ich liefere den Gemini-Prompt)" },
   { id: "kamera", text: "Beim Neu-Rendern Untersicht und Kamera-Shake auf der Kick im Prompt stärker betonen" },
   { id: "jubel", text: "Jubel-Maul akzeptieren: Es ist der Drop, das offene Maul darf als Jubel stehen bleiben" }
  ]
 },
 {
  id: "S09", a: 43.61, b: 45.50, abschnitt: "Drop 1 · Disco Bayou", lip: false,
  bild: "Insert: Ochsenfrosch bläht die Kehle wie eine Bassbox",
  kamera: "Makro",
  stimme: "Keine Stimme.",
  befund: [
   "Kein Joe im Bild, in keiner Variante – die Regel NO_JOE wirkt.",
   "Der Frosch bläht eine violett leuchtende Kehlblase, Glühwürmchen fliegen, Disco-Set dahinter."
  ],
  varianten: {
   V1: "Größter Frosch, fast Makro. Blase 0–1,5 s voll, bei 2,0 s leer. Für 1,89 s ideal.",
   V2: "Weiter, Steg im Bild, Frosch klein. Blase pumpt unregelmäßig.",
   V3: "Wie V2, am Ende (9,5 s) Farbsprung im Licht.",
   V4: "Ab ca. 4 s nah von vorn, die Blase pumpt etwa alle 0,5 s – wirklich wie eine Bassbox. Im leeren Zustand wirkt das Froschgesicht verschmiert."
  },
  empf: "V1", start: 0,
  empfText: "V1 ab 0. Wer das Pumpen im Takt will: V4 ab Quellsekunde 4,5.",
  ampel: "gruen",
  aenderungen: [
   { id: "v4", text: "Stattdessen V4 ab Quellsekunde 4,5 nutzen (pumpt im Takt, Gesicht im leeren Zustand etwas verschmiert)" },
   { id: "ok", text: "Nichts ändern", on: true }
  ]
 },
 {
  id: "S10", a: 45.50, b: 49.28, abschnitt: "Drop 1 · Disco Bayou", lip: true,
  bild: "Close-up: „Banjo Man!“ (Clipsekunde 1,4) und die zerhackten Wiederholungen",
  kamera: "statisch, Licht pulsiert",
  stimme: "Ruf 0,8–1,8 s, dann Chops bei 2,0 · 2,6 · 3,0 · 3,5 s (weiter alle ~0,47 s bis 7,3 s).",
  befund: [
   "Lipsync-Clip. Im 0,1-s-Raster gegen die Vocal-Spur gelegt.",
   "Glühwürmchen sitzt auf Joes Hand und fliegt später um den Hut – wie im Brief."
  ],
  varianten: {
   V1: "Maul geht bei 1,0 s auf (0,2 s spät), kurze Lücke 1,3–1,6 s mitten im Ruf, dann Chops bei 1,7–2,2 · 2,6–2,7 · 3,1–3,2 · 3,5–3,7 s. Trifft die Chops sehr genau. Bester Close-up.",
   V2: "Ähnlich gut, Maul bei den Chops aber länger offen. Ab ca. 8 s Kopf zur Seite.",
   V3: "Ab 3,6 s fast durchgehend offen, Chops nicht mehr erkennbar.",
   V4: "Weiter Bildausschnitt (kein Close-up), Joe sitzt klein im Bild."
  },
  empf: "V1", start: 0,
  empfText: "V1 ab 0, so wie er ist.",
  ampel: "gruen",
  aenderungen: [
   { id: "ok", text: "Nichts ändern", on: true },
   { id: "vor", text: "Video um 0,1 s vorziehen (ab Quellsekunde 0,1) – Kompromiss: Ruf etwas pünktlicher, Chops bleiben im Rahmen" }
  ]
 },
 {
  id: "S11", a: 49.28, b: 54.95, abschnitt: "Drop 1 · Disco Bayou", lip: false,
  bild: "Totale Steg: Joe stampft im Takt, Seerosen leuchten, Bläser-Stabs",
  kamera: "seitliche Fahrt",
  stimme: "Im Song kurze Vocal-Einwürfe bei ca. 0,2 · 0,7 · 1,2 · 1,6 · 2,1 · 2,6 · 3,5 s. Im Clip-Audio (Instrumental) nicht drin.",
  befund: [
   "Joe kommt den Steg entlang auf die Kamera zu und spielt, Seerosen leuchten, Glühwürmchen. Die seitliche Fahrt fehlt, es ist eher frontal.",
   "Die Vocal-Einwürfe im Song singt Joe hier nicht – wirkt wie Off-Stimme, das ist vertretbar."
  ],
  varianten: {
   V1: "Maul geht bei 4,0–5,0 s auf, ohne Stimme – nicht verwenden.",
   V2: "Maul bleibt zu. Sehr ähnlich zu V3/V4.",
   V3: "Maul bleibt zu.",
   V4: "Maul bleibt zu, Joe kommt am deutlichsten nach vorn (wird im Bild größer) – am meisten Bewegung."
  },
  empf: "V4", start: 0,
  empfText: "V4 (V2 und V3 gehen genauso), V1 nicht.",
  ampel: "gruen",
  aenderungen: [
   { id: "pan", text: "Seitliche Fahrt im Schnitt nachbauen (leichter Pan/Zoom in Resolve)" },
   { id: "ok", text: "Nichts ändern", on: true }
  ]
 },
 {
  id: "S12", a: 54.95, b: 62.51, abschnitt: "Groove · Kochen mit Benjoe", lip: false,
  bild: "Halbtotale Küche: Joe am Herd spielt, Krebse winken aus dem Topf",
  kamera: "statisch",
  stimme: "Keine Stimme.",
  befund: [
   "Die vier Varianten haben unterschiedliche Bildausschnitte, das Startbild wurde nicht überall als erstes Bild übernommen.",
   "Die Krebse sitzen im Topf und halten die Scheren hoch, richtig winken tun sie kaum."
  ],
  varianten: {
   V1: "Halbnah. Maul klappt 0,25–3 s leicht auf und zu (schmaler Spalt) – unsauber.",
   V2: "Halbtotale wie gewünscht, Maul zu. Bei 5 s dreht er den Kopf zu den Krebsen, schöne Geste.",
   V3: "Totale mit anderem Set-Teil (Regale, zwei Töpfe), Joe klein. Gesicht morpht bei 5,0–6,5 s.",
   V4: "Joe trägt Schürze und einen flachen Hut statt Zylinder – Identität verletzt."
  },
  empf: "V2", start: 0,
  empfText: "V2 ab 0.",
  ampel: "gruen",
  aenderungen: [
   { id: "ok", text: "Nichts ändern, die Krebse bekommen in S13/S15 genug Auftritt", on: true },
   { id: "winken", text: "Neu rendern mit deutlicherem Winken der Krebse (Scheren im Takt)" }
  ]
 },
 {
  id: "S13", a: 62.51, b: 70.07, abschnitt: "Groove · Kochen mit Benjoe", lip: false,
  bild: "Topf von oben: Krebse tanzen; Takt 37 (Fill, Clipsekunde 5,7): Deckel fliegt, Dampfwolke",
  kamera: "Draufsicht",
  stimme: "Keine Stimme. Fill bei Clipsekunde 5,7.",
  befund: [
   "Saubere Draufsicht, drei Krebse im Eintopf, oben Joes Hand und Banjo-Hals. Deckel fliegt, Dampf zieht über die Krebse.",
   "Die Krebse tanzen kaum, sie bewegen nur leicht die Scheren.",
   "Deckel-Timing im 0,1-s-Raster gemessen."
  ],
  varianten: {
   V1: "Deckel fliegt 5,6–5,9 s – genau auf dem Fill (5,7). Dampf 6,0–7,5 s.",
   V2: "Deckel erst 6,0–6,2 s, also 0,3–0,5 s zu spät.",
   V3: "Deckel hebt schon ab 5,3 s, etwas früh.",
   V4: "Hand hebt den Deckel ab 5,4 s, der Banjo-Hals flattert unruhig durchs Bild."
  },
  empf: "V1", start: 0,
  empfText: "V1 ab 0.",
  ampel: "gruen",
  aenderungen: [
   { id: "ok", text: "Nichts ändern", on: true },
   { id: "tanzen", text: "Neu rendern mit stärkerem Tanz der Krebse (die anderen Punkte passen)" }
  ]
 },
 {
  id: "S14", a: 70.07, b: 77.63, abschnitt: "Groove · Kochen mit Benjoe", lip: false,
  bild: "Joe rührt mit dem Banjo-Hals, probiert vom Holzlöffel, verzieht das Gesicht",
  kamera: "Halbnah",
  stimme: "Keine Stimme.",
  befund: [
   "Alle vier fast gleich: Joe rührt 0,5–3,5 s mit dem Banjo-Hals, probiert 4,0–5,0 s vom Holzlöffel und schaut dann in die Kamera.",
   "Das Gesichtverziehen fehlt fast, es bleibt bei großen Augen."
  ],
  varianten: {
   V1: "Maul bleibt zu. Sauber.",
   V2: "Maul bleibt zu, bei 5 s kurzer Seitenblick.",
   V3: "Maul geht 6,5–7,5 s auf, ohne Stimme – nicht verwenden.",
   V4: "Maul leicht offen bei 8,5 s (hinter dem Schnitt), sonst wie V1."
  },
  empf: "V1", start: 0,
  empfText: "V1 ab 0.",
  ampel: "gelb",
  aenderungen: [
   { id: "zoom", text: "Reaktion im Schnitt verstärken: kurzer Push-in aufs Gesicht ab Clipsekunde 5", on: true },
   { id: "neu", text: "Neu rendern mit deutlicher Grimasse (Augen zukneifen, Kopf schütteln, Maul bleibt zu)" },
   { id: "ok", text: "Nichts ändern" }
  ]
 },
 {
  id: "S15", a: 77.63, b: 83.30, abschnitt: "Groove · Kochen mit Benjoe", lip: false,
  bild: "Krebse springen aus dem Topf, Joe jagt sie um den Herd",
  kamera: "Totale",
  stimme: "Im Song Stimme bei 0–0,5 s und 3,9–4,2 s, im Clip-Audio (Instrumental) nicht drin.",
  befund: [
   "Krebse springen aus dem Topf, Joe jagt sie mit offenem Jubel-Maul um den Herd – lustig und lebendig.",
   "Kontinuität wackelt: Die Schürze verschwindet mitten im Clip, das Banjo auf dem Rücken wird zeitweise braun wie eine Gitarre.",
   "V1 springt bei 7,5 s hart auf einen weißen Studiohintergrund – das ist das Referenzbild JOE_ganzkoerper. Liegt hinter dem Schnitt."
  ],
  varianten: {
   V1: "Jagd durchgehend 0–6,5 s. Schürze bis ca. 5 s, Banjo 4–5,5 s gitarrenartig. Ab 7,5 s weißer Hintergrund (hinter dem Schnitt).",
   V2: "Jagd nur bis 2,5 s, dann steht er und spielt; die Schürze ist plötzlich weg.",
   V3: "Jagd bis 6,5 s, Schürze ab ca. 5 s weg, Banjo ebenfalls zeitweise gitarrenartig.",
   V4: "Jagd nur bis 2 s, dann spielt er."
  },
  empf: "V1", start: 0,
  empfText: "V1 ab 0 – die Jagd trägt die ganzen 5,67 s. Banjo-Form bei 4–5,5 s bitte selbst anschauen.",
  ampel: "gelb",
  aenderungen: [
   { id: "ok", text: "V1 so nehmen, das Banjo auf dem Rücken fällt in der Bewegung kaum auf", on: true },
   { id: "kurz", text: "S15 im Schnitt auf 0–4,0 s kürzen und den Rest mit S14 oder S16 füllen" },
   { id: "neu", text: "Neu rendern: Schürze und Banjo fest halten, ohne Ganzkörper-Referenz auf weißem Grund" }
  ]
 },
 {
  id: "S16", a: 83.30, b: 90.86, abschnitt: "Breakdown · Spätfilm (S/W)", lip: false,
  bild: "Joe allein auf dem Steg im Mondnebel, Bluesharp (wird in Resolve S/W)",
  kamera: "langsame Fahrt auf ihn zu",
  stimme: "Im Song ein leiser Stimmlaut „I…“ bei ca. 1,9–5,7 s (Adlib). Im Clip-Audio nicht drin, Joe singt ihn nicht – wirkt als Off.",
  befund: [
   "Steg im blauen Mondnebel mit Laterne, Schaukelstuhl und Bude – stimmungsvoll. Maul in allen vier zu.",
   "Die Fahrt auf Joe zu klappt diesmal in drei Varianten. Die Bluesharp ist nur im Ton."
  ],
  varianten: {
   V1: "Sanfte Fahrt, endet halbtotal.",
   V2: "Stärkste Fahrt, endet im Close-up. Danach folgt S17 ebenfalls als Close-up – harter Anschluss.",
   V3: "Kaum Bewegung.",
   V4: "Deutliche, ruhige Fahrt bis halbnah."
  },
  empf: "V4", start: 0, empfText: "V4 ab 0.", ampel: "gruen",
  aenderungen: [
   { id: "ok", text: "Nichts ändern", on: true },
   { id: "v2", text: "Stattdessen V2 (Fahrt bis ins Close-up, S17 schließt Close-up an Close-up an)" }
  ]
 },
 {
  id: "S17", a: 90.86, b: 94.64, abschnitt: "Breakdown · Spätfilm (S/W)", lip: true,
  bild: "Close-up: „I'm da' Lonely Banjo Man…“ (ab Clipsekunde 0,0), wird S/W",
  kamera: "statisch",
  stimme: "Gesprochene Zeile 0,1–2,3 s, danach Stille bis zum Shot-Ende (3,78 s).",
  befund: [
   "Lipsync im 0,2-s-Raster geprüft. In allen vier läuft das Maul nach dem Satzende weiter bis zum Shot-Ende – die bekannte H3-Verspätung (bis 1,5 s).",
   "Close-up am Steg mit Laterne, sehr schön ausgeleuchtet."
  ],
  varianten: {
   V1: "Maul ab ca. 0,6–1,0 s aktiv, ab 2,4 s weit offen bis zum Ende.",
   V2: "Maul erst ab ca. 2,6 s – über 2 s zu spät.",
   V3: "Aktiv ab 0,4 s, aber schwarze Balken links und rechts (Bild schmaler) – nicht verwenden.",
   V4: "Aktiv ab 0,4–0,6 s, bleibt bis zum Ende offen."
  },
  empf: "V4", start: 0.3,
  empfText: "V4 ab Quellsekunde 0,3. Den Shot bei ca. 2,9 s beenden und S18 entsprechend früher beginnen lassen.",
  ampel: "gelb",
  aenderungen: [
   { id: "kuerzen", text: "Shot bei ca. 2,9 s beenden, S18 rund 0,9 s früher anfangen lassen (S18 hat genug Material)", on: true },
   { id: "offset", text: "Clip ab Quellsekunde 0,3 anlegen, damit das Maul mit der Stimme beginnt", on: true },
   { id: "neu", text: "Neu rendern mit strengerem Satz „mouth shuts at 2.3 s and stays shut“" },
   { id: "ok", text: "So lassen – in S/W und im Dunkeln fällt es wenig auf" }
  ]
 },
 {
  id: "S18", a: 94.64, b: 100.31, abschnitt: "Break · Sendestörung", lip: false,
  bild: "Makro der Filzhände am Banjo, Bild zerfällt in Rauschen und Testbild (Resolve)",
  kamera: "Makro",
  stimme: "Keine Stimme.",
  befund: [
   "Makro der Filz-Fäustlinge am Banjo, die Hände greifen und zupfen. Rauschen und Testbild kommen in Resolve dazu."
  ],
  varianten: {
   V1: "Bildausschnitt springt bei ca. 2,5 s (Sumpf-Hintergrund → Latzhose).",
   V2: "Springt ebenso bei ca. 2,5 s.",
   V3: "Durchgehend vor der Latzhose, stabil.",
   V4: "Durchgehend mit Mondnacht im Hintergrund, stabil, Hände spielen sichtbar."
  },
  empf: "V4", start: 0, empfText: "V4 ab 0.", ampel: "gruen",
  aenderungen: [
   { id: "ok", text: "Nichts ändern", on: true }
  ]
 },
 {
  id: "S19", a: 100.31, b: 104.09, abschnitt: "Build-Up 2 · Teleshopping", lip: false,
  bild: "Joe präsentiert das „Einsamkeits-Banjo, nur 3 Dollar!“",
  kamera: "statisch",
  stimme: "Keine Stimme. Achtung: S20 nutzt Quellsekunde 3,78–7,56 desselben Clips (Countdown darüber).",
  befund: [
   "Knalliges Teleshopping-Studio mit Sternen und Lametta. Die leeren Tafeln im Hintergrund sind ideal für die Preis-Einblendung in Resolve.",
   "Maul im 0,2-s-Raster geprüft, auch im S20-Teil (3,8–7,6 s)."
  ],
  varianten: {
   V1: "Präsentiert das Banjo am deutlichsten, aber Maul offen bei 2,4 s und 3,4–3,8 s, im S20-Teil fast durchgehend – nicht verwenden.",
   V2: "Kleine Maul-Zuckungen, auch im S20-Teil.",
   V3: "Maul öffnet bei 0,2 s und mehrmals danach.",
   V4: "Maul fast durchgehend zu (leicht bei 2,4 s), im S20-Teil nur kurz am Anfang."
  },
  empf: "V4", start: 0, empfText: "V4 ab 0 (auch für S20).", ampel: "gelb",
  aenderungen: [
   { id: "preis", text: "„Nur 3 Dollar!“ in Resolve auf die leeren Tafeln setzen", on: true },
   { id: "ok", text: "Sonst nichts ändern", on: true }
  ]
 },
 {
  id: "S21", a: 107.87, b: 115.43, abschnitt: "Drop 2 · Disco Bayou", lip: false,
  bild: "Joe auf dem Wellblechdach der Bude, darunter pulsiert der Sumpf",
  kamera: "Kranfahrt nach oben",
  stimme: "Keine Stimme.",
  befund: [
   "0–5 s: Joe steht auf dem Dach und reckt das Banjo hoch (Jubel aus dem Startbild).",
   "Bei ca. 5 s springt das Bild in allen vier in eine zweite Einstellung: weiter, mit Mond, Joe spielt. Die Kranfahrt nach oben fehlt.",
   "Der Sprung liegt nicht auf einer Taktgrenze (2,5 Takte nach Shotbeginn wäre 4,72 s)."
  ],
  varianten: {
   V1: "Sprung bei ca. 4,9 s. Erster Teil sauber.",
   V2: "Sprung bei ca. 4,9 s.",
   V3: "Sprung bei ca. 5,0 s.",
   V4: "Sprung bei ca. 5,0 s."
  },
  empf: "V1", start: 0,
  empfText: "V1 ab 0. Den Sprung als Schnitt stehen lassen oder nur 0–4,9 s nutzen.",
  ampel: "gelb",
  aenderungen: [
   { id: "schnitt", text: "Sprung als harten Schnitt stehen lassen (wirkt im Drop wie ein Kamerawechsel)", on: true },
   { id: "teilen", text: "Nur 0–4,9 s nutzen, die restlichen 2,7 s mit einem Ausschnitt aus S31 oder S22 füllen" },
   { id: "kran", text: "Kranfahrt in Resolve simulieren (langsamer Zoom-out/Tilt über den ersten Teil)" },
   { id: "neu", text: "Neu rendern" }
  ]
 },
 {
  id: "S22", a: 115.43, b: 122.98, abschnitt: "Drop 2 · Disco Bayou", lip: false,
  bild: "Tanz auf dem Steg, Moos zuckt als Laser-Vorhang",
  kamera: "frontal, leichtes Kreisen",
  stimme: "Keine Stimme.",
  befund: [
   "Joe tanzt mit Banjo auf dem Steg. Das Startbild hat das Jubel-Maul offen, nach dem ersten Bild ist es zu.",
   "Nur V1 zeigt den Laser-Vorhang aus Moos wirklich."
  ],
  varianten: {
   V1: "Ab ca. 6 s grüne und pinke Lichtstreifen wie ein Laser-Vorhang. Joe dreht sich dabei mit dem Rücken zur Kamera.",
   V2: "Lichtwechsel, ab ca. 6 s seitlich.",
   V3: "Ab ca. 5 s im Profil.",
   V4: "Ab ca. 6 s Rückenansicht, das Banjo wirkt dunkel wie eine Gitarre."
  },
  empf: "V1", start: 0, empfText: "V1 ab 0 – als einzige mit Laser-Vorhang.", ampel: "gelb",
  aenderungen: [
   { id: "ok", text: "Nichts ändern, die Rückenansicht passt zum Tanz", on: true },
   { id: "v2", text: "Stattdessen V2 (Joe bleibt eher frontal, kein Laser-Vorhang)" }
  ]
 },
 {
  id: "S24", a: 130.54, b: 136.21, abschnitt: "Drop 2 – Variation · Disco Bayou", lip: false,
  bild: "Close-ups im Takt: Stiefel stampfen auf den Planken, Hutkrempe wippt",
  kamera: "Makro",
  stimme: "Keine Stimme.",
  befund: [
   "Stiefel und Latzhose nah auf den nassen, bunt spiegelnden Planken. Kein Gesicht, also keine Maul-Frage. Die Hutkrempe kommt nicht vor."
  ],
  varianten: {
   V1: "Ruhiges Stampfen.",
   V2: "Glühwürmchen-Funken ab ca. 3 s.",
   V3: "Anfangs anderer Ausschnitt mit Banjo, dann Wasserspritzer.",
   V4: "Deutliche Wasserspritzer beim Stampfen."
  },
  empf: "V4", start: 0, empfText: "V4 ab 0.", ampel: "gruen",
  aenderungen: [
   { id: "ok", text: "Nichts ändern", on: true },
   { id: "hut", text: "Hutkrempe fehlt – im Schnitt mit einem Ausschnitt aus S22 oder S33 ergänzen" }
  ]
 },
 {
  id: "S25", a: 136.21, b: 143.77, abschnitt: "Chop-Break · Nachrichten", lip: true,
  bild: "Joe am Nachrichtenpult: „Lonely!“ … „Lonely!“, Laufschrift in Resolve",
  kamera: "statisch",
  stimme: "„Lonely!“ 1,1–3,6 s und 5,5–7,2 s (leiser Einsatz ab ca. 0,5 s).",
  befund: [
   "Nachrichtenstudio mit Pult, Papieren, Weltkarte und Monitor – passt sehr gut.",
   "In allen vier öffnet das Maul bei 1,6–2,4 s und 6,0–6,8 s: ca. 0,5 s spät, schließt etwas früh.",
   "Bei 4,5–5,0 s holt Joe in allen vier das Banjo unter dem Pult hervor – fließend, kein Schnitt."
  ],
  varianten: {
   V1: "Links und rechts Bildschirme mit Schrift im Bild – nicht verwenden.",
   V2: "Ohne Schrift, Lipsync wie beschrieben.",
   V3: "Wie V2.",
   V4: "Maul schon im ersten Bild leicht offen."
  },
  empf: "V2", start: 0.4, empfText: "V2 ab Quellsekunde 0,4.", ampel: "gruen",
  aenderungen: [
   { id: "offset", text: "Clip ab Quellsekunde 0,4 anlegen, damit „Lonely!“ pünktlicher sitzt", on: true },
   { id: "ok", text: "Ab 0 lassen" }
  ]
 },
 {
  id: "S26", a: 143.77, b: 147.55, abschnitt: "Vocal-Chop-Break · Nachrichten", lip: true,
  bild: "„Lonely Banjo Man…“ (Clipsekunde 1,7): ernst in die Kamera, Archivfotos in Resolve",
  kamera: "Push-in",
  stimme: "Stimme ab 1,7 s bis Shot-Ende.",
  befund: [
   "Im 0,2-s-Raster geprüft: V1 und V3 öffnen das Maul bei 1,8 s – fast punktgenau."
  ],
  varianten: {
   V1: "Push-in von halbnah auf nah, Maul ab 1,8 s. Beste Variante.",
   V2: "Totale, Joe klein am Pult.",
   V3: "Nah, ohne Push-in, Maul ab 1,8 s.",
   V4: "Totale, Joe klein."
  },
  empf: "V1", start: 0, empfText: "V1 ab 0.", ampel: "gruen",
  aenderungen: [
   { id: "ok", text: "Nichts ändern", on: true }
  ]
 },
 {
  id: "S27", a: 147.55, b: 153.22, abschnitt: "Vocal-Chop-Break · Nachrichten", lip: true,
  bild: "Drums weg: Studiolicht geht aus, nur Spot auf Joe, dann Crash-Zoom auf „Banjo Man“",
  kamera: "statisch → Crash-Zoom",
  stimme: "„Lonely Banjo Man, Banjo Man“ durchgehend 0–6,5 s.",
  befund: [
   "0–3,0 s: Totale im Spot, Studio dunkel. Bei ca. 3,1 s harter Schnitt in ein Close-up – der Crash-Zoom kommt als Schnitt. Im Close-up ist das Studio wieder normal hell.",
   "Das Maul arbeitet durchgehend, passend zur durchgehenden Stimme."
  ],
  varianten: {
   V1: "Close-up nah.",
   V2: "Engstes Close-up – am meisten Crash-Zoom-Wirkung.",
   V3: "Close-up halbnah, ab ca. 4,5 s geht das Licht aus – passt zum Spot-Gedanken.",
   V4: "Close-up halbnah."
  },
  empf: "V2", start: 0, empfText: "V2 ab 0.", ampel: "gelb",
  aenderungen: [
   { id: "zoom", text: "Crash-Zoom in Resolve als schnellen Zoom-Übergang über den Schnitt bei 3,1 s bauen", on: true },
   { id: "licht", text: "Close-up in Resolve abdunkeln (Vignette), damit das Spotlicht weiterläuft", on: true },
   { id: "v3", text: "Stattdessen V3 (Licht geht im Close-up aus)" }
  ]
 },
 {
  id: "S28", a: 153.22, b: 157.00, abschnitt: "Extended A · Werbeblock", lip: false,
  bild: "Spot „Zylinder-Spray“: Joe sprüht seinen Hut glänzend",
  kamera: "Werbe-Look",
  stimme: "Nur am Anfang 0–0,3 s ein Rest des vorigen Chops.",
  befund: [
   "Goldener Glitzer-Hintergrund, echter Werbe-Look. Joe sprüht ab ca. 1 s, der Hut wird sichtbar glänzend. Maul in allen zu."
  ],
  varianten: {
   V1: "Augen am Anfang zu, Hut am Ende golden glänzend.",
   V2: "Wie V1, Sprühnebel am deutlichsten.",
   V3: "Wie V1, Hut glänzt etwas weniger.",
   V4: "Hält das Banjo in der Hand, Glanz schwächer."
  },
  empf: "V2", start: 0, empfText: "V2 ab 0.", ampel: "gruen",
  aenderungen: [
   { id: "ok", text: "Nichts ändern", on: true }
  ]
 },
 {
  id: "S29", a: 157.00, b: 160.78, abschnitt: "Extended A · Werbeblock", lip: false,
  bild: "Spot „Bart-Kamm deluxe“: Joe kämmt den Bart mit einem riesigen goldenen Kamm",
  kamera: "Werbe-Look",
  stimme: "Keine Stimme.",
  befund: [
   "Himmel mit Filzwolken, riesiger verzierter Goldkamm, Joe mit zufrieden geschlossenen Augen wie im Startbild."
  ],
  varianten: {
   V1: "Kämmt ruhig, Augen zu, Maul zu. Sauber.",
   V2: "Wie V1, Kamm bei ca. 2 s vor dem Mund.",
   V3: "Banjo schwebt neben dem Kopf, Maul bei ca. 3,2 s offen.",
   V4: "Augen gehen auf und zu, Maul bei ca. 3,2 s offen."
  },
  empf: "V1", start: 0, empfText: "V1 ab 0.", ampel: "gruen",
  aenderungen: [
   { id: "ok", text: "Nichts ändern", on: true }
  ]
 },
 {
  id: "S30", a: 160.78, b: 168.34, abschnitt: "Extended A · Disco Bayou", lip: false,
  bild: "Silhouette gegen den Mond, Wasserfontänen im Takt",
  kamera: "Gegenlicht",
  stimme: "Keine Stimme.",
  befund: [
   "V1 und V4 springen von ca. 0,5 bis 6 s auf den weißen Studiohintergrund – das ist das Referenzbild JOE_ganzkoerper. Unbrauchbar.",
   "Die Silhouette gibt es nur im ersten Bild, danach ist Joe normal beleuchtet."
  ],
  varianten: {
   V1: "Weißer Hintergrund 0,5–6 s – nicht verwenden.",
   V2: "Disco-Steg, Fontänen im Takt ab ca. 3 s.",
   V3: "Fontänen erst ab ca. 6 s.",
   V4: "Weißer Hintergrund 0,5–6 s – nicht verwenden."
  },
  empf: "V2", start: 0, empfText: "V2 ab 0.", ampel: "gelb",
  aenderungen: [
   { id: "grade", text: "Silhouette in Resolve per Gegenlicht-Grading verstärken (Joe abdunkeln, Mond hell)", on: true },
   { id: "neu", text: "Neu rendern mit Ganzkörper-Referenz auf dunklem Grund" }
  ]
 },
 {
  id: "S31", a: 168.34, b: 174.01, abschnitt: "Extended B · Disco Bayou", lip: false,
  bild: "Totale: der ganze Sumpf als Club, Glühwürmchen-Wirbel, Joe klein auf dem Steg",
  kamera: "Drohnen-artige Fahrt",
  stimme: "Keine Stimme. Achtung: S39 nutzt Quellsekunde 5,67–7,56 desselben Clips – mitgeprüft.",
  befund: [
   "Weite Totale, Joe klein auf dem Steg, Seerosen, Nebel, Lichtkegel. Eine Drohnenfahrt gibt es kaum."
  ],
  varianten: {
   V1: "Sehr weit und ruhig, auch im S39-Teil stabil.",
   V2: "Wie V1.",
   V3: "Fährt näher an Joe heran.",
   V4: "Fährt näher heran."
  },
  empf: "V1", start: 0, empfText: "V1 ab 0 (auch für S39).", ampel: "gruen",
  aenderungen: [
   { id: "drohne", text: "Drohnenfahrt in Resolve simulieren (langsamer Zoom/Schwenk)", on: true },
   { id: "ok", text: "Sonst nichts ändern", on: true }
  ]
 },
 {
  id: "S32", a: 174.01, b: 179.68, abschnitt: "Extended B · Senderjingle", lip: true,
  bild: "Stimm-Effekte als Jingle: Joe winkt und „singt“ vor blauem Studiohintergrund, Logo in Resolve",
  kamera: "statisch",
  stimme: "Stimm-Effekte in Fetzen: 1,1–2,3 · 2,5–3,2 · 3,4–4,1 · 4,4–6,0 s.",
  befund: [
   "Blaue Bühne mit Pappmond und Schilf, Joe winkt und klappt das Maul im Wechsel. Weil die Effekte keine Silben haben, reicht lockeres Mitklappen."
  ],
  varianten: {
   V1: "Maul öffnet schon bei ca. 1,0 s, sonst gut.",
   V2: "Gut.",
   V3: "Joe am größten im Bild, viel Bewegung.",
   V4: "Gut."
  },
  empf: "V3", start: 0, empfText: "V3 ab 0.", ampel: "gruen",
  aenderungen: [
   { id: "ok", text: "Nichts ändern", on: true }
  ]
 },
 {
  id: "S33", a: 179.68, b: 187.24, abschnitt: "Extended B · Disco Bayou", lip: false,
  bild: "Joe tanzt durch das Seerosen-Licht, Fontänen, Bläser-Stabs",
  kamera: "Kreisfahrt",
  stimme: "Keine Stimme (nur ein kurzer Rest bei 0,1 s).",
  befund: [
   "Jubel-Maul aus dem Startbild am Anfang offen, danach zu. Fontänen in allen vier."
  ],
  varianten: {
   V1: "Frontal, ab ca. 6 s seitlich, Banjo wirkt dann wie eine Gitarre.",
   V2: "Echte Kreisfahrt um Joe ab ca. 3 s, bei 5,6–6 s von hinten. Banjo zeitweise braun wie eine Gitarre (4,4–5,2 s).",
   V3: "Frontal, stabil, ab ca. 6 s seitlich.",
   V4: "Frontal, ab ca. 6 s im Profil."
  },
  empf: "V2", start: 0, empfText: "V2 ab 0 – die einzige mit Kreisfahrt. Sicherer: V3.", ampel: "gelb",
  aenderungen: [
   { id: "ok", text: "V2 nehmen, die Gitarren-Form fällt in der Drehung kaum auf", on: true },
   { id: "v3", text: "Stattdessen V3 (frontal, stabil, keine Kreisfahrt)" }
  ]
 },
 {
  id: "S37", a: 206.13, b: 213.69, abschnitt: "Final Drop · Disco Bayou", lip: false,
  bild: "Joe springt vom Steg ins seichte Wasser, steht bis zur Hüfte drin und spielt weiter (Dip ab Clipsekunde 3,8)",
  kamera: "Zeitlupe → Echtzeit",
  stimme: "Keine Stimme.",
  befund: [
   "Glücksfall: V1 und V3 schneiden bei 3,8 s – genau auf dem Dip – vom Sprung auf Joe hüfttief im Wasser mit Wellenringen.",
   "Der Sprung wirkt bis 3,8 s wie in leichter Zeitlupe."
  ],
  varianten: {
   V1: "Sprung 0–3,8 s, Schnitt bei 3,8 s ins Wasser. Bester Sprung.",
   V2: "Sprung auf die Kamera zu (sehr nah), Schnitt bei ca. 3,9 s.",
   V3: "Kleinerer Sprung, Schnitt bei 3,8 s ins Wasser.",
   V4: "Landet auf dem Steg, nicht im Wasser – nicht verwenden."
  },
  empf: "V1", start: 0, empfText: "V1 ab 0.", ampel: "gruen",
  aenderungen: [
   { id: "ok", text: "Nichts ändern", on: true },
   { id: "ramp", text: "Sprung in Resolve zusätzlich verlangsamen (Speed-Ramp bis 3,8 s)" }
  ]
 },
 {
  id: "S38", a: 213.69, b: 219.36, abschnitt: "Final Drop · Disco Bayou", lip: false,
  bild: "Nur Bass + Drums: Joe im Wasser, Fontänen, Glühwürmchen, der Sumpf tobt",
  kamera: "Untersicht, Schnitte im Takt",
  stimme: "Keine Stimme.",
  befund: [
   "Joe hüfttief im Wasser, Fontänen ab ca. 2,3 s. Jubel-Maul aus dem Startbild nur ganz am Anfang offen.",
   "Untersicht fehlt. Die vier Varianten haben fast denselben Aufbau – gut zum Schneiden im Takt."
  ],
  varianten: {
   V1: "Kräftigste Fontänen.",
   V2: "Fontänenwand, ruhiger.",
   V3: "Maul 0–0,8 s offen, Fontänen ab ca. 3 s.",
   V4: "Maul 0–0,8 s offen."
  },
  empf: "V1", start: 0, empfText: "V1 ab 0.", ampel: "gruen",
  aenderungen: [
   { id: "takt", text: "„Schnitte im Takt“ aus V1, V2 und V3 zusammensetzen (je 1 Takt = 1,89 s)", on: true },
   { id: "ok", text: "Nur V1 durchlaufen lassen" }
  ]
 },
 {
  id: "S40", a: 223.14, b: 225.03, abschnitt: "Outro · Wohnzimmer", lip: false,
  bild: "Rückfahrt vom Fernsehbild: Joe von hinten auf dem Sofa; am Clipende drückt er die Fernbedienung, der Fernseher geht aus",
  kamera: "Zoom-out",
  stimme: "Keine Stimme. Achtung: S43 soll aus diesem Clip kommen (Storyboard: Quellsekunde 3,0–9,0).",
  befund: [
   "Joe von hinten vor dem Röhrenfernseher mit Disco-Bild, Fernbedienung in der Hand. Die Rückfahrt gibt es kaum.",
   "Bei ca. 1,9–2,1 s geht der Fernseher aus – in V1 mit weißem Punkt. Danach neue Einstellung: Joe sitzt mit Banjo neben dem dunklen Fernseher.",
   "Für S43 heißt das: Der Ausschalt-Moment liegt schon bei ca. 2 s, nicht bei 3 s."
  ],
  varianten: {
   V1: "Fernseher aus bei ca. 2,0 s mit weißem Punkt. Danach Joe mit Banjo, seitlich.",
   V2: "Fernseher aus bei ca. 2,0 s, danach sehr weite, dunkle Totale.",
   V3: "Fernseher aus bei ca. 2,0 s, danach Joe mit Banjo.",
   V4: "Fernseher erst bei ca. 2,5 s aus."
  },
  empf: "V1", start: 0, empfText: "V1 ab 0 – und S43 aus V1 ab Quellsekunde 1,8.", ampel: "gelb",
  aenderungen: [
   { id: "s43", text: "S43 aus V1 ab Quellsekunde 1,8 schneiden (Ausschalten + weißer Punkt), nicht ab 3,0", on: true },
   { id: "zoom", text: "Rückfahrt in Resolve als Zoom-out vom Fernsehbild bauen", on: true }
  ]
 },
 {
  id: "S41", a: 225.03, b: 230.70, abschnitt: "Outro · Wohnzimmer", lip: true,
  bild: "Joe auf dem Sofa spricht leise mit: „I'm da' Lonely Banjo Man…“ (Clipsekunde 1,4)",
  kamera: "Halbnah von der Seite",
  stimme: "Gesprochene Zeile 1,4–3,7 s.",
  befund: [
   "Alle vier sind eine dunkle Totale, Joe sitzt klein auf dem Sofa – nicht halbnah von der Seite.",
   "Lipsync im 0,2-s-Raster: Das Maul startet zu spät und läuft bis ca. 4,6 s nach."
  ],
  varianten: {
   V1: "Maul ab ca. 2,0–3,0 s, bis über das Satzende offen.",
   V2: "Maul erst ab ca. 2,8 s – 1,4 s zu spät.",
   V3: "Maul ab ca. 1,8 s.",
   V4: "Maul ab ca. 1,8 s, ruhigstes Bild."
  },
  empf: "V4", start: 0.4, empfText: "V4 ab Quellsekunde 0,4.", ampel: "gelb",
  aenderungen: [
   { id: "offset", text: "Clip ab Quellsekunde 0,4 anlegen", on: true },
   { id: "zoom", text: "In Resolve auf Joe zoomen (ca. 150 %), damit es halbnah wird – kostet etwas Schärfe" },
   { id: "neu", text: "Neu rendern mit Startbild halbnah von der Seite" }
  ]
 },
 {
  id: "S42", a: 230.70, b: 232.00, abschnitt: "Outro · Wohnzimmer", lip: false,
  bild: "Ein Glühwürmchen landet auf der Hutkrempe, kleines Lächeln (Schnitt bei 3:52,0)",
  kamera: "Close-up",
  stimme: "Keine Stimme.",
  befund: [
   "Close-up im dunklen Wohnzimmer, Joe schaut hoch. Das Glühwürmchen sitzt schon im ersten Bild auf der Krempe, die Landung sieht man nicht. Für 1,3 s reicht das."
  ],
  varianten: {
   V1: "Ruhig, stabil.",
   V2: "Ab ca. 3,5 s Überblendung auf weißen Studiohintergrund (hinter dem Schnitt).",
   V3: "Ruhig.",
   V4: "Ruhig."
  },
  empf: "V1", start: 0, empfText: "V1 ab 0.", ampel: "gruen",
  aenderungen: [
   { id: "ok", text: "Nichts ändern", on: true }
  ]
 }
];
