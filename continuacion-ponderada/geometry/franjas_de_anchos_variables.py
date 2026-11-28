"""Mosaico binario sobre una escalera con anchos arbitrarios. Calcula sus distancias."""
from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random


def triangle(n):
    return n * (n + 1) // 2


def folded_area(line_width, width):
    residue = line_width % width
    end = min(residue, width - residue - 1)
    base = triangle(end)
    carry = (triangle(line_width) - base) % width
    assert carry in (0, width // 2)
    return base + carry


def tiles(groups, lines):
    exponents = Counter(len(flat) - 1 for flat in lines)
    top = 1 << (max(exponents) - 1).bit_length()
    native = defaultdict(list)
    assigned = []
    heights = 0
    for i, size in enumerate(groups):
        pieces = [top] * (size // top)
        pieces += [1 << j for j in reversed(range(top.bit_length() - 1))
                   if (size >> j) & 1]
        if heights:
            for w in pieces:
                native[w].append((len(assigned), heights))
                assigned.append((w, heights))
        heights += size

    verdict = True
    active = []
    for exponent in range(1, top.bit_length()):
        r = 1 << exponent
        geometry = sum(sum(groups[:j]) * (g % r) for j, g in enumerate(groups))
        supply = sum(number * folded_area(a, r) for a, number in exponents.items())
        active.append((r, geometry, supply))
        verdict &= geometry <= supply
    freq = [0] + [sum(cnt for a, cnt in exponents.items() if a >= j)
                  for j in range(1, top + 1)]
    answers = {}

    def make(r, data, extra_height=0):
        heights = [extra_height] * 2 + [h for _, h in native[r]]
        available = sum(heights)
        prefix = [(r,)] * data[r]
        half = r // 2
        small = data[:half + 1]
        for i in range(1, half):
            multiplicity = data[r - i]
            small[i] -= multiplicity
            assert small[i] >= 0
            prefix.extend([(i, r)] * multiplicity)
        unused = available - len(prefix)
        if unused < 0:
            return None
        if half:
            result = make(half, small, unused)
            if result is None:
                return None
            first, second = result
            prefix.extend(x + tuple(half + c for c in y)
                          for x, y in zip(first, second))
        else:
            assert unused == 0
        assert len(prefix) == available
        offset = 2 * extra_height
        for idx, height in native[r]:
            answers[idx] = prefix[offset:offset + height]
            offset += height
        return prefix[:extra_height], prefix[extra_height:2 * extra_height]

    completed = make(top, freq) is not None
    assert completed == verdict
    if not completed:
        return None, active
    # Recupera las distancias directamente, cruzando también cada costura.
    actual = Counter()
    east = []
    for idx, (width, h) in enumerate(assigned):
        rows = answers[idx]
        assert all(c in lower or c + 1 in lower for upper, lower in zip(rows, rows[1:])
                   for c in upper)
        for x in reversed(range(width)):
            north = 10 ** 9
            values = []
            for k, cuts in enumerate(rows):
                y = h - k - 1
                previous = east[y] if y < len(east) else 10 ** 9
                dist = 0 if x + 1 in cuts else min(north, previous) + 1
                assert dist == min(c - 1 - x for c in cuts if c > x)
                values.append(dist)
                actual[dist] += 1
                north = dist
            east = values[::-1]
    expected = Counter()
    for a, n in exponents.items():
        expected.update({j: n * (a - j) for j in range(a)})
    assert actual == expected
    return sum(actual.values()), active


def actual_space(groups, long):
    rays = [[(i, j) for j in range(g)] for i, g in enumerate(groups)]
    todo = {frozenset(pair) for A, B in combinations(rays, 2) for pair in product(A, B)}
    flats = []
    for line in long:
        pairs = {frozenset(pair) for pair in combinations(line, 2)}
        assert pairs <= todo and len(line) == len({i for i, j in line})
        todo -= pairs
        flats.append(tuple(line))
    return flats + list(todo)


def examples():
    rng = Random(390061)
    stats = Counter()
    for trial in range(140):
        d = rng.choice([4, 8, 16])
        n = rng.randrange(6, 19)
        if trial % 2:
            groups = [rng.randint(1, d), rng.randint(1, d)] + [d] * (n - 2)
        else:
            groups = [rng.randrange(1, 2*d) for _ in range(n)]
        active = set()
        block = []
        for rep in range(rng.randint(14, 160)):
            q = rng.randint(3, min(n, d + 1))
            I = rng.sample(range(n), q)
            if trial % 2 and 0 in I and 1 in I and triangle(q-1) % 2 == 0:
                continue
            line = [(i, rng.randrange(groups[i])) for i in I]
            used = {frozenset(pair) for pair in combinations(line, 2)}
            if used.isdisjoint(active):
                active.update(used)
                block.append(line)
        rows = actual_space(groups, block)
        count, levels = tiles(groups, rows)
        if trial % 2:
            assert count is not None
        stats['espacios'] += 1
        if count is not None:
            stats['mosaicos'] += 1
            stats['casillas'] += count
            stats['con franjas menores efectivas'] += any(a > 0 for r, a, b in levels)
            stats['criterio de dos rayos'] += trial % 2
        else:
            stats['sin mosaico por división binaria'] += 1
    for q in (2, 3, 5, 7, 11):
        # TD(q+1,q), en el plano proyectivo con centro en el infinito.
        rays = [q] * (q + 1)
        lines = [[(i, (j + i * k) % q) for i in range(q)] + [(q,k)]
                 for j in range(q) for k in range(q)]
        lines = actual_space(rays, lines)
        count, levels = tiles(rays, lines)
        print('PG(2,%d)' % q, 'mosaico', count is not None, 'áreas', levels)
        if q == 3:
            assert count is None and levels[0] == (2, 18, 0)
    print(dict(stats))


if __name__ == '__main__':
    examples()
