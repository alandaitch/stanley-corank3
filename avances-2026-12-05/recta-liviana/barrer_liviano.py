# Conjetura RL-omega con hasta 5 puntos fuera de L, por cubrimiento exacto con z3.
# Hipotesis "L liviano": cada punto de L que esta sobre una recta de R pesa a lo sumo lo que pesa cada punto de R.
# Unica familia: pilas de recta fija (1 eje, (P1)). Cada construccion aporta su region exacta de validez (formula lineal con "y" y "o").
# z3 da un punto de pesos fuera de todas las regiones; la busqueda halla una pila de recta fija ahi; se agrega la negacion de su region.
# 'unsat' = toda la camara liviana tiene pila de recta fija.
# Configuraciones: R en posicion general con K puntos; (M, S) como en ../cubrimiento/barrer_gp5.py. Una por orbita, una camara por orbita del estabilizador.
# Uso: python3 barrer_liviano.py K TRABAJADOR CANTIDAD DIR_SALIDA [TOPE_SEG]
#      python3 barrer_liviano.py una K CONF ORDEN [TOPE_SEG]        (una sola camara, para probar)
import itertools, sys, os, json, time, gzip, math, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "cubrimiento"))
import z3
# Cota de los anfitriones, por la variable de entorno COTA: "ultimo" (el punto mas liviano de R; es la hipotesis "L liviano")
# o "segundo" (el segundo punto mas pesado de R; hipotesis mas debil). Con un solo punto en R las dos son ese punto.
# Tambien "tercero" y "cuarto": el tercer o el cuarto punto mas pesado de R (con menos puntos, el mas liviano).
_c = os.environ.get("COTA", "ultimo"); assert _c in ("ultimo", "segundo", "tercero", "cuarto")
def _cota(k): return -1 if _c == "ultimo" else min({"segundo": 1, "tercero": 2, "cuarto": 3}[_c], k - 1)
import cubrir_exacto as CE
from cubrir_exacto import RF, GeoGen, check_1axis, formula_pila, filas_om
def rectas(K): return list(itertools.combinations(range(K), 2))
def emparejamientos(K):
    R_ = rectas(K); aristas = [(l1, l2) for l1, l2 in itertools.combinations(R_, 2) if not set(l1) & set(l2)]; out = [()]
    def rec(i, act, usados):
        for j in range(i, len(aristas)):
            l1, l2 = aristas[j]
            if l1 in usados or l2 in usados: continue
            nuevo = act + (aristas[j],); out.append(nuevo); rec(j + 1, nuevo, usados | {l1, l2})
    rec(0, (), frozenset()); return out
def imagen(conf, pm):
    M, S = conf; f = lambda l: tuple(sorted((pm[l[0]], pm[l[1]])))
    return (tuple(sorted(tuple(sorted((f(l1), f(l2)))) for l1, l2 in M)), tuple(sorted(f(l) for l in S)))
def configuraciones(K):
    PERMS = list(itertools.permutations(range(K))); vistos = set(); reps = []
    for M in emparejamientos(K):
        usadas = set(l for e in M for l in e); libres = [l for l in rectas(K) if l not in usadas]
        for n in range(len(libres) + 1):
            for S in itertools.combinations(libres, n):
                conf = (tuple(sorted(tuple(sorted(e)) for e in M)), tuple(sorted(S)))
                if conf in vistos: continue
                orb = set(imagen(conf, pm) for pm in PERMS); vistos |= orb; reps.append(min(orb))
    return sorted(reps, key=lambda c: (len(c[0]) + len(c[1]), len(c[0]), c))
def camaras(K, conf):
    PERMS = list(itertools.permutations(range(K))); G = [pm for pm in PERMS if imagen(conf, pm) == conf]; vistos = set(); reps = []
    for o in PERMS:
        if o in vistos: continue
        reps.append(o)
        for g in G: vistos.add(tuple(g[x] for x in o))
    return reps, len(G)
