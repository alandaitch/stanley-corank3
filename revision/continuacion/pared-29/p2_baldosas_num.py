"""Teorema R en perfiles numéricos: embaldosados al azar de E grandes (revisor).
El contenido define los c_l. Se descartan contenidos con coeficientes negativos.
Control: (S), (M), pisos con ventanas e ideal de la pila contra h del perfil.
"""
import random
import sys
from p2_core import *
from p2_num import hvec_profile
from p2_baldosas import content, marks_of, check_stack


def random_tiling(rows, rnd):
    cells = {(x, y) for y in range(len(rows)) for x in range(rows[y])}
    order = sorted(cells, key=lambda c: (c[1], c[0]))
    cov = set()
    T = []
    for c in order:
        if c in cov:
            continue
        x0, y0 = c
        maxw = 0
        while (x0 + maxw, y0) in cells and (x0 + maxw, y0) not in cov:
            maxw += 1
        w = rnd.randint(1, maxw)
        hh = 0
        while all((x0 + i, y0 + hh) in cells and (x0 + i, y0 + hh) not in cov for i in range(w)):
            hh += 1
        h = rnd.randint(1, hh)
        if rnd.random() < 0.5:
            h = max(1, min(hh, w + rnd.randint(-1, 1)))
        for i in range(w):
            for j in range(h):
                cov.add((x0 + i, y0 + j))
        T.append((x0, y0, w, h))
    return T


rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 2)
N = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
tot = bad = 0
for it in range(N):
    t = rnd.randint(2, 5)
    g = [rnd.randint(1, 7) for _ in range(t)]
    rows = staircase(g)
    if not rows:
        continue
    T = random_tiling(rows, rnd)
    cont = content(T)
    if any(v < 0 for v in cont.values()):
        continue
    es = [l for l, v in cont.items() for _ in range(v)]
    W = sum(g)
    r = check_stack(g, marks_of(T), rows, W, es, lambda a: hvec_profile(g, es, a))
    tot += 1
    if r != 'ok':
        bad += 1
        print('R MAL', g, T, cont, r, flush=True)
print('embaldosados válidos', tot, 'mal', bad)
