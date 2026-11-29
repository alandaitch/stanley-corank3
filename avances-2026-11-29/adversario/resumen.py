"""Resumen de los registros: holgura mínima por zona y estado del exhaustivo."""
import glob
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))


def main():
    zonas = {}
    for f in sorted(glob.glob(os.path.join(AQUI, "registros", "adv_*.jsonl"))):
        clave = os.path.basename(f)[4:-6]
        arr = []
        for line in open(f):
            d = json.loads(line)
            if not d.get("resumen"):
                arr.append(d)
        if not arr:
            continue
        b = min(arr, key=lambda d: (d["frac"], d["h"]))
        ceros = [d for d in arr if d["h"] == 0]
        sin_plazo = [d for d in arr if d["plazos"] == 0]
        b2 = min(sin_plazo, key=lambda d: d["frac"]) if sin_plazo else None
        zonas[clave] = (len(arr), b, ceros, b2)
    print("| Corrida | Arranques | Fracción mínima | h / máximo | Plazos | Mínimo sin plazos | Ceros |")
    print("|---|---:|---:|---:|---:|---:|---:|")
    for k, (n, b, ceros, b2) in zonas.items():
        s2 = "%.3f (%s, m=%d)" % (b2["frac"], b2["tipo"], b2["m"]) if b2 else "-"
        print("| %s | %d | %.3f (%s, m=%d) | %d / %d | %d | %s | %d |" % (
            k, n, b["frac"], b["tipo"], b["m"], b["h"], b["max"], b["plazos"], s2, len(ceros)))
    print()
    for k, (n, b, ceros, b2) in zonas.items():
        print(k, "minimo:", json.dumps({x: b[x] for x in ("tipo", "m", "R", "a", "h", "max", "plazos", "prof")}))
    print()
    for f in sorted(glob.glob(os.path.join(AQUI, "registros", "exh_*.jsonl"))):
        geos = vec = malos = 0
        incompleta = 0
        for line in open(f):
            d = json.loads(line)
            geos += 1
            vec += d["canonicos"]
            malos += len(d["malos"])
            incompleta += not d["completa"]
        print(os.path.basename(f), "geometrías", geos, "vectores canónicos", vec, "malos", malos,
              "geometrías incompletas", incompleta)


if __name__ == "__main__":
    main()
