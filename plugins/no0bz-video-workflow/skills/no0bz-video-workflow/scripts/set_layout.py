"""Set-Layout: aus einem Raumplan (JSON) ein Klötzchenmodell rendern, je Kamera ein Layoutbild, dazu Grundriss und RAUMPLAN.md.

Das Layoutbild geht als Image 1 in den Bildprompt und legt Kamera, Plätze und Anzahl der Dinge fest. So passen alle Ausschnitte zum selben Raum.
Braucht nur numpy und Pillow.

  python set_layout.py [Set-Layout/kueche.json …] [--nur SET_kueche_herd,S04]

Raumplan, alles in Metern. x von links nach rechts, z von der Rückwand nach vorn zur Kamera, y nach oben:
 {"id": "kueche", "name": "Küche",
  "raum": {"b": 4.5, "t": 4.0, "h": 2.6, "waende": ["hinten", "links", "rechts"], "boden": "#8a7a68", "wand": "#a39a8c"},
  "objekte": [{"id": "herd", "name": "Herd", "form": "quader", "x": 2.2, "z": 0.4, "b": 0.9, "h": 0.9, "t": 0.6, "farbe": "#555"}],
  "kameras": {"SET_kueche": {"pos": [2.2, 1.5, 5.2], "ziel": [2.2, 1.0, 0.5], "winkel": 60, "format": "16:9",
              "sichtbar": ["herd"], "unsichtbar": [], "zusatz": [], "ohne": []}}}
Formen: quader, zylinder, kegel, kugel, tisch, stuhl, figur. y ist die Unterkante (Vorgabe 0), dreh in Grad um die Hochachse.
Bei dreh 0 schauen Stuhl und Figur nach vorn (+z), bei 90 nach rechts, bei 180 zur Rückwand, bei -90 nach links. figur ist eine graue Attrappe, haltung „steht“ oder „sitzt“.
„zusatz“ sind Objekte nur für diese Kamera, etwa die Attrappe in einem Startbild. „ohne“ blendet Objekte aus."""
import math
import re
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import mv

FEIN = 2                       # doppelt so groß rendern, dann verkleinern
FORMATE = {"16:9": (1280, 720), "9:16": (720, 1280), "3:4": (960, 1280), "4:3": (1280, 960), "1:1": (1024, 1024)}
WAENDE = ("hinten", "links", "rechts", "vorn")
MINDEST = .0004                # ab diesem Anteil am Bild gilt etwas als sichtbar


def rgb(h):
    h = h.lstrip("#")
    h = "".join(c * 2 for c in h) if len(h) == 3 else h
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)


def drehen(p, grad):
    a = math.radians(grad)
    return p @ np.array([[math.cos(a), 0, -math.sin(a)], [0, 1, 0], [math.sin(a), 0, math.cos(a)]])


def quader(x, y, z, b, h, t):
    """Mittelpunkt x/z, Unterkante y."""
    X, Y, Z = (x - b / 2, x + b / 2), (y, y + h), (z - t / 2, z + t / 2)
    p = lambda i, j, k: (X[i], Y[j], Z[k])
    return [np.array(f, float) for f in (
        [p(0, 0, 1), p(1, 0, 1), p(1, 1, 1), p(0, 1, 1)], [p(1, 0, 0), p(0, 0, 0), p(0, 1, 0), p(1, 1, 0)],
        [p(0, 0, 0), p(0, 0, 1), p(0, 1, 1), p(0, 1, 0)], [p(1, 0, 1), p(1, 0, 0), p(1, 1, 0), p(1, 1, 1)],
        [p(0, 1, 1), p(1, 1, 1), p(1, 1, 0), p(0, 1, 0)], [p(0, 0, 0), p(1, 0, 0), p(1, 0, 1), p(0, 0, 1)])]


def drehkoerper(x, y, z, profil, tiefe=1.0, n=20):
    """Profil = [(Radius, Höhe)] von unten nach oben."""
    ring = lambda r, h: [(x + r * math.cos(2 * math.pi * i / n), y + h, z + tiefe * r * math.sin(2 * math.pi * i / n)) for i in range(n)]
    ringe, f = [ring(r, h) for r, h in profil], []
    for u, o in zip(ringe, ringe[1:]):
        f += [np.array([u[(i + 1) % n], u[i], o[i], o[(i + 1) % n]], float) for i in range(n)]
    return f + [np.array(ringe[0], float), np.array(ringe[-1][::-1], float)]


