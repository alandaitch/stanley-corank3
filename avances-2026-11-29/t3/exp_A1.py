"""Clase A1: ordenes que admiten un piso siguiente con centro de peso maximo.

Mide sobre ordenes del primer piso:
  A1 y vivo;  A1 y muerto;
  cierre de A1: O en A1 tiene (q, O') anidado, q cualquiera, con O' en A1 o terminal;
  cierre fuerte: lo mismo con q de peso maximo.
Uso: python3 exp_A1.py familia pruebas semilla [modos]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from pisos import Pisos


def pesados(P, Qn):
    pts = P.puntos(Qn)
    am = max(P.a[x] for x in pts)
    return [x for x in pts if P.a[x] == am]


def en_A1(P, Qn, c, memo):
    key = (Qn, c)
    r = memo.get(key)
    if r is None:
        r = P.admite(Qn, c, pesados(P, Qn))
        memo[key] = r
    return r


def cierre(P, Qn, c, memo, centros):
    for q in centros:
        Q2 = Qn & ~(1 << q)
        fin = P.g.collinear(Q2)
        vistos = set()
        for o2 in P.ordenes_anidados(Qn, q, c):
            if fin:
                return True
            c2 = P.cortes([P.masa(b) for b in o2])
            if c2 in vistos:
                continue
            vistos.add(c2)
            if en_A1(P, Q2, c2, memo):
                return True
    return False


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    cnt = {"ordenes": 0, "A1": 0, "A1_muerto": 0, "A1_sin_cierre": 0, "A1_sin_cierre_fuerte": 0, "vivo_no_A1": 0}
    ejemplos = []
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        P = Pisos(m, R, a)
        memo = {}
        Q = (1 << m) - 1
        for p in range(m):
            Qn = Q & ~(1 << p)
            if P.g.collinear(Qn):
                continue
            vistos = set()
            for orden in P.ordenes_anidados(Q, p, None):
                c = P.cortes([P.masa(b) for b in orden])
                if c in vistos:
                    continue
                vistos.add(c)
                cnt["ordenes"] += 1
                v = P.vivo(Qn, c)
                if not en_A1(P, Qn, c, memo):
                    cnt["vivo_no_A1"] += v
                    continue
                cnt["A1"] += 1
                if not v:
                    cnt["A1_muerto"] += 1
                    if len(ejemplos) < 10:
                        ejemplos.append({"m": m, "rectas": R, "a": a, "p": p, "orden": [P.puntos(b) for b in orden], "modo": modo, "tipo": "A1_muerto"})
                if not cierre(P, Qn, c, memo, P.puntos(Qn)):
                    cnt["A1_sin_cierre"] += 1
                    if len(ejemplos) < 10:
                        ejemplos.append({"m": m, "rectas": R, "a": a, "p": p, "orden": [P.puntos(b) for b in orden], "modo": modo, "tipo": "sin_cierre"})
                if not cierre(P, Qn, c, memo, pesados(P, Qn)):
                    cnt["A1_sin_cierre_fuerte"] += 1
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "cuenta": cnt, "ejemplos": ejemplos,
           "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "A1_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "ejemplos"})
    for x in ejemplos[:6]:
        print("ej", x)


if __name__ == "__main__":
    main()
