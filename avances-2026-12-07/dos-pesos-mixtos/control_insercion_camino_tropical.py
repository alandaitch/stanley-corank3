"""Control del camino tropical. Python 3.12 con aserciones."""
from collections import Counter
from itertools import combinations, permutations, product
from functools import cache

assert __debug__


def subir(v, i, h=1):
    return v[:i] + (v[i]+h,) + v[i+1:]


def caja(t):
    return product(*(range(x+1) for x in t))


def ideal(T):
    return set().union(*(set(caja(t)) for t in T))


def directo(G, d):
    for v in G:
        if any(v[i] and subir(v, i, -1) not in G for i in range(3)):
            return False
        if sum(v) != d and not any(subir(v, i) in G for i in range(3)):
            return False
    return True


@cache
def camino(pasos):
    P = [(0, 0)]
    for i in pasos:
        P.append(subir(P[-1], i))
    return P


def sector(v, P):
    x, y, z = v
    return 0 if x >= P[x+y+1][0] else 1


def mover(v, P, h=1):
    return subir(v, sector(v, P), h)


def pruebas(G, A, pasos, d):
    P = camino(pasos)
    for v in G:
        x, y, z = v
        if P[x+y] != (x, y):
            continue
        if v not in A:
            return False, False
        i = pasos[x+y]
        j = 1-i
        if not v[j] or subir(v, i) in A:
            continue
        m = subir(v, j, -1)
        if subir(m, i) not in G and subir(m, 2) not in G:
            return False, False
    repetible = True
    for v in A:
        x, y, z = v
        if x and y and (x-1, y-1, z) not in G:
            return False, False
        i = pasos[x+y]
        j = 1-i
        if sum(v) < d+1:
            if v not in G and subir(v, 2) not in A and subir(v, i) not in A:
                return False, False
        elif v[j]:
            m = subir(v, j, -1)
            if m not in G and subir(m, 2) not in A:
                if not any(mover(t, P) == subir(m, 2) for t in G):
                    repetible = False
    return True, repetible


def planos(r):
    for alturas in product(*(range(r+2-j) for j in range(r+1))):
        if any(a < b for a, b in zip(alturas, alturas[1:])):
            continue
        if not any(alturas) or max(j+a-1 for j, a in enumerate(alturas) if a) != r:
            continue
        yield {(j, z) for j, a in enumerate(alturas) for z in range(a)}


def locales(d):
    cima = [(x, y, d-x-y) for x in range(d+1) for y in range(d-x+1)]
    inferiores = [ideal(T) for k in range(1, len(cima)+1) for T in combinations(cima, k)]
    c = Counter()
    for pasos in product((0, 1), repeat=d+2):
        P = camino(pasos + (0, 1, 0, 1))
        for plano in planos(d+1):
            A = {P[l] + (z,) for l, z in plano}
            for G in inferiores:
                uno, rep = pruebas(G, A, pasos, d)
                J = {mover(v, P) for v in G} | A
                assert uno == directo(J, d+1)
                if uno:
                    K = {mover(v, P) for v in J} | A
                    assert rep == directo(K, d+2)
                    if rep:
                        R = {mover(v, P) for v in K} | A
                        assert directo(R, d+3)
                        T = {mover(v, P, 3) for v in G if sum(v) == d}
                        T |= {mover(v, P, 2) for v in A if sum(v) == d+1}
                        assert R == ideal(T)
                c['casos'] += 1
                c['primero'] += uno
                c['repiten'] += rep
    print('Grado', d, dict(c))


@cache
def escalera(w):
    D = sum(w)
    return {(l, z) for i in range(1, len(w)) for l in range(D-sum(w[:i]))
            for z in range(sum(w[:i]))}


def ejemplo():
    G = ideal({(i, j, 4-i-j) for i in range(5) for j in range(5-i)}
              - {(2, 2, 0), (0, 0, 4), (1, 1, 2)})
    pasos = (1, 0)*4
    P = camino(pasos)
    A = {P[l]+(z,) for l, z in escalera((3, 1, 3))}
    assert pruebas(G, A, pasos, 4) == (True, True)
    for h in range(1, 13):
        T = {mover(v, P, h) for v in G if sum(v) == 4} | {(1, h+1, 2), (h, 1, 3)}
        J = ideal(T)
        H = Counter(map(sum, J))
        esperado = Counter(sum(v)+h for v in G)
        esperado.update(sum(v)+k for v in A for k in range(h))
        assert H == esperado and len(T) == 14
    print('Ejemplo. Pesos 1 a 12, catorce maximales por peso')


