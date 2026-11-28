"""Experimento 12: R1 y Pa en sistemas de Steiner de 21, 25 y 27 puntos.

STS(21) y STS(25) son ciclicos. STS(27) es AG(3,3).
Uso: python3 exp_grandes.py pruebas semilla
"""
import itertools
import json
import os
import random
import sys
import time

from bloques import tabla_rectas
from nucleo import AQUI, MODOS, anidada, buscar_r1, ciclico, es_lineal, pesos


def sts21():
    return ciclico(21, ([0, 1, 3], [0, 4, 12], [0, 5, 11], [0, 7, 14]))


def sts25():
    return ciclico(25, ([0, 1, 3], [0, 4, 11], [0, 5, 13], [0, 6, 15]))


def sts27():
    pts = list(itertools.product(range(3), repeat=3))
    idx = {p: i for i, p in enumerate(pts)}
    rectas = set()
    for p, q in itertools.combinations(pts, 2):
        r = tuple((-p[i] - q[i]) % 3 for i in range(3))
        rectas.add(tuple(sorted((idx[p], idx[q], idx[r]))))
    return 27, sorted(rectas)


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    out = {}
    for nombre, (m, R) in (("sts21", sts21()), ("sts25", sts25()), ("sts27", sts27())):
        assert es_lineal(m, R) and 3 * len(R) == m * (m - 1) // 2
        otros = tabla_rectas(m, R)
        c = {"r1": {"si": 0, "no": 0, "limite": 0}, "pa": {"si": 0, "no": 0, "limite": 0}}
        t0 = time.time()
        for i in range(pruebas):
            a = pesos(m, rng, rng.choice(MODOS))
            r = sorted(range(m), key=lambda x: (-a[x], x))
            p = otros[r[0]][r[1]][0]
            e, pila = buscar_r1(m, R, a, limite=300000, primero=p)
            c["pa"][e] += 1
            if e == "si":
                assert anidada(pila, a)
                c["r1"]["si"] += 1
            else:
                e2, pila = buscar_r1(m, R, a, limite=300000)
                c["r1"][e2] += 1
                print(nombre, "Pa", e, "R1", e2, a, flush=True)
            out[nombre] = {"hechas": i + 1, "cuenta": c, "seg": round(time.time() - t0, 1)}
            if i % 20 == 19:
                json.dump(out, open(os.path.join(AQUI, "registros", "grandes_%d.json" % semilla), "w"), indent=1)
        json.dump(out, open(os.path.join(AQUI, "registros", "grandes_%d.json" % semilla), "w"), indent=1)
        print(nombre, c, "seg %.1f" % (time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
