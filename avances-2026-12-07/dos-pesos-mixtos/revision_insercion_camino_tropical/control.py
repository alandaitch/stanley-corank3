"""Cierre directo por divisores y pruebas locales de inserción. Python 3.10+."""

from itertools import combinations, product, permutations
from functools import cache
from collections import Counter


def nivel(d):
    return [(i, j, d-i-j) for i in range(d+1) for j in range(d-i+1)]


@cache
def caja(v):
    return set(product(*(range(k+1) for k in v)))


def cierre(V):
    return set().union(*(caja(v) for v in V))


def puros(d):
    g = nivel(d)
    for i in range(1, len(g)+1):
        for a in combinations(g, i):
            yield cierre(a), a


def planos(t, P):
    def longitudes(resto, ultimo):
        if not resto:
            yield ()
        else:
            for h in range(min(resto, ultimo)+1):
                for cola in longitudes(resto-1, h):
                    yield (h,)+cola

    for f in longitudes(t+1, t+1):
        if all(l+h <= t for l, h in enumerate(f)):
            continue
        A = {(P[l], l-P[l], z) for l, h in enumerate(f) for z in range(h)}
        M = {(P[l], l-P[l], h-1) for l, h in enumerate(f)
             if h > (f[l+1] if l < t else 0)}
        yield A, M


@cache
def mover(v, i, r=1):
    return v[:i]+(v[i]+r,)+v[i+1:]


def revisar(G, M, A, B, pasos, veces):
    d = sum(M[0])
    P = [0]
    for s in pasos:
        P.append(P[-1]+int(s == 0))

    def eje(v):
        x, y, z = v
        return int(x < P[x+y+1])

    def trans(U):
        return {mover(v, eje(v)) for v in U} | A

    J = trans(G)
    Y = {v for v in G if P[v[0]+v[1]] == v[0]}
    ok = Y <= A
    for x, y, z in B:
        if x and y and (x-1, y-1, z) not in G:
            ok = False
        if x+y+z <= d and (x, y, z) not in G:
            ok = False
    for v in Y:
        i = pasos[v[0]+v[1]]
        if v[1-i]:
            p = mover(v, 1-i, -1)
            if not (mover(v, i) in A or mover(p, i) in G or mover(p, 2) in G):
                ok = False
    extra = True
    top = {v for v in B if sum(v) == d+1}
    for v in top:
        j = 1-pasos[v[0]+v[1]]
        if v[j]:
            p = mover(v, j, -1)
            extra &= p in G or mover(p, 2) in J
    anterior = True
    historial = []
    for h in range(1, veces+1):
        if h > 1:
            J = trans(J)
        altos = {v for v in J if sum(v) == d+h}
        assert altos == ({mover(v, eje(v), h) for v in M}
                         | {mover(v, eje(v), h-1) for v in top})
        es = cierre(altos) == J
        historial.append(int(es))
        if h == 1:
            assert es == ok
        if h == 2:
            assert (anterior and es) == (ok and extra)
        if h > 2 and ok and extra:
            assert es
        anterior = es
    return tuple(historial)


def recorrer(d):
    c = Counter()
    for a in product(range(2), repeat=d+2):
        pasos = a+(1, 0)*4
        P = [a[:i].count(0) for i in range(d+2)]
        casos = list(planos(d+1, P))
        for G, M in puros(d):
            for A, B in casos:
                h = revisar(G, M, A, B, pasos, 4)
                c['todos'] += 1
                c['primero'] += h[0]
                c['cuatro'] += all(h)
    print('Grado', d, dict(c))


def anterior(G):
    t = 0
    for abc in permutations(range(3)):
        for w in set(permutations((3, 3, 1))):
            s = 0
            candidatos = {(7, 7)}
            for k in w:
                posibles = set()
                for x in range(8-s-k):
                    y = 7-s-k-x
                    u = (x, y, s)
                    v = (x-1, y-1, s+k-1)
                    if tuple(u[i] for i in abc) in G:
                        continue
                    if x*y and tuple(v[i] for i in abc) not in G:
                        continue
                    if any(x <= i and y <= j for i, j in candidatos):
                        posibles.add((x, y))
                s += k
                candidatos = posibles
            assert not candidatos
            t += 1
    return t


def ejemplo():
    M = sorted(set(nivel(4))-{(2, 2, 0), (0, 0, 4), (1, 1, 2)})
    G = cierre(M)
    assert [sum(sum(v) == i for v in G) for i in range(5)] == [1, 3, 6, 10, 12]
    B = {(1, 2, 2), (1, 1, 3)}
    A = {(l//2, (l+1)//2, z) for l, h in enumerate((4, 4, 4, 3))
         for z in range(h)}
    res = revisar(G, M, A, B, (1, 0)*12, 12)
    assert all(res)
    print('Ejemplo, asignaciones anteriores descartadas', anterior(G))
    print('Pesos verificados', sum(res))


def impuro():
    M = sorted(set(nivel(3))-{(1, 1, 1), (2, 1, 0)})
    G = cierre(M)
    pasos = (0, 1)+(0,)*20
    B = {(1, 0, 3), (1, 1, 0)}
    A = {(l//2+l%2, l//2, z) for l, h in enumerate((4, 4, 1))
         for z in range(h)}
    assert [sum(sum(v) == i for v in A) for i in range(5)] == [1, 2, 3, 2, 1]
    res = revisar(G, M, A, B, pasos, 12)
    assert all(res)
    casos = 0
    for a in product(range(2), repeat=5):
        P = [a[:i].count(0) for i in range(5)]
        for D, T in planos(4, P):
            if any(sum(v) != 4 for v in T):
                continue
            if [sum(sum(v) == i for v in D) for i in range(5)] != [1, 2, 3, 2, 1]:
                continue
            for abc in permutations(range(3)):
                N = [tuple(v[i] for i in abc) for v in M]
                assert not revisar(cierre(N), N, D, T, a+(1, 0), 1)[0]
                casos += 1
    assert casos == 6*32
    print('Perfil impuro, casos puros descartados', casos, 'pesos', sum(res))


if __name__ == '__main__':
    assert __debug__
    for grado in range(3):
        recorrer(grado)
    ejemplo()
    impuro()
