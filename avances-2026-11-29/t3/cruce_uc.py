"""Cruce de dos programas para el cubrimiento universal de nivel 1.

Programa 1: exp_uc_k.nivel (conjuntos de cortes con busqueda binaria, sobre pisos.Pisos).
Programa 2: verif_lemas.cubre_todo (fuerza bruta sobre listas de bloques, sin pisos.Pisos).
Compara, para cada primer centro p, si existe q con cubrimiento universal.
Uso: python3 cruce_uc.py familia pruebas semilla
"""
import itertools
import json
import os
import random
import sys

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from exp_uc_k import nivel
from pisos import Pisos
from verif_lemas import cubre_todo


def bloques_directos(m, R, vivos, c):
    """Bloques del centro c entre los puntos vivos, sin usar Geo."""
    out = []
    usados = set()
    for x in sorted(vivos):
        if x == c or x in usados:
            continue
        b = [x]
        for L in R:
            if c in L and x in L:
                b = [y for y in L if y != c and y in vivos]
        usados.update(b)
        out.append(tuple(b))
    return out


def colineal(R, S):
    S = set(S)
    return len(S) <= 2 or any(S <= set(L) for L in R)


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    comp = disc = 0
    for i in range(pruebas):
        m, R = gen()
        a = pesos(m, rng, rng.choice(MODOS))
        P = Pisos(m, R, a)
        for p in range(m):
            vivos = set(range(m)) - {p}
            if colineal(R, vivos):
                continue
            n1 = nivel(P, (1 << m) - 1, p, 1) == 1
            inf = bloques_directos(m, R, vivos, p)
            n2 = False
            for q in sorted(vivos):
                v2 = vivos - {q}
                sup = bloques_directos(m, R, v2, q)
                if colineal(R, v2):
                    # la cadena termina: basta un orden cubierto del ultimo piso
                    from verif_lemas import cortes, anida
                    ci = [cortes(o, a) for o in itertools.permutations(inf)]
                    n2 = any(anida(cortes(o2, a), c, a[q]) for o2 in itertools.permutations(sup) for c in ci)
                    if n2:
                        break
                    continue
                if cubre_todo(a, inf, sup, a[q]):
                    n2 = True
                    break
            comp += 1
            disc += n1 != n2
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "comparaciones": comp, "discrepancias": disc}
    json.dump(out, open(os.path.join(AQUI, "registros", "cruce_uc_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print(out)


if __name__ == "__main__":
    main()
