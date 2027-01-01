"""Control auxiliar de Exterior sin cota. Usar Python 3 con aserciones."""
from fractions import Fraction
from collections import Counter
from random import Random
from itertools import combinations


def reducir(perfiles, s):
    # Base de columnas con trazas de las operaciones de eliminación.
    pesos = {i: Fraction(1) for i in range(len(perfiles))}
    while len(pesos) > s:
        inds = list(pesos)[:s+1]
        base = {}
        for r, i in enumerate(inds):
            u = list(map(Fraction, perfiles[i]))
            v = [Fraction(j == r) for j in range(s+1)]
            for j in sorted(base):
                a, b = base[j]
                c = u[j]
                u = [x-c*y for x, y in zip(u, a)]
                v = [x-c*y for x, y in zip(v, b)]
            if not any(u):
                t = min(pesos[i]/c for i, c in zip(inds, v) if c > 0)
                for i, c in zip(inds, v):
                    pesos[i] -= c*t
                    assert pesos[i] >= 0
                    if not pesos[i]:
                        del pesos[i]
                break
            j = next(j for j, x in enumerate(u) if x)
            base[j] = ([x/u[j] for x in u], [x/u[j] for x in v])
    assert all(sum(pesos[i]*perfiles[i][j] for i in pesos) ==
               sum(a[j] for a in perfiles) for j in range(s))
    return pesos


def banda(K, s, filas):
    V = []
    for a, bs in filas:
        assert sum(bs) == K
        P = [0]*s
        for b in bs:
            for x in range(a):
                for y in range(b):
                    P[x+y] += 1
        V.append(P)
    pesos = reducir(V, s)
    alto = h0 = 0
    marcas = set()
    for i, c in pesos.items():
        a, bs = filas[i]
        for _ in range(int(c)):
            x = 0
            alto += a
            for b in bs:
                x += b
                marcas.add((x-1, alto-1))
        if int(c):
            marcas.update((x, alto-1) for x in range(K))
    h0 = sum(a for a, _ in filas)
    assert 0 <= h0-alto < s*s
    A = {}
    C = Counter()
    for y in reversed(range(alto)):
        for x in reversed(range(K)):
            d = 0 if (x, y) in marcas else 1+min(A.get((x+1, y), s), A.get((x, y+1), s))
            assert d < s
            A[x, y] = d
            C[d] += 1
    err = max(abs(C[j]-sum(v[j] for v in V)) for j in range(s))
    assert err <= 2*K*s*s
    return len(A), sum(c.denominator != 1 for c in pesos.values())


def tabla(m, e, a, t):
    A = set(range(m-e))
    Q = set(range(m-e, m))
    K = sum(a[i] for i in Q)
    largos = [A]+[{i, min(Q)+i*2, min(Q)+i*2+1} for i in range(t)]
    largos += [set(ij) for ij in combinations(range(m), 2)
               if not any(set(ij) <= L for L in largos)]
    def w(L):
        return sum(a[i] for i in L)
    def T(L, j):
        return max(0, w(L)-j-1)-sum(max(0, a[i]-j-1) for i in L)
    for j in range(max(map(w, largos))):
        r = sum(max(0, x-j-1) for x in a)-sum(a)+j+1
        if j < w(A):
            assert r+T(A, j) == sum(max(0, a[i]-j-1) for i in Q)-K
        for L in largos[1:]:
            if L & A:
                b = w(L & Q)
                c = w(L & A)
                assert T(L, j)-T(L & Q, j) == sum(0 <= j-i < b for i in range(c))
    return len(largos)-1


if __name__ == '__main__':
    rng = Random(301226)
    datos = []
    for s in range(2, 13):
        for K in range(7, 49, 3):
            filas = []
            for _ in range(2*s+3):
                a = rng.randint(1, s)
                resto = K
                bs = []
                while resto:
                    b = rng.randint(1, min(resto, s+1-a))
                    resto -= b
                    bs.append(b)
                filas.append((a, bs))
            datos.append(banda(K, s, filas))
    print('Pilas', len(datos), 'celdas y coeficientes no enteros', *map(sum, zip(*datos)))
    otros = [tabla(m, e, [rng.randint(1, 6) for _ in range(m)], t)
             for m in range(10, 19) for e in range(3, 9) for t in range(min(e//2, m-e)+1)]
    print('Expansiones', len(otros), 'rectas distintas de la base', sum(otros))