def kugel(x, y, z, b, h, t):
    w = [math.pi * i / 10 for i in range(11)]
    return drehkoerper(x, y, z, [(max(1e-4, b / 2 * math.sin(a)), h / 2 * (1 - math.cos(a))) for a in w], t / b)


def form(o):
    """Flächen eines Objekts um den Ursprung: [(Fläche, Farbe)]"""
    art, f = o.get("form", "quader"), rgb(o.get("farbe", "#9a8f80"))
    if art == "figur":
        h = o.get("h", 1.7)
        k, grau, dunkel = h / 1.7, rgb(o.get("farbe", "#b9bcbe")), rgb("#7d8082")
        sitzt = o.get("haltung", "steht") == "sitzt"
        sitz = o.get("sitz", .46)
        T = []
        if sitzt:
            u = sitz
            T += [(q, grau) for x in (-.1, .1) for q in quader(x * k, u, .22 * k, .15 * k, .15 * k, .5 * k) + quader(x * k, 0, .42 * k, .13 * k, u, .14 * k)]
        else:
            u = .82 * k
            T += [(q, grau) for x in (-.1, .1) for q in quader(x * k, 0, 0, .15 * k, u, .17 * k)]
        T += [(q, grau) for q in quader(0, u, 0, .42 * k, .56 * k, .24 * k)]
        T += [(q, grau) for x in (-.27, .27) for q in quader(x * k, u + .02 * k, .02 * k, .1 * k, .52 * k, .13 * k)]
        T += [(q, grau) for q in drehkoerper(0, u + .54 * k, 0, [(.06 * k, 0), (.06 * k, .1 * k)])]
        T += [(q, grau) for q in kugel(0, u + .59 * k, 0, .25 * k, .29 * k, .26 * k)]
        return T + [(q, dunkel) for q in quader(0, u + .69 * k, .15 * k, .05 * k, .06 * k, .09 * k)]      # Nase zeigt die Blickrichtung
    b, h, t = (float(o.get(m, .5)) for m in "bht")
    if art == "quader":
        T = quader(0, 0, 0, b, h, t)
    elif art == "zylinder":
        T = drehkoerper(0, 0, 0, [(b / 2, 0), (b / 2, h)], t / b if "t" in o else 1)
    elif art == "kegel":
        T = drehkoerper(0, 0, 0, [(b / 2, 0), (1e-4, h)], t / b if "t" in o else 1)
    elif art == "kugel":
        T = kugel(0, 0, 0, b, h, t if "t" in o else b)
    elif art == "tisch":
        T = quader(0, h - .05, 0, b, .05, t) + [q for x in (-1, 1) for z in (-1, 1) for q in quader(x * (b / 2 - .06), 0, z * (t / 2 - .06), .07, h - .05, .07)]
    elif art == "stuhl":
        s = o.get("sitz", .46)
        T = quader(0, s - .05, 0, b, .05, t) + quader(0, s, -t / 2 + .03, b, max(.1, h - s), .05)
        T += [q for x in (-1, 1) for z in (-1, 1) for q in quader(x * (b / 2 - .04), 0, z * (t / 2 - .04), .05, s - .05, .05)]
    else:
        mv.fehler(f"{o['id']}: unbekannte Form {art!r}")
    return [(q, f) for q in T]


def setzen(o):
    return [(drehen(q, o.get("dreh", 0)) + (o["x"], o.get("y", 0), o["z"]), f) for q, f in form(o)]


def raumflaechen(r):
    b, t, h = r["b"], r["t"], r["h"]
    boden, wand, T = rgb(r.get("boden", "#8c7f70")), rgb(r.get("wand", "#a8a096")), []
    nx, nz = max(1, round(b / .5)), max(1, round(t / .5))
    for i in range(nx):
        for j in range(nz):
            x0, x1, z0, z1 = b * i / nx, b * (i + 1) / nx, t * j / nz, t * (j + 1) / nz
            T.append((np.array([(x0, 0, z1), (x1, 0, z1), (x1, 0, z0), (x0, 0, z0)], float), boden * (1 if (i + j) % 2 else .93)))
    W = {"hinten": [(0, 0, 0), (b, 0, 0), (b, h, 0), (0, h, 0)], "links": [(0, 0, t), (0, 0, 0), (0, h, 0), (0, h, t)],
         "rechts": [(b, 0, 0), (b, 0, t), (b, h, t), (b, h, 0)], "vorn": [(b, 0, t), (0, 0, t), (0, h, t), (b, h, t)]}
    T += [(np.array(W[w], float), wand) for w in r.get("waende", ["hinten", "links", "rechts"])]
    if r.get("decke"):
        T.append((np.array([(0, h, 0), (b, h, 0), (b, h, t), (0, h, t)], float), rgb(r["decke"])))
    return T


