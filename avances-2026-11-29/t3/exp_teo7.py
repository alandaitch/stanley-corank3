"""Teorema 7 con el medio de cada piso al azar.

Regimen lexicografico: pesos casi iguales con desvios superincrecientes.
Orden de borrado: p libre y despues R1. En cada piso: primero el bloque G del punto mas pesado,
ultimo el bloque del punto mas pesado fuera de G, y los demas bloques en orden al azar.
Terna danina: el punto mas pesado del piso superior esta en G y el piso inferior tiene otro par.
Comprueba que sin terna danina la pila anida. Usa dos chequeos: cortes propios y verificar_pila.
Uso: python3 exp_teo7.py familia pruebas semilla [repeticiones]
"""
import json
import os
import random
import sys

from base import AQUI, verificar_pila
from exp_alternado import pesos_lex
from exp_todo_orden import geos_de
from pisos import Pisos


def pila_teo7(P, p, rng):
    """Devuelve (pila, anida, terna_danina) con el medio de cada piso al azar."""
    m, a = P.m, P.a
    Q = (1 << m) - 1
    centros = [p] + sorted([x for x in range(m) if x != p], key=lambda x: (-a[x], x))
    prev = None
    anida = True
    terna = False
    pila = []
    s = 0
    while not P.g.collinear(Q):
        j = centros[s]
        Qn = Q & ~(1 << j)
        bl = P.bloques(Q, j)
        q = centros[s + 1]
        G = [b for b in bl if b >> q & 1][0]
        resto = [b for b in bl if b != G]
        if not P.g.collinear(Qn) and G >> centros[s + 2] & 1 and any(bin(b).count("1") == 2 for b in resto):
            terna = True
        ultimo = max(resto, key=lambda b: max(a[x] for x in P.puntos(b)))
        medio = [b for b in resto if b != ultimo]
        rng.shuffle(medio)
        o = [G] + medio + [ultimo]
        c = P.cortes([P.masa(b) for b in o])
        if prev is not None and not all(P.cabe(lp, prev, a[j]) for lp in c):
            anida = False
        prev = c
        pila.append((j, tuple(P.masa(b) for b in o)))
        Q = Qn
        s += 1
    return pila, anida, terna


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rep = int(sys.argv[4]) if len(sys.argv) > 4 else 3
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    cnt = {"sin_terna_danina": 0, "anidadas": 0, "verificadas_aparte": 0, "con_terna_danina": 0, "con_terna_anidadas": 0}
    for i in range(pruebas):
        m, R = gen()
        a = pesos_lex(m, rng)
        P = Pisos(m, R, a)
        for p in range(m):
            if P.g.collinear(((1 << m) - 1) & ~(1 << p)):
                continue
            for _ in range(rep):
                pila, ok, terna = pila_teo7(P, p, rng)
                if terna:
                    cnt["con_terna_danina"] += 1
                    cnt["con_terna_anidadas"] += ok
                    continue
                cnt["sin_terna_danina"] += 1
                cnt["anidadas"] += ok
                if cnt["sin_terna_danina"] % 7 == 0:
                    assert verificar_pila(m, R, a, pila, modo="A") == ("ok" if ok else "anidamiento")
                    cnt["verificadas_aparte"] += 1
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "repeticiones": rep, "cuenta": cnt}
    json.dump(out, open(os.path.join(AQUI, "registros", "teo7_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print(out)


if __name__ == "__main__":
    main()
