"""Control de los subárboles por divisibilidad y de todos los conjuntos de marcas."""
from collections import Counter
from itertools import product, permutations
from random import Random


def le(a, b):
    return all(x <= y for x, y in zip(a, b))


def move(v, i):
    u = list(v)
    u[i] += 1
    return tuple(u)


def verify(L, word):
    chain = [[t for t, x in enumerate(word) if x == i] for i in range(3)]

    def choose(v):
        return max(range(3), key=lambda i: chain[i][v[i]])

    points = {p for p in product(range(L+1), repeat=3) if sum(p) <= L}
    Y = points-{move(v, choose(v)) for v in points if sum(v) < L}
    last = sorted(v for v in Y if sum(v) == L)
    assert len(last) == L+1
    b = tuple(word[:L].count(i) for i in range(3))
    arms = []
    edges = set()
    for i, length in enumerate(b):
        arm = []
        u = b
        for x in word[L:]:
            if len(arm) == length:
                break
            if i != x:
                v = tuple(u[j] + (j == x) - (j == i) for j in range(3))
                edges.add(frozenset((u, v)))
                arm.append(v)
                u = v
        arms.append(arm)
    assert set(last) == {b}.union(*arms)
    I = {v: frozenset(t for t in last if le(v, t)) for v in Y}
    assert edges == {S for v, S in I.items() if sum(v) == L-1}
    masks = []
    for v, S in I.items():
        assert len(S) == L-sum(v)+1
        assert sum(e <= S for e in edges) == len(S)-1
        assert tuple(map(min, zip(*S))) == v
        masks.append((sum(1 << last.index(u) for u in S), sum(v)))
    for arm in arms:
        for p in range(len(arm)):
            for q in range(p, len(arm)):
                assert frozenset(arm[p:q+1]) in I.values()
    special = hits = 0
    for mask in range(1, 1 << len(last)):
        missing = Counter(deg for M, deg in masks if not M & mask)
        numer = [missing[l]-2*missing[l-1]+missing[l-2] for l in range(L+1)]
        marked = {v for i, v in enumerate(last) if mask >> i & 1}
        roots = Counter()
        g = []
        for arm in arms:
            ends = [k for k, u in enumerate(arm) if u in marked]+[len(arm)]
            g.append(ends[0])
            if b in marked:
                ends.insert(0, -1)
            for p, q in zip(ends, ends[1:]):
                if q > p+1:
                    roots[L-(q-p-1)+1] += 1
        if b not in marked:
            alpha = tuple(x-y for x, y in zip(b, g))
            a = sum(alpha)
            if alpha in Y:
                roots[a] += 1
            else:
                special += 1
                i = choose(alpha)
                u = chain[i][alpha[i]-1]
                m, n = [word[:u].count(j)-alpha[j] for j in range(3) if j != i]
                assert min(m, n) > 0 and a+m+n <= L
                roots[a+m] += 1
                roots[a+n] += 1
                roots[a+m+n] -= 1
                hits += roots[a+m+n] >= 0
        assert numer == [roots[l] for l in range(L+1)]
    return (1 << len(last))-1, special, hits


def words(L):
    if not L:
        yield (0, 1, 2)
        return
    if L == 1:
        yield from sorted(set(permutations((0, 0, 1, 1, 2, 2))))
        return
    for _ in range(36):
        w = list(range(3))*(L+1)
        rng.shuffle(w)
        yield tuple(w)


rng = Random(517)
for l in range(10):
    table = [verify(l, w) for w in words(l)]
    print('L =', l, 'palabras =', len(table), 'marcas, correcciones, cancelables =',
          *map(sum, zip(*table)))
