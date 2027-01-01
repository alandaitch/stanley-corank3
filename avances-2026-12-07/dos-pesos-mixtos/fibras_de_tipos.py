"""Controles de FTUPX1 y FTUPX2 con aserciones activas. Python 3.12."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random
from tipos_por_restriccion import tres_reglas, numerador, objetivo


def h(n, L):
    if n < 3:
        return 0
    return (n-1)*(n-2)//2-sum((len(A)-1)*(len(A)-2)//2 for A in L)


def grafo(n, L):
    aristas = [(i, j) for i in range(3) for j in range(3) if i != j]
    pesos = {(i, j): 1 << k for k, (i, j) in enumerate(aristas)}
    buenos = {0}
    for O in permutations(range(3)):
        a, b, c = (pesos[i, j] for i, j in combinations(O, 2))
        buenos.update((a, b, c, a+b, a+c, b+c, a+b+c))
    def compatible(p, q):
        r = 0
        for i, j in zip(p, q):
            if i != j:
                r |= pesos[i, j]
                if r not in buenos:
                    return False
        return True
    F = [p for p in product(range(3), repeat=n) if len(set(p)) == 3
         and all(len({p[i] for i in A}) <= 2 for A in L)]
    G = [0]*len(F)
    for j, q in enumerate(F):
        for i in range(j):
            if compatible(F[i], q):
                G[i] |= 1 << j
                G[j] |= 1 << i
    return F, G


def maxima(G):
    mejor = []
    def paso(R, B):
        nonlocal mejor
        if len(R) > len(mejor):
            mejor = R
        C = []
        U = B
        k = 0
        while U:
            k += 1
            W = U
            while W:
                b = W & -W
                i = b.bit_length()-1
                C.append((i, k))
                U ^= b
                W &= U & ~G[i]
        for i, c in reversed(C):
            if len(R)+c <= len(mejor):
                return
            paso(R+[i], B & G[i])
            B ^= 1 << i
    paso([], (1 << len(G))-1)
    return mejor


def restricciones(n, L, F, stats):
    D = {}
    for t in range(n+1):
        for S in combinations(range(n), t):
            R = [A & set(S) for A in L if len(A & set(S)) >= 3]
            U = {tuple(p[i] for i in S) for p in F if len({p[i] for i in S}) == 3}
            D[S] = h(t, R)-len(U)
            assert D[S] >= 0
            for i in range(t):
                assert D[S[:i]+S[i+1:]] <= D[S]
                stats['borrados'] += 1
            stats['restricciones'] += 1
    return D[tuple(range(n))]


def control():
    rng = Random(830)
    stats = Counter()
    Fano = sorted({tuple(sorted((i-1, j-1, (i ^ j)-1)))
                   for i, j in combinations(range(1, 8), 2)})
    for n, k in [(4, 0), (5, 1), (6, 0), (6, 4), (7, 5), (7, 6), (7, 7)]:
        L = [set(A) for A in Fano if max(A) < n][:k]
        assert len(L) == k
        F, G = grafo(n, L)
        A = [F[i] for i in maxima(G)]
        print(n, k, 'vértices', len(F), 'h', h(n, L), 'clique', len(A), flush=True)
        delta = restricciones(n, L, A, stats)
        for _ in range(20):
            T = [p for p in A if rng.randrange(3)]
            restricciones(n, L, T, stats)
        bases = {S for S in combinations(range(n), 3)
                 if not any(set(S) <= X for X in L)}
        assert tres_reglas(A, n, bases) == (delta == 0)
        for a in ([1]*n, [1 << i for i in range(n)], list(range(2, n+2))):
            assert (numerador(A, a) == objetivo(n, a, L)) == (delta == 0)
            stats['numeradores'] += 1
    print(sorted(stats.items()))


if __name__ == '__main__':
    control()