def render(flaechen, kam, groesse):
    """flaechen: [(Fläche, Farbe, Nummer)]; 0 = Raum. Gibt Bild, Nummernbild und je Nummer die unverdeckte Fläche in Punkten zurück."""
    B, H = (g * FEIN for g in groesse)
    pos, ziel = np.array(kam["pos"], float), np.array(kam["ziel"], float)
    vor = ziel - pos
    if np.linalg.norm(np.cross(vor, (0, 1, 0))) < 1e-6:
        vor = vor + (0, 0, -1e-3)
    vor /= np.linalg.norm(vor)
    rechts = np.cross(vor, (0, 1, 0))
    rechts /= np.linalg.norm(rechts)
    M, f = np.array([rechts, np.cross(rechts, vor), vor]), B / 2 / math.tan(math.radians(kam.get("winkel", 55)) / 2)
    bild, tief, num = np.zeros((H, B, 3), np.float32), np.zeros((H, B), np.float32), np.full((H, B), -1, np.int32)
    bild[:] = rgb("#c9cbcc")
    frei, licht, nah = {}, np.array([.35, .8, .5]) / np.linalg.norm([.35, .8, .5]), .05
    for fl, farbe, nr in flaechen:
        n = sum(np.cross(fl[i] - fl[0], fl[(i + 1) % len(fl)] - fl[0]) for i in range(1, len(fl)))
        if not np.linalg.norm(n):
            continue
        n = n / np.linalg.norm(n)
        if n @ (pos - fl.mean(0)) <= 0:
            continue                                   # Rückseite: So schaut die Kamera auch von außen durch die Wand
        p, teil = (fl - pos) @ M.T, []
        for a, b in zip(p, np.roll(p, -1, 0)):           # an der Nahebene abschneiden
            if a[2] >= nah:
                teil.append(a)
            if (a[2] >= nah) != (b[2] >= nah):
                teil.append(a + (b - a) * (nah - a[2]) / (b[2] - a[2]))
        if len(teil) < 3:
            continue
        p = np.array(teil)
        xy, iz = np.stack([B / 2 + f * p[:, 0] / p[:, 2], H / 2 - f * p[:, 1] / p[:, 2]], 1), 1 / p[:, 2]
        x0, y0 = np.maximum(np.floor(xy.min(0)), 0).astype(int)
        x1, y1 = np.minimum(np.ceil(xy.max(0)) + 1, (B, H)).astype(int)
        if x0 >= x1 or y0 >= y1:
            continue
        gx, gy = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5)
        innen, vorz = np.ones(gx.shape, bool), 0.0
        for a, b in zip(xy, np.roll(xy, -1, 0)):
            vorz += a[0] * b[1] - b[0] * a[1]
        if abs(vorz) < 1e-6:
            continue
        for a, b in zip(xy, np.roll(xy, -1, 0)):
            innen &= ((b[0] - a[0]) * (gy - a[1]) - (b[1] - a[1]) * (gx - a[0])) * np.sign(vorz) >= 0
        # 1/z ist auf einer ebenen Fläche linear im Bild
        A = np.linalg.lstsq(np.c_[xy, np.ones(len(xy))], iz, rcond=None)[0]
        w = (A[0] * gx + A[1] * gy + A[2]).astype(np.float32)
        s = np.s_[y0:y1, x0:x1]
        if nr:
            if nr not in frei:
                frei[nr] = np.zeros((H, B), bool)
            frei[nr][s] |= innen
        sicht = innen & (w > tief[s] * (1 + 1e-5))
        tief[s][sicht], num[s][sicht] = w[sicht], nr
        bild[s][sicht] = np.clip(farbe * (.62 + .38 * max(0, float(n @ licht))), 0, 255)
    kante = np.zeros((H, B), bool)
    for ax in (0, 1):
        kante |= num != np.roll(num, 1, ax)
    kante[0], kante[:, 0] = False, False
    bild[kante] *= .55
    im = Image.fromarray(bild.astype(np.uint8)).resize(groesse, Image.LANCZOS)
    return im, num, {n: int(m.sum()) for n, m in frei.items()}


