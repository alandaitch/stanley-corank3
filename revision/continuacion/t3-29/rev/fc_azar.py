"""Busca pares (instancia, primer centro) sin pila: contraejemplos a FC.

Uso: python3 fc_azar.py familia instancias semilla segundos
Ascenso de colinas: minimiza la cantidad de ordenes vivos del piso de p.
"""
import itertools
import random
import sys
import time
import rgeo
from vivo import Buscador


def vivos(g, a, p):
    b = Buscador(g, a)
    Q1 = set(range(g.m)) - {p}
    bl = g.bloques(p, set(range(g.m)))
    return sum(1 for o in itertools.permutations(bl) if b.vivo(Q1, list(o)) is not None)


def main():
    fam, n, seed, lim = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    rng = random.Random(seed)
    geos = {"fano": [rgeo.fano()], "ag23": [rgeo.ag23()], "cat8": rgeo.catalogo(8),
            "cat9": rgeo.catalogo(9), "cat10": rgeo.catalogo(10)}[fam]
    t0 = time.time()
    hallados = []
    ev = 0
    for it in range(n):
        if time.time() - t0 > lim:
            break
        g = rng.choice(geos)
        m = g.m
        a = [rng.randint(1, 60) for _ in range(m)]
        p = rng.randrange(m)
        if not g.rango3(set(range(m)) - {p}):
            continue
        v = vivos(g, a, p)
        ev += 1
        for _ in range(60):
            if v == 0:
                break
            b = list(a)
            i = rng.randrange(m)
            b[i] = max(1, b[i] + rng.randint(-8, 8))
            v2 = vivos(g, b, p)
            ev += 1
            if v2 <= v:
                a, v = b, v2
        if v == 0:
            hallados.append((g.rectas if fam.startswith("cat") else fam, a, p))
    print(fam, "evaluaciones", ev, "contraejemplos a FC:", len(hallados))
    for h in hallados[:6]:
        print(h)


if __name__ == "__main__":
    main()
