"""Parte finita del teorema y controles adicionales independientes de esa parte."""
from collections import Counter
from itertools import product
from math import comb
from random import Random


def impar(s):
    return sum(s[::2])-sum(s[1::2])


def pedidos(n):
    N = comb(n, 2)
    for C in range(N+1):
        D = N-C
        # El número de unos de color cero es menor cuando hay más ternas.
        p0 = D-2*(D//3)
        for q in range(C//3+1):
            p = C-2*q
            if n == 4:
                # Dos ternas en cuatro puntos repetirían un par.
                if q >= 2:
                    continue
                p0 = D-2*min(1-q, D//3)
            m = max(2, (2*p+q+n-1)//n)
            yield C, p, q, p0, m


def finito(n):
    pendientes = {}
    total = 0
    for C, p, q, p0, m in pedidos(n):
        pendientes.setdefault(C, []).append((p, q, p0, m))
        total += 1
    for codigo in range(1 << (n-1)):
        s = [j for j in range(n-1, 0, -1) if codigo & (1 << (j-1))]
        C = sum(s)
        if C not in pendientes:
            continue
        t = [j for j in range(n-1, 0, -1) if j not in s]
        a, b = impar(s), impar(t)
        faltan = []
        for p, q, p0, m in pendientes[C]:
            if (len(s) > 2*m or sum(s[m:]) > q or a > p or b > p0):
                faltan.append((p, q, p0, m))
        if faltan:
            pendientes[C] = faltan
        else:
            del pendientes[C]
        if not pendientes:
            return total
    raise AssertionError((n, pendientes))


def pareja(e):
    if e <= 2:
        return [e] if e else []
    a = (e+2)//2
    return [a, e-a]


def construir(n, C, p, q, p0, m):
    tot = list(range(n-1, 0, -1))
    D = sum(tot)-C
    if p < n-1:
        s = pareja(C) if C <= 2*n-3 else [n-1, n-2]+pareja(C-2*n+3)
        caso = 2
    elif p0 < n-1:
        if D <= n:
            t = pareja(D)
        else:
            l = 4 if D <= 2*n else 6
            inicio, r = divmod(D-comb(l, 2), l)
            t = [inicio+l-1-i+(i < r) for i in range(l)]
        s = [j for j in tot if j not in t]
        caso = 3
    else:
        s = []
        resta = C
        for j in tot:
            if resta:
                e = min(j, resta)
                s.append(e)
                resta -= e
        caso = 1
    t = [j for j in tot if j not in s]
    assert s == sorted(set(s), reverse=True) and sum(s) == C and sum(t) == D
    assert len(s) <= 2*m and sum(s[m:]) <= q
    assert impar(s) <= p and impar(t) <= p0
    return caso


def valido(P):
    return (all(v[0] == 0 and all(b-a in (0, 1) for a, b in zip(v, v[1:]))
                for v in P)
            and all(0 <= b-a <= 2 for v, w in zip(P, P[1:]) for a, b in zip(v, w)))


def camino(A, B, m):
    d = [b-a for a, b in zip(A, B)]
    P = [[a+j*h//m for a, h in zip(A, d)] for j in range(m+1)]
    U = [[min(a+2*j, b) for a, b in zip(A, B)] for j in range(m+1)]
    posibles = set()
    while True:
        assert valido(P)
        posibles.add(sum(b-a == 2 for v, w in zip(P, P[1:]) for a, b in zip(v, w)))
        if P == U:
            break
        for j, r in product(range(1, m), range(1, len(A))):
            if P[j][r] == U[j][r]:
                continue
            P[j][r] += 1
            if valido(P):
                break
            P[j][r] -= 1
        else:
            raise AssertionError
    assert posibles == set(range(sum(max(0, h-m) for h in d), 1+sum(h//2 for h in d)))
    return len(posibles)


def main():
    total = 0
    for n in range(3, 21):
        k = finito(n)
        total += k
        print(n, k)
    print("total finito", total)
    rng = Random(20261226)
    casos = Counter()
    for n in (21, 22, 27, 36, 55, 80, 127, 240):
        for _ in range(2500):
            N = comb(n, 2)
            C = rng.choice([rng.randrange(3*n-5), N-rng.randrange(3*n-5),
                            rng.randrange(N+1)])
            D = N-C
            q = rng.randrange(C//3+1)
            p = C-2*q
            p0 = D-2*rng.randrange(D//3+1)
            m = max(2, (2*p+q+n-1)//n)
            casos[construir(n, C, p, q, p0, m)] += 1
    print("control grande", sorted(casos.items()))
    secuencias = 0
    for n in range(2, 12):
        for _ in range(50):
            x, y = [0], [0]
            for i in range(1, n):
                x.append(x[-1]+rng.randrange(2))
                y.append(y[-1]+rng.randrange(2))
            a = list(map(min, x, y))
            b = list(map(max, x, y))
            m = max(rng.randrange(1, 6), (max(j-i for i, j in zip(a, b))+1)//2)
            secuencias += camino(a, b, m)
    print("500 caminos, cantidades de doses", secuencias)


if __name__ == '__main__':
    main()
