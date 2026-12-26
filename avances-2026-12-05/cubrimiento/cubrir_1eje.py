# Cubrimiento exacto con pilas de 1 eje solamente (Conjetura A literal). No usa la familia D.
# Familias:
#   OM   pila de recta fija (borra solo R).
#   G1   pila anidada general: borra puntos de L y de R en un orden cualquiera, hasta que el resto sea colineal.
#        Se prueban ordenes candidatos y el buscador exhaustivo de otra IA halla los ordenes de clases.
# Region de las dos: Lema 4 exacto entre etapas seguidas.
# Uso: python3 cubrir_1eje.py TIPO INDICE_DE_CONFIGURACION ORDEN [TOPE]
import z3, itertools, sys, os, time, math, random, json
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import cubrir_rl as C
from cubrir_rl import GeoRL, filas_om, buscar_omega, formula_pila
from gp5_4_ag_lib import check_1axis
from gp5_4_ag_buscar import search

def truncar(g, orden):
    """Corta el orden de borrado cuando el resto queda colineal. Devuelve None si no es una pila valida."""
    Q = set(g.points); out = []
    for p in orden:
        if not g.rank3(Q): break
        out.append(p); Q.discard(p)
    return out if not g.rank3(Q) else None

def candidatos(g, a, rng):
    L = sorted(g.L, key=lambda u: (-a[u], u)); R = sorted(g.R, key=lambda r: (-a[r], r)); todos = sorted(g.points, key=lambda p: (-a[p], p))
    vistos = set(); out = []
    def agrega(orden):
        t = truncar(g, orden)
        if t is not None and tuple(t) not in vistos: vistos.add(tuple(t)); out.append(t)
    for p in todos: agrega([p] + [q for q in todos if q != p])                 # peso decreciente, con cualquier primer punto
    for j in range(1, len(L) + 1):                                             # los j puntos mas pesados de L primero, despues R
        for r1 in R: agrega(L[:j] + [r1] + [r for r in R if r != r1] + L[j:])
        agrega(L[:j] + R + L[j:])
    for r1 in R:                                                               # un punto de L metido en el orden de R
        base = [r1] + [r for r in R if r != r1]
        for u in L:
            for t in range(len(base) + 1): agrega(base[:t] + [u] + base[t:] + [v for v in L if v != u])
    for _ in range(30):
        o = todos[:]; rng.shuffle(o); agrega(o)
    return out

def cubrir_config(k, largas, pos, nfree, orden, tope, log=print, nombre="config"):
    g = GeoRL(k, largas, pos, nfree); rng = random.Random(1)
    V = {p: z3.Real(p) for p in g.points}; sol = z3.Solver()
    for p in g.points: sol.add(V[p] > 0)
    o = [g.R[int(ch)] for ch in orden]
    for i in range(k - 1): sol.add(V[o[i]] >= V[o[i + 1]])
    cons = []; cuenta = {"OM": 0, "G1": 0}; t0 = time.time()
    while True:
        if time.time() - t0 > tope:
            log("%s orden %s: CORTADO por tope; construcciones %d %s" % (nombre, orden, len(cons), cuenta)); return False, cons
        if sol.check() != z3.sat:
            log("%s orden %s: CUBIERTO en 1 eje; construcciones %d %s; %.0f s" % (nombre, orden, len(cons), cuenta, time.time() - t0)); return True, cons
        md = sol.model(); vals = [md.eval(V[p], model_completion=True).as_fraction() for p in g.points]
        den = 1
        for v in vals: den = den * v.denominator // math.gcd(den, v.denominator)
        w = [int(v * den) for v in vals]; gg = 0
        for x in w: gg = math.gcd(gg, x)
        a = {p: x // gg for p, x in zip(g.points, w)}
        dec = sorted(g.R, key=lambda r_: (-a[r_], r_)); sig_dec = [[r1] + [r_ for r_ in dec if r_ != r1] for r1 in dec]
        hall = buscar_omega(g, a, 2500, rng, sig_dec)
        if hall is not None:
            sigma, om = hall; filas = filas_om(g, sigma, om); fam = "OM"
        else:
            rr = search(g, a, sigmas=candidatos(g, a, rng))
            if not rr:
                otras = [list(s) for s in itertools.permutations(g.R) if list(s) not in sig_dec]
                rr = search(g, a, sigmas=otras)
            if not rr:
                log("%s orden %s: SIN PILA DE 1 EJE HALLADA en %s (construcciones hasta ahi: %d %s)" % (nombre, orden, a, len(cons), cuenta)); return False, cons
            sigma = list(rr[0][0]); filas = [list(pi) for _, pi in rr[0][1]]; fam = "G1"
        ok, msg = check_1axis(g, a, list(zip(sigma, filas))); assert ok, msg
        F = formula_pila(filas, sigma, V); cons.append({"familia": fam, "sigma": sigma, "filas": [[sorted(cl) for cl in f] for f in filas], "muestra": a}); cuenta[fam] += 1
        chk = z3.Solver(); chk.add(F)
        for p in g.points: chk.add(V[p] == a[p])
        assert chk.check() == z3.sat
        sol.add(z3.Not(F))
        if len(cons) % 100 == 0: log("   ... %d construcciones %s, %.0f s" % (len(cons), cuenta, time.time() - t0))

if __name__ == "__main__":
    tipo, ci, orden = sys.argv[1], int(sys.argv[2]), sys.argv[3]; tope = int(sys.argv[4]) if len(sys.argv) > 4 else 600
    k, largas, reps, camaras = C.configuraciones(tipo); M, S = reps[ci]
    pos = [[e[0], e[1]] for e in M] + [[l] for l in S]; nfree = max(0, 2 - len(pos))
    ok, cons = cubrir_config(k, largas, pos, nfree, orden, tope, log=lambda s: print(s, flush=True), nombre="%s_%d" % (tipo, ci))
    import gzip
    for c in cons: c.pop("muestra", None)
    with gzip.open(os.path.join(AQUI, "cert_1eje_%s_%d_%s.json.gz" % (tipo, ci, orden)), "wt") as fh:
        json.dump({"tipo": tipo, "ci": ci, "pos": pos, "nfree": nfree, "orden": orden, "cubierto": ok, "construcciones": cons}, fh, default=str)
