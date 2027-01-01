"""VOLMX1. Conteo de tuplas y control por comparación de cruces."""
from itertools import product, combinations


def perfiles(r, n, m):
    for c in product(range(n+1), repeat=r):
        if sum(c) != n:
            continue
        for w in product(range(r), repeat=m):
            if all(c[i] or i in w for i in range(r)):
                yield c, w


def conjuntos(P):
    c, w = P
    filas = [list(range(t)) + [-1-p for p, j in enumerate(w) if j == i]
             for i, t in enumerate(c)]
    return set(product(*filas)), set(product(*(range(len(F)) for F in filas)))


def prueba(F):
    U, V = set(), set()
    for P in F:
        A, B = conjuntos(P)
        U.update(A)
        V.update(B)
    return len(U) == len(V)


def cruces(F, a, pesos, p):
    r = len(F[0][0])
    grupos = [[] for _ in range(r)]
    for c, w in F:
        L = [x*a for x in c]
        for k, i in enumerate(w):
            if k != p:
                L[i] += pesos[k]
        grupos[w[p]].append(L)
    for i, j in combinations(range(r), 2):
        for U, V in product(grupos[i], grupos[j]):
            M = [V[k] if k == i else U[k] if k == j else min(U[k], V[k]) for k in range(r)]
            if 0 not in M:
                for l in (i, j):
                    if not any(all(x >= y for x, y in zip(v, M)) for v in grupos[l]):
                        return False
    return True


def recorrer(r, n, m, tam):
    A = list(perfiles(r, n, m))
    casos = positivos = indecisos = 0
    for k in range(1, tam+1):
        for F in combinations(A, k):
            casos += 1
            v = prueba(F)
            positivos += v
            c = all(cruces(F, a, w, p) for a in range(1, 4)
                    for w in product(range(1, 4), repeat=m) for p in range(m))
            assert not v or c
            indecisos += c and not v
    print(r, n, m, tam, casos, positivos, indecisos)


if __name__ == '__main__':
    print('r, n, m, tamaño máximo, familias, positivas, negativas sin fallo pequeño')
    for datos in [(2, 2, 2, 3), (3, 2, 2, 3), (3, 1, 3, 2), (4, 2, 2, 2), (5, 3, 2, 2)]:
        recorrer(*datos)
