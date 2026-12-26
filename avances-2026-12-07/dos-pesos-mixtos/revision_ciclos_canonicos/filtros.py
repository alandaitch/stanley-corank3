"""Control de ciclos con todas las elecciones de flechas en masa baja."""
from itertools import product, combinations
from collections import Counter
from math import comb


def domina(v, u):
    return all(x >= y for x, y in zip(v, u))


def grafos(sitios):
    opciones = []
    for i, v in enumerate(sitios):
        for j in range(3):
            w = tuple(0 if k == j else v[k] for k in range(3))
            opciones.append([(i, -1, w)] +
                            [(min(i, m), max(i, m), tuple(map(min, v, p)))
                             for m, p in enumerate(sitios) if m != i and domina(p, w)])
    for a in product(*opciones):
        yield tuple(sorted(set(a)))


def rango(b):
    pivotes = {}
    for x in b:
        while x:
            i = x.bit_length()
            if i in pivotes:
                x ^= pivotes[i]
            else:
                pivotes[i] = x
                break
    return len(pivotes)


def ciclos(g, u):
    pivotes = {}
    z = []
    for j, (s, t, b) in enumerate(g):
        if not domina(b, u):
            continue
        x = (1 << (s + 1)) | (1 << (t + 1))
        c = 1 << j
        while x:
            i = x.bit_length()
            if i not in pivotes:
                pivotes[i] = (x, c)
                break
            y, d = pivotes[i]
            x ^= y
            c ^= d
        else:
            z.append(c)
    return z


def directo(s, n):
    ideal = set()
    for v in s:
        ideal.update(product(*(range(x) for x in v)))
    pol = Counter()
    for u in ideal:
        for j in range(4):
            pol[n - 3 - sum(u) + j] += (-1)**j * comb(3, j)
    return pol


def prueba(s, g, n, esperado, umbrales):
    bases = {u: ciclos(g, u) for u in umbrales}
    for u, z in bases.items():
        v = sum(domina(p, u) for p in s)
        e = sum(domina(b, u) for _, _, b in g)
        if v - e + len(z) != int(v > 0 and min(u) > 0):
            return False
    cuenta = Counter({0: len(s), n: -1})
    for _, _, b in g:
        cuenta[n - sum(b)] -= 1
    for u, z in bases.items():
        b = []
        alt = 0
        for h in product((0, 1), repeat=3):
            w = tuple(map(sum, zip(u, h)))
            alt += (-1)**sum(h) * len(bases.get(w, []))
            if sum(h) == 1:
                b += bases.get(w, [])
        c = len(z) - rango(b)
        assert c == alt + int(not any(u))
        cuenta[n - sum(u)] += c
    assert cuenta == esperado
    return True


def recorrer(n, k):
    sitios = [(i, j, n-i-j) for i in range(1, n) for j in range(1, n-i)]
    umbrales = [(i, j, h) for i in range(n) for j in range(n-i) for h in range(n-i-j)]
    a = b = d = 0
    for s in combinations(sitios, k):
        esperado = directo(s, n)
        for g in set(grafos(s)):
            a += 1
            if prueba(s, g, n, esperado, umbrales):
                b += 1
                d += any(t >= 0 and all(i != j for i, j in zip(s[r], s[t]))
                         for r, t, _ in g)
    print(n, k, a, b, d)


if __name__ == '__main__':
    for n in range(3, 8):
        for k in range(1, min(3, comb(n-1, 2)) + 1):
            recorrer(n, k)
