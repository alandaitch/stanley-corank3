"""Controles finitos para SCINX1 y SCINX2. Python 3.12."""

from collections import Counter
from itertools import combinations_with_replacement, product


def cambiar(u, i, h):
    return u[:i] + (u[i] + h,) + u[i + 1:]


def cilindros(p, q, e, l):
    return (
        {(x, y, z) for x in range(l) for y, m in enumerate(p) for z in range(m)},
        {(x, y, z) for x, m in enumerate(q) for y in range(l) for z in range(m)},
        {(x, y, z) for x, m in enumerate(e) for y in range(m) for z in range(l)},
    )


def colorear(p, q, e, l):
    # Cotas cerradas en la caja finita. Preferir y en caso de empate.
    w = tuple(a + (0,) * (l - len(a)) for a in (p, q, e))
    p, q, e = w
    s = {}
    for x, y in product(range(l), repeat=2):
        if y >= e[x]:
            for z in range(max(p[y], q[x])):
                s[x, y, z] = int(p[y] <= q[x])
        else:
            # Para x bastan las columnas exteriores en la misma abscisa.
            # Para y usar la menor abscisa exterior de esta fila.
            b = next(i for i in range(l) if e[i] <= y)
            a = p[e[x]] if p[e[x]] > q[x] else 0
            c = q[b] if q[b] >= p[y] else 0
            assert not (a and c)
            for z in range(l):
                s[x, y, z] = 0 if z < a else 1 if z < c else 2
    return s


def control(p, q, e):
    n = len(p)
    l = n + 4
    u = cilindros(p, q, e, l)
    c = set.union(*u)
    s = colorear(p, q, e, l)
    assert s.keys() == c
    imagen = {}
    for t, i in s.items():
        assert t in u[i]
        v = cambiar(t, i, 1)
        assert v not in imagen
        imagen[v] = t
        if v[i] < l:
            assert s[v] == i
        for j in range(3):
            if j != i and t[j] > 0:
                assert s[cambiar(t, j, -1)] == i
    a = c - imagen.keys()
    # El relleno tiene un punto inicial por cada rayo.
    assert len(a) == sum(p) + sum(q) + sum(e)
    # La serie del truncamiento difiere sólo en las salidas de la caja.
    assert Counter(map(sum, a)) + Counter(map(sum, imagen)) == (
        Counter(map(sum, c)) + Counter(map(sum, imagen.keys() - c))
    )
    cruce = (u[0] & u[1]) | (u[0] & u[2]) | (u[1] & u[2])
    cubo = {v for v in c if max(v) < n}
    for g in (cruce, cubo):
        anterior = g
        for f in range(1, 4):
            # Agregar los primeros f ausentes directamente en cada rayo.
            nuevo = g.copy()
            for i in range(3):
                for v in u[i] - g:
                    if v[i] < f or cambiar(v, i, -f) in g:
                        nuevo.add(v)
            assert nuevo == a | {cambiar(v, s[v], 1) for v in anterior}
            anterior = nuevo
    return len(c), len(a)


def ejemplo():
    # Bases x, y, z de la sección 4.
    p, q, e = (1, 1), (2, 0), (1, 1)
    l = 12
    s = colorear(p, q, e, l)
    u = cilindros(p, q, e, l)
    c = set.union(*u)
    a = c - {cambiar(v, i, 1) for v, i in s.items()}
    assert Counter(map(sum, a)) == {0: 1, 1: 2, 2: 3}
    for t, i in (((1, 1, 0), 0), ((0, 1, 1), 1), ((1, 0, 1), 2)):
        assert [j for j in range(3) if t in u[j]] == [i]
    g = {v for v in c if sum(v) <= 1}
    for f in range(1, 11):
        g = a | {cambiar(v, s[v], 1) for v in g}
        maximos = {v for v in g if all(cambiar(v, i, 1) not in g for i in range(3))}
        assert maximos == {
            t[i:] + t[:i] for i in range(3) for t in ((f + 1, 0, 0), (f, 1, 0))
        }
    print("Ejemplo cíclico. Pesos 1 a 10 verificados.")


if __name__ == "__main__":
    n = 3
    listas = [a[::-1] for a in combinations_with_replacement(range(n + 1), n)]
    casos = puntos = rellenos = 0
    for p, q, e in product(listas, repeat=3):
        m, r = control(p, q, e)
        casos += 1
        puntos += m
        rellenos += r
    print("Ternas de cilindros", casos)
    print("Puntos coloreados en la caja", puntos)
    print("Puntos de los rellenos", rellenos)
    print("Pasos de inserción", casos * 2 * 3)
    ejemplo()
