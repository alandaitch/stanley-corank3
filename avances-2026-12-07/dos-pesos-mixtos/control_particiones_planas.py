"""Control auxiliar de PPLX1 y PPLX2. Python 3 sin dependencias."""
from collections import Counter
from itertools import accumulate, combinations, product
from random import Random

rng = Random(80128)
axes = range(3)
count = Counter()


def unit(i, s):
    return tuple(s * int(i == j) for j in axes)


def plus(a, b):
    return tuple(x+y for x, y in zip(a, b))


def side(a, i):
    return [a[p] for p in i]


def empty():
    return ([], [[], [], []], [])


def leaf(a, pts):
    n = sum(side(a, pts))
    orders = [rng.sample(pts, len(pts)) for _ in axes]
    return [((0, 0, 0), (n, n, n))], orders, [pts] if len(pts) > 2 else []


def combine(a, nodes, chosen):
    points = [node[1][i] for i, node in enumerate(nodes)]
    cuts = [list(accumulate(side(a, pts), initial=0)) for pts in points]
    W = [l[-1] for l in cuts]
    n = sum(W)
    lines = []
    orders = [[] for _ in axes]
    pieces = []
    for i, node in enumerate(nodes):
        lines.extend(node[2])
        for h in (i-1, i, (i+1) % 3):
            orders[i].extend(nodes[h][1][i])
        offset = unit(i, n-W[i])
        for b, up in node[0]:
            pieces.append((plus(b, offset), plus(up, offset)))

    def add(indices):
        vertices = set()
        for q in product(*indices):
            x, y, z = [cuts[i][q[i]] for i in axes]
            vertices.add((W[1]-y+z, W[2]-z+x, W[0]-x+y))
        mins = tuple(map(min, zip(*vertices)))
        maxs = tuple(map(max, zip(*vertices)))
        pieces.append((mins, maxs))

    for q in chosen:
        lines.append([points[i][q[i]] for i in axes])
        add([[r, r+1] for r in q])
    for i in axes:
        j, k = (i+1) % 3, (i+2) % 3
        for r, s in product(range(len(points[j])), range(len(points[k]))):
            if any(q[j] == r and q[k] == s for q in chosen):
                continue
            h = max((q[i]+1 for q in chosen if q[j] >= r and q[k] >= s), default=0)
            indices = [None]*3
            indices[i], indices[j], indices[k] = [h], [r, r+1], [s, s+1]
            add(indices)
    return pieces, orders, lines


def uniform(a, pts, i):
    if len(pts) == 1:
        return leaf(a, pts)
    k, j = i-1, (i+1) % 3
    q = len(pts)//2
    nodes = [empty() for _ in axes]
    nodes[k] = uniform(a, pts[:q], i)
    nodes[j] = uniform(a, pts[q:], i)
    result = combine(a, nodes, [])
    assert result[1][i] == pts
    return result


def layer(sizes):
    h = sum(s-1 for s in sizes)//2
    return [q for q in product(*map(range, sizes)) if sum(q) == h]


def dense(a, pts):
    if len(pts) == 1:
        return leaf(a, pts)
    s = len(pts)//3
    return combine(a, [dense(a, pts[s*i:s*i+s]) for i in axes], layer([s]*3))


