"""PUNOX1. Decisión con coordenadas comprimidas y control por fuerza bruta."""
from itertools import product, combinations
from collections import Counter
from functools import lru_cache


def borrar(a, i):
    return a[:i] + a[i+1:]


def mover(a, i, k):
    return a[:i] + (a[i] + k,) + a[i+1:]


def cortes(G, J, i):
    """Esquinas máximas de todos los rectángulos buenos, no solo las extremas."""
    A = tuple(G) + tuple(J)
    X, Y = [sorted({b[j] for b in map(lambda a: borrar(a, i), A)}) for j in range(2)]
    buenos = []
    anterior = [True] * len(Y)
    for x in X:
        fila = True
        for h, y in enumerate(Y):
            def altura(F):
                return max((a[i]+1 for a in F if all(u <= v for u, v in
                            zip((x, y), borrar(a, i)))), default=0)
            fila = fila and anterior[h] and altura(J)-altura(G) == 1
            anterior[h] = fila
            if fila:
                buenos.append((x, y))
    return buenos


def construir(G, J):
    """G, J son las listas de maximales de ideales anidados de grados d, d+1."""
    B = [cortes(G, J, i) for i in range(3)]

    def P(y):
        return max((z+1 for t, z in B[0] if t >= y), default=0)

    def Q(x):
        return max((z+1 for t, z in B[1] if t >= x), default=0)

    def E(x, y):
        return any(x <= s and y <= t for s, t in B[2])

    def eje(a):
        x, y, z = a
        # Para forzar x desde fuera de E basta probar la misma abscisa.
        y0 = max(y, max((t+1 for s, t in B[2] if s >= x), default=0))
        if P(y0) > max(Q(x), z):
            return 0
        x0 = max(x, max((s+1 for s, t in B[2] if t >= y), default=0))
        if Q(x0) >= P(y) and Q(x0) > z:
            return 1
        if E(x, y):
            return 2
        return None

    w = tuple(map(eje, J))
    return None if None in w else w


def capa(d):
    return tuple((i, j, d-i-j) for i in range(d+1) for j in range(d-i+1))


@lru_cache(None)
def caja(a):
    return frozenset(product(*(range(x+1) for x in a)))


def ideal(F):
    return frozenset().union(*(caja(a) for a in F))


def serie(A):
    return Counter(map(sum, A))


def subconjuntos(A):
    for k in range(1, len(A)+1):
        yield from combinations(A, k)


def comprobar(d):
    pares = positivas = listas = exitos = ambiguas = 0
    for J in subconjuntos(capa(d+1)):
        U = ideal(J)
        for G in subconjuntos(tuple(u for u in capa(d) if u in U)):
            pares += 1
            V = ideal(G)
            delta = U-V
            elegido = construir(G, J)
            hay = False
            falla = False
            posibles = [[i for i in range(3)
                         if not a[i] or mover(a, i, -1) in V] for a in J]
            for w in product(*posibles):
                listas += 1
                rayos = {(i, b) for a, i in zip(J, w) for b in caja(borrar(a, i))}
                assert len(rayos) >= len(delta)
                vale = len(rayos) == len(delta)
                if vale:
                    exitos += 1
                    hay = True
                else:
                    falla = True
                if d < 2 or vale or w == elegido:
                    for f in (2, d+4):
                        H = ideal(mover(a, i, f-1) for a, i in zip(J, w))
                        requerido = serie(V)
                        for k in range(f):
                            requerido.update(sum(q)+k for q in delta)
                        if vale or f == d+4:
                            assert (serie(H) == requerido) == vale
                if w == elegido:
                    assert vale
            assert (elegido is not None) == hay
            if hay:
                positivas += 1
                ambiguas += falla
                assert ideal(mover(a, i, -1) for a, i in zip(J, elegido)) == V
                assert all(not a[i] or mover(a, i, -1) in V for a, i in zip(J, elegido))
    print('d, pares, positivos, listas, exactas, positivos con fallos de otra lista',
          d, pares, positivas, listas, exitos, ambiguas)


if __name__ == '__main__':
    for grado in range(3):
        comprobar(grado)
    for h in (1, 10**50):
        G = ((h, h, h),)
        J = tuple(mover(G[0], i, 1) for i in range(3))
        assert construir(G, J) is not None
    print('También se comprobaron dos cajas con sus tres sucesores.')
