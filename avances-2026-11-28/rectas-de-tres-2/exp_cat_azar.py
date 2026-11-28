"""Experimento D4: catalogos de 9 y 10 puntos con ordenes de rangos al azar.

Rectas de 3 puntos como maximo. Variantes de Pa: 'tercero', 'A' y 'B'.
Uso: python3 exp_cat_azar.py m pruebas semilla
"""
import json
import os
import random
import sys
import time

from dominio import AQUI, orden_r1_rangos, pila_dom, pisos_de_orden, tabla_rectas
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
from geom import catalogo  # noqa: E402
from nucleo import rango3  # noqa: E402


def main():
    m, pruebas, sem = map(int, sys.argv[1:4])
    rng = random.Random(sem)
    geos = [[tuple(L) for L in b] for b in catalogo(m) if all(len(L) <= 3 for L in b) and rango3(m, b)]
    r = {"m": m, "geometrias": len(geos), "tercero": [0, 0], "A": [0, 0], "B": [0, 0], "fallas": []}
    t0 = time.time()
    for i in range(pruebas):
        R = rng.choice(geos)
        rango = list(range(m))
        rng.shuffle(rango)
        otros = tabla_rectas(m, R)
        pr = sorted(range(m), key=lambda x: rango[x])
        h1, h2 = pr[0], pr[1]
        var = [("tercero", otros[h1][h2][0])] if otros[h1][h2] else [("A", h1), ("B", h2)]
        for nom, p1 in var:
            P = pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1))
            ok = pila_dom(P, rango) is not None
            r[nom][0 if ok else 1] += 1
            if not ok:
                r["fallas"].append({"rectas": R, "rango": rango, "variante": nom})
                print("FALLA", R, rango, nom, flush=True)
    r["seg"] = round(time.time() - t0, 1)
    json.dump(r, open(os.path.join(AQUI, "registros", "cat_azar_%d_%d.json" % (m, sem)), "w"), indent=1)
    print({k: (len(v) if k == "fallas" else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
