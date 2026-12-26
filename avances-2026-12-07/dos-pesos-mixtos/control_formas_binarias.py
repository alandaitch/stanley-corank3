"""Controle los restos, la pureza ordinaria y ejemplos con valuación en 2."""

from itertools import combinations
from math import gcd


# Use enteros binarios para polinomios sobre el cuerpo de dos elementos.
def resto(f, g):
    while f.bit_length() >= g.bit_length():
        f ^= g << (f.bit_length() - g.bit_length())
    return f


def coprimos(f, g):
    while g:
        f, g = g, resto(f, g)
    return f == 1


def por(f, g):
    h = 0
    while g:
        if g & 1:
            h ^= f
        f <<= 1
        g >>= 1
    return h


def listas(grados, fs=(), z=False):
    if len(fs) == len(grados):
        yield fs
        return
    a = grados[len(fs)]
    for f in range(1 << a if z else 1, 2 << a):
        if all(coprimos(h, f) for h in fs):
            yield from listas(grados, fs + (f,), z or f.bit_length() <= a)


def criterio(grados, fs):
    for i, (g, f) in enumerate(zip(grados, fs)):
        if f.bit_length() <= g:
            if i and f != 1:
                return False
        elif any(resto(h, f) != 1 for h in fs[:i]):
            return False
    return True


def ordinario(grados, fs):
    top = sum(grados) - 2
    generadores = []
    for i, g in enumerate(grados):
        h = 1
        for j, f in enumerate(fs):
            if i != j:
                h = por(h, f)
        generadores.append((top + 2 - g, h))
    anterior = 0
    for d in range(top + 1):
        base = {}
        for a, h in generadores:
            for e in range(d - a + 1):
                v = h << e
                while v.bit_length() in base:
                    v ^= base[v.bit_length()]
                assert v
                base[v.bit_length()] = v
        libres = (2 << d) - 1
        for i in base:
            libres ^= 1 << (i - 1)
        if anterior & ~(libres | (libres >> 1)):
            return False
        anterior = libres
    assert anterior.bit_count() == len(grados) - 1
    return True


# Trabaje sobre los racionales con eliminación entera por filas.
def producto(f, g):
    h = {}
    for i, a in f.items():
        for j, b in g.items():
            h[i+j] = h.get(i+j, 0) + a*b
    return {i: a for i, a in h.items() if a}


def prioridad(i, a, peso):
    valor = (a & -a).bit_length() - 1
    return 7 * valor + peso * i, -i


def valuado(grados, fs, peso):
    G = sum(grados)
    generadores = []
    for i, a in enumerate(grados):
        q = {0: 1}
        for j, f in enumerate(fs):
            if i != j:
                q = producto(q, f)
        generadores.append((G - a, q))
    previos = set()
    bajos = 0
    for d in range(G - 1):
        base = {}
        for a, q in generadores:
            for e in range(d - a + 1):
                v = {j + e: b for j, b in q.items()}
                while v:
                    i = min(v, key=lambda j: prioridad(j, v[j], peso))
                    if i not in base:
                        base[i] = v
                        break
                    u = base[i]
                    h = {j: u[i]*v.get(j, 0)-v[i]*u.get(j, 0) for j in u.keys() | v.keys()}
                    factor = gcd(*h.values())
                    v = {j: b // factor for j, b in h.items() if b}
                assert v
        libres = set(range(d+1)) - base.keys()
        bajos += sum(i not in libres and i+1 not in libres for i in previos)
        previos = libres
    assert len(previos) == len(grados)-1
    return bajos


def principal():
    assert __debug__
    for g in ((4, 3, 2, 1), (5, 4, 3, 2), (6, 5, 3, 2)):
        total = puros = 0
        for fs in listas(g):
            total += 1
            puro = ordinario(g, fs)
            assert puro == criterio(g, fs)
            puros += puro
        print("Cuerpo de dos elementos", g, "listas", total, "puras", puros)

    total = 0
    for d, c, b, a in combinations(range(1, 10), 4):
        fs = [{a: 1, 0: 2}, {b: 1}, {0: 1, c: 2}, {0: 1}]
        assert valuado((a, b, c, d), fs, 0) == 0
        total += 1
    print("Cuatro formas valuadas, ejemplos puros", total)

    for g in ((12, 11, 10, 9, 8), (14, 13, 12, 11, 10)):
        fs = [{a: 1, 0: 2**(i+1)} for i, a in enumerate(g)]
        bajos = [valuado(g, fs, w) for w in range(-4, 5)]
        assert min(bajos) > 0
        print("Cinco formas valuadas", g, "maximales inferiores", bajos)


if __name__ == "__main__":
    principal()
