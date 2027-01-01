"""Revisión independiente por bases y cierre bajo subconjuntos. Python 3.10 o posterior."""

from functools import cache
from itertools import combinations, product
from math import comb


def spaces(s):
    points = range(s)
    extra = [frozenset(line) for k in range(3, s) for line in combinations(points, k)]

    def extend(lines, remaining, start):
        yield lines + tuple(remaining)
        for i in range(start, len(extra)):
            edges = {frozenset(p) for p in combinations(extra[i], 2)}
            if edges <= remaining:
                yield from extend(lines + (extra[i],), remaining - edges, i + 1)

    yield from extend((), {frozenset(p) for p in combinations(points, 2)}, 0)


@cache
def tables(n):
    containing = [0] * n
    levels = [0] * (n + 1)
    for subset in range(1 << n):
        levels[subset.bit_count()] |= 1 << subset
        for i in range(n):
            if subset >> i & 1:
                containing[i] |= 1 << subset
    return containing, levels


@cache
def base_masks(weights):
    labels = [i for i, w in enumerate(weights) for _ in range(w)]
    n = len(labels)
    result = {}
    for a, b, c in combinations(range(n), 3):
        triple = frozenset((labels[a], labels[b], labels[c]))
        if len(triple) == 3:
            complement = ((1 << n) - 1) ^ (1 << a) ^ (1 << b) ^ (1 << c)
            result[triple] = result.get(triple, 0) | (1 << complement)
    return result


def make_ideal(h):
    r = len(h) - 1
    g = [1] + [max(0, b - a) for a, b in zip(h, h[1:])]
    board = {(i, d - i) for d, width in enumerate(g) for i in range(width)}
    # Emparejar por caminos aumentantes desde las celdas de grado par.
    mate = {}

    def extend(pt, seen):
        x, y = pt
        for q in ((x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)):
            if q not in board or q in seen:
                continue
            seen.add(q)
            if q not in mate or extend(mate[q], seen):
                mate[q] = pt
                return True
        return False

    for pt in sorted(board):
        if sum(pt) % 2 == 0:
            extend(pt, set())
    need = len(board) - h[-1]
    assert 0 <= need <= len(mate)
    removed = {min(q, p, key=sum) for q, p in list(mate.items())[:need]}
    level = {(x, y, r - x - y) for x, y in board - removed}
    for d in range(r, -1, -1):
        assert len(level) == h[d]
        level = {u[:i] + (e - 1,) + u[i + 1:] for u in level
                 for i, e in enumerate(u) if e > 0}


def check_heavy(lines, weights, h, val):
    if max(weights) < 3:
        return 0, 0
    p = weights.index(max(weights))
    other = [line for line in lines if p not in line]
    ok = all(sum(weights[i] for i in line) <= 3 for line in other)
    assert ok == (h[-2] >= h[-3])
    if not ok:
        return 0, 0
    assert all(i == p or a <= 2 for i, a in enumerate(weights))
    pure = [line for line in other if all(weights[i] == 1 for i in line)]
    assert len(pure) == 2 * h[-1] - h[-2] >= val
    groups = [sum(weights[i] == 1 for i in line) for line in lines if p in line]
    odd = sum(a % 2 for a in groups)
    assert odd // 2 <= len(pure)
    assert 2 * val == len(pure) + (1 if weights[p] % 2 else -1) * (odd // 2)
    make_ideal(h)
    return 1, int(h[-1] < h[-2])


def check(lines, weights):
    n = sum(weights)
    r = n - 3
    containing, levels = tables(n)
    vertices = 0
    for triple, base in base_masks(weights).items():
        if not any(triple <= line for line in lines):
            vertices |= base
    assert vertices
    for i, mask in enumerate(containing):
        vertices |= (vertices & mask) >> (1 << i)
    f = [(vertices & levels[i]).bit_count() for i in range(r + 1)]
    h = [sum((-1) ** (j - i) * comb(r - i, j - i) * f[i] for i in range(j + 1))
         for j in range(r + 1)]

    lhs = [0] * (n + 1)
    for d, value in enumerate(h):
        for shift, factor in enumerate((1, -3, 3, -1)):
            lhs[d + shift] += value * factor
    rhs = [0] * (n + 1)
    rhs[0] = 1
    rhs[n] = len(lines) - 1
    for line in lines:
        rhs[n - sum(weights[i] for i in line)] -= 1
    for i, a in enumerate(weights):
        correction = sum(i in line for line in lines) - 1
        rhs[n - a] += correction
        rhs[n] -= correction
    assert lhs == rhs
    odd = {i for i, a in enumerate(weights) if a % 2}
    val = sum((-1) ** (r - d) * v for d, v in enumerate(h))
    assert val >= 0
    assert 2 * val == sum(len(line & odd) // 2 for line in lines) - len(odd) // 2
    heavy = check_heavy(lines, weights, h, val)
    if h[-2] <= h[-1] or any(a > b for a, b in zip(h[:-2], h[1:-1])):
        return 0, 0, *heavy
    g = [1] + [max(0, b - a) for a, b in zip(h, h[1:])]
    j = 2 * h[-1] - h[-2]
    imbalance = sum((-1) ** d * a for d, a in enumerate(g))
    assert imbalance == (-1) ** r * (2 * val - j)
    assert (abs(imbalance) <= j) == (j >= val)
    return 1, int(j >= val), *heavy


def main():
    for s in range(3, 7):
        examples = list(spaces(s))
        vectors = [w for w in product(range(1, 5 if s <= 5 else 3), repeat=s)
                   if 4 <= sum(w) <= 12]
        cases = drop = yes = large = final = 0
        if s == 6:
            vectors.extend(w for w in product(range(1, 5), repeat=s)
                           if sum(a >= 3 for a in w) == 1 and sum(w) <= 12)
        for lines in examples:
            for w in vectors:
                a, b, c, d = check(lines, w)
                large += c
                final += d
                cases += 1
                drop += a
                yes += b
        print("Puntos", s, "geometrías", len(examples), "casos", cases,
              "caída final única", drop, "con J >= A", yes, "corolario", large, "con caída", final)


if __name__ == "__main__":
    main()
