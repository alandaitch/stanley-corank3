"""Control de VYLSX1-2. Incluye el sustituto del plano de Fano."""
from itertools import combinations, product
from collections import Counter


def partes(a):
    return [frozenset(b) for k in range(len(a)+1) for b in combinations(a, k)]


def caras(c):
    return set(product(*(partes(a)[1:] for a in c)))


def vertices(p):
    return set().union(*(set(product(*c)) for c in p))


def volumen(p, w):
    u = sum(prod(w[i][e] for i, e in enumerate(b)) for b in vertices(p))
    v = set().union(*(set(product(*(range(sum(w[i][e] for e in a))
                                   for i, a in enumerate(c)))) for c in p))
    return u-len(v)


def prod(secuencia):
    n = 1
    for a in secuencia:
        n *= a
    return n


def prueba(r, k):
    todo = list(product(*([partes((0, 1))[1:]]*r)))
    h = {c: caras(c) for c in todo}
    uno = ((1, 1),)*r
    w = tuple((1+i % 3, 1+(i+1) % 3) for i in range(r))
    cuenta = Counter()
    for i in range(k+1):
        for p in combinations(todo, i):
            if any(b in h[a] or a in h[b] for a, b in combinations(p, 2)):
                continue
            celdas = set().union(*(h[a] for a in p))
            chi = {a: (-1)**(sum(map(len, a))-r) for a in celdas}
            bien = all(sum(chi[b] for b in t) == 1 for a in todo
                       if (t := (h[a] & celdas)))
            d = volumen(p, uno)
            f = volumen(p, w)
            assert f >= d >= 0 and (d == 0) == (f == 0) == bien
            cuenta[bien] += 1
    print('filas', r, 'hasta', k, 'productos maximales', dict(cuenta))


def numerador(b, w):
    h = Counter()
    for s in partes(range(len(w))):
        if not any(z <= s for z in b):
            continue
        q = Counter({sum(w[j] for j in range(len(w)) if j not in s): 1})
        for j in s:
            for a, k in list(q.items()):
                q[a+w[j]] -= k
        h.update(q)
    return h


def fano():
    e = range(7)
    triples = set(map(frozenset, combinations(e, 3)))
    rectas = {frozenset((i-1, j-1, (i ^ j)-1)) for i, j in combinations(range(1, 8), 2)}
    bases = triples - rectas
    t = set(map(frozenset, [(0, 5, 6), (1, 3, 5), (1, 5, 6), (0, 3, 5)]))
    modelo = bases ^ t
    assert len(modelo) == 28
    assert all(any(b <= s for b in modelo) for s in partes(e) if len(s) == 4)
    lista = '0100021 0100221 0100222 0102222 0110121 0110221 0112221 0112222'.split()
    p = [tuple(tuple(j for j, c in enumerate(a) if c == i) for i in '012')
         for a in lista]
    assert set(map(frozenset, vertices(p))) == modelo
    assert len(vertices(p)) == 28 and volumen(p, ((1,)*7,)*3) == 0
    print('Fano, tuplas', len(vertices(p)), 'sitios', len(lista))
    for w in [(1,)*7, (2, 2, 3, 5, 7, 11, 13), (1, 1, 2, 4, 8, 16, 32),
              (1, 2, 3, 5, 7, 11, 5), (1, 2, 3, 5, 7, 11, 13)]:
        v = set().union(*(set(product(*(range(sum(w[j] for j in a)) for a in c)))
                          for c in p))
        h = Counter(map(sum, v))
        for _ in range(3):
            for a, k in list(h.items()):
                h[a+1] -= k
        assert h == numerador(modelo, w)
        assert (h == numerador(bases, w)) == (w[0] == w[1] or w[3] == w[6])
        print(w, 'divisores', len(v), 'coincide con Fano', h == numerador(bases, w))


if __name__ == '__main__':
    prueba(2, 9)
    prueba(3, 4)
    fano()
