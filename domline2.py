"""Dominancia: recta final R, primer centro libre, despues peso decreciente fuera de R.
Uso: python3 domline2.py m muestras semilla   (muestras = 0: todos los ordenes)
"""
import itertools
import random
import sys
from catalog3 import load_catalog, all_lines
from domstack import search_dom, relabel

m = int(sys.argv[1])
samples = int(sys.argv[2])
rng = random.Random(int(sys.argv[3]))
tot = bad = 0
ex = None
for big in load_catalog(m):
    lines = all_lines(m, big)
    if len(lines) <= 1:
        continue
    perms = list(itertools.permutations(range(m))) if samples == 0 else [rng.sample(range(m), m) for _ in range(samples)]
    for sigma in perms:
        mm, ll = relabel(m, lines, list(sigma))
        tot += 1
        ok = False
        for R in ll:
            Rs = set(R)
            f = lambda trace, j, Q, Rs=Rs: j not in Rs and (not trace or j == min(Q - Rs))
            try:
                if search_dom(mm, ll, seqfilter=f, limit=200000) is not None:
                    ok = True
                    break
            except TimeoutError:
                pass
        if not ok:
            bad += 1
            if ex is None:
                ex = [H for H in ll if len(H) > 2]
print("m", m, "pares probados", tot, "| sin pila:", bad, "| ejemplo:", ex)
