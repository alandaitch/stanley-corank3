"""Segundo programa, independiente de nucleo.py.

Uso: python3 verificar.py archivo.jsonl [archivo2.jsonl ...]
Para cada arreglo hallado:
- recalcula h del objetivo por borrado-contraccion del polinomio de Tutte (no por actividad);
- toma TODOS los puntos enteros de una caja que contiene los vertices (los vertices de un arreglo
  con apices enteros son enteros) y genera I con sus tipos estrictos;
- arma Gamma por fuerza bruta, controla: finito, ideal de orden, puro, Hilbert = h.
"""
import json
import sys
from functools import lru_cache


def tutte_h(m, big, w):
    """h_j del dual por T_N(1,y): h_j = coef de y^(n-3-j). Borrado-contraccion sobre la matroide."""
    pts = [p for p in range(m) for _ in range(w[p])]
    bigs = [frozenset(L) for L in big]
    n = len(pts)

    def rk(S):
        P = frozenset(pts[e] for e in S)
        if len(P) <= 2:
            return len(P)
        return 2 if any(P <= L for L in bigs) else 3

    # T(x,y) = sum_{A} (x-1)^{r-r(A)} (y-1)^{|A|-r(A)}; con x=1 solo cuentan A de rango pleno.
    # T(1,y) = sum_{A: r(A)=3} (y-1)^{|A|-3}. Se calcula por recursion borrado-contraccion
    # sobre subconjuntos: f(i, A) recorre elementos (equivalente a expandir la suma).
    import itertools
    from collections import Counter
    poly = Counter()  # potencia de (y-1)
    for k in range(3, n + 1):
        for A in itertools.combinations(range(n), k):
            if rk(A) == 3:
                poly[k - 3] += 1
    # pasar de (y-1)^e a y^d
    from math import comb
    coef = Counter()
    for e, c in poly.items():
        for d in range(e + 1):
            coef[d] += c * comb(e, d) * (-1) ** (e - d)
    return tuple(coef[n - 3 - j] for j in range(n - 2))


def s_of(q, arr):
    s = [0, 0, 0]
    for x, y, w in arr:
        f = (q[0] - x, q[1] - y, 0)
        for i in range(3):
            if all(f[i] > f[j] for j in range(3) if j != i):
                s[i] += w
    return s


def check(arr, h):
    n = sum(a[2] for a in arr)
    xs = [a[0] for a in arr]
    ys = [a[1] for a in arr]
    span = (max(xs) - min(xs)) + (max(ys) - min(ys)) + 2
    G = []
    for X in range(min(xs) - span, max(xs) + span + 1):
        for Y in range(min(ys) - span, max(ys) + span + 1):
            G.append(tuple(s_of((X, Y, 0), arr)))
    G = set(G)
    D = n + 1
    gam = set()
    for a in range(D + 1):
        for b in range(D + 1 - a):
            for c in range(D + 1 - a - b):
                if not any(g[0] <= a and g[1] <= b and g[2] <= c for g in G):
                    gam.add((a, b, c))
    finito = not any(sum(t) == D for t in gam)
    orden = all(tuple(t[k] - (k == i) for k in range(3)) in gam for t in gam for i in range(3) if t[i] > 0)
    maxs = [t for t in gam if all(tuple(t[k] + (k == i) for k in range(3)) not in gam for i in range(3))]
    puro = len(set(sum(t) for t in maxs)) == 1
    hil = [0] * (D + 1)
    for t in gam:
        hil[sum(t)] += 1
    while hil and hil[-1] == 0:
        hil.pop()
    return finito, orden, puro, tuple(hil) == tuple(h), max(sum(t) for t in maxs) if maxs else None


if __name__ == "__main__":
    tot = ok = 0
    for fn in sys.argv[1:]:
        for line in open(fn):
            r = json.loads(line)
            if not r["arreglo"]:
                continue
            tot += 1
            res = check([tuple(a) for a in r["arreglo"]], r["h"])
            extra = ""
            if "spec" in r:
                th = tutte_h(*r["spec"])
                extra = " tutte=%s" % (th == tuple(r["h"]))
            good = all(res[:4]) and res[4] == r["n"] - 3
            ok += good
            print("OK " if good else "MAL", r["nombre"], res, extra)
    print("verificados", ok, "de", tot)
