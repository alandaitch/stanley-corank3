"""Cierre de la clase E1 en k pasos.

E1: el bloque de un punto mas pesado esta en una punta.
nivel(O) = menor k tal que O llega a E1 o a un piso terminal en k pasos anidados (k >= 1).
Uso: python3 exp_cierre_k.py familia pruebas semilla [modos] [kmax]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_cierre_E import en_E
from exp_todo_orden import geos_de
from pisos import Pisos


class Niveles:
    def __init__(self, P, kmax):
        self.P = P
        self.kmax = kmax
        self.memo = {}

    def llega(self, Qn, orden, k):
        """Existe un camino de a lo sumo k pasos desde (Qn, orden) a E1 o a un terminal."""
        if k == 0:
            return False
        P = self.P
        c = P.cortes([P.masa(b) for b in orden])
        key = (Qn, c, k)
        r = self.memo.get(key)
        if r is not None:
            return r
        res = False
        for q in P.puntos(Qn):
            Q2 = Qn & ~(1 << q)
            fin = P.g.collinear(Q2)
            for o2 in P.ordenes_anidados(Qn, q, c):
                if fin or en_E(P, Q2, o2) or self.llega(Q2, o2, k - 1):
                    res = True
                    break
            if res:
                break
        self.memo[key] = res
        return res


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    kmax = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    tot = 0
    por_k = {}
    ejemplos = []
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        P = Pisos(m, R, a)
        NV = Niveles(P, kmax)
        Q = (1 << m) - 1
        for p in range(m):
            Qn = Q & ~(1 << p)
            if P.g.collinear(Qn):
                continue
            for orden in P.ordenes_anidados(Q, p, None):
                if not en_E(P, Qn, orden):
                    continue
                tot += 1
                nivel = None
                for k in range(1, kmax + 1):
                    if NV.llega(Qn, orden, k):
                        nivel = k
                        break
                por_k[str(nivel)] = por_k.get(str(nivel), 0) + 1
                if nivel is None or nivel >= 3:
                    if len(ejemplos) < 12:
                        ejemplos.append({"m": m, "rectas": R, "a": a, "p": p, "orden": [P.puntos(b) for b in orden], "modo": modo, "nivel": nivel})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "ordenes_E1": tot, "por_nivel": por_k,
           "ejemplos": ejemplos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "cierrek_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "ejemplos"})
    for x in ejemplos[:6]:
        print("ej", x)


if __name__ == "__main__":
    main()
