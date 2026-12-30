"""Contrastes auxiliares de ACOTAR_TRES_CAIDAS.md. Python 3 sin paquetes."""
from itertools import combinations, product
from functools import lru_cache
from math import comb


def geometria(m, largas):
    suelo = frozenset(range(m))
    rectas = list(map(frozenset, largas))
    assert all(1 < len(L) < m for L in rectas)
    for par in map(frozenset, combinations(suelo, 2)):
        veces = sum(par <= L for L in rectas)
        assert veces <= 1
        if not veces:
            rectas.append(par)
    # Una parte de M con clases completas A es independiente si las
    # clases incompletas contienen los puntos de una base del dual.
    bases = [B for B in map(frozenset, combinations(suelo, 3))
             if not any(B <= L for L in rectas)]
    incompletas = [S for j in range(3, m+1)
                   for S in map(frozenset, combinations(suelo, j))
                   if any(B <= S for B in bases)]
    return rectas, incompletas


@lru_cache(None)
def aportes(a):
    # Selección de menos de wi elementos en cada clase incompleta.
    # Las clases completas solo añaden su grado a cada término.
    f = [1]
    for wi in a:
        g = [0]*(len(f)+wi-1)
        for j in range(wi):
            for i, v in enumerate(f):
                g[i+j] += comb(wi, j)*v
        f = g
    return f


def verificar(a, rectas, incompletas):
    n = sum(a)
    r = n-3
    f = [0]*(r+1)
    for S in incompletas:
        b = tuple(sorted(a[i] for i in S))
        grado = n-sum(b)
        for j, v in enumerate(aportes(b)):
            f[grado+j] += v
    h = [sum(f[j]*(-1)**(i-j)*comb(r-j, i-j) for j in range(i+1))
         for i in range(r+1)]
    assert h[0] == 1 and min(h) > 0
    h = [0]*4 + h
    H = h[-4]
    delta = H-h[-5]
    k = H-h[-3]
    d = sum(y < x for x, y in zip(h, h[1:]))
    assert (d <= 3) == (delta >= 0)
    assert (d <= 2) == (k <= 0)
    w = [sum(a[i] for i in L) for L in rectas]
    if max(a) >= 5:
        for p, peso in enumerate(a):
            if peso >= 5:
                assert (delta >= 0) == all(s <= 5 for L, s in zip(rectas, w) if p not in L)
    elif n >= 6:
        W = n-5
        c = [max(0, s-5) for s in w]
        K = W-max(c)
        F = sum(sum(i in L for L in rectas)-1 for i, v in enumerate(a) if v == 1)
        assert delta == W-sum(c)
        assert 2*H == W*(W+1)-sum(j*(j+1) for j in c)
        assert k == sum(s >= 5 for s in w)-1-delta
        assert F == 3*h[-1]-h[-2]
        if delta >= 0:
            assert 2*H >= W*K
        if max(c):
            assert K == n-max(w)
            if K <= 5:
                assert all(len(a)-len(L) <= 5 for L, s in zip(rectas, w) if s == max(w))
    return d


def fronteras():
    # Se comprueban márgenes de umbrales, sin suponer que cada par se realice.
    c = 10**12
    Z = 10**40
    S = 10**25
    pruebas = 0
    for K in (1, 5, 6, 10, 11, 12, 255, 256, 2199999999, 2200000000,
              50*c-1, 50*c, Z-1, Z, Z+1):
        for W in (K, S*K**4-1, S*K**4, S*K**4+1, 10**185-1, 10**185):
            pruebas += 1
            if K >= Z:
                assert K >= max(50*c, 2200000000, 256, 100000)
                # Si F <= H/100 y k <= cK, de 2H >= WK se obtiene
                # 2700F + 1700k <= 27H + 1700cK <= 99H.
                assert 3400*c <= 72*W
            elif W < S*K**4:
                assert W+5 < 10**185+5
            if W >= S*K**4:
                assert W > K and W >= 10**12*K**4
                if K % 2 == 0:
                    assert K >= 12 or K//2 <= 5
    print('Pares de frontera', pruebas)


def main():
    for m, largas, mayor in [(3, [], 6), (4, [], 6),
                             (5, [(0, 1, 2), (2, 3, 4)], 6),
                             (6, [(0, 1, 2, 3), (3, 4, 5)], 4)]:
        R, S = geometria(m, largas)
        cuenta = [0]*3
        for a in product(range(1, mayor+1), repeat=m):
            d = verificar(a, R, S)
            cuenta[min(2, max(0, d-2))] += 1
        print('Puntos', m, 'pesos hasta', mayor, 'caídas 0..2, 3, 4+', *cuenta)
    fronteras()


if __name__ == '__main__':
    main()
