"""Cierre local de la clase E.

E: ordenes de un piso con el bloque de un punto mas pesado en una punta.
Cierre: todo orden O de E tiene un piso siguiente (q, O') anidado con O' en E, o terminal.
Variantes del centro siguiente: 'max' (q de peso maximo) y 'libre' (cualquier q).
Uso: python3 exp_cierre_E.py familia pruebas semilla [modos]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from pisos import Pisos


def en_E(P, Q, orden):
    """Q: puntos del piso (sin el centro). El bloque de un punto mas pesado esta en una punta."""
    pts = P.puntos(Q)
    amax = max(P.a[x] for x in pts)
    for b in (orden[0], orden[-1]):
        for x in pts:
            if P.a[x] == amax and b >> x & 1:
                return True
    return False


def cierre(P, Qn, c, centros):
    """Existe (q, O') anidado bajo c con O' en E o terminal. Qn: puntos del piso inferior."""
    for q in centros:
        Q2 = Qn & ~(1 << q)
        fin = P.g.collinear(Q2)
        for o2 in P.ordenes_anidados(Qn, q, c):
            if fin or en_E(P, Q2, o2):
                return True
    return False


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    tot = 0
    falla = {"max": 0, "libre": 0}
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
            pts = P.puntos(Qn)
            amax = max(a[x] for x in pts)
            for orden in P.ordenes_anidados(Q, p, None):
                if not en_E(P, Qn, orden):
                    continue
                c = P.cortes([P.masa(b) for b in orden])
                tot += 1
                if not cierre(P, Qn, c, [x for x in pts if a[x] == amax]):
                    falla["max"] += 1
                    if not cierre(P, Qn, c, pts):
                        falla["libre"] += 1
                        if len(ejemplos) < 12:
                            ejemplos.append({"m": m, "rectas": R, "a": a, "p": p, "orden": [P.puntos(b) for b in orden], "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "ordenes_E": tot, "fallas": falla,
           "ejemplos": ejemplos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "cierreE_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "ejemplos"})
    for x in ejemplos[:8]:
        print("ej", x)


if __name__ == "__main__":
    main()
