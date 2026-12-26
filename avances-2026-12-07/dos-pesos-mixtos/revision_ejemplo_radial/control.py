"""Compruebe el ejemplo radial por divisibilidad y subconjuntos generadores."""
from functools import cache
from itertools import combinations, permutations
from math import comb


@cache
def capa(d):
    return frozenset((x, y, d - x - y) for x in range(d + 1)
                     for y in range(d + 1 - x))


def sumar(p, i, k=1):
    return tuple(x + k * (i == j) for j, x in enumerate(p))


def psi(p, k=1):
    return sumar(p, p.index(max(p)), k)


def levantado(S, k):
    T = {psi(p, k) for p in S}
    assert len(T) == len(S)
    return T


def arriba(S):
    return {sumar(p, i) for p in S for i in range(3)}


def sombra(S):
    return {sumar(p, i, -1) for p in S for i in range(3) if p[i]}


def central(d):
    return {(x, y, z) for x, y, z in capa(d) if min(x, y, z) >= 8}


def especiales(r):
    return set(permutations((6, 7, r + 7)))


def laterales(r):
    S = arriba(especiales(r)) | set(permutations((0, 0, r + 21)))
    assert len(S) == 18
    return S


def perfil(r, h):
    puntos = [1] * (r + 24) + ([h] if h else [])
    n = sum(puntos)
    rectas = [tuple(range(r)) + ((r + 24,) if h else ())]
    rectas.extend(tuple(range(i, i + 4)) for i in range(r, r + 24, 4))
    pares = set(combinations(range(len(puntos)), 2))
    for L in rectas:
        for p in combinations(L, 2):
            pares.remove(p)
    rectas.extend(sorted(pares))
    no_generan = [0] * (n + 1)
    for a in puntos:
        for k in range(1, a + 1):
            no_generan[k] += comb(a, k)
    for L in rectas:
        masa = sum(puntos[p] for p in L)
        for k in range(1, masa + 1):
            no_generan[k] += comb(masa, k) - sum(comb(puntos[p], k) for p in L)
    assert no_generan[2] == comb(n, 2)
    H = [0] * (n - 2)
    for k in range(3, n + 1):
        generan = comb(n, k) - no_generan[k]
        for j in range(k - 2):
            H[n - k + j] += (-1)**j * comb(k - 3, j) * generan
    return H


def ideal(S, r, h):
    d = r + 21 + h
    I = [None] * (d + 1)
    I[d] = set(S)
    for j in reversed(range(d)):
        I[j] = sombra(I[j + 1])
    assert list(map(len, I)) == perfil(r, h)
    for j in range(d + 1):
        k = max(0, j - r - 22)
        esperado = levantado(capa(j - k) - central(j - k), k)
        if j == d:
            esperado -= laterales(r + h)
        if j == d - 1:
            esperado -= especiales(r + h)
        assert I[j] == esperado
    return I



def dos_colores(r, T):
    d = r + 21
    f = lambda p: int(p[0] < 8 <= p[1] or (p[0] == 8 and p[1] >= r + 7))
    avanzar = lambda p: sumar(p, f(p))
    q = 6, 8, r + 7
    prohibidos = {sumar(p, int(p.index(max(p)) == 1)) for p in laterales(r)}
    V = capa(d + 1) - central(d + 1) - prohibidos
    perfil_ideal = perfil(r, 1)
    B = V
    extras = {sumar(p, int(p.index(max(p)) == 1)) for p in especiales(r)}
    assert sombra(V) == capa(d) - central(d) - extras
    for l in reversed(range(d + 2)):
        assert len(B) == perfil_ideal[l]
        B = sombra(B)
    nuevos = V - {avanzar(t) for t in T}
    assert len(V) == len(T) + 24 and len(nuevos) == 24
    complemento = capa(d + 1) - {avanzar(t) for t in capa(d)}
    esperado = complemento - central(d + 1)
    assert esperado - nuevos == {sumar(q, 0)}
    assert nuevos - esperado == {sumar(q, 1)}
    for t in T:
        i = f(t)
        for u in T:
            if u[1 - i] <= t[1 - i] and u[2] <= t[2]:
                assert f(u) == i
        for a in nuevos:
            assert a[1 - i] > t[1 - i] or a[2] > t[2]
    U = {avanzar(v) for v in V}
    assert len(sombra(U)) == perfil(r, 2)[d + 1] - 1


def prueba(r, pesos):
    d = r + 21
    T = capa(d) - central(d) - laterales(r)
    G = ideal(T, r, 0)
    dos_colores(r, T)
    assert capa(24) - G[24] == {(8, 8, 8)}
    for i, j, k in permutations(range(3)):
        v = sumar(sumar((8, 8, 8), i, -1), k, r - 1)
        assert sum(v) == d + 1
        u = sumar(sumar(v, i, -1), j, -1)
        assert u in especiales(r) and u not in G[d - 1]
    A = capa(d + 1) - levantado(capa(d), 1) - central(d + 1)
    assert len(A) == 24
    T1 = levantado(T, 1) | A
    I = ideal(T1, r, 1)
    for j in range(d + 2):
        Y = capa(j) - levantado(capa(j - 1), 1)
        assert len(I[j] & Y) == min(j + 1, 24)
        if j <= d:
            assert levantado(G[j], 1) <= I[j + 1]
    for v in laterales(r):
        assert all(v.index(max(v)) == u.index(max(u)) for u in arriba({v}))
    for t in T:
        i = t.index(max(t))
        for a in A:
            assert any(a[j] > t[j] for j in range(3) if i != j)
    for h in pesos:
        J = ideal(levantado(T1, h - 1), r, h)
        for j, U in enumerate(I):
            assert levantado(U, h - 1) <= J[j + h - 1]
    print(r, len(T), len(T1), len(pesos), "Correcto en ambos controles")


if __name__ == "__main__":
    pesos = (1, 2, 3, 4, 7, 10)
    print("Pesos insertados", pesos)
    print("r caras_previas caras_finales pesos resultado")
    for r in (5, 6, 7, 8, 9, 10, 12, 17):
        prueba(r, pesos)
