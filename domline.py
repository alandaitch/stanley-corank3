"""Dominancia con recta final fija y borrado por peso decreciente.
HF: existe una recta R tal que la pila borra los puntos fuera de R del mas pesado al mas liviano.
Uso: python3 domline.py m muestras semilla   (muestras = 0: todos los ordenes)
"""
import itertools
import random
import sys
from catalog3 import load_catalog, all_lines
from domstack import search_dom, relabel

m = int(sys.argv[1])
samples = int(sys.argv[2])
rng = random.Random(int(sys.argv[3]))
PAIRS = len(sys.argv) > 4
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
        cands = list(ll) + ([p for p in itertools.combinations(range(mm), 2)] if PAIRS else [])
        for R in cands:
            Rs = set(R)
            f = lambda trace, j, Q, Rs=Rs: j not in Rs and j == min(Q - Rs)
            if search_dom(mm, ll, seqfilter=f) is not None:
                ok = True
                break
        if not ok:
            bad += 1
            if ex is None:
                ex = [H for H in ll if len(H) > 2]
print("m", m, "pares probados", tot, "| sin pila HF:", bad, "| ejemplo:", ex)
