"""Conjetura R en el catalogo: toda (S,p) tiene pila real fina anidada con recta final por p
y muescas del bloque de p en cadena (regla B sola, sin D')."""
import sys
from collections import Counter
import base
import geom
from regla import pila_real
m = int(sys.argv[1]); c = Counter()
for gi, big in enumerate(geom.catalogo(m)):
    g = geom.Geo(m, big, [1] * m)
    for p in range(m):
        ok = None
        for L in sorted([tuple(sorted(L)) for L in g.lines if p in L], key=len, reverse=True):
            r = pila_real(g, p, L, "B", limite=20000)
            if r is not None:
                ok = len(L)
                if len(sys.argv) > 2:
                    from base import ideal_pila, camino, prueba, verificar, rango2, rayos
                    from muescas import palabra
                    rows, el = r
                    G = ideal_pila(rows); T = [x for x in G if sum(x) == m - 3]
                    P = camino(palabra(rows, el), 2)
                    v = prueba(P, G, T, rango2(rayos(m, big, p))) and verificar(P, T, m, big, p)
                    c["verificado" if v else "FALLA VERIFICACION"] += 1
                break
        c["con pila" if ok else "sin pila (tope)"] += 1
        if not ok: print("sin pila", gi, p, flush=True)
print("m", m, dict(c))
