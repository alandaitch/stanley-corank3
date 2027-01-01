"""Regla OTROX1 para coloraciones de tres colores. Control de los pasos."""
from collections import Counter
from itertools import combinations, product
from orden_de_las_bases import resolver, familias


def sitio(colores, pesos):
    return tuple(sum(a for c, a in zip(colores, pesos) if c == i) for i in range(3))


def activos(f, pesos):
    d = {}
    for p in sorted(f):
        u = sitio(p, pesos)
        if min(u) > 0:
            r = tuple(c if a else -1 for c, a in zip(p, pesos))
            assert d.setdefault(u, r) == r
    return d


def incremento(u, i):
    return tuple(v + (j == i) for j, v in enumerate(u))


def domina(v, u, i):
    return all(s <= t for j, (s, t) in enumerate(zip(v, u)) if i != j)


def paso(f, pesos, e):
    antiguos = activos(f, pesos)
    nuevos_pesos = list(pesos)
    nuevos_pesos[e] += 1
    nuevos = activos(f, nuevos_pesos)
    libres = {u: {p[e] for p in f if sitio(p, pesos) == u} for u in antiguos}
    exige = {v: {i for u in antiguos if u != v for i in libres[u] if domina(v, u, i)}
             for v in antiguos}
    assert all(len(t) <= 1 and t <= libres[v] for v, t in exige.items())
    elecciones = {v: sorted(exige[v] or libres[v]) for v in antiguos}
    return antiguos, nuevos, elecciones


def verificar(f, pesos, e, cnt):
    ant, post, op = paso(f, pesos, e)
    if not ant:
        return
    cnt['pasos'] += 1
    cnt['copias'] += bool(pesos[e])
    for eleccion in product(*op.values()):
        sigma = dict(zip(ant, eleccion))
        tras = set()
        for u, i in sigma.items():
            q = incremento(u, i)
            assert q in post and post[q][e] == i
            assert all(a < 0 or a == b for a, b in zip(ant[u], post[q]))
            assert all(not domina(v, u, i) or sigma[v] == i for v in ant)
            tras.add(q)
        assert len(tras) == len(ant)
        extras = set(post) - tras
        if pesos[e]:
            assert not extras
        assert not any(v[i] > u[i] and domina(v, u, i)
                       for v in extras for u, i in sigma.items())
        cnt['firmas'] += 1


def main():
    bases = set(combinations(range(5), 3))
    datos = Counter()
    for o in resolver(5, 3, bases):
        f = familias(5, 3, o)
        datos['familias'] += 1
        for e in range(5):
            w = [1]*5
            w[e] = 0
            verificar(f, w, e, datos)
            verificar(f, [1]*5, e, datos)
    print('uniforme de cinco', dict(datos))
    f = [tuple(map(int, p)) for p in '01120 00122 00120 01112 01122 01222'.split()]
    a, b, c = paso(f, [1, 1, 1, 1, 0], 4)
    assert set(a) == {(1, 1, 2), (1, 2, 1), (2, 1, 1)} and len(b) == 6
    assert c[2, 1, 1] == [0] and c[1, 2, 1] == [0, 2]
    print('elecciones en el ejemplo', sorted(c.items()))
    f = [tuple(map(int, p)) for p in
         '0100021 0100221 0100222 0102222 0110121 0110221 0112221 0112222'.split()]
    datos = Counter()
    for w in product(range(3), repeat=7):
        for e in range(7):
            if w[e] < 2:
                verificar(f, w, e, datos)
    print('sistema de ternas del ejemplo de Fano', dict(datos))


if __name__ == '__main__':
    main()
