"""D' con orden inicial libre de ladrillos (variante adaptada a p).

Mismas cadenas que D' (algo_dprima). El piso 1 se arma con un orden dado de las fichas
(cadenas y unos). Las transiciones son las de virtual_c.rows_from_chains.
Cada pila obtenida se controla: anidada y con el vector h correcto.
Uso: python3 variante.py m   (prueba los pares donde la regla de muescas falla con D' fijo)
"""
import itertools
import sys
from base import algo_dprima, array_from_chains, filas_dprima, ideal_pila, hilb, rayos, camino, prueba, \
    verificar, rango2
import geom
from muescas import buscar, palabra


def filas_orden(n, M, orden_fichas):
    k = len(M)
    L = len(M[0])
    d = M[0][0]
    size = [[1 + sum(1 for j in range(L) if M[s][j] > i) for i in range(d)] for s in range(k)]
    row = list(orden_fichas)
    rows = []
    for s in range(k):
        comp = [size[s][t[1]] if t[0] == "c" else 1 for t in row]
        if sum(comp) != n - 1 - s:
            return None
        rows.append(comp)
        if s == k - 1:
            break
        shr = [pos for pos, t in enumerate(row) if t[0] == "c" and size[s + 1][t[1]] < size[s][t[1]]]
        if not shr:
            us = [pos for pos, t in enumerate(row) if t[0] == "u"]
            if not us:
                return None
            last = max(us)
            row = row[:last] + row[last + 1:]
        else:
            rightmost = shr[-1]
            new = []
            for pos, t in enumerate(row):
                if t[0] == "c" and size[s + 1][t[1]] == 1 and size[s][t[1]] == 2:
                    new.append(("u", None))
                else:
                    new.append(t)
                if pos in shr and pos != rightmost:
                    new.append(("u", None))
            row = new
    return rows


def variantes(m, big):
    tam = sorted((len(L) for L in big), reverse=True)
    K = tam[0]
    otros = tam[1:]
    k = m - K
    J = max([t - 2 for t in otros if t >= 3], default=0)
    if J == 0:
        yield [[1] * (m - 1 - z) for z in range(k)]
        return
    ch = algo_dprima(K, k, otros)
    M = array_from_chains(K, k, ch, J)
    d = M[0][0]
    size0 = [1 + sum(1 for j in range(len(M[0])) if M[0][j] > i) for i in range(d)]
    u = m - 1 - sum(size0)
    fichas = [("c", i) for i in range(d)] + [("u", None)] * u
    vistos = set()
    for perm in itertools.permutations(range(len(fichas))):
        orden = tuple(fichas[i] for i in perm)
        if orden in vistos:
            continue
        vistos.add(orden)
        rows = filas_orden(m, M, orden)
        if rows is not None:
            yield rows


if __name__ == "__main__":
    m = int(sys.argv[1])
    cat = geom.catalogo(m)
    tot = res = 0
    for gi, big in enumerate(cat):
        rows0 = filas_dprima(m, big)
        K = max([len(L) for L in big], default=2)
        h = geom.hvec_subsets(geom.Geo(m, big, [1] * m))
        for p in range(m):
            ry = rayos(m, big, p)
            if (K - 1) not in ry or isinstance(buscar(rows0, ry), list):
                continue
            tot += 1
            hallado = None
            nval = 0
            for rows in variantes(m, big):
                G = ideal_pila(rows)
                if hilb(G) != h:
                    continue
                nval += 1
                r = buscar(rows, ry)
                if isinstance(r, list):
                    hallado = (rows, r)
                    break
            if hallado:
                rows, r = hallado
                G = ideal_pila(rows)
                T = [x for x in G if sum(x) == m - 3]
                P = camino(palabra(rows, r), 2)
                ok = prueba(P, G, T, rango2(ry)) and verificar(P, T, m, big, p)
                res += ok
                print(gi, p, ry, "variante", rows, "verificada", ok, flush=True)
            else:
                print(gi, p, ry, "sin variante (validas probadas: %d)" % nval, flush=True)
    print("m", m, "pares donde D' fijo falla:", tot, "resueltos con variante verificada:", res)
