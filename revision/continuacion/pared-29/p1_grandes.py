"""Teorema D en espacios mayores: subconjuntos de PG(2,q), q primo, y AG(2,q) con puntos del infinito.
Uso: python3 p1_grandes.py SEMILLA CANTIDAD
"""
import sys, random, itertools
from p1_core import *
from p1_teoD import build_cert

def pg(q):
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((a, b, 1))
    for a in range(q):
        pts.append((a, 1, 0))
    pts.append((1, 0, 0))
    idx = {p: i for i, p in enumerate(pts)}
    lines = []
    for L in pts:
        lines.append(frozenset(i for i, P in enumerate(pts) if sum(x * y for x, y in zip(L, P)) % q == 0))
    return pts, lines

def induced(sub, lines):
    sub = sorted(sub); pos = {x: i for i, x in enumerate(sub)}
    out = []
    for L in lines:
        I = [pos[x] for x in L if x in pos]
        if len(I) >= 2: out.append(frozenset(I))
    return len(sub), out

seed, cnt = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(seed)
stats = {}; fails = []; seen = set(); done = 0
while done < cnt:
    q = rng.choice([3, 5, 7, 11])
    pts, lines = pg(q)
    mode = rng.random()
    if mode < 0.5:
        # AG(2,q) más algunos puntos del infinito, subconjunto de filas
        aff = [i for i, P in enumerate(pts) if P[2] == 1]
        inf = [i for i, P in enumerate(pts) if P[2] == 0]
        sub = set(rng.sample(aff, rng.randint(min(28, max(6, len(aff) // 3)), min(len(aff), 28))))
        sub |= set(rng.sample(inf, rng.randint(0, min(3, len(inf)))))
    else:
        sub = set(rng.sample(range(len(pts)), rng.randint(8, min(len(pts), 28))))
    if len(sub) > 28: continue
    n, L = induced(sub, lines)
    if not is_rank3(range(n), L): continue
    p = rng.randrange(n)
    Q = [x for x in range(n) if x != p]
    if not is_rank3(Q, L): continue
    rays, ext = profile(n, L, p)
    gs = sorted(len(r) for r in rays); es = sorted(len(x) for x in ext)
    key = (tuple(gs), tuple(es))
    if key in seen: continue
    seen.add(key); done += 1
    for var in (1, 2):
        rowsT, info = build_cert(gs, es, var)
        if rowsT is None:
            tag = (var, info.split(':')[0])
            stats[tag] = stats.get(tag, 0) + 1
            if not info.startswith(('hip', 'K0')): fails.append((var, key, info, n, sorted(map(sorted,L)), p))
            continue
        sup = support_ok(rowsT)
        err = full_check(n, L, p, gs, rowsT, weights=(1, 3))
        tag = (var, 'ok J=%d' % info[2]) if (sup is None and err is None) else (var, 'FALLA')
        stats[tag] = stats.get(tag, 0) + 1
        if tag[1] == 'FALLA': fails.append((var, key, sup, err))
print(sorted(stats.items()))
print('fallas', len(fails))
for f in fails[:5]: print(f)
