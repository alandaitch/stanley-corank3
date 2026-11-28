"""Pesos unitarios: toda matroide simple de rango 3 con m puntos tiene pila anidada verificada."""
import pickle
import sys
import time
from catalog3 import all_lines, load_catalog
from nested import search
from nested_check import verify

m = int(sys.argv[1])
cat = load_catalog(m)
t0 = time.time()
bad = lim = 0
for idx, big in enumerate(cat):
    lines = all_lines(m, list(big))
    a = [1] * m
    try:
        r = search(m, lines, a, limit=5 * 10**6)
    except TimeoutError:
        lim += 1
        continue
    if r is None:
        bad += 1
        print("SIN PILA", big, flush=True)
    else:
        verify(m, lines, a, r)
print("m =", m, "matroides:", len(cat), "sin pila:", bad, "limite:", lim, "seg:", round(time.time() - t0, 1))
