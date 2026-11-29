"""Exhaustiva para h = (1,3,6,3), n = 6, grilla G x G, pesos <= 3 (un vertice de masa >= 4 daria h_2 < 6).
Primer apice (orden lexicografico) en la columna 0 (traslacion en x). Uso: python3 huecos_exh.py G"""
import itertools, sys, time
from nucleo import hilbert
from busqueda import particiones
G = int(sys.argv[1]); h = (1, 3, 6, 3); n = 6
grid = [(x, y) for x in range(G) for y in range(G)]
ev = 0; t0 = time.time(); vistos = {}
for part in particiones(n, n):
    if max(part) > 3: continue
    perms = sorted(set(itertools.permutations(part)))
    for S in itertools.combinations(grid, len(part)):
        if S[0][0] != 0: continue
        for ws in perms:
            arr = [(x, y, w) for (x, y), w in zip(S, ws)]
            ev += 1
            hil = hilbert(arr)[0]
            vistos[hil] = vistos.get(hil, 0) + 1
            if hil == h:
                print("HALLADO", arr); sys.exit()
    print(part, ev, round(time.time() - t0, 1), flush=True)
print("no hallado; evaluados", ev, "grilla", G)
print("vectores (1,3,6,*) vistos:", sorted(k for k in vistos if k and k[:3] == (1, 3, 6)))
