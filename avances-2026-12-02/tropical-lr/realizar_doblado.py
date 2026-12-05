# Modelo "haz doblado": los apices del haz L estan sobre una pared horizontal y = 0, x <= Tmax.
# Las rectas de R no tocan la pared. Las de arriba (b > 0, a > Tmax) ven los rayos noreste del haz (x - y = t).
# Las de abajo (b < 0, a - b > Tmax) ven los rayos sur del haz (x = t).
# Un cruce v = (x, y) de rectas de R tiene anfitrion de parametro t = x - y si y > 0, y t = x si y < 0.
# Uso: python3 realizar_doblado.py <gp4|gp5|k1|c3a|c3b> [seg]
import itertools, sys, json, os
import z3
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento-z3"))
from fichas2 import rlines_from_triples
from realizar_lr import pattern_classes, mx, mn

def realizar(k, rl, pat, tmax=60, enteros=None):
    mk = z3.Int if enteros else z3.Real
    a = [mk("a%d" % i) for i in range(k)]
    b = [mk("b%d" % i) for i in range(k)]
    be = [b[i] - a[i] for i in range(k)]
    T = mk("Tmax")
    s = z3.Solver(); s.set("timeout", int(tmax * 1000))
    if enteros:
        for i in range(k): s.add(a[i] >= -enteros, a[i] <= enteros, b[i] >= -enteros, b[i] <= enteros)
        s.add(T >= -enteros, T <= enteros)
    s.add(z3.Distinct(*a), z3.Distinct(*b), z3.Distinct(*be))
    for i in range(k):
        s.add(b[i] != 0)
        s.add(z3.If(b[i] > 0, a[i] > T, a[i] - b[i] > T))
    def cruce(p, q):
        return (mx(b[p], b[q]) - mx(be[p], be[q]), mx(a[p], a[q]) + mn(be[p], be[q]))
    X = []; Y = []; P = []
    for l in rl:
        pts = sorted(l)
        x0, y0 = cruce(pts[0], pts[1])
        for p, q in itertools.combinations(pts, 2):
            if (p, q) != (pts[0], pts[1]):
                x1, y1 = cruce(p, q)
                s.add(x1 == x0, y1 == y0)
        X.append(x0); Y.append(y0)
        s.add(y0 != 0)
        t = z3.If(y0 > 0, x0 - y0, x0)
        s.add(t <= T)
        P.append(t)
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
            if grp[i] == grp[j]: s.add(P[i] == P[j])
            else: s.add(P[i] != P[j])
    # alturas estrictas: el rayo sur del anfitrion no contiene apices de abajo; su rayo noreste no contiene apices de arriba
    for i in range(n):
        for r in range(k):
            s.add(z3.If(b[r] < 0, P[i] != a[r], P[i] != a[r] - b[r]))
    r = s.check()
    if r != z3.sat: return str(r), None
    m = s.model()
    val = lambda e: m.eval(e, model_completion=True)
    f = (lambda e: val(e).as_long()) if enteros else (lambda e: str(val(e).as_fraction()))
    return "sat", {"a": [f(x) for x in a], "b": [f(x) for x in b], "t": [f(x) for x in P], "Tmax": f(T)}

if __name__ == "__main__":
    which = sys.argv[1]; tmax = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    big = {"gp4": (4, []), "gp5": (5, []), "c3a": (5, [(0, 1, 2)]), "c3b": (5, [(0, 1, 2), (0, 3, 4)]), "k1": (4, [(0, 1, 2)])}[which]
    k = big[0]
    rl = rlines_from_triples(k, big[1])
    cls = pattern_classes(k, rl)
    out = []
    for ci, pat in enumerate(cls):
        res, sol = realizar(k, rl, pat, tmax)
        if sol:
            for cota in range(3, 14):
                r2, s2 = realizar(k, rl, pat, tmax, enteros=cota)
                if s2: sol = s2; sol["cota"] = cota; break
        desc = [tuple(tuple(sorted(rl[j])) for j in g) for g in pat]
        print("%s clase %d fusiones %d %s -> %s %s" % (which, ci, len(pat), desc, res, sol if sol else "")); sys.stdout.flush()
        if sol: out.append({"tipo": which, "clase": ci, "k": k, "rectas_R": [sorted(l) for l in rl], "fusiones": [[sorted(rl[j]) for j in g] for g in pat], "sol": sol})
    json.dump(out, open(os.path.join(AQUI, "doblado_%s.json" % which), "w"), indent=1)
    print("%s: %d clases, %d realizables (haz doblado)" % (which, len(cls), len(out)))
