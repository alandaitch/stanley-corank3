"""Caza 2: perturbaciones fuertes y sesgadas, para buscar espacios fuera de todos los criterios probados.

Modos de perturbacion de un espacio TD(s, g) con exteriores aisladas:
  parejo: quita hasta el 40 % de los puntos al azar;
  sesgado: deja intactos algunos rayos y recorta mucho los demas;
  plano: subconjunto de PG(2, q) que conserva enteras varias rectas por un punto.
Para varios puntos p de cada espacio aplica todos los criterios.
Uso: python3 caza2.py semilla cantidad
"""
import sys
from collections import Counter
from random import Random

import rayos as R
import grandes as G
import hueco_td as HT

semilla, cantidad = int(sys.argv[1]), int(sys.argv[2])
rng = Random(semilla)
cuenta = Counter()
fuera = []
vistos = set()
for it in range(cantidad):
    modo = rng.choice(("parejo", "sesgado", "plano"))
    if modo == "plano":
        q = rng.choice((5, 7, 8, 9, 11))
        m, rectas = G.plano_proyectivo(q)
        centro = 0
        por_centro = [L for L in rectas if centro in L]
        enteras = rng.sample(por_centro, rng.randint(3, min(len(por_centro), 7)))
        puntos = set([centro])
        for L in enteras:
            puntos |= set(L)
        resto = [x for x in range(m) if x not in puntos]
        puntos |= set(rng.sample(resto, rng.randint(0, min(len(resto), 12))))
        m2, r2 = G.restringir(rectas, sorted(puntos))
        centros = [sorted(puntos).index(centro)]
    else:
        g = rng.choice((7, 11, 13))
        s = rng.randint(3, g - 3)
        c2 = rng.randint(0, (g - s) // 2)
        c1 = rng.randint(max(c2, 1), g - s - c2)
        m, rectas = HT.construir(g, s, c1, c2)
        if modo == "parejo":
            quitar = rng.randint(0, (2 * m) // 5)
            puntos = sorted(rng.sample(range(1, m), m - 1 - quitar)) + [0]
        else:
            intactos = set(rng.sample(range(s), rng.randint(2, min(s, 4))))
            puntos = [0]
            for x in range(1, m):
                rayo = (x - 1) // g if x <= s * g else None
                if rayo is None or rayo in intactos or rng.random() < rng.choice((0.3, 0.5, 0.7)):
                    puntos.append(x)
        m2, r2 = G.restringir(rectas, sorted(puntos))
        centros = [0] + (rng.sample(range(1, m2), 2) if rng.random() < 0.3 else [])
    if not G.no_colineal(m2, r2):
        continue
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
        cuenta[(modo, cr[0].split(" q=")[0] if cr else "ninguno")] += 1
        if not cr:
            fuera.append((sum(rayos) + 1, modo, dict(Counter(rayos)), dict(sorted(Counter(exts).items(), reverse=True))))
print("semilla %d | perfiles %d | (modo, primer criterio): %s" % (semilla, len(vistos), dict(sorted(cuenta.items()))))
for x in sorted(fuera, key=lambda t: t[0])[:6]:
    print("   fuera de todos: %d puntos (%s), rayos %s, exteriores %s" % x)
