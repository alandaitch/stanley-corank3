# Camaras de k = 7 sin solucion uniforme: cubrimiento perezoso solo con fichas (pesos de R, 7 dimensiones).
import itertools, math, sys, time, json
import numpy as np
import z3
from fichas import line_of, hosts_from_groups
from fichas2 import rlines_from_triples
k = 7
rl = rlines_from_triples(k, [])
n = len(rl)
idx = {l: i for i, l in enumerate(rl)}
Lidx = [[line_of(rl, p, q) if p != q else -1 for q in range(k)] for p in range(k)]
E = lambda a, b: idx[frozenset((a, b))]
pat = [(E(0,1), E(2,3), E(4,5)), (E(0,2), E(1,3), E(4,6))]
host, nh = hosts_from_groups(n, pat)

def deltas(sg):
    S = k - 1
    d = np.zeros((nh, S, k), dtype=np.int64)
    for s in range(S):
        for t in range(s + 1, k): d[host[Lidx[sg[s]][sg[t]]], s, sg[t]] += 1
        for t in range(s + 2, k): d[host[Lidx[sg[s + 1]][sg[t]]], s, sg[t]] -= 1
    return d

def solve_num(sg, w):
    """Devuelve omega (lista) o None. Busqueda por niveles con pesos concretos."""
    S = k - 1
    dc = deltas(sg)
    delta = dc @ np.array(w, dtype=np.int64)       # (nh, S)
    win = np.array([w[sg[s + 1]] for s in range(S)], dtype=np.int64)
    masks = np.array([0], dtype=np.int64); D = np.zeros((1, S), dtype=np.int64); parents = []
    for level in range(nh):
        nm = []; nd = []; npar = []; nx = []
        for x in range(nh):
            sel = np.nonzero((masks >> x) & 1 == 0)[0]
            if len(sel) == 0: continue
            d2 = D[sel] + delta[x][None, :]
            ok = ((d2 >= 0) & (d2 <= win[None, :])).all(axis=1)
            if ok.any():
                nm.append(masks[sel[ok]] | (1 << x)); nd.append(d2[ok]); npar.append(sel[ok]); nx.append(np.full(int(ok.sum()), x))
        if not nm: return None
        nm = np.concatenate(nm); nd = np.concatenate(nd); npar = np.concatenate(npar); nx = np.concatenate(nx)
        um, first = np.unique(nm, return_index=True)
        parents.append((npar[first], nx[first])); masks = um; D = nd[first]
    order = []; i = 0
    for level in range(nh - 1, -1, -1):
        par, xs = parents[level]; order.append(int(xs[i])); i = int(par[i])
    return order[::-1]

def cone_of(sg, om):
    dc = deltas(sg)
    cone = []
    for s in range(k - 1):
        acc = np.zeros(k, dtype=np.int64)
        for x in om[:-1]:
            acc = acc + dc[x, s]
            up = -acc.copy(); up[sg[s + 1]] += 1
            for v in (acc, up):
                if (v < 0).any(): cone.append([int(c) for c in v])
    return cone

res = {}
for order in [(5, 6, 0, 1, 2, 3, 4), (5, 6, 0, 1, 3, 2, 4), (5, 6, 0, 2, 1, 3, 4), (5, 6, 0, 2, 3, 1, 4)]:
    xs = [z3.Real("r%d" % i) for i in range(k)]
    sol = z3.Solver()
    for x in xs: sol.add(x > 0)
    for i in range(k - 1): sol.add(xs[order[i]] >= xs[order[i + 1]])
    cons = []; t0 = time.time()
    while True:
        if sol.check() != z3.sat:
            print("camara", order, "CUBIERTA con", len(cons), "soluciones de fichas, seg %.0f" % (time.time() - t0)); break
        md = sol.model()
        vals = [md.eval(x, model_completion=True).as_fraction() for x in xs]
        den = 1
        for v in vals: den = den * v.denominator // math.gcd(den, v.denominator)
        w = [int(v * den) for v in vals]
        found = None
        cands = [tuple([f] + [p for p in order if p != f]) for f in order[::-1]]
        for sg in cands + [s for s in itertools.permutations(range(k)) if s not in cands]:
            om = solve_num(sg, w)
            if om is not None: found = (sg, om); break
        if found is None:
            print("camara", order, "SIN SOLUCION DE FICHAS en pesos", w, "tras", len(cons)); break
        sg, om = found
        cone = cone_of(sg, om)
        assert all(sum(c * x for c, x in zip(v, w)) >= 0 for v in cone)
        cons.append([list(sg), om])
        sol.add(z3.Or([z3.Sum([c * x for c, x in zip(v, xs) if c]) < 0 for v in cone]) if cone else z3.BoolVal(False))
    res[str(order)] = cons
    sys.stdout.flush()
json.dump({"anfitrion": host, "camaras": res}, open("g7_sub.json", "w"))
