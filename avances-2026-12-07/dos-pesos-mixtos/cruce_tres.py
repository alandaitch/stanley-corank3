"""Cruce de tres columnas. Distancias en piezas con márgenes ordinarios."""
from collections import Counter
from math import lcm


def rect(x, y, e=0):
    return Counter(e+i+j for i in range(x) for j in range(y))


def count(c, t, marks, pieces, expected):
    """Reste las coordenadas de la suma mínima de destino en cada celda."""
    by_x = {}
    for x, y in marks:
        by_x.setdefault(x, []).append(y)
    got = Counter()
    costs = {}
    lower = min(y for _, _, y, _ in pieces)
    upper = max(y for _, _, _, y in pieces)
    for x0, x1, lo, hi in reversed(pieces):
        for x in range(x1, x0-1, -1):
            rows = set(by_x.get(x, ()))
            best = 10**8
            for y in range(upper, lower, -1):
                if y in rows:
                    best = x+y
                best = min(best, costs.get(y, 10**8))
                costs[y] = best
                if lo < y <= hi:
                    got[best-x-y] += 1
    assert got == expected, (got-expected, expected-got)
    assert min(got) == 0 and max(got) <= c+t-2
    assert all(got[i] == (i+1)*len(marks) for i in range(c))
    return sum(got.values())


def crossing(c, b, t, r):
    p, m = c+1, (t-1)//c
    marks = [(r, c), (c, c+r+1), (p, 2*c+r+1), (p+t, 2*c)]
    marks.extend((p+c+i*c, c-i*c) for i in range(m))
    cols = [(1-b, 0, r, c), (1, p, 0, 2*c+r+1), (p+1, p+t, c-m*c, 2*c)]
    expected = rect(b, c)+rect(p, c)+rect(p, c)
    expected.update(rect(p, r))
    expected.subtract(rect(b, r))
    expected.update(rect(c, 1, c))
    expected[c+r] += 1
    for _ in range(m+1):
        expected.update(rect(t, c))
    pieces = []
    for x, X, y, Y in cols:
        while y >= -m*c-2*c:
            marks.append((X, y))
            y -= c
            expected.update(rect(X-x+1, c))
        while Y < 5*c:
            Y += c
            marks.append((X, Y))
            expected.update(rect(X-x+1, c))
        pieces.append((x, X, y, Y))
    return count(c, t, marks, pieces, expected)


def replacement(c, b):
    H = lcm(b, 2*c-1)
    S = c+b+1
    marks = [(c, y) for y in range(b, H+1, b)]
    expected = Counter()
    for _ in range(H//b):
        expected.update(rect(c, b))
    for y in range(0, H, 2*c-1):
        marks.extend([(S-1, y+c), (S, y+2*c-1)])
        expected.update(rect(c, b))
        expected.update(rect(c, b))
        expected.update(rect(1, c-1, b))
        expected.subtract(rect(1, b-c, 2*c-1))
    return count(c, b, marks, [(1, S, 0, H)], expected)


def main():
    moves = cells = blocks = other = 0
    for c in range(2, 14):
        for b in range(2*c+1, 3*c+2):
            other += replacement(c, b)
            blocks += 1
            for t in sorted({b, b+1, b+c-1, 4*c}):
                for r in range(c):
                    cells += crossing(c, b, t, r)
                    moves += 1
    print('2 <= c <= 13, 2c+1 <= b <= 3c+1')
    print('Cruces', moves, 'celdas', cells)
    print('Reemplazos', blocks, 'celdas', other)


if __name__ == '__main__':
    main()
