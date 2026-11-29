# Control rapido del teorema de arreglos tropicales (posicion general).
import random, itertools, sys
from fractions import Fraction

def norm(q):  # representante con q[2]=0
    return (q[0]-q[2], q[1]-q[2], 0)

def gp(c1, c2):
    d = [c2[j]-c1[j] for j in range(3)]
    return len(set(d)) == 3

def inter(c1, c2):
    d = [c2[j]-c1[j] for j in range(3)]
    order = sorted(range(3), key=lambda j: d[j])  # gamma, beta, alpha
    g, b, a = order
    v = list(c1); v[g] -= (d[b]-d[g])
    return norm(v)

def sector(q, c):
    f = [q[j]-c[j] for j in range(3)]
    m = max(f)
    idx = [j for j in range(3) if f[j] == m]
    return idx[0] if len(idx) == 1 else None

def stype(q, apex, w):
    s = [0,0,0]
    for c, a in zip(apex, w):
        i = sector(q, c)
        if i is not None: s[i] += a
    return tuple(s)

def hvec_from_N(m, blocks, w):
    # h_j = bases con j elementos externamente pasivos. Elementos: copias (p, k).
    elems = [p for p in range(m) for _ in range(w[p])]
    n = len(elems)
    line_of = {}
    for B in blocks:
        for x, y in itertools.combinations(sorted(B), 2):
            line_of[(x, y)] = frozenset(B)
    def rank(S):
        pts = sorted(set(elems[i] for i in S))
        if len(pts) == 0: return 0
        if len(pts) == 1: return 1
        L = line_of[(pts[0], pts[1])]
        return 2 if all(p in L for p in pts) else 3
    h = [0]*(n-2)
    for B in itertools.combinations(range(n), 3):
        if rank(B) < 3: continue
        passive = 0
        for e in range(n):
            if e in B: continue
            # e es activo si es el minimo de su circuito fundamental
            # circuito fundamental: C = {e} + {b en B : rank(B - b + e) == 3}
            C = [e] + [b for b in B if rank([x for x in B if x != b] + [e]) == 3]
            if min(C) != e: passive += 1
        h[passive] += 1
    return h

def check(apex, w, verbose=False):
    m = len(apex)
    n = sum(w)
    # vertices y bloques
    vert = {}
    for i, j in itertools.combinations(range(m), 2):
        v = inter(apex[i], apex[j])
        vert.setdefault(v, set()).update([i, j])
    blocks = [frozenset(B) for B in vert.values()]
    if any(len(B) == m for B in blocks): return None
    gens = set(stype(v, apex, w) for v in vert)
    for v, B in vert.items():
        assert sum(stype(v, apex, w)) == n - sum(w[p] for p in B)
    # Gamma = monomios fuera del ideal
    def inI(mn):
        return any(all(mn[k] >= g[k] for k in range(3)) for g in gens)
    Gam = []
    for deg in range(0, n+1):
        layer = [(a, b, deg-a-b) for a in range(deg+1) for b in range(deg+1-a)]
        layer = [mn for mn in layer if not inI(mn)]
        Gam.append(layer)
    hil = [len(l) for l in Gam]
    while hil and hil[-1] == 0: hil.pop()
    h = hvec_from_N(m, blocks, w)
    okH = (hil == h)
    # pureza: todo monomio no maximo de grado < n-3 tiene sucesor
    top = len(hil) - 1
    S = set(mn for l in Gam for mn in l)
    pure = True
    for mn in S:
        if sum(mn) < top:
            if not any(tuple(mn[k] + (1 if k == j else 0) for k in range(3)) in S for j in range(3)):
                pure = False
    return okH, pure, top == n-3, max(len(B) for B in blocks), hil, h

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
tot = bad = tri = 0
for trial in range(400):
    m = random.randint(4, 7)
    while True:
        apex = []
        # forzar algunos bloques triples
        if random.random() < 0.7:
            v = (random.randint(-20, 20), random.randint(-20, 20), 0)
            ts = random.sample(range(1, 30), 3)
            for j in range(3):
                c = list(v); c[j] += ts[j]; apex.append(tuple(c))
        while len(apex) < m:
            apex.append((random.randint(-40, 40), random.randint(-40, 40), 0))
        if all(gp(a, b) for a, b in itertools.combinations(apex, 2)): break
    w = [random.randint(1, 3) for _ in range(m)]
    if sum(w) > 12: continue
    r = check(apex, w)
    if r is None: continue
    tot += 1
    if r[3] >= 3: tri += 1
    if not (r[0] and r[1] and r[2]):
        bad += 1
        if bad <= 3: print("FALLA", apex, w, r)
print("arreglos:", tot, "con bloque triple:", tri, "fallas:", bad)
