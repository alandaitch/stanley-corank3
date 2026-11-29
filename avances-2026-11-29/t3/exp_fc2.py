"""Experimento FC2: dos primeros centros prescritos (p, q), orden libre despues.

Mide cuantos pares (p, q) admiten pila. Registra el rango de peso de q en N - p.
Uso: python3 exp_fc2.py familia pruebas semilla [modos]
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
    t0 = time.time()
    tot = fallas = 0
    por_rango = {}
    ejemplos = []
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
            ords = list(P.ordenes_anidados(Q, p, None))
            cs = set(P.cortes([P.masa(b) for b in o]) for o in ords)
            pts = sorted(P.puntos(Qn), key=lambda x: -a[x])
            for r, q in enumerate(pts):
                ok = any(P.vivo_centro(Qn, q, c) for c in cs)
                tot += 1
                d = por_rango.setdefault(r, [0, 0])
                d[0] += 1
                if not ok:
                    fallas += 1
                    d[1] += 1
                    if len(ejemplos) < 10:
                        ejemplos.append({"m": m, "rectas": R, "a": a, "p": p, "q": q, "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "pares": tot, "fallas": fallas,
           "por_rango_de_q": por_rango, "ejemplos": ejemplos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "fc2_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "ejemplos"})
    for x in ejemplos[:5]:
        print("ej", x)


if __name__ == "__main__":
    main()
