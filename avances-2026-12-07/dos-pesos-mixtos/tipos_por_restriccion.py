"""Control de TUPX1–3. Python 3.12, con aserciones activas."""
from itertools import combinations, permutations
from math import comb
from collections import Counter


def restringir(F, S):
    A = {tuple(p[i] for i in S) for p in F}
    return sorted(p for p in A if len(set(p)) == 3)


def comparar(P, Q):
    cambios = {(a, b) for a, b in zip(P, Q) if a != b}
    return any(all(t.index(i) < t.index(j) for i, j in cambios)
               for t in permutations(range(3)))


def tres_reglas(F, n, bases):
    cubiertas = {S for S in combinations(range(n), 3) if restringir(F, S)}
    if cubiertas != bases:
        return False
    for p, q in combinations(F, 2):
        if not comparar(p, q):
            return False
        for x in range(3):
            u = {i for i in range(n) if p[i] == x}
            v = {i for i in range(n) if q[i] == x}
            if u <= v or v <= u:
                continue
            if not any(all(r[i] == x for i in u | v)
                       and all(r[i] == a for i, (a, b) in enumerate(zip(p, q))
                               if a == b) for r in F):
                return False
    return True


def sitios(F, a):
    return {tuple(sum(w for w, y in zip(a, p) if y == x)
                  for x in range(3)) for p in F}


def controles_cortos(F, n):
    for t in range(3, min(n, 6)+1):
        for S in combinations(range(n), t):
            A = restringir(F, S)
            for a in [[1]*t, [1 << j for j in range(t)]]:
                if len(sitios(A, a)) != comb(t-1, 2):
                    return False
    return True


def numerador(F, a):
    inter = {}
    for v in sorted(sitios(F, a)):
        D = Counter({v: 1})
        for u, m in inter.items():
            D[tuple(map(min, u, v))] -= m
        for u, m in D.items():
            inter[u] = inter.get(u, 0) + m
            if not inter[u]:
                del inter[u]
    N = sum(a)
    H = [0]*(N+1)
    for v, m in inter.items():
        for k in range(4):
            for J in combinations(v, k):
                H[sum(J)] += (-1)**k*m
    return H


def objetivo(n, a, largas=()):
    N = sum(a)
    P = [0]*(N+1)
    for k in range(3, n+1):
        for S in combinations(range(n), k):
            if any(set(S) <= set(L) for L in largas):
                continue
            for r in range(k+1):
                for T in combinations(S, r):
                    P[N-sum(a[i] for i in S)+sum(a[i] for i in T)] += (-1)**r
    return P


def ejemplo():
    pares = list(permutations(range(3), 2))
    def cambio(J):
        return tuple(y if i in J else x for i, (x, y) in enumerate(pares))
    F = [cambio({i}) for i in range(6)]
    F += [cambio({i for i, (x, y) in enumerate(pares) if y == j})
          for j in range(3)]
    return F, cambio(set())


def pruebas():
    F, R = ejemplo()
    assert all(comparar(p, q) for p, q in combinations(F, 2))
    assert not comparar(R, (1, 0, 0, 1, 2, 2))
    K = Counter()
    for s in range(3, 7):
        S3 = set(combinations(range(s), 3))
        for S in combinations(range(6), s):
            G = restringir(F, S)
            K[s, len(G)] += 1
            assert tres_reglas(G, s, S3) == controles_cortos(G, s) == (s < 6)
            for a in ([1]*s, list(range(2, s+2)), [1 << j for j in range(s)]):
                assert (numerador(G, a) == objetivo(s, a)) == (s < 6)
    print('Restricciones del ejemplo por tamaño y cardinal', sorted(K.items()))
    assert tres_reglas(F+[R], 6, set(combinations(range(6), 3)))
    T = Counter()
    for mask in range(1 << 10):
        G = [p for j, p in enumerate(F+[R]) if mask & (1 << j)]
        a = tres_reglas(G, 6, set(combinations(range(6), 3)))
        b = controles_cortos(G, 6)
        assert a == b == (mask == (1 << 10)-1)
        T['subfamilias'] += 1
    for n in range(3, 10):
        G = [tuple(0 if k < i else 1 if k < j else 2 for k in range(n))
             for i, j in combinations(range(1, n), 2)]
        assert tres_reglas(G, n, set(combinations(range(n), 3)))
        assert controles_cortos(G, n)
        for a in ([1]*n, list(range(1, n+1)), [1 << j for j in range(n)]):
            assert numerador(G, a) == objetivo(n, a)
            T['uniformes'] += 1
    for n in range(3, 9):
        G = [(0,)*i+(1,)*(n-i-1)+(2,) for i in range(1, n-1)]
        L = tuple(range(n-1))
        B = {S for S in combinations(range(n), 3) if n-1 in S}
        assert tres_reglas(G, n, B)
        for a in ([1]*n, list(range(1, n+1)), [1 << j for j in range(n)]):
            assert numerador(G, a) == objetivo(n, a, [L])
            T['recta y punto'] += 1
    print('Otros controles', sorted(T.items()))


if __name__ == '__main__':
    pruebas()