def ejemplo_impuro():
    G = ideal({(i, j, 3-i-j) for i in range(4) for j in range(4-i)}
              - {(1, 1, 1), (2, 1, 0)})
    pasos = (0, 1, 0, 0, 0)
    P = camino(pasos)
    A = {P[l]+(z,) for l, a in enumerate((4, 4, 1)) for z in range(a)}
    assert Counter(map(sum, A)) == Counter(map(sum, escalera((3, 3))))
    assert pruebas(G, A, pasos, 3) == (True, True)
    for h in range(1, 13):
        T = {mover(v, P, h) for v in G if sum(v) == 3} | {(h, 0, 3)}
        H = Counter(map(sum, ideal(T)))
        esperado = Counter(sum(v)+h for v in G)
        esperado.update(sum(v)+k for v in A for k in range(h))
        assert H == esperado and len(T) == 9
    print('Ejemplo impuro. Pesos 1 a 12, nueve maximales por peso')


def geometrias(n):
    puntos = range(n)
    candidatas = [frozenset(L) for h in range(3, n) for L in combinations(puntos, h)]

    def ampliar(fijas, desde):
        yield fijas
        for i in range(desde, len(candidatas)):
            L = candidatas[i]
            if all(len(L & r) <= 1 for r in fijas):
                yield from ampliar(fijas + (L,), i+1)
    yield from ampliar((), 0)


def insertar(G, w, t):
    d = sum(w)-3
    ordenes = sorted(set(permutations(w)))
    # Se ensayan primero los caminos rectos.
    for tipo in (0, 1):
        for g in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
            B = {tuple(v[i] for i in g) for v in G}
            caminos = product((0, 1), repeat=d+2) if tipo else [(0,)*(d+2), (1,)*(d+2)]
            for pasos in caminos:
                if tipo and len(set(pasos)) == 1:
                    continue
                P = camino(pasos)
                for u in ordenes:
                    A = {P[l]+(z,) for l, z in escalera(u)}
                    if not pruebas(B, A, pasos, d)[1]:
                        continue
                    T = {mover(v, P, t) for v in B if sum(v) == d}
                    T |= {mover(v, P, t-1) for v in A if sum(v) == d+1}
                    nuevo = ideal(T)
                    H = Counter(sum(v)+t for v in B)
                    H.update(sum(v)+k for v in A for k in range(t))
                    assert H == Counter(map(sum, nuevo))
                    return nuevo, tipo
    return None, None


def secuencia(L, a):
    for orden in permutations(range(len(a))):
        inicial = set(orden[:3])
        if any(inicial <= r for r in L):
            continue
        G = ideal({tuple(a[i]-1 for i in orden[:3])})
        dobles = 0
        for p in orden[3:]:
            grupos = [r & inicial for r in L if p in r and r & inicial]
            grupos += [{i} for i in sorted(inicial - set().union(*grupos))]
            w = tuple(sum(a[i] for i in g) for g in grupos)
            G, modo = insertar(G, w, a[p])
            if G is None:
                break
            dobles += modo
            inicial.add(p)
        else:
            return dobles
    return None


def catalogo(n):
    tipos = casos = dobles = 0
    for L in geometrias(n):
        tipos += 1
        pesos = (product((1, 2), repeat=n) if n <= 6 else
                 [(1,)*7, (2, 1, 2, 1, 2, 1, 2)])
        for a in pesos:
            v = secuencia(L, a)
            assert v is not None, (L, a)
            casos += 1
            dobles += int(v > 0)
    print('Puntos', n, 'geometrías', tipos, 'casos', casos,
          'soluciones con algún camino no recto', dobles)


if __name__ == '__main__':
    for d in range(3):
        locales(d)
    ejemplo()
    ejemplo_impuro()
    for n in range(3, 8):
        catalogo(n)
