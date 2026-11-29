"""Regla fija alternada con R1 despues de un primer centro libre.

Pisos de una paridad: G primero y los demas bloques por punto maximo creciente.
Pisos de la otra paridad: los demas bloques por punto maximo decreciente y G ultimo.
Variantes de la clave de un bloque: 'max' (punto mas pesado) o 'min' (punto mas liviano).
Mide las instancias y los primeros centros con pila anidada, para las dos paridades iniciales.
Modo 'lex': pesos casi iguales con desvios superincrecientes.
Uso: python3 exp_alternado.py familia pruebas semilla modos
"""
import json
import os
import random
import sys

from base import AQUI, pesos
from exp_todo_orden import geos_de
from pisos import Pisos


def pesos_lex(m, rng):
    """Casi iguales con desvios superincrecientes: comparaciones lexicograficas."""
    perm = list(range(m))
    rng.shuffle(perm)
    base = (m + 1) * 3 ** m
    return [base + 3 ** perm[i] for i in range(m)]


def orden_piso(P, Q, j, q, modo_piso, clave):
    """Orden del piso de centro j. q: centro siguiente. modo_piso: 0 = G primero y creciente; 1 = decreciente y G ultimo."""
    a = P.a
    bl = P.bloques(Q, j)
    G = [b for b in bl if b >> q & 1][0]
    resto = [b for b in bl if b != G]
    f = (lambda b: max((a[x], x) for x in P.puntos(b))) if clave == "max" else (lambda b: min((a[x], x) for x in P.puntos(b)))
    if modo_piso == 0:
        return [G] + sorted(resto, key=f)
    return sorted(resto, key=f, reverse=True) + [G]


def anidada(P, p, paridad, clave):
    m, a = P.m, P.a
    Q = (1 << m) - 1
    resto = sorted([x for x in range(m) if x != p], key=lambda x: (-a[x], x))
    centros = [p] + resto
    prev = None
    s = 0
    while not P.g.collinear(Q):
        j = centros[s]
        Qn = Q & ~(1 << j)
        if P.g.collinear(Qn):
            # ultimo piso: todos sueltos; cualquier orden por peso
            o = sorted(P.bloques(Q, j), key=lambda b: -P.masa(b))
            if (s + paridad) % 2 == 0:
                o = o[::-1]
        else:
            o = orden_piso(P, Q, j, centros[s + 1], (s + paridad) % 2, clave)
        c = P.cortes([P.masa(b) for b in o])
        if prev is not None and not all(P.cabe(lp, prev, a[j]) for lp in c):
            return False
        prev = c
        Q = Qn
        s += 1
    return True


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",")
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    res = {}
    for clave in ("max", "min"):
        inst = con = pares = pares_ok = 0
        rng2 = random.Random(semilla)
        gen2 = geos_de(familia, rng2)
        for i in range(pruebas):
            m, R = gen2()
            modo = rng2.choice(modos)
            a = pesos_lex(m, rng2) if modo == "lex" else pesos(m, rng2, modo)
            P = Pisos(m, R, a)
            inst += 1
            alguna = False
            for p in range(m):
                if P.g.collinear(((1 << m) - 1) & ~(1 << p)):
                    continue
                pares += 1
                ok = anidada(P, p, 0, clave) or anidada(P, p, 1, clave)
                pares_ok += ok
                alguna = alguna or ok
            con += alguna
        res[clave] = {"instancias": inst, "con_pila": con, "pares": pares, "pares_con_pila": pares_ok}
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "modos": modos, "resultado": res}
    json.dump(out, open(os.path.join(AQUI, "registros", "alternado_%s_%d_%s.json" % (familia, semilla, "-".join(modos))), "w"), indent=1)
    print(out)


if __name__ == "__main__":
    main()