def schrift(g):
    for n in ("segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(n, g)
        except OSError:
            pass
    return ImageFont.load_default(g)


def grundriss(plan):
    r, kams = plan["raum"], plan["kameras"]
    xs, zs = [0, r["b"], *(c["pos"][0] for c in kams.values())], [0, r["t"], *(c["pos"][2] for c in kams.values())]
    m, rand = 1100 / max(max(xs) - min(xs), max(zs) - min(zs)), 60
    P = lambda x, z: (rand + (x - min(xs)) * m, rand + (z - min(zs)) * m)
    im = Image.new("RGB", (int(2 * rand + (max(xs) - min(xs)) * m), int(2 * rand + (max(zs) - min(zs)) * m)), "#e4e5e6")
    d, f = ImageDraw.Draw(im), schrift(19)
    d.rectangle([P(0, 0), P(r["b"], r["t"])], fill="#d3cdc4")
    L = {"hinten": ((0, 0), (r["b"], 0)), "links": ((0, 0), (0, r["t"])), "rechts": ((r["b"], 0), (r["b"], r["t"])), "vorn": ((0, r["t"]), (r["b"], r["t"]))}
    for w in r.get("waende", ["hinten", "links", "rechts"]):
        d.line([P(*L[w][0]), P(*L[w][1])], fill="#4a4d50", width=8)
    for o in sorted(plan["objekte"], key=lambda o: o.get("y", 0) + o.get("h", .5)):
        for fl, farbe in setzen(o):
            if np.ptp(fl[:, 1]) < 1e-6 or o.get("form") in ("kugel", "kegel"):
                d.polygon([P(x, z) for x, _, z in fl], fill=tuple(int(v) for v in farbe), outline="#333")
    belegt = []

    def marke(x, z, text, bg, fg):
        px, py = P(x, z)
        k = d.textbbox((px, py), text, font=f, anchor="mm")
        while any(k[0] < b[2] and b[0] < k[2] and k[1] - 6 < b[3] and b[1] < k[3] + 6 for b in belegt):
            py += 8
            k = d.textbbox((px, py), text, font=f, anchor="mm")
        belegt.append(k)
        d.rounded_rectangle([k[0] - 5, k[1] - 3, k[2] + 5, k[3] + 3], 4, fill=bg)
        d.text((px, py), text, font=f, fill=fg, anchor="mm")
    for name, c in kams.items():
        (x, _, z), (zx, _, zz) = c["pos"], c["ziel"]
        a, w = math.atan2(zz - z, zx - x), math.radians(c.get("winkel", 55)) / 2
        for s in (-w, w):
            d.line([P(x, z), P(x + .9 * math.cos(a + s), z + .9 * math.sin(a + s))], fill="#1d5fa8", width=3)
    for o in plan["objekte"]:
        marke(o["x"], o["z"], o.get("name", o["id"]), "#ffffff", "#1c1e20")
    for name, c in kams.items():
        marke(c["pos"][0], c["pos"][2], name, "#1d5fa8", "#ffffff")
    return im


def pruefen(datei, plan):
    for feld in ("id", "raum", "objekte", "kameras"):
        if feld not in plan:
            mv.fehler(f"{datei}: {feld} fehlt")
    ids = [o.get("id") for o in plan["objekte"]]
    if None in ids or len(set(ids)) != len(ids):
        mv.fehler(f"{datei}: jedes Objekt braucht eine eigene id")
    if falsch := set(plan["raum"].get("waende", [])) - set(WAENDE):
        mv.fehler(f"{datei}: unbekannte Wand {', '.join(falsch)}")
    for name, c in plan["kameras"].items():
        if not re.fullmatch(r"\w+", name):
            mv.fehler(f"{datei}: Kameraname {name!r} nur aus Buchstaben, Ziffern und _")
        if c.get("format", "16:9") not in FORMATE:
            mv.fehler(f"{name}: format {c['format']} gibt es nicht ({', '.join(FORMATE)})")
        alle = set(ids) | {o["id"] for o in c.get("zusatz", [])}
        if falsch := (set(c.get("sichtbar", [])) | set(c.get("unsichtbar", [])) | set(c.get("ohne", []))) - alle:
            mv.fehler(f"{name}: unbekannte Objekte {', '.join(sorted(falsch))}")
    return plan


def bauen(datei, nur):
    plan = pruefen(datei, mv.lies_json(datei))
    raum, hinweise, zeilen = [(f, c, 0) for f, c in raumflaechen(plan["raum"])], [], []
    r = plan["raum"]
    for o in plan["objekte"]:
        p = np.concatenate([f for f, _ in setzen(o)])
        if p[:, 0].min() < -.05 or p[:, 0].max() > r["b"] + .05 or p[:, 2].min() < -.05 or p[:, 2].max() > r["t"] + .05 or p[:, 1].max() > r["h"] + .05:
            hinweise.append(f"{o['id']} ragt aus dem Raum")
    for name, c in plan["kameras"].items():
        if nur and name not in nur:
            continue
        objekte = [o for o in plan["objekte"] if o["id"] not in c.get("ohne", [])] + c.get("zusatz", [])
        im, num, frei = render(raum + [(f, fa, i) for i, o in enumerate(objekte, 1) for f, fa in setzen(o)], c, FORMATE[c.get("format", "16:9")])
        ziel = mv.ROOT / f"Set-Layout/layoutbilder/LAYOUT_{name}.png"
        ziel.parent.mkdir(parents=True, exist_ok=True)
        im.save(ziel)
        zahl, rand = np.bincount(num[num > 0], minlength=len(objekte) + 1), set(np.concatenate([num[0], num[-1], num[:, 0], num[:, -1]]))
        sicht = {}
        for i, o in enumerate(objekte, 1):
            if zahl[i] / num.size >= MINDEST:
                verdeckt = round(100 * (1 - zahl[i] / frei[i]))
                sicht[o["id"]] = (verdeckt, i in rand)
        for x in c.get("sichtbar", []):
            if x not in sicht:
                hinweise.append(f"{name}: {x} soll zu sehen sein, ist es aber nicht")
            elif sicht[x][0] > 60:
                hinweise.append(f"{name}: {x} ist zu {sicht[x][0]} % verdeckt")
        hinweise += [f"{name}: {x} soll nicht zu sehen sein, ist es aber" for x in c.get("unsichtbar", []) if x in sicht]
        namen = {o["id"]: o.get("name", o["id"]) for o in objekte}
        zeilen.append((name, ", ".join(namen[i] + (" (angeschnitten)" if a else "") + (f" (zu {v} % verdeckt)" if v > 30 else "") for i, (v, a) in sicht.items()) or "nichts",
                       ", ".join(namen[i] for i in namen if i not in sicht) or "–"))
    if not nur:
        grundriss(plan).save(mv.ROOT / f"Set-Layout/layoutbilder/GRUNDRISS_{plan['id']}.png")
        z = [f"# Raumplan {plan.get('name', plan['id'])}", "", f"Erzeugt von `set_layout.py` aus `{datei}`. Der Raumplan gilt für alle Bilder dieses Schauplatzes.", "",
             f"![Grundriss](layoutbilder/GRUNDRISS_{plan['id']}.png)", "", f"Raum: {r['b']} × {r['t']} m, {r['h']} m hoch. x = Abstand von links, z = Abstand von der Rückwand.", "",
             "| Gegenstand | x | z | Unterkante | Aussehen |", "|---|---|---|---|---|"]
        z += [f"| {o.get('name', o['id'])} | {o['x']} | {o['z']} | {o.get('y', 0)} | {o.get('aussehen', '')} |" for o in plan["objekte"]]
        z += ["", "## Kameras", "", "| Bild | Zu sehen | Nicht zu sehen |", "|---|---|---|"] + [f"| [{n}](layoutbilder/LAYOUT_{n}.png) | {a} | {b} |" for n, a, b in zeilen]
        if plan.get("regeln"):
            z += ["", "## Regeln", ""] + [f"- {x}" for x in plan["regeln"]]
        z += ["", "## Prüfung", ""] + ([f"- {h}" for h in hinweise] or ["Alle Vorgaben erfüllt."])
        mv.schreib(f"Set-Layout/RAUMPLAN_{plan['id']}.md", "\n".join(z))
    print(f"{plan['id']}: {len(zeilen)} Layoutbilder")
    for h in hinweise:
        print("  PRÜFEN", h)
    return bool(hinweise)


def main():
    a, nur = sys.argv[1:], None
    if "--nur" in a:
        i = a.index("--nur")
        nur = set(a[i + 1].split(","))
        del a[i:i + 2]
    dateien = a or sorted(p.relative_to(mv.ROOT).as_posix() for p in (mv.ROOT / "Set-Layout").glob("*.json"))
    if not dateien:
        mv.fehler("In Set-Layout/ liegt noch kein Raumplan (*.json)")
    kameras = [n for d in dateien for n in mv.lies_json(d).get("kameras", {})]
    if doppelt := {n for n in kameras if kameras.count(n) > 1}:
        mv.fehler(f"Kameraname mehrfach vergeben: {', '.join(sorted(doppelt))}")
    if nur and nur - set(kameras):
        mv.fehler(f"Kamera gibt es nicht: {', '.join(sorted(nur - set(kameras)))}")
    sys.exit(1 if sum([bauen(d, nur) for d in dateien]) else 0)


if __name__ == "__main__":
    main()
