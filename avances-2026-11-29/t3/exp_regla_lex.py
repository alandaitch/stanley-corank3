"""Regla A con R1 en el regimen lexicografico (casi iguales con desvios superincrecientes).

Regla A: en cada piso, G primero y los demas bloques por punto mas pesado creciente.
Orden de borrado: p libre y despues peso decreciente (R1).
Mide, por primer centro p: si la pila anida, y si hay una terna danina.
Terna: tres centros consecutivos colineales, es decir, el centro que sigue al siguiente esta en el bloque G.
La terna es danina si ademas el piso inferior tiene otro par.
Uso: python3 exp_regla_lex.py familia pruebas semilla [modo]
"""
import json
import os
import random
import sys

from base import AQUI, pesos
from exp_alternado import pesos_lex
from exp_todo_orden import geos_de
from pisos import Pisos


def pila_regla_A(P, p):
    """Devuelve (anida, hay_terna)."""
    m, a = P.m, P.a
    Q = (1 << m) - 1
    centros = [p] + sorted([x for x in range(m) if x != p], key=lambda x: (-a[x], x))
    prev = None
    s = 0
    anida = True
    terna = False
    while not P.g.collinear(Q):
        j = centros[s]
        Qn = Q & ~(1 << j)
        bl = P.bloques(Q, j)
        q = centros[s + 1]
        G = [b for b in bl if b >> q & 1][0]
        if not P.g.collinear(Qn) and len(centros) > s + 2 and G >> centros[s + 2] & 1:
            # terna: el centro que sigue al siguiente esta en G. Es inofensiva si el piso no tiene otro par.
            if any(bin(b).count("1") == 2 for b in bl if b != G):
                terna = True
        resto = sorted([b for b in bl if b != G], key=lambda b: max(a[x] for x in P.puntos(b)))
        o = [G] + resto
        c = P.cortes([P.masa(b) for b in o])
        if prev is not None and not all(P.cabe(lp, prev, a[j]) for lp in c):
            anida = False
        prev = c
        Q = Qn
        s += 1
    return anida, terna


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modo = sys.argv[4] if len(sys.argv) > 4 else "lex"
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    tabla = {"sin_terna": [0, 0], "con_terna": [0, 0]}
    inst = con = con_sin_terna = 0
    ejemplos = []
    for i in range(pruebas):
        m, R = gen()
        a = pesos_lex(m, rng) if modo == "lex" else pesos(m, rng, modo)
        P = Pisos(m, R, a)
        inst += 1
        alguna = False
        alguna_st = False
        for p in range(m):
            if P.g.collinear(((1 << m) - 1) & ~(1 << p)):
                continue
            ok, terna = pila_regla_A(P, p)
            d = tabla["con_terna" if terna else "sin_terna"]
            d[0] += 1
            d[1] += ok
            alguna = alguna or ok
            alguna_st = alguna_st or not terna
            if not ok and not terna and len(ejemplos) < 5:
                ejemplos.append({"m": m, "rectas": R, "a": a, "p": p})
        con += alguna
        con_sin_terna += alguna_st
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "modo": modo, "primeros_centros_total_y_anidados": tabla,
           "instancias": inst, "instancias_con_pila": con, "instancias_con_centro_sin_terna": con_sin_terna,
           "ejemplos_sin_terna_fallidos": ejemplos}
    json.dump(out, open(os.path.join(AQUI, "registros", "regla_lex_%s_%d_%s.json" % (familia, semilla, modo)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "ejemplos_sin_terna_fallidos"})
    for x in ejemplos[:3]:
        print("ej", x)


if __name__ == "__main__":
    main()
