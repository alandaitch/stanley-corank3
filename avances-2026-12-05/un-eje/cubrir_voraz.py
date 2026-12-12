# Igual que cubrir_uneje.py, con eleccion voraz: en cada punto de z3 junta varias construcciones validas
# (recta fija y LF con distintos P y sigma) y se queda con la que cubre mas puntos de una nube alrededor del punto.
# La nube solo sirve para elegir. La prueba es la respuesta unsat de z3 con las regiones exactas.
# Uso: python3 cubrir_voraz.py CI ORDEN TOPE_SEG SALIDA.json.gz [RES] [PRESUPUESTO_SEG]
import sys, os, time, random, json, gzip, itertools, math
import uneje_lib as U
from uneje_lib import z3
import cubrir_uneje as CU

def nube(g, o, a, res, rng, m=300):
    out = []; anf = [u for u in g.L if u.startswith("u")]
    while len(out) < m:
        s = rng.choice((0.1, 0.25, 0.5))
        b = {p: max(1, int(round(10**4 * a[p] * math.exp(rng.uniform(-s, s))))) for p in g.points}   # enteros: aritmetica exacta
        vals = sorted((b[r] for r in o), reverse=True)
        for r, v in zip(o, vals): b[r] = v
        if res and not any(b[u] >= b[o[{"segundo": 1, "tercero": 2, "cuarto": 3}[res]]] for u in anf): continue
        out.append(b)
    return out

def candidatos(g, a, rng, presupuesto):
    t0 = time.time(); out = []
    dec = sorted(g.R, key=lambda r: (-a[r], r)); sig_dec = [[r1] + [r for r in dec if r != r1] for r1 in dec]
    todas = sig_dec + [list(s) for s in itertools.permutations(g.R) if list(s) not in sig_dec]
    for s in sig_dec:
        h = U.RF.buscar_omega(g, a, iteraciones=800, rng=rng, sigmas=[s])
        if h: out.append({"familia": "OM", "sigma": h[0], "omega": h[1]})
    heavy = sorted(g.L, key=lambda u: (-a[u], u))
    Ps = [tuple(heavy[:p]) for p in range(1, len(g.L) + 1)]
    for p in (2, 3):                                  # variantes: otro orden de los p mas pesados
        for perm in itertools.permutations(heavy[:p]):
            if perm != tuple(heavy[:p]): Ps.append(perm)
    for P in Ps:
        if time.time() - t0 > presupuesto and out: break
        n = 0
        for s in todas:
            if time.time() - t0 > presupuesto and out: break
            h = U.buscar_LFr(g, a, list(P), [s], rng, CU.REGLA, 250)
            if h:
                h["familia"] = "LF"; out.append(h); n += 1
                if n >= 2: break
    if not out:
        h = U.RF.buscar_omega(g, a, iteraciones=800, rng=rng, sigmas=todas[5:])
        if h: out.append({"familia": "OM", "sigma": h[0], "omega": h[1]})
    if not out:
        c = CU.hallar(g, a, rng, ("G1",))
        if c: out.append(c)
    return out

def cubrir(ci, orden, tope, res=None, presupuesto=4.0, log=print):
    g, pos, nfree = U.geo(ci); rng = random.Random(1)
    V = {p: z3.Real(p) for p in g.points}; sol = z3.Solver()
    for p in g.points: sol.add(V[p] > 0)
    o = [g.R[int(ch)] for ch in orden]
    for i in range(len(o) - 1): sol.add(V[o[i]] >= V[o[i + 1]])
    anf = [u for u in g.L if u.startswith("u")]
    if res == "tercero": sol.add(z3.Or([V[u] >= V[o[2]] for u in anf]))
    cons = []; cuenta = {"OM": 0, "LF": 0, "G1": 0}; t0 = time.time(); tz = 0.0
    while True:
        if time.time() - t0 > tope:
            log("conf %d orden %s: CORTADO por tope; %d construcciones %s; %.0f s (z3 %.0f s)" % (ci, orden, len(cons), cuenta, time.time() - t0, tz))
            return "tope", cons, None
        t1 = time.time(); r = sol.check(); tz += time.time() - t1
        if r != z3.sat:
            est = "unsat" if r == z3.unsat else "unknown"
            log("conf %d orden %s: CUBIERTO en 1 eje (%s); %d construcciones %s; %.0f s (z3 %.0f s)" % (ci, orden, est, len(cons), cuenta, time.time() - t0, tz))
            return est, cons, None
        a = CU.entero(sol.model(), V, g.points)
        cands = candidatos(g, a, rng, presupuesto)
        if not cands:
            log("conf %d orden %s: SIN PILA HALLADA en %s (%d construcciones %s)" % (ci, orden, a, len(cons), cuenta))
            return "sin", cons, a
        nb = nube(g, o, a, res, rng); mejor = None
        for c in cands:
            pre = U.pre_LF(g, c, CU.REGLA, a) if c["familia"] == "LF" else U.pre_OM(g, c)
            sc = sum(1 for b in nb if U.vale(g, c, pre, b))
            if mejor is None or sc > mejor[0]: mejor = (sc, c)
        c = mejor[1]
        ordn, filas = CU.etapas(g, c); ok, msg = U.chequear(g, a, ordn, filas); assert ok, msg
        F = CU.formula(g, c, V, a)
        chk = z3.Solver(); chk.add(F)
        for p in g.points: chk.add(V[p] == a[p])
        assert chk.check() == z3.sat, "la region no contiene a la muestra"
        sol.add(z3.Not(F))
        c2 = {"familia": c["familia"], "muestra": a, "nube": mejor[0], "candidatos": len(cands)}
        if c["familia"] in ("OM", "LF"): c2.update({"sigma": c["sigma"], "omega": [str(x) for x in c["omega"]]})
        if c["familia"] == "LF": c2["P"] = c["P"]; c2["regla"] = CU.REGLA
        if c["familia"] == "G1": c2.update({"orden": c["orden"], "filas": [[sorted(cl) for cl in f] for f in c["filas"]]})
        cons.append(c2); cuenta[c["familia"]] += 1
        if len(cons) % 25 == 0: log("   ... %d construcciones %s, %.0f s (z3 %.0f s)" % (len(cons), cuenta, time.time() - t0, tz))

if __name__ == "__main__":
    ci, orden, tope, salida = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4]
    res = sys.argv[5] if len(sys.argv) > 5 and sys.argv[5] != "-" else None
    pres = float(sys.argv[6]) if len(sys.argv) > 6 else 4.0
    est, cons, punto = cubrir(ci, orden, tope, res, pres, log=lambda s: print(s, flush=True))
    with gzip.open(salida, "wt") as fh:
        json.dump({"ci": ci, "orden": orden, "restriccion": res, "estado": est, "punto": punto, "regla": CU.REGLA, "construcciones": cons}, fh, default=str)
