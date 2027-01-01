"""Comparación de caminos, perfiles y dos iteraciones de psi. Python 3.10+."""

from collections import Counter
from functools import cache
from itertools import combinations, product


@cache
def caja(p):
    return set(product(*(range(x+1) for x in p)))


def puros(D):
    d = D-3
    cima = [(i, j, d-i-j) for i in range(d+1) for j in range(d+1-i)]
    for k in range(1, len(cima)+1):
        for S in combinations(cima, k):
            yield set().union(*(caja(p) for p in S))


def particiones(n, m):
    if not n:
        yield ()
    else:
        for a in range(1, min(m, n)+1):
            for b in particiones(n-a, a):
                yield (a,)+b


def perfiles(D):
    for h in product(*(range(D-l) for l in range(D))):
        if any(a < b for a, b in zip(h, h[1:])):
            continue
        if not any(l+a == D-1 for l, a in enumerate(h[:-1])):
            continue
        yield h


def serie(h, D):
    return tuple(sum(l <= d < l+b for l, b in enumerate(h)) for d in range(D-1))


def escalera(D, partes):
    return tuple(D-sum(partes[:i+1]) for i, r in enumerate(partes) for _ in range(r))


def subir(v, i, k=1):
    return v[:i]+(v[i]+k,)+v[i+1:]


def imagen(v, P):
    return subir(v, int(v[0] < P[sum(v[:2])+1][0]))


def dos(G, h, P, D):
    # Prueba las cinco condiciones y comprueba directamente las dos iteraciones.
    A = {P[l]+(z,) for l in range(D) for z in range(h[l])}
    pasos = [int(Q[1] > R[1]) for R, Q in zip(P, P[1:])]
    J = {imagen(v, P) for v in G} | A
    ok = True
    for v in G:
        l = sum(v[:2])
        if P[l] != v[:2]:
            continue
        i, j = pasos[l], 1-pasos[l]
        ok &= v in A
        if v[j]:
            w = subir(v, j, -1)
            ok &= subir(v, i) in A or subir(w, i) in G or subir(w, 2) in G
    for v in A:
        l = sum(v[:2])
        i, j = pasos[l], 1-pasos[l]
        if subir(v, i) in A or subir(v, 2) in A:
            continue
        if min(v[:2]):
            ok &= (v[0]-1, v[1]-1, v[2]) in G
        if sum(v) < D-2:
            ok &= v in G
        elif v[j]:
            w = subir(v, j, -1)
            ok &= w in G or subir(w, 2) in J

    def puro(U, grado):
        return U == set().union(*(caja(v) for v in U if sum(v) == grado))

    directo = puro(J, D-2) and puro({imagen(v, P) for v in J} | A, D-1)
    assert directo == ok
    return ok


def local(P, i, anterior, entrada, g, D):
    l = sum(P)
    T = D-1-l
    if min(P) and g[tuple(k-1 for k in P)] < T:
        return False
    j = 1-i
    if not P[j] or g[subir(P, j, -1)] >= T:
        return True
    if entrada == j:
        return anterior
    return g[tuple(k-1 for k in P)] >= T+1


def intervalo(P, i, g):
    j = 1-i
    if not P[j]:
        return False
    R = subir(P, j, -1)
    return g[P] > max(g[subir(P, i)], g[subir(R, i)], g[R]-1)


def cortes(P, pasos, g, D, c):
    for l in range(1, D-1):
        i = pasos[l]
        R = P[l]
        j = 1-i
        if pasos[l-1] == i and R[j]:
            V = tuple(k-1 for k in R)+(D-1-l,)
            assert imagen(V, P) == subir(R, j, -1)+(D-1-l,)
            c['preimágenes'] += 1
    validos = set()
    maximo = 0
    for Z in range(1, 1 << (D-1)):
        if any(not local(P[l], pasos[l], bool(l and Z >> (l-1) & 1),
                         pasos[l-1], g, D)
               for l in range(D-1) if Z >> l & 1):
            continue
        if any(intervalo(P[l], pasos[l], g) and
               not any(Z >> a & 1 for a in range(l+1, D-g[P[l]]))
               for l in range(D-1)):
            continue
        maximo |= Z
        s = D-1
        h = []
        for l in reversed(range(D)):
            if Z >> l & 1:
                s = l
            h.append(max(g[P[l]], D-1-s))
        validos.add(tuple(reversed(h)))
    if validos:
        assert tuple(map(max, zip(*validos))) in validos
    assert bool(maximo) == bool(validos)
    return validos


