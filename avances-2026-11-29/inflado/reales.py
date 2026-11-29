"""Pilas reales finas con recta final L que contiene a p (Teorema R).

Enumera ordenes de borrado de los puntos fuera de L y ordenes de bloques en cada piso.
Una pila sirve si es anidada (ideal de orden), tiene el vector h correcto y las muescas
del bloque de p forman una cadena. Tambien prueba cualquier eleccion de muescas (buscar).
Uso: python3 reales.py m gi p [gi p ...]
"""
import itertools
import sys
from base import ideal_pila, hilb, rayos, camino, prueba, verificar, rango2
import geom
from muescas import buscar, palabra, notch


def es_ideal(G):
    for (x, y, z) in G:
        for q in ((x - 1, y, z), (x, y - 1, z), (x, y, z - 1)):
            if min(q) >= 0 and q not in G:
                return False
    return True


def pilas(m, big, p, L, limite=20000):
    g = geom.Geo(m, big, [1] * m)
    fuera = [x for x in range(m) if x not in L]
    cuenta = 0
    for orden in itertools.permutations(fuera):
        Q = (1 << m) - 1
        bloques = []
        for j in orden:
            Q &= ~(1 << j)
            gs = g.groups(Q, j)
            bloques.append([(bin(b).count("1"), bool(b >> p & 1)) for b in gs])
        for perms in itertools.product(*[sorted(set(itertools.permutations(B))) for B in bloques]):
            cuenta += 1
            if cuenta > limite:
                return
            yield orden, perms


if __name__ == "__main__":
    m = int(sys.argv[1])
    cat = geom.catalogo(m)
    args = list(map(int, sys.argv[2:]))
    for gi, p in zip(args[::2], args[1::2]):
        big = cat[gi]
        h = geom.hvec_subsets(geom.Geo(m, big, [1] * m))
        ry = rayos(m, big, p)
        K = max(len(L) for L in big)
        hallado = False
        nval = 0
        for L in sorted([tuple(sorted(L)) for L in geom.Geo(m, big, [1] * m).lines if p in L], key=len, reverse=True):
            for orden, perms in pilas(m, big, p, L):
                rows = [[c for c, _ in B] for B in perms]
                G = ideal_pila(rows)
                if hilb(G) != h or not es_ideal(G):
                    continue
                nval += 1
                # muescas del bloque de p
                W = m - 1
                qs = []
                for z, B in enumerate(perms):
                    j = [i for i, (_, t) in enumerate(B) if t][0] + 1
                    qs.append(notch(rows[z], j, W - z))
                cadena = all((a[0] <= b[0] and a[1] <= b[1]) or (a[0] >= b[0] and a[1] >= b[1])
                             for a in qs for b in qs)
                r = buscar(rows, ry)
                if cadena or isinstance(r, list):
                    T = [x for x in G if sum(x) == m - 3]
                    P = camino(palabra(rows, r), 2) if isinstance(r, list) else None
                    ok = P is not None and prueba(P, G, T, rango2(ry)) and verificar(P, T, m, big, p)
                    print(gi, p, ry, "recta final", L, "orden", orden, "filas", rows,
                          "cadena del bloque de p", cadena, "verificada", ok, flush=True)
                    hallado = True
                    break
            if hallado:
                break
        if not hallado:
            print(gi, p, ry, "sin pila real fina util; pilas reales validas:", nval, flush=True)
