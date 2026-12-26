"""Control independiente del teorema de alturas fijas. Python 3.10 o posterior."""

from collections import defaultdict
from itertools import combinations_with_replacement as multisets
from math import comb, factorial, isqrt


def size(c, d):
    return int(d == 0) if c == 0 else comb(c + d - 1, d)


def prime(k, c):
    for p in range(4 * k * c, 2 * k * c, -1):
        if all(p % i for i in range(2, isqrt(p) + 1)):
            return p
    raise AssertionError((k, c))


def label(mono, j, p):
    return tuple(sum(pow(x, l, p) for x in mono) % p for l in range(1, j + 1))


def test_children():
    # Un ápice que divide al hijo pero no al padre deja un sobrante sin i.
    cases = 0
    for k in range(1, 6):
        for c in range(3, 16):
            p = prime(k, c)
            for j in range(1, k + 1):
                letters = [label([i], j, p) for i in range(c)]
                for s in range(j + 1):
                    seen = set()
                    for tup in multisets(range(c), s):
                        color = label(tup, j, p)
                        assert color not in seen
                        seen.add(color)
                    common = None
                    for i, w in enumerate(letters):
                        # Diferencias permitidas entre colores de ápice y padre.
                        other = [x for x in range(c) if x != i]
                        allowed = {tuple((a - b) % p for a, b in zip(w, label(tup, j, p)))
                                   for tup in multisets(other, s)}
                        common = allowed if common is None else common & allowed
                        if not common:
                            break
                    assert not common, (c, k, j, s, common)
                    cases += 1
    print("Pruebas de inyectividad y de intersección vacía", cases)


def test_counts():
    for k in range(1, 65):
        m = k + 1
        cap = (4 * m) ** (4 * m)
        for j in range(k + 1):
            assert 2 * (4 * m) ** (2 * m) * factorial(j + 1) * 4 ** (j + 1) * (4 * k) ** j <= cap
    print("Constante suficiente comprobada hasta k", k)
    covered = 0
    for k in range(1, 9):
        m, b = k + 1, k + 2
        for c in range(2 * b, 65):
            z = c // m
            for r in range(1, 2 * c + 2):
                for j in range(min(k + 1, r)):
                    d, n = r - j, r + c
                    total = size(c, d)
                    if r >= 2 * j + 2:
                        a = comb(n, c - 1)
                        u = comb(c + j, c - 1)
                        y = comb(n, r - 2 * j - 1)
                        v = comb(r - j, r - 2 * j - 1)
                        num, den = (a, u) if r >= c else (y, v)
                        assert num * c ** (j + 1) <= (
                            den * total * factorial(j + 1) * 4 ** (j + 1))
                    if r <= 2 * k + 1:
                        num, den = size(z, d), total
                    else:
                        num, den = size(c, d - b), m * total
                        if d <= c:
                            num *= size(z, b)
                            den *= comb(d, b)
                    assert num * (4 * m) ** (2 * m) >= den
                    covered += 1
    print("Cotas de población y densidad comprobadas", covered)


def test_ideals():
    count = 0
    for k in range(1, 4):
        m, b = k + 1, k + 2
        for c in (2 * b, 2 * b + 1):
            p, z = prime(k, c), c // m
            ranks = [2 * k + 1, 2 * k + 2]
            if k <= 2:
                ranks.append(c + 1)
            for r in ranks:
                levels = [set(multisets(range(c), d)) for d in range(r + 1)]
                left = [row.copy() for row in levels]
                needed = list(map(len, levels))
                for j in range(k + 1):
                    classes = defaultdict(list)
                    d = r - j
                    for a in levels[d]:
                        h = [0] * (m + 1)
                        for x in a:
                            h[min(m, x // z)] += 1
                        if r <= 2 * k + 1:
                            if h[j] != d:
                                continue
                        elif any(h[j] - h[i] < b for i in range(m) if i != j):
                            continue
                        color = sum(a) % c if j == 0 else label(a, j, p)
                        classes[color].append(a)
                    amount = sum(map(len, classes.values()))
                    assert amount * (4 * m) ** (2 * m) >= size(c, d)
                    if j == 0:
                        omitted = min(range(c), key=lambda i: len(classes[i]))
                        apex = [a for i in classes if i != omitted for a in classes[i]]
                    else:
                        apex = classes[min(classes, key=lambda i: (-len(classes[i]), i))]
                    assert apex
                    for a in apex:
                        for s in range(j + 1):
                            needed[d + s] -= size(c, s)
                            for factor in levels[s]:
                                left[d + s].remove(tuple(sorted(a + factor)))
                assert needed == list(map(len, left))
                for d in range(r, 0, -1):
                    parents = {x[:i] + x[i + 1:] for x in left[d] for i in range(d)}
                    assert parents == left[d - 1]
                count += 1
    print("Ideales de orden construidos con todas las alturas", count)


def test_series():
    # Enumerar familias sin fijar una cota de altura.
    total = 0
    for n in range(4, 8):
        whole = (1 << n) - 1
        for c in range(3, n):
            r = n - c
            possible = [x for x in range(whole) if x.bit_count() >= c]
            bases = [x for x in range(whole) if x.bit_count() == r]

            def visit(seq, base, expected):
                faces = [0] * (r + 1)
                for x in range(whole + 1):
                    if any(x & y == x for y in base):
                        faces[x.bit_count()] += 1
                actual = [sum((-1) ** (d - i) * comb(r - i, d - i) * faces[i]
                              for i in range(d + 1)) for d in range(r + 1)]
                assert actual == expected
                count = 1
                for i, h in enumerate(seq):
                    rest = [u for u in seq[i + 1:] if (u & h).bit_count() < c - 1]
                    new_base = [x for x in base if (whole ^ x) & h != (whole ^ x)]
                    j = h.bit_count() - c
                    curve = expected.copy()
                    for s in range(j + 1):
                        curve[r - j + s] -= size(c, s)
                    count += visit(rest, new_base, curve)
                return count

            total += visit(possible, bases, [size(c, d) for d in range(r + 1)])
    print("Familias etiquetadas con verificación de la serie", total)


if __name__ == "__main__":
    test_counts()
    test_children()
    test_ideals()
    test_series()
