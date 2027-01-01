"""Control PRYX. Python 3.10 o posterior, -B y aserciones activas."""
from collections import Counter
from itertools import combinations, product
from random import Random

tot = Counter()
rng = Random(130273)


def metas(q, w):
    # q primo o 4 para más de dos rayos. El último rayo posible es el del infinito.
    b, n = len(w), q*sum(w)
    def punto(i, j):
        return q*i+j
    def valor(x, m, d):
        if x == q:
            return m
        if q != 4:
            return (m*x+d) % q
        y = (m if x & 1 else 0) ^ (m << 1 if x & 2 else 0)
        return (y ^ 7 if y & 4 else y) ^ d
    W = [a for a in w for _ in range(q)]
    L = [list(range(i*q, i*q+q)) for i in range(b)]
    for m, d in product(range(q), repeat=2):
        if b == 2:
            L.append([m, q+d])
        else:
            L.append([punto(i, valor(i, m, d)) for i in range(b)])
    assert Counter(e for l in L for e in combinations(l, 2)) == Counter(combinations(range(b*q), 2))
    p = 1-b*q+sum(len(l)-1 for l in L)
    H = Counter({0: 1, n: -p})
    for x in W:
        H[n-x] -= 1
    for l in L:
        H[n-sum(W[i] for i in l)] -= 1
        for i in l:
            H[n-W[i]] += 1
    return p, H


def borde(V):
    x0 = 0
    for x, y in sorted(V, reverse=True):
        if y > x0:
            yield x, y
            x0 = y


def control(q, w, sitios):
    D = sum(w)
    n = q*D
    N, meta = metas(q, w)
    puros = {P for P in sitios if sum(P) == n}
    assert len(puros) == N
    # Reconstrucción del ideal desde los sitios de grado máximo.
    assert all(min(p) > 0 and sum(p) <= n for p in sitios)
    assert all((x+D-1)//D+(y+D-1)//D <= q for x, y, _ in puros)
    A = Counter()
    anterior = 0
    for h in sorted({z for x, y, z in sitios}):
        sup = list(borde(set((x, y) for x, y, z in puros if z >= h)))
        assert list(borde(set((x, y) for x, y, z in sitios if z >= h))) == sup
        u = 0
        for v, y in reversed(sup):
            for t, signo in ((anterior, 1), (h, -1)):
                A[t+u] += signo
                A[t+v] -= signo
                A[t+u+y] -= signo
                A[t+v+y] += signo
            u = v
        anterior = h
    assert A == meta
    tot['ideales'] += 1
    tot['sitios'] += N
    tot['puntos interiores a cajas puras'] += len(sitios)-N


def agregar(q, D, C, sitios):
    assert D >= (q-2)*C
    tot['ampliaciones'] += 1
    tot['con supresión'] += D == (q-2)*C
    for t in range(q):
        previo = list(borde({(x, y) for x, y, z in sitios}))
        sitios = {(x, y, z+C) for x, y, z in sitios}
        nuevos = set()
        for d in range(1, q):
            x, y = (q-d)*D, d*D
            nuevos.add((x, y+min(d, t)*C))
            if t >= d:
                nuevos.add((x+(t+1-d)*C, y+(d-1)*C))
        assert set(borde(nuevos)) == set(borde(nuevos | set(previo)))
        sitios.update((x, y, C) for x, y in nuevos)
    return sitios


def base(q, a, b):
    # Certificado del giro de dos rectas en sus dos variantes.
    if a > b:
        a, b = b, a
    D = a+b
    V = set()
    corta = q*a <= D
    tot['base corta' if corta else 'base girada'] += 1
    if not corta:
        if not any((q-1)*a <= j*D <= q*a for j in range(1, q)):
            a, b = b, a
        assert any((q-1)*a <= j*D <= q*a for j in range(1, q))
    for i, j in product(range(q), repeat=2):
        x, y = (i+1)*a, (j+1)*b
        z = q*D-x-y
        if z:
            if corta:
                V.add((x, z, y))
            elif i+1 < q:
                V.add((x, y, z))
            else:
                V.add(((q-1)*a+y, a, z))
    return V


def iterar(q, w):
    V = base(q, *w[:2])
    control(q, w[:2], V)
    for j in range(2, len(w)):
        V = agregar(q, sum(w[:j]), w[j], V)
        control(q, w[:j+1], V)
    tot['planos o restricciones'] += 1


if __name__ == '__main__':
    for q in range(2, 14):
        for d, c in product(range(4), range(1, 5)):
            D = max(1, (q-2)*c+d)
            V = agregar(q, D, c, set())
            control(q, [D, c], V)
    for q in (2, 3, 4):
        for w in product(range(1, 4), repeat=q+1):
            if all(sum(w[:i]) >= (q-2)*w[i] for i in range(2, q+1)):
                iterar(q, list(w))
    for q in (5, 7, 11):
        for _ in range(5):
            w = [1, 2*q] if _ == 0 else [rng.randint(q, 3*q) for _ in range(2)]
            for j in range(2, q+1):
                w.append(rng.randint(1, sum(w)//(q-2)))
            iterar(q, w)
    for k in sorted(tot):
        print(k, tot[k])