def check(a, tree):
    n = sum(a)
    m = len(a)
    pieces, orders, lines = tree
    vertices = set()
    cells = set()
    for b, up in pieces:
        for i, j in product(axes, repeat=2):
            if i == j:
                continue
            k = 3-i-j
            p = n-b[i]-up[j]
            if b[k] <= p <= up[k]:
                v = [0]*3
                v[i], v[j], v[k] = b[i], up[j], p
                vertices.add(tuple(v))
        for x, y in product(range(b[0], up[0]), range(b[1], up[1])):
            for h in (1, 2):
                z = n-h-x-y
                if b[2] <= z < up[2]:
                    assert (x, y, z) not in cells
                    cells.add((x, y, z))
    assert len(cells) == n*n
    for i in axes:
        j, k = (i+1) % 3, (i+2) % 3
        cuts = set(accumulate(side(a, orders[i]), initial=0))
        assert all(v[j] in cuts for v in vertices if v[i] == 0)
        for b, up in pieces:
            assert all(v[j] <= b[j] or v[k] <= b[k] for v in vertices if v[i] == up[i])

    pairs = set(combinations(range(m), 2))
    for line in lines:
        for pair in combinations(sorted(line), 2):
            pairs.remove(pair)
    lines = lines + sorted(pairs)
    assert all(len(line) < m for line in lines)
    T = 1-m+sum(len(line)-1 for line in lines)
    sites = {v for v in vertices if min(v) > 0}
    assert len(sites) == T

    # Alturas exactas en cada par de exponentes desde uno.
    zmax = [[0]*(n+1) for _ in range(n+1)]
    for x, y, z in sites:
        zmax[x][y] = z
    delta = [0]*(n+1)
    for x in reversed(range(1, n)):
        for y in reversed(range(1, n-x)):
            h = zmax[x][y] = max(zmax[x][y], zmax[x+1][y], zmax[x][y+1])
            delta[x+y-2] += 1
            delta[x+y-2+h] -= 1
    for _ in range(2):
        delta = [x-y for x, y in zip(delta, [0]+delta)]
    target = [0]*(n+1)
    target[0], target[n] = 1, -T
    for p in range(m):
        target[n-a[p]] += sum(p in line for line in lines)-1
    for line in lines:
        target[n-sum(side(a, line))] -= 1
    assert target == delta
    count["geometrias"] += 1
    count["sitios"] += T
    count["triangulos_unitarios"] += len(cells)


def random_tree(a, pts):
    n = len(pts)
    if n < 2 or (n < len(a) and rng.random() < .30):
        return leaf(a, pts)
    d = 3 if n > 2 and rng.random() < .75 else 2
    cuts = [0]+sorted(rng.sample(range(1, n), d-1))+[n]
    nodes = [random_tree(a, pts[x:y]) for x, y in zip(cuts, cuts[1:])]
    if d == 2:
        nodes.append(empty())
    rng.shuffle(nodes)
    cells = list(product(*(range(len(v[1][0])) for v in nodes)))
    rng.shuffle(cells)
    chosen = []
    for c in cells:
        if rng.random() < .30:
            continue
        if all(any(x < y for x, y in zip(c, q)) and any(x > y for x, y in zip(c, q))
               for q in chosen):
            chosen.append(c)
    return combine(a, nodes, chosen)


def antichains(cells):
    if not cells:
        yield []
        return
    top = cells[-1]
    yield from antichains(cells[:-1])
    for partial in antichains([q for q in cells[:-1] if any(x > y for x, y in zip(q, top))]):
        yield partial+[top]


def main():
    for sizes in ((2, 2, 2), (2, 2, 3), (2, 3, 3)):
        tests = list(antichains(list(product(*map(range, sizes)))))
        print("tamaños", sizes, "anticadenas", len(tests))
        cuts = list(accumulate(sizes, initial=0))
        for q in tests:
            for kind in range(3):
                n = sum(sizes)
                a = [1]*n if not kind else rng.sample(range(1, n+2), n)
                pts = [list(range(x, y)) for x, y in zip(cuts, cuts[1:])]
                nodes = [leaf(a, p) if kind == 2 else uniform(a, p, i)
                         for i, p in enumerate(pts)]
                check(a, combine(a, nodes, q))
    for _ in range(320):
        m = rng.randrange(5, 18)
        a = [rng.randrange(1, 8) for _ in range(m)]
        check(a, random_tree(a, list(range(m))))
    for m in (9, 27):
        a = rng.sample(range(1, m+1), m)
        tree = dense(a, list(range(m)))
        assert len(tree[2]) == (m*m-1)//8
        check(a, tree)
        print("árbol completo", m, "rectas largas", len(tree[2]))
    for key in sorted(count):
        print(key, count[key])
    print("Sin discrepancias.")


if __name__ == "__main__":
    assert __debug__
    main()
