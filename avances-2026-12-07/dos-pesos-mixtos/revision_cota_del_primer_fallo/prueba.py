"""Control independiente. Python 3.12, con aserciones."""
from collections import Counter
from functools import reduce
from itertools import combinations, product
from math import gcd, isqrt, lcm


def dot(u, v):
    return sum(x*y for x, y in zip(u, v, strict=True))


def det(rows):
    if not rows:
        return 1
    return sum((1 if i % 2 == 0 else -1)*a*
               det([r[:i]+r[i+1:] for r in rows[1:]])
               for i, a in enumerate(rows[0]) if a)


def cotas(h, m):
    d = isqrt(3**h*6**(2*h))
    M = isqrt(3**(h-1)*(h+3)*6**(2*h+1))
    return d, M, isqrt(m**m*M**(2*m-2))


def signos(a):
    return tuple((x > 0)-(x < 0) for x in a)


def sumar(b, direcciones, coef):
    return tuple(x+dot(u, coef) for x, u in zip(b, zip(*direcciones), strict=True))


def ensayar(base, exigencias, m, h, contador):
    # Las filas de exigencias piden A X <= B a.
    k = 3*h
    A = [r[0] for r in base]
    B = [r[1] for r in base]
    d, M, Q = cotas(h, m)
    P = lcm(*range(1, d+1))
    assert A[:h] == [tuple(int(i == j//3) for j in range(k)) for i in range(h)]
    assert B[:h] == [(1,)*m]*h
    for j in range(m):
        ampliadas = [r+(b[j],) for r, b in base[:h]]
        assert det([[dot(u, v) for u in ampliadas] for v in ampliadas]) == 3**(h-1)*(h+3)
    for r, b in base+exigencias:
        assert dot(r, r)+max(x*x for x in b) <= 6
    delta = det(A)
    assert abs(delta) <= d
    if not delta:
        return
    contador['bases'] += 1
    assert P % delta == 0
    C = [tuple(det([r[:i]+(b[j],)+r[i+1:] for r, b in base])
               for j in range(m)) for i in range(k)]
    formas = []
    for r, b in exigencias:
        u = tuple(det([v+(z[j],) for v, z in base+[(r, b)]]) for j in range(m))
        assert max(map(abs, u)) <= M
        assert u == tuple(delta*b[j]-dot(r, col) for j, col in enumerate(zip(*C)))
        formas.append(tuple(x if delta > 0 else -x for x in u))
    formas.extend(tuple(int(i == j) for i in range(m)) for j in range(m))
    formas = sorted(set(formas)-{(0,)*m})
    rayos = set()
    for filas in combinations(formas, m-1):
        v = tuple((-1)**i*det([r[:i]+r[i+1:] for r in filas]) for i in range(m))
        g = reduce(gcd, v)
        if g == 0 or min(v) < 0 < max(v):
            continue
        v = tuple(abs(x)//g for x in v)
        assert sum(v) <= Q
        if all(dot(r, v) >= 0 for r in formas):
            rayos.add(v)
    for l in range(1, min(m, len(rayos))+1):
        for direcciones in combinations(sorted(rayos), l):
            a = sumar((0,)*m, direcciones, (1,)*l)
            if not min(a):
                continue
            if not det([[dot(u, v) for u in direcciones] for v in direcciones]):
                continue
            contador['conos simpliciales'] += 1
            for r in direcciones:
                if not min(r):
                    contador['rayos con ceros'] += 1
                if any(dot(c, r) % delta for c in C):
                    contador['rayos con denominador'] += 1
            # Coeficientes originales (i+1)*P + b_i con 1 <= b_i <= P.
            for b in [(1,)*l, (P,)*l, tuple(1+i for i in range(l))]:
                paso = tuple((i+1)*P for i in range(l))
                menor = sumar((0,)*m, direcciones, b)
                mayor = sumar(menor, direcciones, paso)
                assert sum(menor) <= m*P*Q
                assert signos(dot(r, menor) for r in formas) == signos(dot(r, mayor) for r in formas)
                if any(dot(c, menor) % delta for c in C):
                    continue
                X = tuple(dot(c, menor)//delta for c in C)
                for r, t in zip(direcciones, paso, strict=True):
                    V = tuple((t//delta)*dot(c, r) for c in C)
                    X = tuple(x+y for x, y in zip(X, V))
                assert all(dot(r, X) == dot(b, mayor) for r, b in base)
                assert all(dot(r, X) <= dot(b, mayor) for r, b in exigencias)
                contador['extensiones enteras'] += 1


def unidad(i, k):
    return tuple(int(j == i) for j in range(k))


def artificiales():
    # Sistemas auxiliares de igualdades y de orden, no necesariamente firmas.
    c = Counter()
    filas = [(u, b) for u in [(1, -1, 0), (0, 1, -1), (1, 1, 0), (1, 0, -1)]
             for b in [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 0, 1)]]
    ex = [(tuple(-x for x in unidad(j, 3)), (0,)*3) for j in range(3)]
    ex += [((0, 0, 1), (1, 1, 0)), ((0, -1, 0), (0, 0, -1))]
    for u, v in combinations(filas, 2):
        ensayar([((1,)*3, (1,)*3), u, v], ex, 3, 1, c)
    assert c['rayos con denominador'] and c['rayos con ceros']
    print('sistemas auxiliares', dict(sorted(c.items())))


def serie(cajas):
    g = Counter()
    for tamanio in range(1, len(cajas)+1):
        for sub in combinations(cajas, tamanio):
            longitudes = [min(col) for col in zip(*sub)]
            for s in product(range(2), repeat=3):
                g[dot(s, longitudes)] += (-1)**(tamanio+1+sum(s))
    return g


def geometria():
    # Cuatro puntos, recta 123 y punto 4 exterior.
    # Dos sitios (a,b+c,d), (a+b,c,d), fijados por las sumas y cuatro filas.
    c = Counter()
    base = [((1, 1, 1, 0, 0, 0), (1,)*4), ((0, 0, 0, 1, 1, 1), (1,)*4)]
    base += [(unidad(i, 6), unidad(j, 4)) for i, j in [(0, 0), (2, 3), (4, 2), (5, 3)]]
    ex = [(tuple(-x for x in unidad(j, 6)), (0,)*4) for j in range(6)]
    ex += [((1, 0, 0, -1, 0, 0), (0,)*4), ((0, -1, 0, 0, 1, 0), (0,)*4)]
    ensayar(base, ex, 4, 2, c)
    for a, b, e, d in product(range(5), repeat=4):
        cajas = [(a, b+e, d), (a+b, e, d)]
        n = a+b+e+d
        perfil = Counter({0: 1})
        for w in [a+b+e, a+d, b+d, e+d]:
            perfil[n-w] -= 1
        for w in [a, b, e, d, d]:
            perfil[n-w] += 1
        perfil[n] -= 2
        assert serie(cajas) == perfil
        c['perfiles positivos' if min(a, b, e, d) else 'perfiles con ceros'] += 1
    print('recta de tres puntos y un exterior', dict(sorted(c.items())))


if __name__ == '__main__':
    assert __debug__
    artificiales()
    geometria()
