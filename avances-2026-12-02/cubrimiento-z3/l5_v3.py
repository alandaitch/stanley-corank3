# v3: cada construccion aporta su region EXACTA de validez (formula z3), no un solo cono.
#  - Pila (A o A2): Lema 4 exacto: para cada corte l' de pi_{s+1} existe un corte l de pi_s con l' <= l <= l' + delta.
#  - W2 (C): pila exacta + ventanas: algun prefijo del orden fijo de rayos cae en [C_s, C_s + f_s] (y [C_s, C_s + u_s]).
import itertools, sys, time, json, math
import z3
from cubrir import *
from arena import find_A2, class_forms
from l5_v2 import stabilizer, chamber_reps, pattern_classes

def zf(v, xs):
    return z3.Sum([c * x for c, x in zip(v, xs) if c]) if any(v) else z3.RealVal(0)

def stack_valid(conf, sg, orders, xs):
    W = class_forms(conf, sg)
    parts = []
    for s in range(len(sg) - 1):
        d = form(conf, rs=[sg[s + 1]])
        cs = []; acc = form(conf)
        for x in orders[s][:-1]:
            acc = add(acc, W[s][x]); cs.append(acc)
        acc = form(conf)
        for x in orders[s + 1][:-1]:
            acc = add(acc, W[s + 1][x])
            alts = []
            for c in cs:
                lo = sub(c, acc); hi = sub(add(acc, d), c)
                if all(v >= 0 for v in lo) and all(v >= 0 for v in hi):
                    alts = None; break          # siempre valido
                if all(v <= 0 for v in lo) and any(v < 0 for v in lo): continue   # nunca (salvo borde)
                if all(v <= 0 for v in hi) and any(v < 0 for v in hi): continue
                alts.append(z3.And(zf(lo, xs) >= 0, zf(hi, xs) >= 0))
            if alts is None: continue
            parts.append(z3.Or(alts) if alts else z3.BoolVal(False))
    return parts

def ray_order(ray_forms, masks, w):
    order = []
    for msk in masks:
        new = [i for i in range(len(ray_forms)) if msk >> i & 1 and i not in order]
        order += sorted(new, key=lambda i: ev(ray_forms[i], w))
    order += sorted([i for i in range(len(ray_forms)) if i not in order], key=lambda i: ev(ray_forms[i], w))
    return order

def c_data(conf, p1, p2):
    rest = [q for q in range(conf.k) if q not in (p1, p2)]
    k0_host = conf.pos(p1, p2)
    k0_pts = [q for q in rest if conf.L[p1][q] == conf.L[p1][p2]]
    rays2 = rays(conf, p2, rest, excl_host=k0_host, excl_pts=k0_pts)
    rays1 = rays(conf, p1, rest, excl_host=k0_host, excl_pts=k0_pts)
    return rest, rays2, rays1

def c_valid(conf, p1, p2, sg, om, ord2, ord1, xs):
    rest, rays2, rays1 = c_data(conf, p1, p2)
    parts = stack_valid(conf, sg, [om] * len(sg), xs)
    sd = stage_data(conf, sg, om)
    pre2 = []; acc = form(conf)
    for i in ord2:
        acc = add(acc, rays2[i]); pre2.append(acc)
    pre1 = []; acc = form(conf)
    for i in ord1:
        acc = add(acc, rays1[i]); pre1.append(acc)
    for (C, f, u) in sd:
        parts.append(z3.Or([z3.And(zf(sub(M, C), xs) >= 0, zf(sub(add(C, f), M), xs) >= 0) for M in pre2]))
        parts.append(z3.Or([z3.And(zf(sub(Lr, C), xs) >= 0, zf(sub(add(C, u), Lr), xs) >= 0) for Lr in pre1]))
    return parts

def normalize(conf, found, w):
    """Devuelve la descripcion estructurada (dict) de una construccion hallada."""
    desc, cone = found
    if desc[0] == "A":
        return {"t": "P", "sigma": list(desc[1]), "ordenes": [list(desc[2])] * conf.k}
    if desc[0] == "A2":
        return {"t": "P", "sigma": list(desc[1]), "ordenes": [list(o) for o in desc[2]]}
    _, (p1, p2), sg, om, ch2, ch1 = desc
    rest, rays2, rays1 = c_data(conf, p1, p2)
    return {"t": "W2", "p1": p1, "p2": p2, "sigma": list(sg), "omega": list(om),
            "ord2": ray_order(rays2, ch2, w), "ord1": ray_order(rays1, ch1, w)}

def valid_parts(conf, d, xs):
    if d["t"] == "P":
        return stack_valid(conf, d["sigma"], d["ordenes"], xs)
    return c_valid(conf, d["p1"], d["p2"], d["sigma"], d["omega"], d["ord2"], d["ord1"], xs)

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
        d = normalize(conf, found, w)
        parts = valid_parts(conf, d, xs)
        cons.append(d); key = found[0][0]; stats[key] = stats.get(key, 0) + 1
        sol.add(z3.Not(z3.And(parts)) if parts else z3.BoolVal(False))
        if len(cons) % 100 == 0:
            log("%s it %d %s seg %.1f (z3 %.1f)" % (tag, len(cons), stats, time.time() - t0, tz))
        if time.time() - t0 > tmax:
            log("%s TIEMPO agotado %d %s" % (tag, len(cons), stats)); return None, cons

def run_class(name, k, rl, pat, tmax, out_prefix, log, only=None):
    host, nh = hosts_from_groups(len(rl), pat)
    conf = Conf(k, rl, host, nh)
    G = stabilizer(k, rl, pat)
    reps = chamber_reps(k, G)
    log("== %s: fusiones %s anfitriones %d estabilizador %d camaras %d" % (name, [tuple(tuple(sorted(rl[i])) for i in g) for g in pat], nh, len(G), len(reps)))
    allok = True; total = 0; res = []
    for ci, order in enumerate(reps):
        if only is not None and ci not in only: continue
        ok, cons = cover_chamber(conf, order, (find_A, find_C, find_A2), log, tmax, "%s camara %d/%d %s" % (name, ci + 1, len(reps), order))
        if ok is not True:
            allok = False
            res.append({"orden": list(order), "ok": ok, "punto": (cons[0] if ok is False else None)})
        else:
            total += len(cons)
            res.append({"orden": list(order), "ok": True, "cons": cons})
        json.dump({"nombre": name, "k": k, "rectas": [sorted(l) for l in rl], "anfitrion": host, "patron": [list(g) for g in pat], "camaras": res}, open(out_prefix + ".json", "w"))
    log("== %s FIN: todo cubierto %s, construcciones %d" % (name, allok, total))
    return allok

STRUCT = {"gp4": (4, []), "gp5": (5, []), "c3a": (5, [(0, 1, 2)]), "c3b": (5, [(0, 1, 2), (0, 3, 4)]), "k1": (4, [(0, 1, 2)]), "c4": (5, [(0, 1, 2, 3)])}
if __name__ == "__main__":
    which = sys.argv[1]; ci = int(sys.argv[2]); tmax = float(sys.argv[3]) if len(sys.argv) > 3 else 3600
    k, big = STRUCT[which]
    rl = rlines_from_triples(k, big)
    cls = pattern_classes(k, rl)
    def log(s):
        print(s); sys.stdout.flush()
    run_class("%s_%d" % (which, ci), k, rl, list(cls[ci]), tmax, "cert3_%s_%d" % (which, ci), log)
