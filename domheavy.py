"""Dominancia con orden de borrado fijo. Uso: python3 domheavy.py m muestras semilla
V1: borra siempre el punto mas pesado que queda.
V2: primer centro libre; despues el mas pesado que queda.
"""
import itertools
import random
import sys
from catalog3 import load_catalog, all_lines
from domstack import search_dom, relabel

m = int(sys.argv[1])
samples = int(sys.argv[2])
rng = random.Random(int(sys.argv[3]))
f1 = lambda trace, j, Q: j == min(Q)
f2 = lambda trace, j, Q: (not trace) or j == min(Q)
cat = load_catalog(m)
tot = bad1 = bad2 = 0
ex1 = ex2 = None
for big in cat:
    lines = all_lines(m, big)
    if len(lines) <= 1:
        continue
    perms = list(itertools.permutations(range(m))) if samples == 0 else [rng.sample(range(m), m) for _ in range(samples)]
    for sigma in perms:
        mm, ll = relabel(m, lines, list(sigma))
        tot += 1
        if search_dom(mm, ll, seqfilter=f1) is None:
            bad1 += 1
            if ex1 is None:
                ex1 = [H for H in ll if len(H) > 2]
            if search_dom(mm, ll, seqfilter=f2) is None:
                bad2 += 1
                if ex2 is None:
                    ex2 = [H for H in ll if len(H) > 2]
print("m", m, "pares probados", tot, "| V1 sin pila:", bad1, ex1, "| V2 sin pila:", bad2, ex2)
