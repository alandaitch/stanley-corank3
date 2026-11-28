"""Experimento 6: ascenso de colinas contra R1.

Objetivo: minimizar la holgura. La holgura cuenta los primeros centros que completan una pila R1.
Holgura 0 es un contraejemplo a R1.
Uso: python3 exp_colinas.py familia arranques pasos semilla [maxrecta]
"""
import json
import os
import random
import sys
import time

from nucleo import (AQUI, ag23, azar_triples, catalogo, fano, pesos, primeros_validos, rango3,
                    restringir, sts13, sts15)


def geometrias(familia, rng, maxrecta):
    if familia == "sts":
        return [fano(), ag23(), sts13()]
    if familia == "cat":
        out = []
        for m in (7, 8, 9):
            for big in catalogo(m):
                if all(len(L) <= maxrecta for L in big) and len(big) >= m - 4 and (
                        maxrecta == 3 or any(len(L) == maxrecta for L in big)):
                    out.append((m, [tuple(L) for L in big]))
        return out
    if familia == "sub":
        out = []
        for _ in range(200):
            m, R = rng.choice([sts13(), sts15()])
            m2, R2 = restringir(m, R, rng.sample(range(m), rng.randint(8, 11)))
            if rango3(m2, R2):
                out.append((m2, R2))
        return out
    if familia == "azar":
        out = []
        while len(out) < 200:
            m2, R2 = azar_triples(rng.randint(8, 11), rng, densidad=1.0, maxrecta=maxrecta)
            if rango3(m2, R2):
                out.append((m2, R2))
        return out
    raise ValueError(familia)


def vecino(a, rng):
    b = list(a)
    i = rng.randrange(len(b))
    modo = rng.random()
    if modo < 0.4:
        b[i] = max(1, b[i] + rng.choice([-3, -2, -1, 1, 2, 3]))
    elif modo < 0.7:
        b[i] = max(1, int(b[i] * rng.choice([0.5, 0.7, 1.5, 2.0])))
    elif modo < 0.85:
        j = rng.randrange(len(b))
        b[i] = b[j] + rng.choice([-1, 0, 1]) if b[j] > 1 else 1
    else:
        j = rng.randrange(len(b))
        k = rng.randrange(len(b))
        b[i] = max(1, b[j] + b[k] + rng.choice([-1, 0, 1]))
    return b


def main():
    familia, arranques, pasos, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    maxrecta = int(sys.argv[5]) if len(sys.argv) > 5 else 3
    rng = random.Random(semilla)
    geos = geometrias(familia, rng, maxrecta)
    nombre = os.path.join(AQUI, "registros", "colinas_%s_%d_%d.json" % (familia, maxrecta, semilla))
    reg = {"familia": familia, "maxrecta": maxrecta, "arranques": 0, "evaluaciones": 0,
           "holgura_minima": None, "histograma_final": {}, "fallas": []}
    t0 = time.time()
    for r in range(arranques):
        m, R = rng.choice(geos)
        a = pesos(m, rng, rng.choice(["casi", "casi2", "perm", "geo", "u12", "pocos"]))
        v = primeros_validos(m, R, a, limite=300000)
        reg["evaluaciones"] += 1
        if v is None:
            continue
        h = len(v)
        for _ in range(pasos):
            if h == 0:
                break
            b = vecino(a, rng)
            v2 = primeros_validos(m, R, b, limite=300000)
            reg["evaluaciones"] += 1
            if v2 is None:
                continue
            if len(v2) <= h:
                a, h = b, len(v2)
        if h == 0:
            reg["fallas"].append({"m": m, "rectas": R, "pesos": a})
            print("FALLA", m, R, a, flush=True)
        reg["arranques"] = r + 1
        reg["histograma_final"][str(h)] = reg["histograma_final"].get(str(h), 0) + 1
        if reg["holgura_minima"] is None or h < reg["holgura_minima"][0]:
            reg["holgura_minima"] = [h, m, R, a]
        reg["seg"] = round(time.time() - t0, 1)
        json.dump(reg, open(nombre, "w"), indent=1)
    print(familia, maxrecta, "arranques", reg["arranques"], "evaluaciones", reg["evaluaciones"],
          "holgura minima", reg["holgura_minima"][0] if reg["holgura_minima"] else None,
          "fallas", len(reg["fallas"]), "hist", reg["histograma_final"])


if __name__ == "__main__":
    main()
