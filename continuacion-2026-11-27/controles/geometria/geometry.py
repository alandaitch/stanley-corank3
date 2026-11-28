"""Verifica las cotas a partir de incidencias. Sólo usa la biblioteca estándar."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random


def complete(blocks, pts):
    pairs = set(combinations(sorted(pts), 2))
    lines = []
    for block in blocks:
        block = frozenset(block)
        if len(block) < 2:
            continue
        covered = set(combinations(sorted(block), 2))
        assert covered <= pairs
        pairs -= covered
        lines.append(block)
    lines.extend(map(frozenset, sorted(pairs)))
    return lines


def arrangements(s, size, extra=0):
    """s rectas con cruces distintos. Las restantes serán de dos puntos."""
    blocks = [set() for _ in range(s)]
    idx = 0
    for a, b in combinations(range(s), 2):
        blocks[a].add(idx)
        blocks[b].add(idx)
        idx += 1
    for i, block in enumerate(blocks):
        target = size + (extra if i == 0 else 0)
        while len(block) < target:
            block.add(idx)
            idx += 1
    return range(idx), blocks


def affine(q):
    pts = range(q*q)
    blocks = [{x*q + (a*x+b) % q for x in range(q)} for a in range(q) for b in range(q)]
    blocks += [{x*q+y for y in range(q)} for x in range(q)]
    return pts, blocks


def check(pts, blocks, stats):
    lines = complete(blocks, pts)
    K = max(map(len, lines))
    L0 = max(lines, key=len)
    others = [x for x in lines if x != L0]
    J = max(map(len, others))-2
    k = len(pts)-K
    b = len(others)
    a = len(L0 & max(others, key=len))
    sharp = (K-a)*(J+2-a)+1
    assert b >= sharp >= (K-1)*(J+1)+1
    stats['spaces'] += 1
    stats['sharp_b'] += b == sharp
    for j in range(J):
        rich = [line for line in others if len(line) >= j+3]
        s = len(rich)
        R = sum(len(line)-j-2 for line in rich)
        assert R-k <= comb(s,2)-(j+1)*s
        stats['levels'] += 1
        if R > k:
            stats['R_gt_k'] += 1
            stats['sharp_union_gap'] += R-k == comb(s,2)-(j+1)*s


def main():
    stats = Counter()
    for s in range(2,13):
        for size in range(max(3,s-1), max(3,s-1)+6):
            for extra in (0, 2):
                pts, blocks = arrangements(s,size,extra)
                check(pts,blocks,stats)
    rng = Random(228)
    for q in (3,5,7,11):
        pts, plane = affine(q)
        for _ in range(30):
            subset = set(rng.sample(list(pts), rng.randint(2*q, q*q)))
            check(subset,[b & subset for b in plane],stats)
    print(dict(sorted(stats.items())))


if __name__ == '__main__':
    main()