def cubrir_liviano(k, pos, nfree, orden, tope, log=print, nombre="conf"):
    g = GeoGen(k, pos, nfree); rng = random.Random(1)
    V = {p: z3.Real(p) for p in g.points}; sol = z3.Solver()
    for p in g.points: sol.add(V[p] > 0)
    o = [g.R[int(ch)] for ch in orden]
    for i in range(k - 1): sol.add(V[o[i]] >= V[o[i + 1]])
    for u in g.L:
        if u.startswith("u"): sol.add(V[u] <= V[o[_cota(k)]])           # los anfitriones pesan a lo sumo el punto de R numero COTA de la camara
    cons = []; t0 = time.time(); tz = 0.0
    todas = [list(s) for s in itertools.permutations(g.R)]
    while True:
        if time.time() - t0 > tope:
            log("%s orden %s: CORTADO por tope; construcciones %d; %.0f s" % (nombre, orden, len(cons), time.time() - t0)); return "tope", cons, None
        t1 = time.time(); r = sol.check(); tz += time.time() - t1
        if r != z3.sat:
            log("%s orden %s: CUBIERTO (%s); construcciones %d; %.0f s (z3 %.0f s)" % (nombre, orden, r, len(cons), time.time() - t0, tz))
            return ("unsat" if r == z3.unsat else "unknown"), cons, None
        md = sol.model(); vals = [md.eval(V[p], model_completion=True).as_fraction() for p in g.points]; den = 1
        for v in vals: den = den * v.denominator // math.gcd(den, v.denominator)
        w = [int(v * den) for v in vals]; gg = 0
        for x in w: gg = math.gcd(gg, x)
        a = {p: x // gg for p, x in zip(g.points, w)}
        dec = sorted(g.R, key=lambda r_: (-a[r_], r_)); sig_dec = [[r1] + [r_ for r_ in dec if r_ != r1] for r1 in dec]
        hall = RF.buscar_omega(g, a, iteraciones=3000, rng=rng, sigmas=sig_dec)
        if hall is None:
            otras = [s for s in todas if s not in sig_dec]; rng.shuffle(otras)
            hall = RF.buscar_omega(g, a, iteraciones=3000, rng=rng, sigmas=otras)
        if hall is None:
            log("%s orden %s: SIN RECTA FIJA HALLADA en %s (construcciones hasta ahi: %d)" % (nombre, orden, a, len(cons))); return "sin", cons, a
        sigma, om, etapas = hall; ok, msg = check_1axis(g, a, etapas); assert ok, msg
        F = formula_pila(filas_om(g, sigma, om), sigma, V); cons.append({"sigma": sigma, "omega": [str(x) for x in om]})
        chk = z3.Solver(); chk.add(F)
        for p in g.points: chk.add(V[p] == a[p])
        assert chk.check() == z3.sat, "la formula no vale en la muestra"
        sol.add(z3.Not(F))
if __name__ == "__main__":
    if sys.argv[1] == "una":
        K, ci, orden = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; tope = int(sys.argv[5]) if len(sys.argv) > 5 else 600
        confs = configuraciones(K); M, S = confs[ci]; pos = [[e[0], e[1]] for e in M] + [[l] for l in S]; nfree = max(0, 2 - len(pos))
        print("conf %d de %d: %d fusiones, %d simples, %d libres" % (ci, len(confs), len(M), len(S), nfree), flush=True)
        cubrir_liviano(K, pos, nfree, orden, tope, log=lambda s: print(s, flush=True), nombre="conf%d" % ci)
    else:
        K, w, nw, dirsal = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; tope = int(sys.argv[5]) if len(sys.argv) > 5 else 600
        os.makedirs(dirsal, exist_ok=True); confs = configuraciones(K)
        registro = os.path.join(dirsal, "resumen_k%d_%d.jsonl" % (K, w)); hechas = set()
        if os.path.exists(registro):
            for l in open(registro):
                d = json.loads(l); hechas.add((d["ci"], d["orden"]))
        print("K = %d: configuraciones (orbitas) %d; trabajador %d de %d" % (K, len(confs), w, nw), flush=True)
        for ci, conf in enumerate(confs):
            if ci % nw != w: continue
            M, S = conf; pos = [[e[0], e[1]] for e in M] + [[l] for l in S]; nfree = max(0, 2 - len(pos))
            reps, tamG = camaras(K, conf)
            for o in reps:
                orden = "".join(map(str, o))
                if (ci, orden) in hechas: continue
                t0 = time.time(); msgs = []
                est, cons, punto = cubrir_liviano(K, pos, nfree, orden, tope, log=msgs.append, nombre="conf%d" % ci)
                with gzip.open(os.path.join(dirsal, "cert_k%d_%d_%s.json.gz" % (K, ci, orden)), "wt") as fh:
                    json.dump({"k": K, "conf": conf, "pos": pos, "nfree": nfree, "orden": orden, "estado": est, "construcciones": cons}, fh)
                with open(registro, "a") as fh:
                    fh.write(json.dumps({"ci": ci, "orden": orden, "estab": tamG, "estado": est, "n": len(cons), "seg": round(time.time() - t0, 1), "punto": punto}) + "\n")
                if est != "unsat": print("conf %d orden %s: %s %s" % (ci, orden, est, punto), flush=True)
            print("conf %d (%d fusiones, %d simples): %d camaras hechas, %.0f s" % (ci, len(M), len(S), len(reps), 0), flush=True)
        print("FIN trabajador %d" % w, flush=True)
