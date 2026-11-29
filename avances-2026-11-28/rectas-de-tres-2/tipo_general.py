"""Experimento E4: tipo comun en el cono general de un orden de rangos, con primer centro libre.

Fija un orden de rangos. Muestrea pesos generales con ese orden: casi iguales, dispares, geometricos y mixtos.
Para cada primer centro p1, interseca los pares (orden inferior, orden superior) anidados en todas las muestras.
Un tipo comun para p1 es una pila con todos sus pares en la interseccion.
Uso: python3 tipo_general.py geometria permutaciones muestras semilla
"""
import json
import os
import random
import sys

from vivos import AQUI, geometrias, orden_desde
from bloques import pisos_de_orden  # noqa: E402
from tipo_comun import hay_pila, pares_validos


def valores(m, rng):
    """m pesos distintos, de mayor a menor, de una familia al azar."""
    forma = rng.choice(["casi", "unif", "geo", "pocos", "pot", "padovan"])
    while True:
        if forma == "casi":
            v = [10 ** 5 + rng.randrange(1000) for _ in range(m)]
        elif forma == "unif":
            v = [rng.randint(1, 60) for _ in range(m)]
        elif forma == "geo":
            v = [int(1.7 ** rng.uniform(0, 14)) + 1 for _ in range(m)]
        elif forma == "pocos":
            v = [rng.randint(1, 3) * 100 + rng.randrange(50) for _ in range(m)]
            for i in rng.sample(range(m), rng.randint(1, 3)):
                v[i] = rng.randint(400, 4000)
        elif forma == "pot":
            v = [int(2 ** rng.uniform(0, 16)) + 1 for _ in range(m)]
        else:
            b = [1, 1, 1]
            while len(b) < m + 3:
                b.append(b[-2] + b[-3])
            v = [x * 10 + rng.randrange(5) for x in b[3:m + 3]]
        if len(set(v)) == m:
            return sorted(v, reverse=True), forma


def main():
    nom, nperm, nmues, sem = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(sem)
    m, R = geometrias(nom, rng)
    res = {"geometria": nom, "rectas": R, "permutaciones": 0, "con_tipo_comun": 0,
           "por_p1_con_tipo": [], "sin_tipo": []}
    for it in range(nperm):
        rango = list(range(m))
        rng.shuffle(rango)
        muestras = [valores(m, rng) for _ in range(nmues)]
        buenos = []
        for p1 in range(m):
            inter = None
            P0 = None
            for v, _ in muestras:
                a = [v[rango[x]] for x in range(m)]
                o = orden_desde(m, R, a, p1)
                P = pisos_de_orden(m, R, o)
                if P0 is None:
                    P0 = P
                pv = pares_validos(a, P)
                inter = pv if inter is None else [x & y for x, y in zip(inter, pv)]
            if hay_pila(inter, P0):
                buenos.append(p1)
        res["permutaciones"] += 1
        res["por_p1_con_tipo"].append({"rango": rango, "p1_por_rango": sorted(rango[p] for p in buenos)})
        if buenos:
            res["con_tipo_comun"] += 1
        else:
            res["sin_tipo"].append(rango)
            print("SIN TIPO COMUN", rango, flush=True)
    out = os.path.join(AQUI, "registros", "tipo_general_%s_%d.json" % (nom, sem))
    json.dump(res, open(out, "w"), indent=1)
    print(nom, "permutaciones", res["permutaciones"], "con tipo comun", res["con_tipo_comun"])


if __name__ == "__main__":
    main()
