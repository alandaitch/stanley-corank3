"""Tablas de resumen de las mediciones (archivos giros_*.jsonl.gz).

Uso: python3 resumen.py > resumen.log
"""
import glob
import gzip
import json
from collections import Counter, defaultdict

CLASES = ["G1t", "G1e", "G1x", "G2", "G2x", "G3"]


def pct(a, b):
    return "%5.1f %%" % (100.0 * a / b) if b else "  -  "


def main():
    archivos = sorted(glob.glob("giros_*_*.jsonl.gz"))
    print("Archivos:", ", ".join(archivos))
    print()
    print("Tabla 1. Paredes por geometria y modo. 'gen' = pared generica (una sola relacion).")
    print("%-8s %-8s %7s %7s %9s %9s %9s %9s %9s" % ("geom", "modo", "paredes", "gen", "1 giro", "ninguno",
                                                     "callejon", "tope", "cola_s>=1"))
    porfam = defaultdict(Counter)
    ultimos = Counter()
    ventanas = defaultdict(Counter)
    dist = defaultdict(Counter)
    clases = defaultdict(Counter)
    final = Counter()
    for f in archivos:
        _, geom, modo, _ = f[:-9].split("_")
        t = Counter()
        for l in gzip.open(f, "rt"):
            e = json.loads(l)
            t["paredes"] += 1
            gen = e["relaciones"] == 1
            t["gen"] += gen
            uno = any(e["sirven"].values())
            t["uno"] += uno
            t["ninguno"] += not uno
            t["callejon"] += e["dist"] == "callejon"
            t["tope"] += e["dist"] == "tope"
            s0 = min(e["fallas"])
            if s0 >= 1:
                t["s1"] += 1
                t["cola_mal"] += not e["cola_en_falla"]
            ventanas[geom][e["ventana"]] += 1
            dist[geom][str(e["dist"])] += 1
            for c in CLASES:
                clases[geom][c] += e["sirven"][c] > 0
            clases[geom]["total"] += 1
            for fam in set(e["familias"]):
                porfam[(geom, fam)]["paredes"] += 1
                porfam[(geom, fam)]["ninguno"] += not uno
                porfam[(geom, fam)]["callejon"] += e["dist"] == "callejon"
            k = e["k"]
            d = (k - 2) - s0
            final[(geom, d, "paredes")] += 1
            final[(geom, d, "ninguno")] += not uno
            final[(geom, d, "callejon")] += e["dist"] == "callejon"
            if e["fallas"] == [k - 2]:
                ultimos[(geom, "ultima_pareja")] += 1
                ultimos[(geom, "ultima_pareja_G3")] += e["sirven"]["G3"] > 0
                ultimos[(geom, "ultima_pareja_algun_giro")] += uno
        print("%-8s %-8s %7d %7d %9s %9s %9s %9s %9s" % (
            geom, modo, t["paredes"], t["gen"], pct(t["uno"], t["paredes"]), pct(t["ninguno"], t["paredes"]),
            "%d" % t["callejon"], "%d" % t["tope"], "%d/%d" % (t["s1"] - t["cola_mal"], t["s1"])))
    print()
    print("Tabla 2. Clase de giro simple que sirve (fraccion de paredes).")
    print("%-8s " % "geom" + " ".join("%7s" % c for c in CLASES))
    for g in sorted(clases):
        print("%-8s " % g + " ".join("%7s" % pct(clases[g][c], clases[g]["total"]).strip() for c in CLASES))
    print()
    print("Tabla 3. Ventana minima (etapas consecutivas a cambiar).")
    for g in sorted(ventanas):
        tot = sum(ventanas[g].values())
        print("%-8s " % g + "  ".join("r=%s: %d (%s)" % (r, n, pct(n, tot).strip()) for r, n in sorted(ventanas[g].items())))
    print()
    print("Tabla 4. Distancia minima con giros gruesos por tipos validos en la pared.")
    for g in sorted(dist):
        print("%-8s " % g + "  ".join("%s: %d" % (d, n) for d, n in sorted(dist[g].items())))
    print()
    print("Tabla 5. Paredes que rompen solo la ultima pareja de etapas.")
    for g in sorted(set(k[0] for k in ultimos)):
        n = ultimos[(g, "ultima_pareja")]
        print("%-8s paredes %d, sirve G3 %d, sirve algun giro %d" % (
            g, n, ultimos[(g, "ultima_pareja_G3")], ultimos[(g, "ultima_pareja_algun_giro")]))
    print()
    print("Tabla 6. Segun la distancia del primer par roto al final de la pila (0 = ultimo par).")
    for g in sorted(set(k[0] for k in final)):
        for d in range(10):
            n = final[(g, d, "paredes")]
            if n:
                print("%-8s d=%d paredes %6d  sin giro simple %s  callejon %d" % (
                    g, d, n, pct(final[(g, d, "ninguno")], n), final[(g, d, "callejon")]))
    print()
    print("Tabla 7. Por familia de pesos de un extremo del segmento.")
    for (g, fam) in sorted(porfam):
        c = porfam[(g, fam)]
        print("%-8s %-8s paredes %6d  ninguno %s  callejon %d" % (g, fam, c["paredes"], pct(c["ninguno"], c["paredes"]),
                                                               c["callejon"]))


if __name__ == "__main__":
    main()
