# Cubrimiento por camaras: una corrida por clase de orden de pesos de R (modulo el estabilizador del patron).
import itertools, sys, time, json, math
import z3
from cubrir import *
from arena import find_A2
from fichas2 import merge_patterns

def stabilizer(k, rl, pat):
    """Permutaciones de R que preservan las rectas de R y el conjunto de grupos fusionados."""
    lines = set(rl)
    groups = set(frozenset(rl[i] for i in g) for g in pat)
    G = []
    for pm in itertools.permutations(range(k)):
        img = lambda l: frozenset(pm[x] for x in l)
        if set(img(l) for l in lines) != lines: continue
        if set(frozenset(img(l) for l in g) for g in groups) != groups: continue
        G.append(pm)
    return G

def chamber_reps(k, G):
    """Un representante por orbita de ordenes de pesos (tuplas: de mas pesado a mas liviano)."""
    seen = set(); reps = []
    for o in itertools.permutations(range(k)):
        if o in seen: continue
        reps.append(o)
        for g in G:
            seen.add(tuple(g[x] for x in o))
    return reps

def pattern_classes(k, rl):
    """Clases de patrones de fusion modulo los automorfismos de la estructura de R."""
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

def cover_chamber(conf, order, families, log, tmax, tag):
    k, nh = conf.k, conf.nh
    xs = [z3.Real("r%d" % i) for i in range(k)] + [z3.Real("h%d" % i) for i in range(nh)]
    sol = z3.Solver()
    for x in xs: sol.add(x > 0)
    for i in range(k - 1): sol.add(xs[order[i]] >= xs[order[i + 1]])
    cons = []; stats = {}; t0 = time.time(); tz = 0.0
    while True:
        t1 = time.time(); r = sol.check(); tz += time.time() - t1
        if r != z3.sat:
            log("%s CUBIERTO %d %s seg %.1f (z3 %.1f) %s" % (tag, len(cons), stats, time.time() - t0, tz, r))
            return (r == z3.unsat), cons
        md = sol.model()
        vals = [md.eval(x, model_completion=True).as_fraction() for x in xs]
        den = 1
        for v in vals: den = den * v.denominator // math.gcd(den, v.denominator)
        w = [int(v * den) for v in vals]
        g = 0
        for v in w: g = math.gcd(g, v)
        w = [v // g for v in w]
        if sum(w) >= 2 ** 50:
            log("%s PESOS ENORMES %s" % (tag, w)); return None, cons
        found = None
        for fam in families:
            found = fam(conf, w)
            if found: break
        if not found:
            log("%s SIN CONSTRUCCION en %s tras %d %s" % (tag, w, len(cons), stats))
            return False, (w, cons)
        desc, cone = found
        assert in_cone(cone, w)
        cone = [v for v in cone if any(c < 0 for c in v)]
        cons.append((desc, cone)); stats[desc[0]] = stats.get(desc[0], 0) + 1
        sol.add(z3.Or([z3.Sum([c * x for c, x in zip(v, xs) if c]) < 0 for v in cone]) if cone else z3.BoolVal(False))
        if len(cons) % 200 == 0:
            log("%s it %d %s seg %.1f (z3 %.1f)" % (tag, len(cons), stats, time.time() - t0, tz))
        if time.time() - t0 > tmax:
            log("%s TIEMPO agotado %d %s" % (tag, len(cons), stats)); return None, cons

def run_class(name, k, rl, pat, tmax, out_prefix, log):
    host, nh = hosts_from_groups(len(rl), pat)
    conf = Conf(k, rl, host, nh)
    G = stabilizer(k, rl, pat)
    reps = chamber_reps(k, G)
    log("== %s: fusiones %s anfitriones %d estabilizador %d camaras %d" % (name, [tuple(tuple(sorted(rl[i])) for i in g) for g in pat], nh, len(G), len(reps)))
    allok = True; total = 0; res = []
    for ci, order in enumerate(reps):
        ok, cons = cover_chamber(conf, order, (find_A, find_C, find_A2), log, tmax, "%s camara %d/%d %s" % (name, ci + 1, len(reps), order))
        if ok is not True:
            allok = False
            res.append({"orden": order, "ok": ok})
            if ok is False:
                res[-1]["punto"] = cons[0]
            continue
        total += len(cons)
        res.append({"orden": order, "ok": True, "cons": [[repr(d), c] for d, c in cons]})
        json.dump({"nombre": name, "k": k, "rectas": [sorted(l) for l in rl], "patron": pat, "camaras": res}, open(out_prefix + ".json", "w"))
    log("== %s FIN: todo cubierto %s, construcciones %d" % (name, allok, total))
    return allok

if __name__ == "__main__":
    which = sys.argv[1]; ci = int(sys.argv[2]); tmax = float(sys.argv[3]) if len(sys.argv) > 3 else 3600
    big = {"gp4": (4, []), "gp5": (5, []), "c3a": (5, [(0, 1, 2)]), "c3b": (5, [(0, 1, 2), (0, 3, 4)]), "k1": (4, [(0, 1, 2)]), "c4": (5, [(0, 1, 2, 3)])}[which]
    k = big[0]
    rl = rlines_from_triples(k, big[1])
    cls = pattern_classes(k, rl)
    def log(s):
        print(s); sys.stdout.flush()
    if ci < 0:
        log("%s: %d clases de patrones" % (which, len(cls)))
        for i, c in enumerate(cls): log("  %d: %s" % (i, [tuple(tuple(sorted(rl[j])) for j in g) for g in c]))
        sys.exit(0)
    run_class("%s_%d" % (which, ci), k, rl, list(cls[ci]), tmax, "cert_%s_%d" % (which, ci), log)
