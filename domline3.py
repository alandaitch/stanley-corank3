"""Estadistica de pares validos (recta final R, primer centro f) en la forma canonica por dominancia.
Uso: python3 domline3.py m muestras semilla
"""
import itertools
import random
import sys
from catalog3 import load_catalog, all_lines
from domstack import search_dom, relabel

m = int(sys.argv[1])
samples = int(sys.argv[2])
rng = random.Random(int(sys.argv[3]))
rules = {
    "R por los dos mas pesados": lambda ll: [H for H in ll if 0 in H and 1 in H],
    "R por los dos mas livianos": lambda ll: [H for H in ll if m - 1 in H and m - 2 in H],
    "R lex minima": lambda ll: [min(ll)],
    "R lex maxima": lambda ll: [max(ll)],
    "R mas larga, lex minima": lambda ll: [min(ll, key=lambda H: (-len(H), H))],
    "R mas larga, lex maxima": lambda ll: [max(ll, key=lambda H: (len(H), H))],
}
fail = {k: 0 for k in rules}
fpos = {}
tot = 0
for big in load_catalog(m):
    lines = all_lines(m, big)
    if len(lines) <= 1:
        continue
    perms = list(itertools.permutations(range(m))) if samples == 0 else [rng.sample(range(m), m) for _ in range(samples)]
    for sigma in perms:
        mm, ll = relabel(m, lines, list(sigma))
        tot += 1
        valid = {}
        for R in ll:
            Rs = set(R)
            off = sorted(set(range(mm)) - Rs)
            good = []
            for f0 in off:
                f = lambda trace, j, Q, Rs=Rs, f0=f0: j not in Rs and ((not trace and j == f0) or (trace and j == min(Q - Rs)))
                try:
                    if search_dom(mm, ll, seqfilter=f, limit=200000) is not None:
                        good.append(off.index(f0))
                except TimeoutError:
                    pass
            if good:
                valid[tuple(R)] = good
        for k, fn in rules.items():
            if not any(tuple(R) in valid for R in fn(ll)):
                fail[k] += 1
        best = min(min(g) for g in valid.values()) if valid else -1
        fpos[best] = fpos.get(best, 0) + 1
print("m", m, "pares", tot)
for k, v in fail.items():
    print("   regla", k, "| fallas:", v)
print("   menor rango posible de f entre los puntos fuera de R (0 = el mas pesado):", sorted(fpos.items()))
