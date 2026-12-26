"""Comprobaciones del pelado en tres ejes. Python 3.10 o posterior."""
from itertools import combinations
from collections import Counter

assert __debug__


def plano(q):
    assert all(q % r for r in range(2, q))
    o = (0, 1, 0)
    X = {(x, y, 1) for x in range(q) for y in range(q)}
    D = {(1, a, 0) for a in range(q)} | {o}
    E = X | D
    rectas = [D] + [{o} | {(x, y, 1) for y in range(q)} for x in range(q)]
    abanico = rectas.copy()
    for a in range(q):
        for b in range(q):
            rectas.append({(1, a, 0)} | {(x, (a*x+b) % q, 1) for x in range(q)})
    assert len(E) == len(rectas) == q*q + q + 1
    assert all(len(A) == q+1 and A <= E for A in rectas)
    pares = Counter(v for A in rectas for v in combinations(sorted(A), 2))
    assert len(pares) == len(E)*(len(E)-1)//2 and set(pares.values()) == {1}
    f = (abanico[:2], abanico[2:8], abanico[8:14], abanico[14:])
    L = [set.union(*g) - {o} for g in f]
    L[0].add(o)
    assert sum(map(len, L)) == len(E) and set.union(*L) == E
    return E, o, rectas, f, L


def comprobar(q):
    E, o, rectas, f, L = plano(q)
    # El dígito de cantidad de una capa precede a todas sus marcas.
    B = len(E)+1
    d = len(E)+4
    a = {}
    for A in L:
        d -= 1
        unidad = B**d
        for x in sorted(A):
            d -= 1
            a[x] = unidad + B**d
    assert d == 0 and len(set(a.values())) == len(E)
    for i in (1, 2, 3):
        assert min(a[x] for x in L[i-1]) > sum(a[x] for x in set.union(*L[i:]))
        assert 2*min(a[x] for x in L[i]) > max(a[x] for x in L[i])
    R = {p: [A for A in rectas if p in A] for p in E}
    assert all(len(r) == q+1 for r in R.values())
    # Cada rayo conserva dos puntos incluso tras las tres pérdidas más dañinas.
    cotas = []
    for j in (1, 2, 3):
        minimo = min(len((A-{u}) & L[j])-3 for u in L[j] for A in R[u])
        assert minimo >= 2
        cotas.append(minimo)
        for p in set.union(*L[:j]):
            assert any(A.isdisjoint(L[j]) for A in R[p])
    # Cada pareja numérica debe situarse en dos rayos distintos de u.
    por = {u: {x:k for k, A in enumerate(R[u]) for x in A-{u}} for u in E}
    casos = 0
    for i in (0, 1, 2):
        inferiores = set.union(*L[i+1:])
        for p in inferiores:
            parejas = [((A & f[i][0]).pop(), (A & f[i][1]).pop())
                       for A in R[p] if o not in A]
            assert len(parejas) == q
            assert len({x for par in parejas for x in par} & L[i]) == 2*q
            for u in inferiores-{p}:
                rayos = por[u]
                separados = sum(rayos[x] != rayos[y] for x, y in parejas)
                assert separados == q-(rayos[p] != rayos[o])
                assert separados-3 > 0
                casos += 1
    print('Orden',q,'puntos',len(E),'tamaños',list(map(len,L)))
    print('Mínimos',cotas,'pares ordenados con capa',casos,
          'núcleo mínimo por L4',len(L[3])-3)


if __name__ == '__main__':
    for q in (19, 23):
        comprobar(q)
