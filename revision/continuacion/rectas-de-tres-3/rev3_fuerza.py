"""Fuerza bruta: todas las combinaciones de ordenes de bloques. Juez: inclusion de escaleras por esquinas (definicion de Gamma) e ideal contra h.
Uso: python3 rev3_fuerza.py  (casos fijos de Fano, centro de rango 0)"""
import itertools
from rev3_lib import fano, orden_borrado, pisos, verificar_ideal, esquinas, en_escalera

g = fano()
casos = [[74, 73, 65, 72, 67, 68, 62], [181, 179, 151, 170, 153, 163, 152], [43, 42, 36, 41, 37, 40, 38]]
ternas_rep = [
    [(0, 1, 5), (0, 2, 4), (0, 3, 6), (1, 2, 3), (1, 4, 6), (2, 5, 6), (3, 4, 5)],
    [(0, 1, 6), (0, 2, 4), (0, 3, 5), (1, 2, 3), (1, 4, 5), (2, 5, 6), (3, 4, 6)],
    [(0, 1, 6), (0, 2, 5), (0, 3, 4), (1, 2, 3), (1, 4, 5), (2, 4, 6), (3, 5, 6)],
]
for a, T in zip(casos, ternas_rep):
    # la estructura de rangos coincide con la de rev3_rango (rango = orden por peso)
    rango = [0] * 7
    for k, x in enumerate(sorted(range(7), key=lambda x: -a[x])):
        rango[x] = k
    clave = tuple(sorted(tuple(sorted(rango[x] for x in t)) for t in g.ternas))
    assert clave == tuple(sorted(tuple(sorted(t)) for t in T)), (clave, T)
    w0, D = min(a), max(a) - min(a)
    print("pesos", a, "CI:", w0 > 5 * D)
    for p1 in range(7):
        P = pisos(g, orden_borrado(g, p1, rango))
        hay = 0
        for ords in itertools.product(*[list(itertools.permutations(range(len(bl)))) for _, bl in P]):
            ws = [[sum(a[x] for x in bl[i]) for i in o] for (c, bl), o in zip(P, ords)]
            if all(en_escalera(u, v, ws[s]) for s in range(len(P) - 1) for (u, v) in esquinas(ws[s + 1])):
                if hay == 0:
                    ok, _ = verificar_ideal(g, a, P, list(ords), explicito_hasta=0)
                    assert ok
                hay += 1
        print("  p1", p1, "rango", rango[p1], "pilas que dan ideal correcto:", hay)
