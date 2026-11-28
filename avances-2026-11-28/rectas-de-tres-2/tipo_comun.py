"""Tipo comun en el cono casi igual.

Fija un orden de rangos de los desvios eps. Muestrea muchos eps con ese orden.
Calcula los pares (orden inferior, orden superior) anidados en cada muestra.
Interseca esos pares. Busca una pila con pares de la interseccion.
Uso: python3 tipo_comun.py geometria permutaciones muestras semilla
"""
import itertools
import json
import os
import random
import sys

from vivos import AQUI, W, cortes, geometrias, orden_pa, superiores
from bloques import pisos_de_orden


def eps_con_rangos(rango, rng, tope=1000):
    """eps con eps[x] creciente en rango[x]. Saltos de varias formas."""
    m = len(rango)
    forma = rng.choice(["unif", "expo", "dos", "pot"])
    if forma == "unif":
        sal = [rng.random() for _ in range(m)]
    elif forma == "expo":
        sal = [rng.expovariate(1) ** 3 for _ in range(m)]
    elif forma == "dos":
        sal = [rng.choice([0.01, 1]) * (1 + rng.random() * 0.01) for _ in range(m)]
    else:
        sal = [2 ** rng.uniform(-12, 0) for _ in range(m)]
    vals, acc = [], 0.0
    for s in sal:
        acc += s
        vals.append(acc)
    esc = (tope - 1) / vals[-1]
    v = sorted(set(int(x * esc) for x in vals))
    if len(v) < m:
        return None
    return [v[rango[x]] for x in range(m)]


def pares_validos(a, pisos):
    """Por transicion: conjunto de pares (o_inf, o_sup) anidados."""
    out = []
    for s in range(len(pisos) - 1):
        bl, bl2 = pisos[s][1], pisos[s + 1][1]
        tau = a[pisos[s + 1][0]]
        S = set()
        for o in itertools.permutations(range(len(bl))):
            ci = cortes(a, [bl[i] for i in o])
            for o2 in superiores(a, bl2, ci, tau):
                S.add((o, o2))
        out.append(S)
    return out


def hay_pila(pares, pisos):
    vivos = set(itertools.permutations(range(len(pisos[-1][1]))))
    for s in range(len(pares) - 1, -1, -1):
        vivos = {o for (o, o2) in pares[s] if o2 in vivos}
    return len(vivos) > 0


def main():
    nom, nperm, nmues, sem = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(sem)
    m, R = geometrias(nom, rng)
    res = {"geometria": nom, "permutaciones": 0, "con_tipo_comun": 0, "sin_tipo": []}
    for it in range(nperm):
        rango = list(range(m))
        rng.shuffle(rango)
        inter = None
        pisos0 = None
        for _ in range(nmues):
            e = eps_con_rangos(rango, rng)
            if e is None:
                continue
            a = [W + x for x in e]
            o = orden_pa(m, R, a)
            if o is None:
                break
            pisos = pisos_de_orden(m, R, o)
            pisos0 = pisos
            pv = pares_validos(a, pisos)
            inter = pv if inter is None else [x & y for x, y in zip(inter, pv)]
        if inter is None:
            continue
        res["permutaciones"] += 1
        if hay_pila(inter, pisos0):
            res["con_tipo_comun"] += 1
        else:
            res["sin_tipo"].append(rango)
            print("SIN TIPO", rango, flush=True)
    print(json.dumps({k: v if k != "sin_tipo" else len(v) for k, v in res.items()}))
    json.dump(res, open(os.path.join(AQUI, "registros", "tipo_comun_%s_%d.json" % (nom, sem)), "w"), indent=1)


if __name__ == "__main__":
    main()
