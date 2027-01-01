"""Búsqueda inversa por perfiles de paredes, sin simular las retiradas."""
from itertools import combinations, product, permutations
from collections import Counter


def poly(M):
    return Counter(j for u in M for j in range(u))


W = 10
a = (3, 1, 2)
M = ((3, 7), (1, 4, 5), (3, 3, 4))
edges = tuple(combinations(range(3), 2))
g = dict(zip(edges, (0, 3, 4)))
boxes = [(1, 8, 1), (2, 6, 2), (3, 3, 4)]
coords = list(permutations(range(3)))
n = W+sum(a)
weights = a+(1, 2, 3, 4)
lines = [{0, 2, 3, 4}, {0, 5, 6}, {1, 2, 6}, {1, 4, 5}]
lines += [set(ij) for ij in combinations(range(7), 2) if not any(set(ij) <= l for l in lines)]


def target(points):
    # Fórmula por complemento de independientes del dual.
    from math import comb
    m = sum(weights[i] for i in points)
    prof = [0]*(m-2)
    for size in range(3, len(points)+1):
        for support in combinations(points, size):
            if any(set(support) <= l for l in lines):
                continue
            counts = Counter({0: 1})
            for p in support:
                other = Counter()
                for i in range(1, weights[p]+1):
                    for k, v in counts.items():
                        other[k+i] += v*comb(weights[p], i)
                counts = other
            for k, v in counts.items():
                for j in range(k-2):
                    prof[m-k+j] += v*(-1)**j*comb(k-3, j)
    return prof


def profile(I):
    return [sum(sum(t) == d for t in I) for d in range(max(map(sum, I))+1)]


core = {v for w in boxes for v in product(*(range(b) for b in w))}
assert profile(core) == target(range(3, 7))
print('núcleo', profile(core), 'completo', target(range(7)))


def options(i, arrows):
    M0 = poly(M[i])
    for j in arrows[i]:
        x = g[tuple(sorted((i, j)))]
        M0.update(range(x, x+a[j]))
    # Elegir por adelantado masas de arista y resolver las partes por diferencias.
    for h in product(range(W), repeat=len(arrows[i])):
        dest = dict(zip(arrows[i], h))
        F = M0.copy()
        for j, z in dest.items():
            F.subtract(range(z, z+a[j]))
        if not all(F[k] >= F[k+1] for k in range(16)):
            continue
        sizes = tuple(k+1 for k in range(16) for _ in range(F[k]-F[k+1]))
        assert sum(sizes) == W and F == poly(sizes)
        for word in sorted(set(permutations(sizes))):
            if len(word) < 2:
                continue
            cuts = [sum(word[:k]) for k in range(1, len(word))]
            walls = {(x, y) for z in cuts for x in range(z) for y in range(W-z)}
            others = [u for u in range(3) if u != i]
            c = dict(zip(others, (word[0], word[-1])))
            fits = {p for p in coords if all(tuple(t[p[j]] for j in others) in walls for t in core)}
            if fits:
                yield dest, walls, c, fits


def verify(data, h, p):
    I = set()
    for t in product(range(n), repeat=3):
        small = tuple(i for i in range(3) if t[i] < a[i])
        u = tuple(t[i]-a[i] for i in range(3) if i not in small)
        if len(small) == 3:
            ok = True
        elif len(small) == 2:
            ok = u[0] < W-h[small]
        elif small:
            ok = u in data[small[0]][1]
        else:
            ok = tuple(u[p.index(j)] for j in range(3)) in core
        if ok:
            I.add(t)
    maxima = [t for t in I if sum(t) == n-3]
    assert I == {u for t in maxima for u in product(*(range(k+1) for k in t))}
    assert profile(I) == target(range(7))


for bits in product(range(2), repeat=3):
    arrows = [[] for _ in a]
    for edge, bit in zip(edges, bits):
        arrows[edge[bit]].append(edge[1-bit])
    choices = [list(options(i, arrows)) for i in range(3)]
    num = 0
    for data in product(*choices):
        fits = set.intersection(*(t[3] for t in data))
        if not fits:
            continue
        h = {tuple(sorted((i, j))): z for i, t in enumerate(data) for j, z in t[0].items()}
        if any(h[i, j] and h[i, j] != min(data[i][2][j], data[j][2][i]) for i, j in edges):
            continue
        for p in fits:
            verify(data, h, p)
            num += 1
    print(''.join(map(str, bits)), 'opciones por pared =', list(map(len, choices)), 'éxitos =', num)
    assert num == (2 if bits == (0, 1, 0) else 0)
