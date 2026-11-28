"""Experimento 2: que restricciones de forma admiten solucion con R1.

Para cada instancia cuenta los primeros centros que completan una pila con cada forma.
Uso: python3 exp_formas.py pruebas semilla
"""
import json
import os
import random
import sys

from bloques import PorBloques, orden_r1, pila_anidada
from nucleo import AQUI, ag23, catalogo, fano, pesos, sts13

FORMAS = ["libre", "Gprimero", "Gultimo", "Gpunta", "desc", "asc"]


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    base = [fano(), ag23(), sts13()]
    for m in (7, 8, 9):
        base += [(m, [tuple(L) for L in big]) for big in catalogo(m) if all(len(L) <= 3 for L in big) and len(big) >= m - 3]
    sin = {f: 0 for f in FORMAS}
    ejemplos = {f: [] for f in FORMAS}
    for i in range(pruebas):
        m, R = rng.choice(base)
        a = pesos(m, rng, rng.choice(["casi", "perm", "ancho", "pot"]))
        if len(set(a)) < m:
            continue
        for f in FORMAS:
            ok = 0
            for p in range(m):
                B = PorBloques(m, R, a, orden_r1(m, R, a, p), modo=f, limite=300000)
                try:
                    pila = B.resolver()
                except TimeoutError:
                    pila = None
                if pila is not None:
                    assert pila_anidada(a, pila)
                    ok += 1
            if ok == 0:
                sin[f] += 1
                if len(ejemplos[f]) < 5:
                    ejemplos[f].append({"m": m, "rectas": R, "pesos": a})
    print(pruebas, sin)
    json.dump({"pruebas": pruebas, "sin_solucion": sin, "ejemplos": ejemplos},
              open(os.path.join(AQUI, "registros", "formas_%d.json" % semilla), "w"), indent=1)


if __name__ == "__main__":
    main()
