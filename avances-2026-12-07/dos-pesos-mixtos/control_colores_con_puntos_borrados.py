"""Comprobaciones auxiliares para colores en planos de orden primo."""
from itertools import product, combinations
from collections import Counter
from math import isqrt


def plano(q):
    v = [(1, i, j) for i, j in product(range(q), repeat=2)]
    v += [(0, 1, i) for i in range(q)] + [(0, 0, 1)]
    p = (1 << len(v))-1
    l = [sum(1 << i for i, y in enumerate(v)
             if sum(a*b for a, b in zip(x, y)) % q == 0) for x in v]
    assert all(r.bit_count() == q+1 for r in l)
    assert all((r & s).bit_count() == 1 for r, s in combinations(l, 2))
    return p, l


def especiales(q):
    n = q*q-q+4
    lista = [(a, i, j) for a in range((n+2)//3, (q-1)**2+1)
             for i in range(1, q) for j in range(i, q)
             if a+2*i*j >= n and (q-i)*(q-j)+q-1 >= a]
    print("Tabla de orden", q, lista)
    assert lista == ([(8, 3, 3)] if q == 5 else [])


def igualdad(q):
    n = q*q-q+3
    def decimas(a):
        return 20*((n-a+1)//2)-30*(q*q+a)+isqrt(3600*q*q*a)
    valores = range((n+2)//3, (q-1)**2+1)
    cota = min(map(decimas, valores))
    assert cota == (11, 6, 18, 3, 6, 26)[q-3]
    lista = [(a, b, n-a-b, i, j) for a in valores for b in range((n-a+1)//2, a+1)
             for i in range(1, q) for j in range(i, q)
             if n-a-b >= 2 and i*j >= b and (q-i)*(q-j) >= a-q+1]
    assert all((q-i)*(q-j) == a-q+1 for a, b, c, i, j in lista)
    print("Igualdad", q, "décimas", cota, "perfiles", lista)


def triangulos(q):
    p, l = plano(q)
    cuenta = 0
    for r, s, t in combinations(l, 3):
        if r & s & t:
            continue
        for d, u, v in ((r, s, t), (s, t, r), (t, r, s)):
            c = d & (u | v)
            b = (d ^ c) | (u & v)
            a = p ^ (r | s | t)
            assert (p ^ (a | b | c)).bit_count() == 2*q-2
            assert all(not (z & a and z & b and z & c) for z in l)
            assert min(x.bit_count() for x in (a, b, c)) >= 2
            assert all((x | y) & ~z for x, y in combinations((a, b, c), 2) for z in l)
            cuenta += 1
    print("Orden", q, "triángulos con lado elegido", cuenta)


def recorrer(q):
    p, l = plano(q)
    total = p.bit_count()
    abanico = [[z for z in l if z >> i & 1] for i in range(total)]
    cuenta = Counter()
    max_huecos = 2*q-2
    colores = [0]*3

    def buscar(i, faltan, usados):
        if total-i+1 < 3-usados:
            return
        if i == total+1:
            anotar(faltan)
            return
        k = i-1
        bit = 1 << k
        if faltan:
            buscar(i+1, faltan-1, usados)
        for h in range(min(usados+1, 3)):
            u, v = colores[(h+1) % 3], colores[(h+2) % 3]
            if any(z & u and z & v for z in abanico[k]):
                continue
            colores[h] |= bit
            buscar(i+1, faltan, max(h+1, usados))
            colores[h] ^= bit

    def anotar(faltan):
        unico = any(x.bit_count() == 1 for x in colores)
        recta = any(not ((x | y) & ~z)
                    for x, y in combinations(colores, 2) for z in l)
        if not unico and not recta:
            assert faltan == 0
        cuenta[max_huecos-faltan, int(unico), int(recta)] += 1

    buscar(1, max_huecos, 0)
    for d in range(max_huecos+1):
        print("Orden", q, "borrados", d, "por tipos",
              *[cuenta[d, a, b] for a, b in product(range(2), repeat=2)])


for q in range(3, 7):
    especiales(q)
for q in range(3, 9):
    igualdad(q)
for q in (3, 5):
    triangulos(q)
for q in (2, 3):
    recorrer(q)
