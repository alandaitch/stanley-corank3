# Busca realizaciones enteras chicas (modelo: R en posicion general, haz horizontal) para las clases realizables.
# Uso: python3 realizar_enteros.py  -> escribe tabla_realizaciones.json
import itertools, sys, json, os
import z3
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento-z3"))
from fichas2 import rlines_from_triples
from realizar_lr import pattern_classes, mx, mn

def realizar_int(k, rl, pat, cota):
    a = [z3.Int("a%d" % i) for i in range(k)]
    b = [z3.Int("b%d" % i) for i in range(k)]
    be = [b[i] - a[i] for i in range(k)]
    s = z3.Solver(); s.set("timeout", 120000)
    for i in range(k): s.add(a[i] >= 0, a[i] <= cota, b[i] >= 0, b[i] <= cota)
    s.add(z3.Distinct(*a), z3.Distinct(*b), z3.Distinct(*be))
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
    if s.check() != z3.sat: return None
    m = s.model()
    A = [m.eval(x).as_long() for x in a]; B = [m.eval(x).as_long() for x in b]
    H = [m.eval(y).as_long() for y in Y]
    return A, B, H

if __name__ == "__main__":
    tabla = []
    for which, k, big in [("gp4", 4, []), ("k1", 4, [(0, 1, 2)]), ("gp5", 5, []), ("c3a", 5, [(0, 1, 2)]), ("c3b", 5, [(0, 1, 2), (0, 3, 4)])]:
        rl = rlines_from_triples(k, big)
        cls = pattern_classes(k, rl)
        for ci, pat in enumerate(cls):
            sol = None
            for cota in range(4, 16):
                sol = realizar_int(k, rl, pat, cota)
                if sol: break
            desc = [[sorted(rl[j]) for j in g] for g in pat]
            if sol:
                A, B, H = sol
                print("%s clase %d: apices %s alturas %s (cota %d)" % (which, ci, list(zip(A, B)), H, cota))
                tabla.append({"tipo": which, "clase": ci, "k": k, "rectas_R": [sorted(l) for l in rl], "fusiones": desc,
                              "apices": [[x, y] for x, y in zip(A, B)], "alturas": H})
            else:
                print("%s clase %d: sin realizacion entera con coordenadas <= 15 (fusiones %s)" % (which, ci, desc))
            sys.stdout.flush()
    json.dump(tabla, open(os.path.join(AQUI, "tabla_realizaciones.json"), "w"), indent=1)
    print("realizaciones:", len(tabla))
