"""Colas buenas y callejones.

Una cola buena es un sufijo de sigma cuyos pisos estan anidados.
Mide por largo: colas buenas, colas sin punto que anteponer (callejon), colas sin extension completa.
Uso: python3 exp_colas.py familia pruebas semilla [modos]
"""
import itertools
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from lider import Lider


def analizar(L):
    m, g = L.m, L.g
    stats = {}

    def rec(cola, Q, sup):
        """Devuelve True si la cola se extiende a una sigma completa."""
        n = len(cola)
        d = stats.setdefault(n, [0, 0, 0])  # buenas, callejones, sin extension completa
        d[0] += 1
        if n == m:
            return True
        hijos = 0
        completa = False
        for x in range(m):
            if Q >> x & 1:
                continue
            inf = L.piso(x, cola)
            if not L.anidado(sup, inf, L.a[cola[0]]):
                continue
            hijos += 1
            if rec([x] + cola, Q | 1 << x, inf):
                completa = True
        if hijos == 0:
            d[1] += 1
        if not completa:
            d[2] += 1
        return completa

    pts = list(range(m))
    for r in (2, 3):
        for Lf in itertools.permutations(pts, r):
            QL = sum(1 << x for x in Lf)
            if not g.collinear(QL):
                continue
            # recta final maximal: ningun otro punto colineal con L puede quedar fuera si r = 2
            for zk in pts:
                if QL >> zk & 1 or g.collinear(QL | 1 << zk):
                    continue
                rec([zk] + list(Lf), QL | 1 << zk, L.piso(zk, list(Lf)))
    return stats


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    total = {}
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        st = analizar(Lider(m, R, a))
        for n, d in st.items():
            t = total.setdefault((m, n), [0, 0, 0])
            for k in range(3):
                t[k] += d[k]
    print("seg", round(time.time() - t0, 1))
    print("(m, largo): [colas buenas, callejones, sin extension completa]")
    for k in sorted(total):
        print(k, total[k])
    json.dump({"familia": familia, "pruebas": pruebas, "semilla": semilla,
               "tabla": {"%d,%d" % k: v for k, v in total.items()}},
              open(os.path.join(AQUI, "registros", "colas_%s_%d.json" % (familia, semilla)), "w"), indent=1)


if __name__ == "__main__":
    main()
