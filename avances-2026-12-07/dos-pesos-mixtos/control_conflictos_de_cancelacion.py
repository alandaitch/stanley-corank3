"""Comprobaciones finitas de CONFLICTOS_DE_CANCELACION.md. Python 3."""

from collections import Counter
from itertools import combinations, product


def techo(a, b):
    return (a+b-1)//b


def cotas(q):
    m = q*q+q+1
    K0 = min(m, (3*m-6)//q)
    K1 = max(k for k in range(K0+1) if q*k + 3*techo(k, q+1) <= 3*m)
    assert q+1 <= K1 <= K0 <= 3*q+2
    return m, K0, K1, techo(m*(m-K0), 2*K0), techo(m*(m-K1), 2*K1)


def plano(q):
    # Solo para q primo.
    P = [p for p in product(range(q), repeat=3) if next((x for x in p if x), 0) == 1]
    L = [{i for i, p in enumerate(P) if sum(x*y for x, y in zip(p, a)) % q == 0}
         for a in P]
    assert len(P) == len(L) == q*q+q+1
    assert all(len(l) == q+1 for l in L)
    assert all(len(l & r) == 1 for l, r in combinations(L, 2))
    m, K0, K1, _, _ = cotas(q)
    recuento = 0
    for k in range(3, m+1):
        for grupo in combinations(range(m), k):
            S = set(grupo)
            tamanos = [len(l & S) for l in L]
            if max(tamanos) == k:
                continue
            recuento += 1
            v = sum(i >= 2 for i in tamanos)
            v1 = tamanos.count(1)
            e = sum(i for i in tamanos if i >= 2) - k
            assert v+v1 <= m and e == q*k-v1
            assert e > 3*v-6 or k <= K0
            assert e > 3*(v-techo(k, q+1)) or k <= K1
    print(f"PG(2,{q}) restricciones de rango tres={recuento}")


def fano():
    # Grafo de FLUJOS_DEBILES §7, con centro final de peso T.
    T = 1000
    grupos = [[1], [1, 1], [1, 1, 1], [2, 2], [1, 2, 2], [2, 2, 2]]
    imagenes = [[], [1], [1, 1], [2], [1, 2]]
    M, E, B = {}, [], []
    for j, g in enumerate(grupos):
        u = T if j == 5 else 1
        for i, b in enumerate(g):
            M[j, i] = b+u
            if i:
                E.append(((j, i-1), (j, i), u))
        B.extend([((j, 0), 0, u if j else 2), ((j, len(g)-1), 2, u if j else 2)])
        if j == 5:
            B.extend([((j, 0), 1, 2), ((j, 1), 1, 2), ((j, 2), 1, T+2)])
            continue
        limites = [0] + imagenes[j] + [len(grupos[j+1])]
        for i in range(len(g)):
            E.extend([((j, i), (j+1, a), grupos[j+1][a])
                      for a in range(limites[i], limites[i+1])])
    assert all(d <= min(M[u], M[v]) for u, v, d in E)
    # Suprimir incidencias con igualdad y conservar el otro nodo.
    while True:
        par = next(((u, v, d) for u, v, d in E if min(M[u], M[v]) == d), None)
        if par is None:
            break
        u, v, d = par
        E.remove(par)
        if M[u] != d:
            u, v = v, u
        del M[u]
        E = [(v if x == u else x, v if y == u else y, a) for x, y, a in E]
        B = [(v if x == u else x, c, a) for x, c, a in B]
        assert all(x != y for x, y, a in E)
    D = len(M)
    assert T > D*6 and all(d < min(M[u], M[v]) for u, v, d in E)
    assert all(sum(d for _, c, d in B if c == i) == T+6 for i in range(3))
    perfil = Counter(M.values())
    perfil.subtract(d for _, _, d in E)
    assert {d: m for d, m in perfil.items() if m} == {3: 4, T+2: 3, 1: -12, T: -2}
    for bits in product((0, 1), repeat=D):
        U = {x for x, bit in zip(M, bits) if bit}
        W = sum(M[x] for x in U) - sum(d for x, y, d in E if x in U and y in U)
        assert W >= max((M[x] for x in U), default=0)
        for i in range(3):
            assert W >= sum(d for x, c, d in B if x in U and c == i)
    nodos = [x for x in M if M[x] >= T]
    aristas = [(x, y) for x, y, d in E if d >= T]
    assert len(nodos) == 3 and len(aristas) == 2
    assert set(nodos) == {x for par in aristas for x in par}
    assert {c for x, c, _ in B if x in nodos} == {0, 1, 2}
    # Para cada ensayo se pueden reasignar las rectas por coincidencia de masas.
    # Las aristas grandes representan al centro pesado de ese ensayo.
    rectas = sorted({tuple(sorted((x, y, x ^ y))) for x, y in combinations(range(1, 8), 2)})
    etiquetas = {p: dict(zip(nodos, [l for l in rectas if p in l])) for p in range(1, 8)}
    conflictos = sum(any(etiquetas[p][x] != etiquetas[q][x] for x in nodos)
                     for p, q in combinations(range(1, 8), 2))
    assert conflictos == 21
    print(f"Fano nodos={D} aristas={len(E)} cortes={2**D} conflictos={conflictos}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    for q in (2, 3, 5, 7, 11, 31, 101):
        print("q m K0 K1 C0 C1", q, *cotas(q))
    plano(2)
    plano(3)
    fano()
