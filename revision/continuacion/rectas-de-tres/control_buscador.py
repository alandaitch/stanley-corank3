"""Compara buscar_ordenes con fuerza bruta (todas las permutaciones de cada piso)."""
import itertools
import random
from comun import Geo, anidada, pisos, todos_r1, buscar_ordenes, lineas_aleatorias

rng = random.Random(7)
pos = neg = 0
for it in range(3000):
    m = rng.randint(5, 7)
    geo = Geo(m, lineas_aleatorias(m, [3, 3, 4], 2 * m, rng))
    if geo.colineal(range(m)):
        continue
    a = [rng.randint(1, 9) for _ in range(m)]
    p = rng.randrange(m)
    for o in todos_r1(geo, a, p)[:1]:
        P = pisos(geo, o)
        masas = [[sum(a[x] for x in B) for B in Bs] for Bs in P]
        taus = [a[c] for c in o]
        if any(len(x) > 6 for x in masas):
            continue
        r = buscar_ordenes(masas, taus)
        bruto = False
        for comps in itertools.product(*[set(itertools.permutations(x)) for x in masas]):
            if anidada(list(comps), taus):
                bruto = True
                break
        assert bruto == (r is not None), (m, a, o)
        if r is not None:
            assert anidada(r, taus)
            pos += 1
        else:
            neg += 1
print("coinciden", pos, "positivos y", neg, "negativos")
