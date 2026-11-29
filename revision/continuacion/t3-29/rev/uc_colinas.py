"""Ascenso de colinas contra UC: maximiza el nivel. Un nivel 4 o None con kmax 4 refuta la cota 3.

Uso: python3 uc_colinas.py familia reinicios pasos semilla segundos
"""
import itertools
import random
import sys
import time
import rgeo
import uc


def deficit1(g, a, p):
    N0 = set(range(g.m))
    Q2 = N0 - {p}
    S1 = {uc.cuts_of(list(o), a) for o in itertools.permutations(g.bloques(p, N0))}
    best = 1.0
    for q in Q2:
        todos = {uc.cuts_of(list(o), a) for o in itertools.permutations(g.bloques(q, Q2))}
        Sp = {cs for cs in todos if any(uc.anida_c(ci, cs, a[q]) for ci in S1)}
        best = min(best, 1 - len(Sp) / len(todos))
    return best


def score(g, a, p):
    k = uc.nivel(g, a, p, 4)
    kk = 5 if k is None else k
    return (kk, deficit1(g, a, p)), k


def main():
    fam, R, P, seed, lim = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
    rng = random.Random(seed)
    geos = {"fano": [rgeo.fano()], "ag23": [rgeo.ag23()], "cat9": rgeo.catalogo(9), "cat10": rgeo.catalogo(10)}[fam]
    t0 = time.time()
    maxk = 0
    evals = 0
    hist = {}
    peores = []
    for r in range(R):
        if time.time() - t0 > lim:
            break
        g = rng.choice(geos)
        m = g.m
        if rng.random() < 0.5:
            base = rng.randint(100, 400)
            a = [base + rng.randint(0, 30) for _ in range(m)]
        else:
            a = [rng.randint(1, 60) for _ in range(m)]
        p = rng.randrange(m)
        sc, k = score(g, a, p)
        evals += 1
        for _ in range(P):
            b = list(a)
            i = rng.randrange(m)
            b[i] = max(1, b[i] + rng.choice([-1, 1]) * rng.randint(1, max(1, b[i] // 4)))
            if rng.random() < 0.3:
                j = rng.randrange(m)
                b[i], b[j] = b[j], b[i]
            p2 = p if rng.random() < 0.9 else rng.randrange(m)
            if not g.rango3(set(range(m)) - {p2}):
                continue
            sc2, k2 = score(g, b, p2)
            evals += 1
            if sc2 >= sc:
                a, p, sc, k = b, p2, sc2, k2
        hist[k] = hist.get(k, 0) + 1
        if (k is None) or k >= 3:
            peores.append((k, g.rectas if fam.startswith("cat") else fam, a, p))
    print(fam, "evaluaciones", evals, "nivel final por reinicio:", hist)
    peores.sort(key=lambda x: (x[0] is not None, x[0] or 0))
    for x in peores[:5]:
        print(x)


if __name__ == "__main__":
    main()
