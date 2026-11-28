"""Inserta varios pesos colineales y verifica cada vector mediante las rectas originales."""
from collections import Counter
from itertools import accumulate, combinations
from random import Random

from tablero_rayos import allocate
from tres_rectas_libres import verifica_vector


def core_boxes(n, lines):
    lengths = sorted((len(L) for L in lines), reverse=True)
    K, *others = lengths
    k = n - K
    targets = [sum(max(0, m - i - 1) for m in others)
               for i in range(1, max(others) - 1)]
    board = [k] * K + list(range(k - 1, 0, -1))
    status, _, _, chains = allocate(board, targets)
    assert status == 'ok'
    parts = [(i, len(c) + 1) for i, c in enumerate(chains)]
    parts += [(None, 1)] * (n - 1 - sum(m for _, m in parts))
    boxes = []
    for s in range(1, k + 1):
        cuts = list(accumulate(m for _, m in parts))[:-1]
        boxes.extend((n-s-c, c, s) for c in cuts)
        if s == k:
            break
        drops = [j for j, (i, m) in enumerate(parts) if i is not None and s in chains[i]]
        if drops:
            for j in reversed(drops):
                i, m = parts[j]
                parts[j] = (i, m - 1)
                if j != drops[-1]:
                    parts.insert(j+1, (None, 1))
        else:
            parts.pop(next(j for j, (_, m) in enumerate(parts) if m == 1))
    assert max(x for x, _, _ in boxes) <= n - max(others)
    assert max(z for _, _, z in boxes) <= n - K
    return boxes


def sample(rng):
    m = rng.randrange(7, 15)
    anchor_count = rng.randrange(0, 5)
    fresh = rng.randrange(2, 7)
    n = m + anchor_count
    outside = list(range(m))
    L = tuple(range(m, n + fresh))
    blocks = [L]
    available = set(combinations(outside, 2))
    old_longs = []
    for _ in range(m):
        G = tuple(sorted(rng.sample(outside, rng.randint(3, min(7, m-1)))))
        edges = set(combinations(G, 2))
        if edges <= available:
            old_longs.append(G)
            available -= edges
    # Los puntos de L se agregan a rectas completas del exterior.
    for v in L:
        vacant = set(outside)
        if old_longs and rng.randrange(5):
            G = old_longs.pop(rng.randrange(len(old_longs)))
            blocks.append((*G, v))
            vacant -= set(G)
        for u, w in sorted(available, key=lambda _: rng.random()):
            if u in vacant and w in vacant and rng.randrange(4) == 0:
                blocks.append((u, w, v))
                available.remove((u, w))
                vacant -= {u, w}
    blocks += old_longs
    covered = set()
    for group in blocks:
        pairs = set(combinations(sorted(group), 2))
        assert pairs.isdisjoint(covered)
        covered |= pairs
    lines = blocks + [e for e in combinations(range(n+fresh), 2) if e not in covered]
    core = [tuple(p for p in g if p < n) for g in lines]
    core = [g for g in core if len(g) >= 2]
    data = []
    for v in range(n, n+fresh):
        sizes = sorted((len(set(g).intersection(outside)) for g in lines if v in g), reverse=True)
        h = sizes[0]
        d = sizes[1:].count(2)
        assert all(s <= 2 for s in sizes[1:])
        data.append((h, d, v))
    data.sort(reverse=True)
    base = core_boxes(n, core)
    if anchor_count > data[0][0]:
        base = [(z,y,x) for x,y,z in base]
    return m, n, data, base, lines


def check(rng, stats):
    m, n, data, base, lines = sample(rng)
    b = rng.randint(1, 6)
    w = [b]*n + [0]*len(data)
    boxes = [(x*b, y*b, z*b) for x,y,z in base]
    previous = []
    for pos, (h, d, v) in enumerate(data):
        if pos == 0 or w[data[pos-1][2]] >= b:
            parts = [h] + [2]*d + [1]*(m-h-2*d)
            parts[1:] = rng.sample(parts[1:], len(parts)-1)
        else:
            oldh, oldd, _ = data[pos-1]
            newpairs = max(0, d-oldd)
            delta = oldh-h
            assert 2*newpairs <= delta
            parts = [h]+[2]*newpairs+[1]*(delta-2*newpairs)
            keep = min(d, oldd)
            for u in previous[1:]:
                if u == 2 and not keep:
                    parts.extend([1,1])
                else:
                    parts.append(u)
                    if u == 2:
                        keep -= 1
            stats['transiciones_ligeras'] += 1
        assert len(parts) >= 2 and sum(parts) == m and parts[1:].count(2) == d
        total = sum(w)
        ends = list(accumulate(b*u for u in parts))
        if total == b*m:
            ends.pop()
        for X, Y, Z in boxes:
            assert any(X <= c <= total-Z for c in ends)
        if pos+1 == len(data):
            a = rng.randint(1, 11)
        else:
            nexth, nextd, _ = data[pos+1]
            light = nextd <= d + (h-nexth)//2
            a = rng.randint(1 if light else b, b+5)
        w[v] = a
        boxes = [(X,Y+a,Z) for X,Y,Z in boxes]+[(c,a,total-c) for c in ends]
        stats['monomios'] += verifica_vector(boxes, w, lines)
        stats['inserciones'] += 1
        previous = parts
    stats['espacios'] += 1


if __name__ == '__main__':
    rng = Random(681230333)
    stats = Counter()
    for _ in range(225):
        check(rng, stats)
    print(dict(stats))
