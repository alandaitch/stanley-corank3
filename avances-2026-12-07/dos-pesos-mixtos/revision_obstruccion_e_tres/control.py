"""Control de los estados tropicales por conjuntos generadores. Python 3.10+."""

from itertools import combinations, product
from collections import Counter
from math import comb


def serie(puntos, lineas):
    d = len(puntos)-3
    h = [0]*(d+1)
    for i in range(d+1):
        for ausentes in combinations(puntos, i):
            quedan = set(puntos)-set(ausentes)
            if any(quedan <= r for r in lineas):
                continue
            # Aporte de t^i (1-t)^(d-i).
            for j in range(d-i+1):
                h[i+j] += (-1)**j*comb(d-i, j)
    return h


def eje(t, i, s=1):
    return t[:i]+(t[i]+s,)+t[i+1:]


def sombra(T):
    return set().union(*(set(product(*(range(x+1) for x in t))) for t in T))


def grado(d):
    return {(i, j, d-i-j) for i in range(d+1) for j in range(d+1-i)}


def sigue(t, u, k):
    return u[k] >= t[k] and all(t[i] >= u[i] for i in range(3) if i != k)


def validar(T, U, k, modelos):
    for t, u in product(T, repeat=2):
        if sigue(t, u, k):
            assert eje(u, k) in U
    imagen = {eje(t, k) for t in T}
    assert imagen <= U
    for v in U-imagen:
        assert all(not sigue(t, eje(v, k, -1), k) for t in T)
        if v[k] and modelos:
            assert v[k] == 1 and v in ((1, sum(v)-1, 0), (0, 1, sum(v)-1))


def ejemplo(lineas, orden, huecos, firmas, modelos=True):
    T = None
    for d, H in enumerate(huecos):
        U = grado(d)-H
        h = serie(orden[:d+3], lineas)
        mon = sombra(U)
        assert Counter(map(sum, mon)) == Counter(dict(enumerate(h)))
        if T is not None:
            validar(T, U, firmas[d-1], modelos)
        T = U
    f = 0
    nuevo = serie(orden+[f], [r|{f} for r in lineas])
    assert nuevo[-2] == len(T)
    # Toda elección de sector debe evitar forzar un divisor nuevo.
    posibles = {}
    for t in T:
        posibles[t] = [k for k in range(3)
                       if all((sombra({eje(u, k)}) & grado(d)) <= T
                              for u in T if sigue(t, u, k))]
    assert not all(posibles.values())
    print('Rectas', len(lineas), 'h', h, 'tras el paso', nuevo)
    print('Caras sin sector posible', sum(not opciones for opciones in posibles.values()))


def tres():
    h = [set() for _ in range(4)]
    for d in (4, 5, 6):
        h.append({eje((0, 0, 0), i, d) for i in range(d-3)})
    ejemplo([{1, 2, 3}, {4, 5, 6}, {7, 8, 9}], [1, 4, 7, 2, 5, 8, 3, 6, 9],
            h, [0, 0, 0, 1, 2, 0], modelos=False)
    h = [set(), set(), {(2, 0, 0)}]
    for d in range(3, 7):
        h.append({eje((0, 0, 0), i, d) for i in range(3 if d == 6 else 2)})
    ejemplo([{1, 2, 3}, {4, 5, 6}, {7, 8, 9}], [1, 2, 4, 5, 3, 6, 7, 8, 9],
            h, [1, 1, 0, 0, 0, 0])


def dos():
    h = [set(), set(), {(0, 0, 2)}, {(0, 0, 3), (1, 0, 2)}]
    h.append({eje((1, 0, 2), i) for i in range(3)}|{(0, 0, 4)})
    h.append({eje(v, i) for i in range(3) for v in ((2, 0, 2), (1, 1, 2))}|{(0, 0, 5)})
    ejemplo([{1, 2, 3, 4}, {5, 6, 7, 8}], [1, 2, 5, 6, 3, 7, 4, 8], h, [1]*5)


def todos(d):
    g = grado(d)
    direcciones = range(3)
    def admite_colores(T):
        def ampliar(colores):
            if len(colores) == len(T):
                return True
            t = min(T-colores.keys())
            for i in direcciones:
                cono = {u for u in g if sigue(t, u, i)}
                if cono <= T and all(colores.get(u, i) == i for u in cono):
                    if ampliar({**colores, **dict.fromkeys(cono, i)}):
                        return True
            return False
        return ampliar({})

    cuenta = 0
    for z in range(1, 1 << len(g)):
        T = {p for i, p in enumerate(sorted(g)) if z >> i & 1}
        local = all(any(all(u in T for u in g if sigue(t, u, i)) for i in direcciones)
                    for t in T)
        assert local == admite_colores(T)
        cuenta += local
        F = g-T
        E = sum(sum(abs(x-y) for x, y in zip(p, q)) == 2 for p, q in combinations(F, 2))
        U = sum(all(eje(p, i) in F for i in direcciones) for p in grado(d-1))
        D = sum(all(p) and all(eje(p, i, -1) in F for i in direcciones)
                for p in grado(d+1))
        chi = len(F)-E+U+D
        B = {p for p in grado(d+1) if all(not p[i] or eje(p, i, -1) in T
                                          for i in direcciones)}
        assert len(grado(d+1))-len(B) == 2*len(F)-U+chi
        assert U == len(grado(d-1)-sombra(T))
    print('Grado', d, 'estados', (1 << len(g))-1, 'coloraciones posibles', cuenta)


if __name__ == '__main__':
    assert __debug__
    tres()
    dos()
    for d in range(4):
        todos(d)
