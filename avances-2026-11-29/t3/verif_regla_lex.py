"""Verificacion independiente de la Regla A en el regimen lexicografico.

Arma la pila de la Regla A para primeros centros sin terna y la pasa por verificar_pila
(avances-2026-11-28/casi-iguales/buscador.py), que recalcula bloques, rango y ventanas.
Con 5 puntos tambien verifica el ideal contra h, con pesos de 25 a 33.
Uso: python3 verif_regla_lex.py familia pruebas semilla
"""
import json
import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "avances-2026-11-28", "estrategia"))
from base import AQUI, Geo, hvec_recursivo, verificar_pila  # noqa: E402
from exp_alternado import pesos_lex  # noqa: E402
from exp_todo_orden import geos_de  # noqa: E402
from pilas import ideal_de_pila, verificar_ideal  # noqa: E402
from pisos import Pisos  # noqa: E402


def pila_A(P, p):
    """Pila de la Regla A: [(centro, composicion)] y si hay terna."""
    m, a = P.m, P.a
    Q = (1 << m) - 1
    centros = [p] + sorted([x for x in range(m) if x != p], key=lambda x: (-a[x], x))
    pila = []
    terna = False
    s = 0
    while not P.g.collinear(Q):
        j = centros[s]
        Qn = Q & ~(1 << j)
        bl = P.bloques(Q, j)
        G = [b for b in bl if b >> centros[s + 1] & 1][0]
        if not P.g.collinear(Qn) and G >> centros[s + 2] & 1:
            if any(bin(b).count("1") == 2 for b in bl if b != G):
                terna = True
        resto = sorted([b for b in bl if b != G], key=lambda b: max(a[x] for x in P.puntos(b)))
        pila.append((j, tuple(P.masa(b) for b in [G] + resto)))
        Q = Qn
        s += 1
    return pila, terna


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    cnt = {"pilas_sin_terna": 0, "verificadas": 0, "ideales": 0, "ideales_ok": 0}
    for i in range(pruebas):
        m, R = gen()
        a = pesos_lex(m, rng)
        P = Pisos(m, R, a)
        for p in range(m):
            if P.g.collinear(((1 << m) - 1) & ~(1 << p)):
                continue
            pila, terna = pila_A(P, p)
            if terna:
                continue
            cnt["pilas_sin_terna"] += 1
            r = verificar_pila(m, R, a, pila, modo="A")
            assert r == "ok", (r, m, R, a, p)
            cnt["verificadas"] += 1
        # ideal contra h: solo con 5 puntos, desvios 0, 1, 2, 4, 8 y base 25. Cumple (CI): 25 > 3 * 8.
        if m == 5:
            perm = [0, 1, 2, 4, 8]
            rng.shuffle(perm)
            a2 = [25 + perm[x] for x in range(m)]
            P2 = Pisos(m, R, a2)
            for p in range(m):
                if P2.g.collinear(((1 << m) - 1) & ~(1 << p)):
                    continue
                pila, terna = pila_A(P2, p)
                if terna:
                    continue
                assert verificar_pila(m, R, a2, pila, modo="A") == "ok"
                g = Geo(m, R, a2)
                cnt["ideales"] += 1
                cnt["ideales_ok"] += verificar_ideal(ideal_de_pila(g, pila), hvec_recursivo(g)) == "ok"
                break
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "cuenta": cnt}
    json.dump(out, open(os.path.join(AQUI, "registros", "verif_regla_lex_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print(out)


if __name__ == "__main__":
    main()
