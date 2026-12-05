# Validacion propia de los certificados del barrido de 9 puntos (no es el verificador independiente).
# Igual que validar_rl.py, sobre las lineas de certs_9p/certs_9p_*.jsonl.gz. Uso: python3 validar_9p.py FRACCION
import z3, sys, os, json, random, itertools, time, gzip, glob
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from cubrir_rl import GeoRL, filas_om, formula_D, etapas_D, formula_pila
from validar_rl import lugar, pila_valida, D_valida
from gp5_4_ag_lib import check_1axis, full_check_3axis
frac = float(sys.argv[1]); rng = random.Random(5); t0 = time.time()
tot = dict(certs=0, cons=0, D=0, unsat=0, desac=0, dentro=0, pilas=0, ideales=0, malos=0, cub=0, sincub=0)
for arch in sorted(glob.glob(os.path.join(AQUI, "certs_9p", "certs_9p_*.jsonl.gz"))):
    for l in gzip.open(arch, "rt"):
        if rng.random() > frac: continue
        d = json.loads(l); pos = [[tuple(p) for p in grupo] for grupo in d["pos"]]
        g = GeoRL(6, [tuple(t) for t in d["largas"]], pos, d["nfree"]); V = {p: z3.Real(p) for p in g.points}
        sol = z3.Solver()
        for p in g.points: sol.add(V[p] > 0)
        for i in range(5): sol.add(V["r%d" % i] >= V["r%d" % (i + 1)])
        pred = []; tot["certs"] += 1
        for c in d["construcciones"]:
            tot["cons"] += 1
            if c["familia"] in ("OM", "P1"):
                sigma = c["sigma"]
                filas = filas_om(g, sigma, [lugar(x) for x in c["omega"]]) if c["familia"] == "OM" else [[frozenset(cl) for cl in f] for f in c["filas"]]
                F = formula_pila(filas, sigma, V); P = (lambda a, filas=filas, sigma=sigma: pila_valida(filas, sigma, a)); et = (lambda filas=filas, sigma=sigma: list(zip(sigma, filas))); tipo_c = "pila"
            else:
                c2 = dict(c); c2["om2"] = [lugar(x) for x in c["om2"]]; tot["D"] += 1
                c2["rayos_Z"] = [[frozenset(r) for r in ro] for ro in c["rayos_Z"]]; c2["rayos_X"] = [[frozenset(r) for r in ro] for ro in c["rayos_X"]]
                F = formula_D(g, c2, V); P = (lambda a, c2=c2: D_valida(g, c2, a)); et = (lambda c2=c2: etapas_D(g, c2)); tipo_c = "D"
            sol.add(z3.Not(F)); pred.append(P)
            for _ in range(6):
                a = {p: rng.randint(1, rng.choice([3, 6, 9])) for p in g.points}
                num = P(a); s = z3.Solver(); s.add(F)
                for p in g.points: s.add(V[p] == a[p])
                if (s.check() == z3.sat) != num: tot["desac"] += 1; print("DESACUERDO", d["i"], a, flush=True)
                if num:
                    tot["dentro"] += 1
                    if tipo_c == "pila":
                        ok, msg = check_1axis(g, a, et()); tot["pilas"] += ok
                        if not ok: tot["malos"] += 1; print("PILA MALA", d["i"], a, msg, flush=True)
                    elif sum(a.values()) <= 80:
                        ok, msg = full_check_3axis(g, a, et()); tot["ideales"] += 1
                        if not ok: tot["malos"] += 1; print("IDEAL MALO", d["i"], a, msg, flush=True)
        if sol.check() == z3.unsat: tot["unsat"] += 1
        else: print("NO ES UNSAT", d["i"], flush=True)
        for _ in range(300):
            a = {p: rng.randint(1, rng.choice([3, 6, 12, 40, 200])) for p in g.points}
            ws = sorted((a[r] for r in g.R), reverse=True)
            for r, w in zip(g.R, ws): a[r] = w
            tot["cub"] += 1
            if not any(P(a) for P in pred): tot["sincub"] += 1; print("SIN CUBRIR", d["i"], a, flush=True)
print("validacion 9 puntos: corridas %d (unsat rehecho en %d); construcciones %d (D: %d); desacuerdos %d; puntos dentro de regiones %d (pilas correctas %d, ideales completos de 3 ejes %d, malos %d); cubrimiento por muestreo %d puntos, sin cubrir %d  (%.0f s)" % (tot["certs"], tot["unsat"], tot["cons"], tot["D"], tot["desac"], tot["dentro"], tot["pilas"], tot["ideales"], tot["malos"], tot["cub"], tot["sincub"], time.time() - t0), flush=True)
