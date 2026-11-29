"""Caza de espacios fuera de todos los criterios probados.

Toma espacios de la familia TD(s, g) con exteriores aisladas y les quita puntos al azar.
Para cada punto p del espacio que queda (no solo el original) aplica todos los criterios.
Uso: python3 caza.py semilla cantidad [primos separados por comas]
"""
import sys
from collections import Counter
from random import Random

import rayos as R
import grandes as G
import hueco_td as HT

semilla, cantidad = int(sys.argv[1]), int(sys.argv[2])
primos = tuple(int(x) for x in sys.argv[3].split(",")) if len(sys.argv) > 3 else (7, 11, 13)
rng = Random(semilla)
cuenta = Counter()
fuera = []
vistos = set()
for it in range(cantidad):
    g = rng.choice(primos)
    s = rng.randint(3, g - 3)
    c2 = rng.randint(0, (g - s) // 2)
    c1 = rng.randint(max(c2, 1), g - s - c2)
    m, rectas = HT.construir(g, s, c1, c2)
    quitar = rng.randint(0, max(1, m // 6))
    puntos = sorted(rng.sample(range(1, m), m - 1 - quitar)) + [0]
    m2, r2 = G.restringir(rectas, puntos)
    if not G.no_colineal(m2, r2):
        continue
    centros = [0] if rng.random() < 0.7 else rng.sample(range(m2), min(m2, 3))
    for p in centros:
        rayos = tuple(sorted((len(L) - 1 for L in r2 if p in L), reverse=True))
        exts = tuple(sorted((len(L) for L in r2 if p not in L), reverse=True))
        if (rayos, exts) in vistos or len(rayos) < 2:
            continue
        vistos.add((rayos, exts))
        if max([x for x in rayos if x >= 2] + list(exts)) == sum(rayos):
            continue
        T = R.tablero_rayos(rayos[0], rayos[1:], exts) is not None
        assert T, ("el algoritmo T falla", rayos, Counter(exts))
        cr = HT.criterios(rayos, exts)
        cuenta[cr[0].split(" q=")[0] if cr else "ninguno"] += 1
        if not cr:
            fuera.append((sum(rayos) + 1, dict(Counter(rayos)), dict(sorted(Counter(exts).items(), reverse=True))))
print("semilla %d | perfiles %d | primer criterio: %s" % (semilla, len(vistos), dict(sorted(cuenta.items()))))
for x in sorted(fuera, key=lambda t: t[0])[:6]:
    print("   fuera de todos: %d puntos, rayos %s, exteriores %s" % x)
