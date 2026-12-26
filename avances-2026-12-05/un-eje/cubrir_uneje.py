# Cubrimiento exacto con z3 solo con pilas de 1 eje (Conjetura A literal), para una camara de una configuracion gp5.
# Familias:
#   OM   pila de recta fija (sigma, omega): borra solo R.
#   LF   "primero L, despues recta fija": borra una lista P de puntos de L y despues R con la pila de recta fija (sigma, omega) de N - P.
#        Las etapas de L ordenan sus clases por una regla: rayos segun sigma (el rayo del punto que sigma borra antes va primero)
#        y la clase de L primera o ultima. La region es la UNION exacta sobre esas elecciones (programa dinamico en la formula).
#   G1   ultimo recurso: pila de 1 eje con ordenes de clases libres (buscador exhaustivo de otra IA).
# Restriccion opcional (RES=tercero): algun anfitrion pesa al menos lo que el tercer punto mas pesado de R.
#   El resto de la camara (todos los anfitriones a lo sumo el tercero) lo da el Teorema RL5g con recta fija.
# Uso: python3 cubrir_uneje.py CI ORDEN TOPE_SEG SALIDA.json.gz [RES]
import sys, os, time, math, random, json, gzip, itertools
import uneje_lib as U
from uneje_lib import z3

REGLA = [("sigma", "primero"), ("sigma", "ultimo")]

def entero(md, V, pts):
    vals = [md.eval(V[p], model_completion=True).as_fraction() for p in pts]; den = 1
    for v in vals: den = den * v.denominator // math.gcd(den, v.denominator)
    w = [int(v * den) for v in vals]; gg = 0
    for x in w: gg = math.gcd(gg, x)
    return {p: x // gg for p, x in zip(pts, w)}

def hallar(g, a, rng, familias=("OM", "LF", "G1")):
    dec = sorted(g.R, key=lambda r: (-a[r], r)); sig_dec = [[r1] + [r for r in dec if r != r1] for r1 in dec]
    todas = sig_dec + [list(s) for s in itertools.permutations(g.R) if list(s) not in sig_dec]
    if "OM" in familias:
        h = U.RF.buscar_omega(g, a, iteraciones=1500, rng=rng, sigmas=sig_dec)
        if h: return {"familia": "OM", "sigma": h[0], "omega": h[1]}
    if "LF" in familias:
        heavy = sorted(g.L, key=lambda u: (-a[u], u))
        for p in range(1, len(g.L) + 1):
            h = U.buscar_LFr(g, a, heavy[:p], todas, rng, REGLA, 400)
            if h: h["familia"] = "LF"; return h
    if "OM" in familias:
        h = U.RF.buscar_omega(g, a, iteraciones=800, rng=rng, sigmas=todas[5:])
        if h: return {"familia": "OM", "sigma": h[0], "omega": h[1]}
    if "G1" in familias:
        sys.path.insert(0, os.path.join(U.AQUI, "..", "cubrimiento"))
        from gp5_4_ag_buscar import search
        import cubrir_1eje as C1
        rr = search(g, a, sigmas=C1.candidatos(g, a, rng))
        if rr:
            return {"familia": "G1", "orden": list(rr[0][0]), "filas": [list(pi) for _, pi in rr[0][1]]}
    return None

def etapas(g, c):
    if c["familia"] == "OM":
        return c["sigma"], U.filas_om(g, c["sigma"], c["omega"])
    return c["orden"], c["filas"]

def formula(g, c, V, a):
    if c["familia"] == "OM": return U.formula_pila(U.filas_om(g, c["sigma"], c["omega"]), c["sigma"], V)
    if c["familia"] == "LF": return U.formula_LFr(g, c, REGLA, V, a)
    return U.formula_pila(c["filas"], c["orden"], V)

def cubrir(ci, orden, tope, res=None, log=print, familias=("OM", "LF", "G1")):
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
        a = entero(sol.model(), V, g.points)
        c = hallar(g, a, rng, familias)
        if c is None:
            log("conf %d orden %s: SIN PILA HALLADA en %s (%d construcciones %s)" % (ci, orden, a, len(cons), cuenta))
            return "sin", cons, a
        ordn, filas = etapas(g, c); ok, msg = U.chequear(g, a, ordn, filas); assert ok, msg
        F = formula(g, c, V, a)
        chk = z3.Solver(); chk.add(F)
        for p in g.points: chk.add(V[p] == a[p])
        assert chk.check() == z3.sat, "la region no contiene a la muestra"
        sol.add(z3.Not(F))
        c2 = {"familia": c["familia"], "muestra": a}
        if c["familia"] in ("OM", "LF"): c2.update({"sigma": c["sigma"], "omega": [str(x) for x in c["omega"]]})
        if c["familia"] == "LF": c2["P"] = c["P"]; c2["regla"] = REGLA
        if c["familia"] == "G1": c2.update({"orden": c["orden"], "filas": [[sorted(cl) for cl in f] for f in c["filas"]]})
        cons.append(c2); cuenta[c["familia"]] += 1
        if len(cons) % 25 == 0: log("   ... %d construcciones %s, %.0f s (z3 %.0f s)" % (len(cons), cuenta, time.time() - t0, tz))

if __name__ == "__main__":
    ci, orden, tope, salida = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4]
    res = sys.argv[5] if len(sys.argv) > 5 and sys.argv[5] != "-" else None
    fam = tuple(sys.argv[6].split(",")) if len(sys.argv) > 6 else ("OM", "LF", "G1")
    est, cons, punto = cubrir(ci, orden, tope, res, log=lambda s: print(s, flush=True), familias=fam)
    with gzip.open(salida, "wt") as fh:
        json.dump({"ci": ci, "orden": orden, "restriccion": res, "familias": fam, "estado": est, "punto": punto, "construcciones": cons}, fh, default=str)
