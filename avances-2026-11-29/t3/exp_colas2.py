"""Extension de colas buenas segun rasgos de la cola.

Para cada cola buena (q, y_1, ...) y cada punto p fuera de la cola mide si p se antepone.
Rasgos: qmax (q es el mas pesado de la cola), pares de p dentro de la cola (0, 1, 2, 3+),
x0 (q tiene pareja en el piso de p).
Uso: python3 exp_colas2.py familia pruebas semilla [modos]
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


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    tabla = {}
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        L = Lider(m, R, a)
        g = L.g

        def rec(cola, Q, sup):
            if len(cola) == m:
                return
            q = cola[0]
            qmax = a[q] >= max(a[x] for x in cola)
            for x in range(m):
                if Q >> x & 1:
                    continue
                inf = L.piso(x, cola)
                ok = L.anidado(sup, inf, a[q])
                npar = sum(1 for msk in g.through[x] if bin(msk & Q).count("1") == 2)
                x0 = bin(g.line_of[x][q] & Q).count("1") == 2
                key = "qmax=%d pares=%d x0=%d" % (qmax, min(npar, 3), x0)
                d = tabla.setdefault(key, [0, 0])
                d[0] += 1
                d[1] += ok
                if ok:
                    rec([x] + cola, Q | 1 << x, inf)

        pts = list(range(m))
        for r in (2, 3):
            for Lf in itertools.permutations(pts, r):
                QL = sum(1 << x for x in Lf)
                if not g.collinear(QL):
                    continue
                for zk in pts:
                    if QL >> zk & 1 or g.collinear(QL | 1 << zk):
                        continue
                    rec([zk] + list(Lf), QL | 1 << zk, L.piso(zk, list(Lf)))
    print("seg", round(time.time() - t0, 1))
    for k in sorted(tabla):
        d = tabla[k]
        print(k, d, round(d[1] / d[0], 3))
    json.dump({"familia": familia, "pruebas": pruebas, "semilla": semilla, "tabla": tabla},
              open(os.path.join(AQUI, "registros", "colas2_%s_%d.json" % (familia, semilla)), "w"), indent=1)


if __name__ == "__main__":
    main()
