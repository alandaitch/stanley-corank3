# Igual que barrer_liviano.py, para cualquier tipo de R de ../cubrimiento/cubrir_rl.py (con ternas colineales una clase lleva varias fichas).
# Hipotesis "L liviano": cada punto de L que esta sobre una recta de R pesa a lo sumo lo que pesa cada punto de R.
# Unica familia: pilas de recta fija (1 eje, (P1)), con su region exacta. 'unsat' = toda la camara liviana tiene pila de recta fija.
# Uso: python3 barrer_liviano_rl.py TIPO TRABAJADOR CANTIDAD DIR_SALIDA [TOPE_SEG]
import itertools, sys, os, json, time, gzip, math, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento"))
import z3
# Cota de los anfitriones, por la variable de entorno COTA: "ultimo" (el punto mas liviano de R; es la hipotesis "L liviano")
# o "segundo" (el segundo punto mas pesado de R; hipotesis mas debil). Con un solo punto en R las dos son ese punto.
# Tambien "tercero" y "cuarto": el tercer o el cuarto punto mas pesado de R (con menos puntos, el mas liviano).
_c = os.environ.get("COTA", "ultimo"); assert _c in ("ultimo", "segundo", "tercero", "cuarto")
def _cota(k): return -1 if _c == "ultimo" else min({"segundo": 1, "tercero": 2, "cuarto": 3}[_c], k - 1)
import cubrir_rl as C
from cubrir_rl import check_1axis, formula_pila
def cubrir_liviano(k, largas, pos, nfree, orden, tope, log=print, nombre="conf"):
    g = C.GeoRL(k, largas, pos, nfree); rng = random.Random(1)
    V = {p: z3.Real(p) for p in g.points}; sol = z3.Solver()
    for p in g.points: sol.add(V[p] > 0)
    o = [g.R[int(ch)] for ch in orden]
    for i in range(k - 1): sol.add(V[o[i]] >= V[o[i + 1]])
    for u in g.L:
        if u.startswith("u"): sol.add(V[u] <= V[o[_cota(k)]])
    cons = []; t0 = time.time(); todas = [list(s) for s in itertools.permutations(g.R)]
    while True:
        if time.time() - t0 > tope:
            log("%s orden %s: CORTADO por tope; construcciones %d" % (nombre, orden, len(cons))); return "tope", cons, None
        r = sol.check()
        if r != z3.sat: return ("unsat" if r == z3.unsat else "unknown"), cons, None
        md = sol.model(); vals = [md.eval(V[p], model_completion=True).as_fraction() for p in g.points]; den = 1
        for v in vals: den = den * v.denominator // math.gcd(den, v.denominator)
        w = [int(v * den) for v in vals]; gg = 0
        for x in w: gg = math.gcd(gg, x)
        a = {p: x // gg for p, x in zip(g.points, w)}
        dec = sorted(g.R, key=lambda r_: (-a[r_], r_)); sig_dec = [[r1] + [r_ for r_ in dec if r_ != r1] for r1 in dec]
        hall = C.buscar_omega(g, a, 3000, rng, sig_dec)
        if hall is None:
            otras = [s for s in todas if s not in sig_dec]; rng.shuffle(otras)
            hall = C.buscar_omega(g, a, 3000, rng, otras)
        if hall is None:
            log("%s orden %s: SIN RECTA FIJA HALLADA en %s" % (nombre, orden, a)); return "sin", cons, a
        sigma, om = hall; filas = C.filas_om(g, sigma, om); ok, msg = check_1axis(g, a, list(zip(sigma, filas))); assert ok, msg
        F = formula_pila(filas, sigma, V); cons.append({"sigma": sigma, "omega": [str(x) for x in om]})
        chk = z3.Solver(); chk.add(F)
        for p in g.points: chk.add(V[p] == a[p])
        assert chk.check() == z3.sat, "la formula no vale en la muestra"
        sol.add(z3.Not(F))
if __name__ == "__main__":
    tipo, w, nw, dirsal = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; tope = int(sys.argv[5]) if len(sys.argv) > 5 else 600
    os.makedirs(dirsal, exist_ok=True); k, largas, reps, camaras = C.configuraciones(tipo)
    registro = os.path.join(dirsal, "resumen_%s_%d.jsonl" % (tipo, w)); hechas = set()
    if os.path.exists(registro):
        for l in open(registro):
            d = json.loads(l); hechas.add((d["ci"], d["orden"]))
    print("tipo %s: %d configuraciones; trabajador %d de %d" % (tipo, len(reps), w, nw), flush=True)
    tot = 0; malas = 0; t00 = time.time()
    for ci, conf in enumerate(reps):
        if ci % nw != w: continue
        M, S = conf; pos = [[e[0], e[1]] for e in M] + [[l] for l in S]; nfree = max(0, 2 - len(pos))
        for o in camaras(conf):
            orden = "".join(map(str, o))
            if (ci, orden) in hechas: continue
            t0 = time.time(); msgs = []
            est, cons, punto = cubrir_liviano(k, largas, pos, nfree, orden, tope, log=msgs.append, nombre="%s_%d" % (tipo, ci)); tot += 1
            with gzip.open(os.path.join(dirsal, "cert_%s_%d_%s.json.gz" % (tipo, ci, orden)), "wt") as fh:
                json.dump({"tipo": tipo, "ci": ci, "conf": conf, "pos": pos, "nfree": nfree, "orden": orden, "estado": est, "construcciones": cons}, fh)
            with open(registro, "a") as fh:
                fh.write(json.dumps({"ci": ci, "orden": orden, "estado": est, "n": len(cons), "seg": round(time.time() - t0, 1), "punto": punto}) + "\n")
            if est != "unsat": malas += 1; print("%s conf %d orden %s: %s %s" % (tipo, ci, orden, est, punto), flush=True)
    print("FIN %s trabajador %d: camaras %d; no cubiertas %d (%.0f s)" % (tipo, w, tot, malas, time.time() - t00), flush=True)
