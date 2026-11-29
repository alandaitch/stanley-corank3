"""Normalizacion: para un orden de borrado fijo compara tres existencias.

A: existen ordenes de bloques anidados (libres).
B: existen ordenes anidados con el centro siguiente en el primer bloque (V2).
C: la pila de lider esta anidada, para algun orden del resto final.
Uso: python3 exp_normal.py familia pruebas semilla [modos]
"""
import itertools
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_lider_r1 import buena
from exp_todo_orden import geos_de
from lider import Lider
from pisos import Pisos


def existe(P, orden, v2):
    """Ordenes anidados para el orden de borrado dado (lista de centros)."""
    Q = (1 << P.m) - 1
    k = len(orden)

    def rec(s, Q, prev, obligado):
        j = orden[s]
        Qn = Q & ~(1 << j)
        for o in P.ordenes_anidados(Q, j, prev):
            if s == k - 1:
                return True
            if v2 and not o[0] >> orden[s + 1] & 1:
                continue
            if rec(s + 1, Qn, P.cortes([P.masa(b) for b in o]), None):
                return True
        return False
    return rec(0, Q, None, None)


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    cnt = {}
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        P = Pisos(m, R, a)
        L = Lider(m, R, a)
        g = P.g
        full = (1 << m) - 1
        # ordenes de borrado: prefijos de permutaciones hasta que el resto es colineal
        vistos = set()
        for perm in itertools.permutations(range(m)):
            Q = full
            k = 0
            while not g.collinear(Q):
                Q &= ~(1 << perm[k])
                k += 1
            # el ultimo centro perm[k-1] deja Q colineal; Q_k (antes) tiene rango 3
            clave = perm[:k]
            if clave in vistos:
                continue
            vistos.add(clave)
            A = existe(P, list(clave), False)
            B = existe(P, list(clave), True)
            resto = [x for x in range(m) if Q >> x & 1]
            C = any(buena(L, list(clave) + list(r)) for r in itertools.permutations(resto))
            key = "A=%d B=%d C=%d" % (A, B, C)
            cnt[key] = cnt.get(key, 0) + 1
    print("seg", round(time.time() - t0, 1))
    for k in sorted(cnt):
        print(k, cnt[k])
    json.dump({"familia": familia, "pruebas": pruebas, "semilla": semilla, "cuenta": cnt},
              open(os.path.join(AQUI, "registros", "normal_%s_%d.json" % (familia, semilla)), "w"), indent=1)


if __name__ == "__main__":
    main()
