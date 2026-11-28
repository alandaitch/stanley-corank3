"""Prueba sin z3: para cada matroide y CADA orden total de los puntos existe una pila por dominancia.

Usa los automorfismos solo de forma implicita: recorre todas las permutaciones.
"""
import itertools
import pickle
import sys
import time
from catalog3 import all_lines, load_catalog
from domstack import search_dom, relabel

m = int(sys.argv[1])
cat = load_catalog(m)
t0 = time.time()
bad = 0
for idx, big in enumerate(cat):
    lines = all_lines(m, list(big))
    for sigma in itertools.permutations(range(m)):
        mm, ll = relabel(m, lines, sigma)
        if search_dom(mm, ll, limit=10**7) is None:
            bad += 1
            print("SIN PILA POR DOMINANCIA", big, sigma, flush=True)
print("m =", m, "matroides:", len(cat), "ordenes por matroide:", len(list(itertools.permutations(range(m)))), "fallas:", bad, "seg:", round(time.time() - t0, 1), flush=True)
