# Control del corolario U4: toda recta por una unidad pesa a lo sumo 4,
# no hay rectas de cuatro unidades y el grafo de rectas {d,u,u'} es un bosque.
import random, sys
from nucleo import *
from insercion import build
import control_teoremas_UD as C
def graph(pts, Ls, w):
    E = {p: set() for p in pts if w[p] == 1}
    for L in Ls:
        us = [p for p in L if w[p] == 1]; ds = [p for p in L if w[p] == 2]
        if len(us) == 2 and len(ds) == 1:
            E[us[0]].add(us[1]); E[us[1]].add(us[0])
    return E
def is_forest(E):
    seen = set()
    for r in E:
        if r in seen: continue
        stack = [(r, None)]
        while stack:
            v, par = stack.pop()
            if v in seen: return False
            seen.add(v)
            for x in E[v]:
                if x != par: stack.append((x, v))
    return True
def hyp(pts, lines, w):
    Ls = C.lines_w(pts, lines, w)
    for L in Ls:
        us = sum(1 for p in L if w[p] == 1)
        if us >= 1 and sum(w[p] for p in L) > 4: return False
        if us >= 4: return False
    return is_forest(graph(pts, Ls, w))
def forest_order(E):
    order, seen = [], set()
    for r in sorted(E):
        if r in seen: continue
        Q = [r]; seen.add(r)
        while Q:
            v = Q.pop(0); order.append(v)
            for x in sorted(E[v]):
                if x not in seen: seen.add(x); Q.append(x)
    return order
seed, N = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(seed); done = fails = edges = 0; notU = 0
while done < N:
    q = rng.choice([5, 7]); P, lines = pg_lines(q)
    allp = list(range(len(P))); rng.shuffle(allp)
    nd = rng.randint(4, 12); D = allp[:nd]
    if not C.rank3(D, lines): continue
    w = {p: 2 for p in D}; U = []
    for p in allp[nd:]:
        if len(U) >= rng.randint(2, 10): break
        w2 = dict(w); w2[p] = 1
        if hyp(D + U + [p], lines, w2): U.append(p); w = w2
    if len(U) < 2: continue
    pts = D + U; G = Geo(pts, C.lines_w(pts, lines, w), w)
    E = graph(pts, G.lines, w); edges += sum(len(v) for v in E.values())//2
    if not C.hyp_U(pts, lines, w): notU += 1
    cert, why = build(G, D, forest_order(E), "dilated")
    if cert is None or not check_ideal(cert.mons, target_h(G))[0]:
        fails += 1; print("FALLA", why, q, pts, w); continue
    done += 1
print("U4 verificados", done, "fallas", fails, "aristas", edges, "fuera de U", notU)
