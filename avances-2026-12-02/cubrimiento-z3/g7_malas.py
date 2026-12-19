import itertools, random, sys
import numpy as np
from fichas import line_of, hosts_from_groups
from fichas2 import rlines_from_triples
from g7 import solve_bfs
k = 7
rl = rlines_from_triples(k, [])
n = len(rl)
idx = {l: i for i, l in enumerate(rl)}
Lidx = [[line_of(rl, p, q) if p != q else -1 for q in range(k)] for p in range(k)]
E = lambda a, b: idx[frozenset((a, b))]
pat = [(E(0,1), E(2,3), E(4,5)), (E(0,2), E(1,3), E(4,6))]
host, nh = hosts_from_groups(n, pat)
perms = list(itertools.permutations(range(k)))
def act(pm, p): return tuple(sorted(tuple(sorted(idx[frozenset(pm[x] for x in rl[i])] for i in g)) for g in p))
c = tuple(sorted(tuple(sorted(g)) for g in pat))
stab = [pm for pm in perms if act(pm, c) == c]
seen = set(); bad = []
for o in perms:
    if o in seen: continue
    for g in stab: seen.add(tuple(g[x] for x in o))
    if not any(solve_bfs(k, rl, host, nh, tuple([f] + [p for p in o if p != f]), Lidx) for f in o):
        bad.append(o)
print("estabilizador", len(stab), "camaras malas (mas pesado -> mas liviano):", bad)
# busqueda numerica con pesos concretos en las camaras malas: todos los sigma (5040) y omega por niveles
def solve_num(sg, w):
    S = k - 1
    delta = np.zeros((nh, S), dtype=np.int64)
    for s in range(S):
        for t in range(s + 1, k): delta[host[Lidx[sg[s]][sg[t]]], s] += w[sg[t]]
        for t in range(s + 2, k): delta[host[Lidx[sg[s + 1]][sg[t]]], s] -= w[sg[t]]
    win = np.array([w[sg[s + 1]] for s in range(S)], dtype=np.int64)
    masks = np.array([0], dtype=np.int64); D = np.zeros((1, S), dtype=np.int64)
    for level in range(nh):
        nm = []; nd = []
        for x in range(nh):
            sel = np.nonzero((masks >> x) & 1 == 0)[0]
            if len(sel) == 0: continue
            d2 = D[sel] + delta[x][None, :]
            ok = ((d2 >= 0) & (d2 <= win[None, :])).all(axis=1)
            if ok.any(): nm.append(masks[sel[ok]] | (1 << x)); nd.append(d2[ok])
        if not nm: return False
        nm = np.concatenate(nm); nd = np.concatenate(nd)
        um, first = np.unique(nm, return_index=True)
        masks = um; D = nd[first]
    return True
rng = random.Random(4)
for o in bad:
    res = []
    for trial in range(6):
        vals = sorted(rng.sample(range(1, 200), k), reverse=True)
        w = [0] * k
        for rank, p in enumerate(o): w[p] = vals[rank]
        found = None
        for sg in itertools.permutations(range(k)):
            if solve_num(sg, w): found = sg; break
        res.append((w, found))
    print("camara", o)
    for w, f in res: print("   pesos", w, "-> sigma", f)
    sys.stdout.flush()
