"""Inserta un centro libre y luego varios puntos colineales con pesos independientes."""

from collections import Counter
from itertools import accumulate, combinations
from math import comb
from random import Random
from banda_rayos import residual_rows
from rayo_tres_septimos import espacio


def numerador(points, lines, weights):
    total = sum(weights[x] for x in points)
    ans = Counter({0:1})
    degrees = Counter()
    for line in lines:
        ans[total-sum(weights[x] for x in line)] -= 1
        degrees.update(line)
    for x in points:
        ans[total-weights[x]] += degrees[x]-1
    ans[total] -= sum(ans.values())
    return ans


def seed(groups, exterior, a):
    G = len(groups[-1])
    lengths = list(map(len, exterior))
    W = sum(map(len, groups))
    V, S = W-G, len(groups[-2])-1
    H = max(lengths)
    mat = residual_rows(G-S, V, lengths, first_chain_last=True)
    starts = list(accumulate(map(len, groups)))[:-1]
    corners = set((a, W-s, s) for s in starts)
    i = 0
    for group in groups[:-1]:
        for j in reversed(range(len(group))):
            left = ([j] if j else [])+[1]*(S-j)
            v = i+1
            for c in list(accumulate(left+mat[i]))[:-1]:
                assert c <= W-H
                # Eje normal, otro eje horizontal, altura.
                corners.add((a+c, W-v-c, v))
            i += 1
    assert max(x for x,y,z in corners) <= W+a-H
    assert max(z for x,y,z in corners) <= W-G
    return corners


def h_de_cajas(corners):
    # Enumeración disjunta por columna transversal para evitar contar dos veces.
    columns = {}
    for x,y,z in corners:
        for i in range(x):
            for j in range(y):
                if columns.get((i,j),0)<z:
                    columns[i,j] = z
    raw = Counter()
    for (i,j), height in columns.items():
        raw[i+j] += 1
        raw[i+j+height] -= 1
    ans = Counter()
    for d,c in raw.items():
        ans[d] += c
        ans[d+1] -= 2*c
        ans[d+2] += c
    return ans


def main():
    stats = Counter()
    rng = Random(11983)
    for k in range(50):
        common = sorted([rng.randint(2,4) for _ in range(3)])
        ray = rng.randint((3*sum(common)+3)//4, 14)
        counts = common+[ray]
        maximum, external = espacio(counts, 17, rng)
        Q = set.union(*external)
        groups = sorted(({u for u in Q if u[0]==x} for x in {u[0] for u in Q}),key=len)
        p = 'p'
        weights = {u:1 for u in Q}
        weights[p] = rng.randint(1,22)
        lines = [set(l) for l in external]+[set(g)|{p} for g in groups]
        points = set(Q)|{p}
        corners = seed(groups, external, weights[p])
        assert h_de_cajas(corners) == numerador(points, lines, weights)
        order = list(reversed(groups))[:rng.randint(2,4)]
        prior = []
        for i,g in enumerate(order):
            q = f'q{i}'
            a = rng.randint(1,24)
            actual = [L for L in lines if len(L)==2 and L<=Q-g]
            rng.shuffle(actual)
            match = []
            used = set()
            for L in actual:
                if not (L & used) and rng.random()<0.6:
                    match.append(L)
                    used |= L
            old = sum(weights[u] for u in points)
            branches = [weights[p]+len(g)]+[len(L) for L in match]+[1]*(len(Q)-len(g)-len(used))
            if prior:
                branches.append(sum(weights[u] for u in prior))
            cuts = list(accumulate(branches))[:-1]
            for x,y,z in corners:
                assert any(x<=s<=old-z for s in cuts)
            corners = {(x,y+a,z) for x,y,z in corners}|{(s,a,old-s) for s in cuts}
            weights[q] = a
            for L in lines:
                if p in L and L.issuperset(g):
                    L.add(q)
            for L in match:L.add(q)
            for u in Q-g-used:lines.append({u,q})
            if len(prior)==1:lines.append({prior[0],q})
            if len(prior)>=2:next(L for L in lines if set(prior)<=L).add(q)
            points.add(q)
            prior.append(q)
            assert sum(comb(len(L),2) for L in lines) == comb(len(points),2)
            assert h_de_cajas(corners) == numerador(points, lines, weights)
            stats['inserciones'] += 1
            stats['secantes_exteriores_de_dos'] += len(match)
            stats['cajas'] += len(corners)
        stats['geometrias'] += 1
    print(dict(stats))


if __name__ == '__main__':
    main()
