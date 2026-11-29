"""Sanidad de hvec_perfil: suma = #bases por fuerza bruta en geometrias chicas; cruce con nucleo.hvec."""
import sys, random
from itertools import combinations
sys.path.insert(0, '.')
from r3_run import *  # noqa
import nucleo as K
import grandes as G
random.seed(3)
n_ok = n = 0
esp = [("cat", m, K.rectas_completas(m, big)) for m in range(4, 9) for big in K.catalogo(m)]
random.shuffle(esp)
for nom, m, R in esp[:150]:
    p = random.randrange(m)
    rayos, ext = K.perfil(m, R, p)
    if sum(rayos) < 3: continue
    for a in (1, 2, 3):
        hv = hvec_perfil(rayos, ext, a)
        pesos = [1]*m; pesos[p] = a
        h2 = K.hvec(m, R, pesos)
        # bases por fuerza bruta: elementos con multiplicidad
        el = []
        for x in range(m): el += [x]*pesos[x]
        col = set()
        for L in R:
            for tr in combinations(sorted(L), 3): col.add(tr)
        nb = 0
        for tr in combinations(range(len(el)), 3):
            pts = tuple(sorted(el[i] for i in tr))
            if len(set(pts)) == 3 and pts not in col: nb += 1
        n += 1
        if list(hv) == list(h2) and sum(hv) == nb: n_ok += 1
        else: print("DIF", nom, p, a, hv, h2, nb)
print("sanidad", n_ok, "/", n)
