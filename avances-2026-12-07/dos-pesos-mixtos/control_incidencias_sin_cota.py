"""Control auxiliar de Incidencias sin cota. Python 3 con aserciones."""
from itertools import product, combinations
from collections import Counter


def familias(m, grandes):
    usados = set()
    for g in grandes:
        for par in combinations(sorted(g), 2):
            assert par not in usados
            usados.add(par)
        yield set(g)
    for par in combinations(range(m), 2):
        if par not in usados:
            yield set(par)


def cuenta(L, a, j):
    v = [a[x] for x in L]
    return max(0, sum(v)-j-1)-sum(max(0, w-j-1) for w in v)


def control(a, lineas):
    n = sum(a)
    m = len(a)
    f = [sum(x in L for L in lineas) for x in range(m)]
    w = [sum(a[x] for x in L) for L in lineas]
    F = sum(f[x]-1 for x in range(m) if a[x] == 1)
    assert F <= 2*m*(m-max(map(len, lineas)))
    q = [sum(cuenta(L, a, j) for L in lineas)+sum(max(0, x-j-1) for x in a)
         - (n-j-1) for j in range(n-1)]
    assert 2*q[0]-q[1] == F
    s = next(j for j in range(1, n-1) if q[j] <= 0)
    pares = pasos = 0
    if max(a) <= s:
        for L, W in zip(lineas, w):
            for x, y in combinations(L, 2):
                assert n-W <= (s+1)*(f[x]+f[y]-2)
                pares += 1
    for j in range(1, s):
        H = {x for x in range(m) if a[x] >= j+2}
        c = sum(W >= j+2 and not L & H for W, L in zip(w, lineas))
        tau = 1-len(H)+sum(max(0, len(L & H)-1) for L in lineas)
        assert q[j]-q[j+1] == c-tau
        for p in H:
            assert sum(f[x]-1 for x in H-{p}) <= q[j]
            pasos += 1
        if max(a) <= j:
            v = q[j:s]+[0, 0]
            assert all(x+z >= 2*y for x, y, z in zip(v, v[1:], v[2:]))
    p = a.index(max(a))
    buenas = [L for L in lineas if p not in L]
    for j in range(1, max(w)):
        H = {x for x in range(m) if x != p and a[x] >= j+1}
        I = sum(len(L & H) for L in buenas)
        assert sum(cuenta(L, a, j) for L in buenas) >= I
        for L in buenas:
            D = (j+1)*cuenta(L, a, j-1)-j*cuenta(L, a, j)
            assert D >= 0
            if min(a[x] for x in L) <= j and cuenta(L, a, j):
                assert D > 0
    return pares, pasos, len(buenas)


def cuadrados(s):
    total = 0
    for j in range(1, s):
        h = s+2
        for modo in (0, 1):
            C = Counter()
            prev = {}
            for x in reversed(range(h)):
                for y in reversed(range(h)):
                    if min(x, y) == 0 or x+y >= j+2 or (modo and x == y == 1):
                        d = 0
                    else:
                        d = 1+min(prev[x+1, y], prev[x, y+1])
                    prev[x, y] = d
                    C[d] += 1
            assert all(C[i] == j+1-i-(modo and i == j) for i in range(1, j+1))
            total += sum(C.values())
    return total


if __name__ == '__main__':
    datos = []
    for m, lineas, pesos in [
        (4, [], range(1, 6)), (5, [(0, 1, 2, 3)], range(1, 5)),
        (6, [(0, 1, 2), (2, 3, 4), (0, 4, 5)], range(1, 4)),
        (7, [tuple((i+j) % 7 for j in (0, 1, 3)) for i in range(7)], range(1, 4))]:
        L = list(familias(m, lineas))
        datos.extend(control(a, L) for a in product(pesos, repeat=m))
    print('Geometrías 4, expansiones', len(datos))
    print('Pares, elecciones de punto y transversales', *map(sum, zip(*datos)))
    print('Celdas de cuadrados hasta edad 60', cuadrados(61))
