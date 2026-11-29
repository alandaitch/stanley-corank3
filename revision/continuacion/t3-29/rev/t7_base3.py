"""Teorema 7 con los pesos del ejemplo del autor: a_x = (m+1) 3^m + 3^r(x). Medio al azar."""
import random, sys, rgeo, t7
rng = random.Random(int(sys.argv[2]))
geos = t7.familia(sys.argv[1])
pil = fal = 0
for _ in range(int(sys.argv[3])):
    g = rng.choice(geos); m = g.m
    r = list(range(m)); rng.shuffle(r)
    a = [(m + 1) * 3 ** m + 3 ** r[x] for x in range(m)]
    for p in range(m):
        if not g.rango3(set(range(m)) - {p}): continue
        cen = t7.pila_r1(g, p, a)
        if any(d for _, d in t7.ternas(g, cen, a)): continue
        for _ in range(3):
            ok, why = rgeo.pila_anidada(g, cen, t7.ordenes_regla(g, cen, a, rng, "medio"), a)
            pil += 1; fal += (not ok)
print(sys.argv[1], "pilas", pil, "fallas", fal)
