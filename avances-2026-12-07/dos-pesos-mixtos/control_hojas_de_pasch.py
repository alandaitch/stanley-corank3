"""Ensayos de HDPX1 y HDPX2. Ejecutar con Python 3.10 o posterior."""
from collections import Counter, namedtuple
from itertools import accumulate, combinations, permutations, product
from random import Random

rng = Random(122549)
A = range(3)
stats = Counter()
Block = namedtuple("Block", "sites orders lines")
pasch_lines = [(0, 1, 2), (0, 3, 4), (1, 3, 5), (2, 4, 5)]
auto = [p for p in permutations(range(6))
        if all(tuple(sorted(p[i] for i in line)) in pasch_lines for line in pasch_lines)]
assert len(auto) == 24


def cuts(w, order):
    return list(accumulate((w[u] for u in order), initial=0))


def simple(pts):
    return Block([], [rng.sample(pts, len(pts)) for _ in A], [tuple(pts)] if len(pts) > 2 else [])


def pasch(w, pts):
    options = [[pts[j] for j in perm] for perm in auto]
    ans = [p for p in options if w[p[4]] == min(w[q] for q in pts) and w[p[3]] <= w[p[2]]]
    assert ans
    p = rng.choice(ans)
    order = [p[i] for i in (0, 1, 2, 4, 3, 5)]
    s = cuts(w, order)
    lines = [tuple(pts[i] for i in v) for v in pasch_lines]
    sites = []
    for x, y in combinations(range(6), 2):
        if y > x+1:
            intr = [v for v in lines if order[x] in v and order[y] in v]
            if not any(set(v).intersection(order[x+1:y]) for v in intr):
                sites.append((s[x+1], s[y]-s[x+1], s[-1]-s[y]))
    assert len(sites) == 6
    return Block(sites, [order, order[::-1], order], lines)


def combine(w, children):
    orders = [sum((children[h].orders[i] for h in (i-1, i, (i+1) % 3)), []) for i in A]
    lines = [u for node in children for u in node.lines]
    L = [children[i].orders[i] for i in A]
    S = [cuts(w, order) for order in L]
    W = [s[-1] for s in S]
    n = sum(W)
    size = [len(v) for v in L]

    # Una capa central o una subfamilia aleatoria.
    h = sum(v-1 for v in size)//2
    layer = {q for q in product(*map(range, size)) if sum(q) == h}
    if rng.randrange(2):
        layer = {q for q in layer if rng.randrange(2)}
    lines.extend(tuple(L[i][q[i]] for i in A) for q in layer)
    stats["ternas_agregadas"] += len(layer)

    # Vértices donde la diagonal deja el ideal, salvo las cimas suprimidas.
    down = set()
    for q in layer:
        down.update(product(*(range(t+1) for t in q)))
    central = set()
    for q in product(*(range(t+1) for t in size)):
        prev = tuple(t-1 for t in q)
        if prev in layer or q in down or (min(q) and prev not in down):
            continue
        x, y, z = (S[i][q[i]] for i in A)
        site = (W[1]-y+z, W[2]-z+x, W[0]-x+y)
        if min(site):
            central.add(site)
    sites = list(central)
    for i, child in enumerate(children):
        j, k = (i+1) % 3, (i+2) % 3
        offset = n-W[i]
        assert all(v[i] <= offset for v in central)
        for t in S[i][1:-1]:
            assert any(v[i] == offset and v[j] == t and v[k] == W[i]-t for v in central)
        for v in child.sites:
            sites.append(tuple(v[l]+offset*(i == l) for l in A))
    return Block(sites, orders, lines)


def verify(w, tree):
    v, lists, large = tree
    pts = set(lists[0])
    n = sum(w[p] for p in pts)
    assert len(set(v)) == len(v)
    assert all(min(x) > 0 and sum(x) == n for x in v)
    for i in A:
        assert sorted(lists[i]) == sorted(pts)
        s = cuts(w, lists[i])
        j, k = (i+1) % 3, (i+2) % 3
        for x in v:
            assert any(x[j] <= t <= n-x[k] for t in s)

    pairs = set(combinations(sorted(pts), 2))
    for line in large:
        for pair in combinations(sorted(line), 2):
            pairs.remove(pair)
    lines = large + sorted(pairs)
    assert len(v) == 1-len(pts)+sum(len(l)-1 for l in lines)
    num = Counter({0: 1, n: -len(v)})
    for p in pts:
        num[n-w[p]] -= 1
    for line in lines:
        num[n-sum(w[p] for p in line)] -= 1
        for p in line:
            num[n-w[p]] += 1

    # Altura exacta por máximos en el cuadrante.
    table = [[0]*(n+1) for _ in range(n+1)]
    for x, y, z in v:
        table[x][y] = z
    diff = [0]*(n+1)
    for x in range(n-1, 0, -1):
        for y in range(n-x-1, 0, -1):
            top = table[x][y] = max(table[x][y], table[x+1][y], table[x][y+1])
            diff[x+y-2] += 1
            diff[x+y+top-2] -= 1
    for _ in range(2):
        diff = [x-y for x, y in zip(diff, [0]+diff)]
    assert diff == [num[i] for i in range(n+1)]
    stats["sitios"] += len(v)


def main():
    for cases in (permutations(range(1, 7)), product(range(1, 4), repeat=6)):
        for w in cases:
            verify(w, pasch(w, list(range(6))))
            stats["hojas"] += 1
    for t in range(120):
        w = [rng.randrange(1, 8) for _ in range(24)]
        nodes = [pasch(w, list(range(i, i+6))) for i in (0, 6)]
        if t % 3:
            nodes.append(pasch(w, list(range(12, 18))))
        else:
            nodes.append(simple([]))
        rng.shuffle(nodes)
        middle = combine(w, nodes)
        verify(w, middle)
        nodes = [middle, simple([18]), simple(list(range(19, 24))) if t % 2 else simple([])]
        rng.shuffle(nodes)
        verify(w, combine(w, nodes))
        stats["uniones"] += 2
    for name in sorted(stats):
        print(name, stats[name])
    print("Sin discrepancias.")


if __name__ == "__main__":
    assert __debug__
    main()