def dinamica(D, g, partes):
    c = [sum(y > i for y in partes) for i in range(max(partes))]
    c[0] -= 1

    @cache
    def paso(x, y, salida, defecto, faltan):
        l = x+y
        if not l:
            return not any(faltan)
        P = x, y
        altura = D-1-l-defecto
        for i in range(2):
            if not P[i]:
                continue
            R = subir(P, i, -1)
            if intervalo(R, i, g) and g[R] > altura:
                continue
            for a in (0, min(D-l-g[R], 1+defecto)):
                if a >= len(faltan) or not faltan[a]:
                    continue
                if l < D-1 and not defecto and not local(P, salida, not a, i, g, D):
                    continue
                if paso(*R, i, a, subir(faltan, a, -1)):
                    return True
        return False

    return any(paso(x, D-1-x, None, 0, tuple(c)) for x in range(D))


def programa(D):
    c = Counter()
    perfiles_A = list(perfiles(D))
    rayos = list(particiones(D, D-1))
    for G in puros(D):
        g = Counter(p[:2] for p in G)
        series = set()
        for pasos in product(range(2), repeat=D-1):
            P = [(0, 0)]
            for i in pasos+(1, 0):
                P.append(subir(P[-1], i))
            validos = cortes(P, pasos, g, D, c)
            por_dos = {h for h in perfiles_A if dos(G, h, P, D)}
            assert validos == por_dos
            c['perfiles'] += len(perfiles_A)
            c['válidos'] += len(validos)
            for h in validos:
                H = serie(h, D)
                series.add(H)
                defectos = sorted(D-1-l-a for l, a in enumerate(h))
                for w in rayos:
                    objetivo = sorted(z for k in w for z in range(k))
                    assert (defectos == objetivo) == (H == serie(escalera(D, w), D))
        for w in rayos:
            es = serie(escalera(D, w), D) in series
            assert es == dinamica(D, g, w)
            c['decisiones'] += 1
            c['sí'] += es
    print('Masa', D, dict(c))


def ejemplos():
    for D, rayos, fuera in (
        (6, (3, 3), {(1, 1, 1), (2, 1, 0)}),
        (7, (3, 3, 1), {(2, 2, 0), (1, 1, 2), (0, 0, 4)}),
        (9, (3, 3, 3), {(6, 0, 0), (0, 6, 0), (0, 0, 6)}),
    ):
        T = [(x, y, D-3-x-y) for x in range(D-2) for y in range(D-2-x)
             if (x, y, D-3-x-y) not in fuera]
        g = Counter(p[:2] for p in set().union(*(caja(v) for v in T)))
        ok = dinamica(D, g, rayos)
        assert ok == (D != 9)
        print('Ejemplo', D, 'admite perfil', ok)



def franja(D):
    t = 0
    for G in puros(D):
        for r in range(3, D):
            for a in range(D-r+1):
                if any(v not in G for v in
                       ((x, y, D-3-x-y) for x in range(a) for y in range(D-2-x))):
                    continue
                for b in range(D-r-a+1):
                    c = D-r-a-b
                    if (a, b, c) in G:
                        continue
                    pasos = (0,)*a+(1,)*(D+1-a)
                    P = [(min(l, a), max(0, l-a)) for l in range(D+2)]
                    for u in particiones(a+b, 2):
                        for v in particiones(c, 2):
                            h = escalera(D, u+(r,)+v)
                            assert dos(G, h, P, D)
                            t += 1
    print('Franja completa', D, t)


if __name__ == '__main__':
    assert __debug__
    for masa in range(3, 6):
        programa(masa)
    ejemplos()
    for D in (4, 5, 6):
        franja(D)
