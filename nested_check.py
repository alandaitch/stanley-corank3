"""Verifica de forma independiente una pila de escaleras.

Construye el multicomplejo, calcula su funcion de Hilbert y la compara con el h-vector.
"""
import itertools
import random
import sys
from activity import CATALOG
from nested import search


def hvec_closed(m, lines, a):
    """h-vector de M = N* por la forma cerrada de rango 3."""
    n = sum(a)
    num = [0] * (n + 1)
    num[n] += 1
    deg = [0] * m
    for H in lines:
        num[sum(a[p] for p in H)] -= 1
        for p in H:
            deg[p] += 1
    for p in range(m):
        num[a[p]] += deg[p] - 1
    num[0] -= sum(d - 1 for d in deg) - len(lines) + 1
    # dividir tres veces por (x - 1)
    cur = num[:]
    for _ in range(3):
        q = [0] * (len(cur) - 1)
        carry = 0
        for k in range(len(cur) - 1, 0, -1):
            carry += cur[k]
            q[k - 1] = carry
        assert carry + cur[0] == 0, "division inexacta"
        cur = q
    return cur[::-1]  # h_0 ... h_{n-3}


def hvec_brute(m, lines, a):
    """h-vector por definicion: T_N(1,x) = suma sobre generadores (x-1)^(|A|-3)."""
    n = sum(a)
    cls = []
    for p in range(m):
        cls += [p] * a[p]
    line_sets = [set(H) for H in lines]
    poly = [0] * (n + 1)  # en la variable u = x - 1
    for mask in range(1 << n):
        pts = {cls[e] for e in range(n) if mask >> e & 1}
        if len(pts) >= 3 and not any(pts <= H for H in line_sets):
            poly[bin(mask).count("1") - 3] += 1
    # T(1,x) con x = u + 1
    r = n - 3
    coef = [0] * (r + 1)
    from math import comb
    for k, c in enumerate(poly):
        if c:
            for i in range(k + 1):
                coef[i] += c * comb(k, i) * (-1) ** (k - i)
    return coef[::-1]


def cells_from_trace(trace, a):
    cells = set()
    z0 = 0
    for j, cls in trace:
        ws = [sum(a[p] for p in c) for c in cls]
        W = sum(ws)
        low = 0
        stair = set()
        for i in range(len(ws) - 1):
            low += ws[i]
            for x in range(W - low):
                for y in range(low):
                    stair.add((x, y))
        for z in range(z0, z0 + a[j]):
            for (x, y) in stair:
                cells.add((x, y, z))
        z0 += a[j]
    return cells


def verify(m, lines, a, trace, brute=False):
    n = sum(a)
    cells = cells_from_trace(trace, a)
    for (x, y, z) in cells:
        assert not x or (x - 1, y, z) in cells, "no es ideal de orden"
        assert not y or (x, y - 1, z) in cells, "no es ideal de orden"
        assert not z or (x, y, z - 1) in cells, "no es ideal de orden"
    hil = [0] * (n - 2)
    for c in cells:
        hil[sum(c)] += 1
    for (x, y, z) in cells:
        if x + y + z < n - 3:
            assert ((x + 1, y, z) in cells or (x, y + 1, z) in cells
                    or (x, y, z + 1) in cells), "no es puro"
    h = hvec_closed(m, lines, a)
    assert hil == h, ("Hilbert distinto", hil, h)
    if brute:
        assert h == hvec_brute(m, lines, a), "forma cerrada distinta de fuerza bruta"
    return h


if __name__ == "__main__":
    name = sys.argv[1]
    amax = int(sys.argv[2])
    trials = int(sys.argv[3])
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    brute = len(sys.argv) > 5
    m, lines = CATALOG[name]
    rng = random.Random(seed)
    ok = 0
    for tr in range(trials):
        a = [rng.randint(1, amax) for _ in range(m)]
        r = search(m, lines, a)
        if r is None:
            print("SIN PILA", a)
            continue
        h = verify(m, lines, a, r, brute)
        ok += 1
        if tr < 2:
            print(" a =", a, "h =", h)
            for st in r:
                print("    quitar", st[0], "clases", st[1])
    print(name, "verificadas:", ok, "de", trials)
