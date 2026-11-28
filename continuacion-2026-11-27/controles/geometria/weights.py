"""Ensayo de levantamiento con pesos. Usa incidencias y polinomios independientes."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random


def choose(n,k):
    return comb(n,k) if 0 <= k <= n else 0


def triples(m, rng):
    candidates = list(combinations(range(m),3))
    rng.shuffle(candidates)
    used = set()
    lines = []
    for triple in candidates:
        pairs = set(combinations(triple,2))
        if not pairs & used:
            used |= pairs
            lines.append(frozenset(triple))
    return lines


def complete(pts, tri):
    pairs = set(combinations(sorted(pts), 2))
    for b in tri:
        pairs -= set(combinations(sorted(b),2))
    return list(tri) + [frozenset(p) for p in pairs]


def tutte(pts, lines, weights):
    n = sum(weights)
    degrees = {i:sum(i in b for b in lines) for i in pts}
    out = []
    for k in range(n-2):
        # (1-y)^3 H(y) por inversión en el retículo de flats.
        value = choose(k+2,2)
        for b in lines:
            l = sum(weights[i] for i in b)
            value -= choose(k-n+l+2,2)
        for p in pts:
            value += (degrees[p]-1)*choose(k-n+weights[p]+2,2)
        out.append(value)
    return out


def certificate(pts, lines, weights):
    pts = set(pts)
    n = sum(weights)
    offset = 0
    previous = None
    gamma = set()
    while len(pts) >= 3 and not any(pts<=b for b in lines):
        p = min(pts, key=lambda i:(-weights[i],i))
        pts.remove(p)
        groups = [list(b&pts) for b in lines if p in b and b&pts]
        rng_key = lambda g: min(g)
        parts = [sum(weights[i] for i in g) for g in sorted(groups,key=rng_key)]
        assert max(parts) <= 1+max(weights[i] for i in pts)
        W = sum(parts)
        E = set()
        cut = 0
        for size in parts[:-1]:
            cut += size
            E.update((x,y) for x in range(W-cut) for y in range(cut))
        assert previous is None or E<=previous
        previous = E
        gamma.update((x,y,z) for x,y in E for z in range(offset,offset+weights[p]))
        offset += weights[p]
    dims = Counter(map(sum,gamma))
    for x,y,z in gamma:
        assert all(delta in gamma for delta in ((x-1,y,z),(x,y-1,z),(x,y,z-1)) if min(delta)>=0)
        if not any(delta in gamma for delta in ((x+1,y,z),(x,y+1,z),(x,y,z+1))):
            assert x+y+z == n-3
    return [dims[i] for i in range(n-2)], len(gamma)


def main():
    rng = Random(7654)
    totals = Counter()
    for m in range(7,22):
        for _ in range(4):
            pts = range(m)
            tri = triples(m,rng)
            order = rng.sample(list(pts),m)
            cap = set()
            for p in order:
                if not any(b <= (cap|{p}) for b in tri):
                    cap.add(p)
            weights = [rng.randint(2,5) if x in cap else 1 for x in pts]
            lines = complete(pts,tri)
            assert all(sum(set(pair)<=b for b in lines)==1 for pair in combinations(pts,2))
            actual,cells = certificate(pts,lines,weights)
            assert actual == tutte(pts,lines,weights)
            totals['spaces'] += 1
            totals['cells'] += cells
            totals['max_heavy'] = max(totals['max_heavy'],len(cap))
    print(dict(sorted(totals.items())))


if __name__ == '__main__':
    main()
