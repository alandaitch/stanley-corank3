"""Comprueba el presupuesto y los pisos mediante restricciones afines genuinas."""

from collections import Counter, defaultdict
from itertools import accumulate, combinations
from math import comb
from random import Random
from banda_rayos import residual_rows


def espacio(groups, field, rng):
    xx = rng.sample(range(field), len(groups))
    points = [(x, y) for x, size in zip(xx, groups) for y in rng.sample(range(field), size)]
    lines = defaultdict(set)
    for (x, y), (u, v) in combinations(points, 2):
        if x == u:
            continue
        slope = (v-y) * pow((u-x) % field, -1, field) % field
        key = slope, (y-slope*x) % field
        lines[key].update(((x, y), (u, v)))
    assert sum(comb(len(line), 2) for line in lines.values()) + sum(comb(g, 2) for g in groups) == comb(len(points), 2)
    return xx[-1], list(lines.values())


def verificar(groups, maximum_x, lines, stats):
    ray = groups[-1]
    total = sum(groups)
    excess = total-ray
    second = groups[-2]
    height = max(map(len, lines))
    index = height-2
    internal = sum(comb(g, 2) for g in groups[:-1])
    touched = [len(line) for line in lines if any(x == maximum_x for x, _ in line)]
    untouched = [len(line) for line in lines if all(x != maximum_x for x, _ in line)]
    assert len(lines) == ray*excess-comb(excess, 2)+internal+sum(comb(size-2, 2) for size in touched)+sum(comb(size, 2)+1 for size in untouched)
    stats['espacios'] += 1
    if 2*ray*excess < excess**2+2*second*(excess-second)-2:
        return
    stats['presupuestos'] += 1
    stats['menos_de_la_mitad'] += 2*ray < total
    stats['por_debajo_de_tres_septimos'] += 7*ray < 3*total
    if height == 2:
        return
    balance = len(lines)+internal-excess*(second-1)
    assert balance >= excess//2+comb(index, 2)+index-1
    matrices = residual_rows(ray-second+1, excess, list(map(len, lines)))
    assert len(matrices) == excess
    cuts_rays = list(accumulate(groups))[:-1]
    previous = None
    target, observed = Counter(), Counter()
    all_sizes = list(map(len, lines))+[g for g in groups if g>=2]
    target[0] = 1
    for size in all_sizes:
        target[total-size] -= 1
    target[total-1] += sum(all_sizes)-total
    target[total] -= sum(target.values())
    idx = 0
    for g in groups[:-1]:
        for first in reversed(range(g)):
            row = ([first] if first else [])+[1]*(second-1-first)+matrices[idx]
            width = total-idx-1
            assert sum(row) == width
            corners = list(accumulate(row))[:-1]
            assert corners
            if previous is not None:
                assert all(c in previous or c+1 in previous for c in corners)
            assert any(idx+1 <= s <= idx+1+row[0] for s in cuts_rays)
            previous = set(corners)
            polynomial = Counter({0: 1})
            for part in row:
                polynomial[width-part] -= 1
            polynomial[width] += len(corners)
            for degree, value in polynomial.items():
                observed[degree+idx] += value
                observed[degree+idx+1] -= value
            idx += 1
    assert target == observed
    stats['pisos'] += idx


def main():
    rng = Random(20261128)
    stats = Counter()
    for field in (11, 13, 17, 19, 23, 29):
        for _ in range(90):
            ray = rng.randint(6, field)
            excess = rng.randint(4, 2*ray)
            groups = []
            while excess:
                g = rng.randint(1, min(excess, ray))
                groups.append(g)
                excess -= g
            if len(groups) == 1:
                groups = [groups[0]//2, groups[0]-groups[0]//2]
            groups.sort()
            groups.append(ray)
            maximum_x, lines = espacio(groups, field, rng)
            verificar(groups, maximum_x, lines, stats)
    print(dict(stats))


if __name__ == '__main__':
    main()
