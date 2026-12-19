# Realizabilidad tropical de N = L ∪ R con L como haz de rectas horizontales.
# Para cada clase de patrones de fusion busca apices (a_i, b_i) de R con z3.
# Altura del cruce de p y q: y = max(a_p, a_q) + min(beta_p, beta_q), con beta = b - a.
# Abscisa del cruce: x = max(b_p, b_q) - max(beta_p, beta_q).
# Uso: python3 realizar_lr.py <gp4|gp5|gp6|k1|c3a|c3b|c4> [seg]
import itertools, sys, json, os
import z3
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento-z3"))
from fichas2 import merge_patterns, rlines_from_triples

def pattern_classes(k, rl):
    lines = set(rl)
    auts = [pm for pm in itertools.permutations(range(k)) if set(frozenset(pm[x] for x in l) for l in lines) == lines]
    idx = {l: i for i, l in enumerate(rl)}
    classes = {}
    for p in merge_patterns(rl):
        best = None
        for pm in auts:
            img = tuple(sorted(tuple(sorted(idx[frozenset(pm[x] for x in rl[i])] for i in g)) for g in p))
            if best is None or img < best: best = img
        classes.setdefault(best, best)
    return sorted(classes, key=lambda z: (len(z), z))

def mx(u, v): return z3.If(u >= v, u, v)
def mn(u, v): return z3.If(u <= v, u, v)

def realizar(k, rl, pat, tmax=60):
    a = [z3.Real("a%d" % i) for i in range(k)]
    be = [z3.Real("be%d" % i) for i in range(k)]
    b = [a[i] + be[i] for i in range(k)]
    s = z3.Solver(); s.set("timeout", int(tmax * 1000))
    s.add(z3.Distinct(*a), z3.Distinct(*be), z3.Distinct(*b))
    def cruce(p, q):
        return (mx(b[p], b[q]) - mx(be[p], be[q]), mx(a[p], a[q]) + mn(be[p], be[q]))
    X = []; Y = []
    for l in rl:
        pts = sorted(l)
        x0, y0 = cruce(pts[0], pts[1])
        for p, q in itertools.combinations(pts, 2):
            if (p, q) != (pts[0], pts[1]):
                x1, y1 = cruce(p, q)
                s.add(x1 == x0, y1 == y0)
        X.append(x0); Y.append(y0)
    n = len(rl)
    for i in range(n):
        for j in range(i + 1, n):
            s.add(z3.Or(X[i] != X[j], Y[i] != Y[j]))
    grp = {}
    for gi, g in enumerate(pat):
        for i in g: grp[i] = gi
    nx = len(pat)
    for i in range(n):
        if i not in grp:
            grp[i] = nx; nx += 1
    for i in range(n):
        for j in range(i + 1, n):
            if grp[i] == grp[j]: s.add(Y[i] == Y[j])
            else: s.add(Y[i] != Y[j])
    r = s.check()
    if r != z3.sat:
        return str(r), None
    m = s.model()
    val = lambda e: m.eval(e, model_completion=True).as_fraction()
    return "sat", ([val(x) for x in a], [val(x) for x in b], [val(y) for y in Y])

if __name__ == "__main__":
    which = sys.argv[1]; tmax = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    big = {"gp4": (4, []), "gp5": (5, []), "gp6": (6, []), "c3a": (5, [(0, 1, 2)]), "c3b": (5, [(0, 1, 2), (0, 3, 4)]),
           "k1": (4, [(0, 1, 2)]), "c4": (5, [(0, 1, 2, 3)]), "c3_6": (6, [(0, 1, 2)]), "c33": (6, [(0, 1, 2), (3, 4, 5)])}[which]
    k = big[0]
    rl = rlines_from_triples(k, big[1])
    cls = pattern_classes(k, rl)
    out = []
    nsat = 0
    for ci, pat in enumerate(cls):
        res, sol = realizar(k, rl, pat, tmax)
        desc = [tuple(tuple(sorted(rl[j])) for j in g) for g in pat]
        print("%s clase %d fusiones %d %s -> %s" % (which, ci, len(pat), desc, res)); sys.stdout.flush()
        if sol:
            nsat += 1
            out.append({"clase": ci, "patron": [list(g) for g in pat], "a": [str(v) for v in sol[0]], "b": [str(v) for v in sol[1]], "alturas": [str(v) for v in sol[2]]})
    print("%s: %d clases, %d realizables" % (which, len(cls), nsat))
    json.dump({"tipo": which, "k": k, "rectas": [sorted(l) for l in rl], "realizables": out}, open(os.path.join(AQUI, "real_%s.json" % which), "w"), indent=1)
