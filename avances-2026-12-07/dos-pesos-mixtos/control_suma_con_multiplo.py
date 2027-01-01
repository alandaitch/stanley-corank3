"""Apoyo al período de SCMU1."""
from math import gcd
from collections import Counter


def pulso(c, p):
    r = p % c
    n = c//gcd(p, c)
    D = [j*r % c for j in range(n)]+[c]
    q = [p+x-y for x, y in zip(D, D[1:])]
    assert all(x % c == 0 and x in (p-r, p+c-r) for x in q)
    if c % r == 0:
        assert max(q) == p-r
    T = n*p-c
    assert sum(q) == T
    der = [i for paso in q for i in range(paso)]
    lista = list(range(c, p))+list(range(p))*(n-1)
    for j in range(3):
        assert len(lista) == T
        marcas = [i for i, x in enumerate(lista) if x == 0]
        assert all(y-x >= c for x, y in zip(marcas, marcas[1:]+[T+marcas[0]]))
        for i, x in enumerate(lista):
            if x:
                assert x == min(lista[i-1]+1, der[i]+c)
        assert Counter(lista) == Counter({i: n-(i < c) for i in range(p)})
        der = lista
        lista = lista[-(p-c):]+lista[:-(p-c)]
    return 3*T


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Activar aserciones.')
    casos = [pulso(c, p) for c in range(2, 31)
             for p in range(c+1, 5*c) if p % c]
    print('2 a 30 y c < p < 5c con resto no nulo')
    print('Casos', len(casos), 'edades de borde', sum(casos))
    print('Sin diferencias.')
