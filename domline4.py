"""Forma canonica por dominancia: R = recta por los dos puntos mas livianos.
Centros: los puntos fuera de R. Primer centro f libre; despues peso decreciente.
Informa el menor rango de f que sirve (0 = el mas pesado fuera de R).
Uso: python3 domline4.py m muestras semilla
"""
import itertools
import random
import sys
from catalog3 import load_catalog, all_lines
from domstack import search_dom, relabel

m = int(sys.argv[1])
samples = int(sys.argv[2])
rng = random.Random(int(sys.argv[3]))
fpos = {}
tot = lim = 0
ex = None
for big in load_catalog(m):
    lines = all_lines(m, big)
    if len(lines) <= 1:
        continue
    perms = list(itertools.permutations(range(m))) if samples == 0 else [rng.sample(range(m), m) for _ in range(samples)]
    for sigma in perms:
        mm, ll = relabel(m, lines, list(sigma))
        tot += 1
        R = [H for H in ll if m - 1 in H and m - 2 in H][0]
        Rs = set(R)
        off = sorted(set(range(mm)) - Rs)
        best = -1
        for f0 in off:
            f = lambda trace, j, Q, Rs=Rs, f0=f0: j not in Rs and ((not trace and j == f0) or (trace and j == min(Q - Rs)))
            try:
                if search_dom(mm, ll, seqfilter=f, limit=300000) is not None:
                    best = off.index(f0)
                    break
            except TimeoutError:
                lim += 1
        fpos[best] = fpos.get(best, 0) + 1
        if best == -1 and ex is None:
            ex = [H for H in ll if len(H) > 2]
print("m", m, "pares", tot, "| menor rango de f:", sorted(fpos.items()), "| limites:", lim, "| ejemplo sin pila:", ex)
