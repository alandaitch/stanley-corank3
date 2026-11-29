"""Ascenso de colinas contra UC: busca pesos con nivel de cadena universal alto o sin cadena.

Objetivo a maximizar: (nivel, cantidad de segundos centros sin cubrimiento universal de nivel 1).
Nivel None (sin cadena hasta kmax) seria un candidato a contraejemplo de UC.
Uso: python3 colinas_uc.py geometria arranques pasos semilla [kmax]
"""
import json
import os
import random
import sys
import time

from base import AQUI, ag23, catalogo3, fano, pesos
from exp_uc_k import nivel
from pisos import Pisos


def main():
    nombre, arranques, pasos, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    kmax = int(sys.argv[5]) if len(sys.argv) > 5 else 5
    rng = random.Random(semilla)
    if nombre == "fano":
        geos = [fano()]
    elif nombre == "ag23":
        geos = [ag23()]
    else:
        k = int(nombre[3:])
        geos = catalogo3(k, k)
    t0 = time.time()
    hist = {}
    peor = None
    evals = 0

    def valor(m, R, a, p):
        P = Pisos(m, R, a)
        k = nivel(P, (1 << m) - 1, p, kmax)
        return 99 if k is None else k

    for s in range(arranques):
        m, R = rng.choice(geos)
        a = pesos(m, rng, rng.choice(["casi", "ancho", "perm", "u12", "geo"]))
        p = rng.randrange(m)
        if Pisos(m, R, a).g.collinear(((1 << m) - 1) & ~(1 << p)):
            continue
        v = valor(m, R, a, p)
        evals += 1
        for _ in range(pasos):
            b = list(a)
            mov = rng.random()
            i, j = rng.sample(range(m), 2)
            if mov < 0.4:
                b[i] = max(1, b[i] + rng.choice([-1, 1]) * rng.randint(1, max(1, max(a) // 10)))
            elif mov < 0.7:
                b[i], b[j] = b[j], b[i]
            else:
                b[i] = max(1, b[j] + rng.randint(-2, 2))
            v2 = valor(m, R, b, p)
            evals += 1
            if v2 >= v:
                a, v = b, v2
            if v == 99:
                break
        hist[v] = hist.get(v, 0) + 1
        if peor is None or v > peor[0]:
            peor = (v, {"m": m, "rectas": R, "a": a, "p": p})
        json.dump({"geometria": nombre, "arranques_hechos": s + 1, "pasos": pasos, "semilla": semilla, "kmax": kmax,
                   "evaluaciones": evals, "histograma_de_nivel_final": hist, "nivel_maximo": peor[0], "peor": peor[1],
                   "seg": round(time.time() - t0, 1)},
                  open(os.path.join(AQUI, "registros", "colinas_uc_%s_%d.json" % (nombre, semilla)), "w"), indent=1)
        if v == 99:
            break
    print({"geometria": nombre, "evaluaciones": evals, "histograma_de_nivel_final": hist, "nivel_maximo": peor[0], "peor": peor[1]})


if __name__ == "__main__":
    main()
