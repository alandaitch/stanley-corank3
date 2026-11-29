"""Rasgos del cubrimiento universal de nivel 1 con q de peso maximo.

Para cada primer centro p y q = punto mas pesado de N - p (unico):
  universal: todo orden del piso de q anida en algun orden del piso de p.
Rasgos: tipo de G (suelto o par), rango de x_0 entre los puntos restantes, pares del piso de p.
Uso: python3 exp_uc_rasgos.py familia pruebas semilla [modos]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from pisos import Pisos


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    tabla = {}
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        P = Pisos(m, R, a)
        Q = (1 << m) - 1
        for p in range(m):
            Qn = Q & ~(1 << p)
            if P.g.collinear(Qn):
                continue
            pts = sorted(P.puntos(Qn), key=lambda x: -a[x])
            if len(pts) > 1 and a[pts[0]] == a[pts[1]]:
                continue
            q = pts[0]
            bl = P.bloques(Q, p)
            G = [b for b in bl if b >> q & 1][0]
            npar = sum(1 for b in bl if bin(b).count("1") == 2 and b != G)
            if bin(G).count("1") == 1:
                tipo = "G suelto"
            else:
                x0 = [x for x in P.puntos(G) if x != q][0]
                tipo = "x0 de rango %d" % min(pts.index(x0), 4)
            dc = set(P.cortes([P.masa(b) for b in o]) for o in P.ordenes_anidados(Q, p, None))
            tau = a[q]
            uni = True
            vistos = set()
            for o2 in P.ordenes_anidados(Qn, q, None):
                c2 = P.cortes([P.masa(b) for b in o2])
                if c2 in vistos:
                    continue
                vistos.add(c2)
                if not any(all(P.cabe(lp, ci, tau) for lp in c2) for ci in dc):
                    uni = False
                    break
            key = "%s; otros pares: %d" % (tipo, min(npar, 4))
            d = tabla.setdefault(key, [0, 0])
            d[0] += 1
            d[1] += uni
    for k in sorted(tabla):
        d = tabla[k]
        print(k, d, round(d[1] / d[0], 3))
    json.dump(tabla, open(os.path.join(AQUI, "registros", "uc_rasgos_%s_%d.json" % (familia, semilla)), "w"), indent=1)


if __name__ == "__main__":
    main()
