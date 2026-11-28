"""Experimento 6b: busqueda restringida de una PVE en el ejemplo de RESTO_FANO.
Cada piso usa tres partes grandes (una por banda alrededor de U, 2U, 4U) y partes chicas.
Un resultado positivo es un certificado (se verifica el ideal). Un negativo no es exhaustivo.
Uso: python3 exp_fano_bandas.py U w3 w4 w5 w6 holgura
"""
import json
import sys
import time

from geom import Geo, hvec_subsets
from pilas import verificar_ideal
from pve_directo import buscar_directo2, ideal_pve, particiones

FANO = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
U = int(sys.argv[1])
ext = [int(x) for x in sys.argv[2:6]]
hol = int(sys.argv[6])
a = [U, 2 * U, 4 * U] + ext
g = Geo(7, FANO, a)
h = hvec_subsets(g)
orden = sorted([3, 4, 5, 6], key=lambda i: -a[i])
taus = [a[j] for j in orden]
n = g.n
E = sum(ext)
t0 = time.time()
partes = []
c = 0
for t in taus:
    c += t
    W = n - c
    cand = set()
    for x in range(U, U + E + 1):
        for y in range(2 * U, 2 * U + E + 1):
            for z in range(4 * U, 4 * U + E + 1):
                r = W - x - y - z
                if r < 0 or r > hol:
                    continue
                for p in ([()] if r == 0 else [q for q in particiones(r)] + [(r,)]):
                    cand.add(tuple(sorted((x, y, z) + tuple(p), reverse=True)))
    partes.append(sorted(cand))
r, ns = buscar_directo2(h, taus, partes=partes)
v = verificar_ideal(ideal_pve(n, taus, r), h) if r else None
print(json.dumps(dict(pesos=a, n=n, orden=orden, espesores=taus, candidatos=[len(p) for p in partes],
                      multiconjuntos_validos=ns, pve=r, verificacion=v,
                      segundos=round(time.time() - t0, 1))))
