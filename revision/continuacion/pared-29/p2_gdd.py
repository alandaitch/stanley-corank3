"""C1 con grupos desiguales: busca un 3-GDD de tipo dado por retroceso y prueba C1 con p sobre los grupos (revisor)."""
import itertools
import random
import sys
from collections import Counter
from p2_core import *
from p2_c1c2 import try_C1


def gdd(types, k, seed=0):
    groups = []
    v = 0
    for g in types:
        groups.append(list(range(v, v + g)))
        v += g
    gid = {x: i for i, G in enumerate(groups) for x in G}
    need = {(a, b) for a in range(v) for b in range(a + 1, v) if gid[a] != gid[b]}
    rnd = random.Random(seed)
    blocks = []

    def rec():
        if not need:
            return True
        a, b = min(need)
        cands = [c for c in range(v) if c not in (a, b) and gid[c] not in (gid[a], gid[b])]
        rnd.shuffle(cands)
        for combo in itertools.combinations(cands, k - 2):
            B = (a, b) + combo
            if len({gid[x] for x in B}) < k:
                continue
            prs = {tuple(sorted(pq)) for pq in itertools.combinations(B, 2)}
            if prs <= need:
                need.difference_update(prs)
                blocks.append(tuple(sorted(B)))
                if rec():
                    return True
                blocks.pop()
                need.update(prs)
        return False
    ok = rec()
    return (v, blocks, groups) if ok else None


if __name__ == '__main__':
    rnd = random.Random(1)
    stats = Counter()
    for types, k in [((2, 2, 2, 4), 3), ((2, 2, 2, 2, 4), 3), ((4, 4, 4, 2), 3), ((2, 2, 2, 2, 2, 2, 4), 3), ((3, 3, 3, 3, 6), 4)]:
        r = gdd(types, k)
        if r is None:
            print(types, k, 'sin GDD')
            continue
        v, blocks, groups = r
        p = v
        big = blocks + [tuple(sorted(G + [p])) for G in groups]
        lines = all_lines(v + 1, big)
        rays, ext = rays_ext(v + 1, lines, p)
        es = [len(L) for L in ext]
        c = Counter(es)
        print(types, k, 'exteriores', dict(c), flush=True)
        before = dict(stats)
        try_C1(rays, dict(c), rnd, stats, v + 1, lines, p, 'GDD%s' % (types,))
        print('  ', dict(stats))
