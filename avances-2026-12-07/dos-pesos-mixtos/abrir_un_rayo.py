"""AURAX1. Exhaustividad por las franjas de FRCIX1."""
from collections import defaultdict, Counter
from itertools import combinations
from franjas_de_cilindros import franjas, inventario, ideal, plano, punto
from peso_uno import construir, mover


def dos_cortes(w):
    return sorted((sum(w[:a])-1, sum(w[a:b])-1, sum(w[b:])-1)
                  for a, b in combinations(range(1, len(w)), 2))


def solucion(G, g):
    n = sum(g)
    assert all(sum(a) == n-3 for a in G)
    beta = [defaultdict(int) for _ in range(3)]
    A = ideal(G)
    for a in A:
        for i in range(3):
            beta[i][plano(i, a)] += 1
    S, estados = franjas(n, inventario(g), beta)
    print(g, 'ternas', len(S), 'estados', estados)
    if not S:
        return None
    E = min(S, key=lambda F: tuple(sorted(V) for V in F))
    extra = {punto(i, q, beta[i][q]) for i in range(3) for q in E[i]}
    J = sorted(t for t in extra if sum(t) == n-2)
    assert ideal(J) == A | extra
    w = construir(G, J)
    assert w is not None
    print('Maximales del peso uno', J)
    print('Traslaciones', ''.join('xyz'[i] for i in w))
    for f in (1, 2, 23):
        L = [mover(a, i, f-1) for a, i in zip(J, w)]
        H = Counter(map(sum, ideal(L)))
        P = Counter(l+f for l in map(sum, A))
        for l in range(n-1):
            r = l+1-sum(max(0, l+1-n+a) for a in g)
            for j in range(f):
                P[l+j] += r
        assert H == P
    return J


if __name__ == '__main__':
    W = [3, 4, 3, 2, 4, 2, 3]
    T = dos_cortes(W)
    assert solucion(T, (8, 6, 4, 3)) is not None
    assert solucion(T, (8, 4, 3, 3, 3)) is None
    U = dos_cortes([W[i] for i in (1, 4, 3, 5, 0, 2, 6)])
    assert solucion(U, (8, 4, 3, 3, 3)) is not None
