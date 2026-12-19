# Validacion propia de los certificados de barrer_rl.py y barrer_gp5.py (no es el verificador independiente).
# Para cada certificado elegido:
#  (1) rehace la respuesta unsat de z3 con las formulas reconstruidas desde el archivo;
#  (2) en puntos enteros al azar compara cada formula con el predicado numerico directo;
#  (3) todo punto dentro de una region pasa el verificador de otra IA: Lema 4 para las pilas, ideal completo en 3 ejes para D (masa chica);
#  (4) cubrimiento por muestreo: todo punto entero al azar de la camara cae en alguna region.
# Uso: python3 validar_rl.py TIPO DIR_CERTS FRACCION [PUNTOS_POR_CONSTRUCCION] [PUNTOS_DE_CUBRIMIENTO]
import z3, sys, os, json, ast, random, itertools, time, gzip, glob
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import cubrir_rl as C
from cubrir_rl import GeoRL, SubL, filas_om, formula_D, etapas_D, formula_pila
from gp5_4_ag_lib import lema4, check_1axis, full_check_3axis

def lugar(x): return ast.literal_eval(x) if isinstance(x, str) and x.startswith("(") else x
def pila_valida(filas, sigma, a):
    W = [[sum(a[p] for p in cl) for cl in f] for f in filas]
    return all(lema4(W[s], W[s + 1], a[sigma[s + 1]])[0] for s in range(len(W) - 1))
def D_valida(g, c, a):
    g2 = SubL(g, set(c["P"])); sigma = c["sigma"]; k = len(sigma); filas = filas_om(g2, sigma, c["om2"])
    if not pila_valida(filas, sigma, a): return False
    Cs = list(itertools.accumulate(a[q] for q in sigma))
    f = [sum(a[x] for x in fila[0]) for fila in filas]; u = [sum(a[x] for x in fila[-1]) for fila in filas]
    PS = lambda ro: list(itertools.accumulate(sum(a[x] for x in ray) for ray in ro))
    for cad, rayos, fin in ((c["Z"], c["rayos_Z"], u), (c["X"], c["rayos_X"], f)):
        for i in range(len(cad) - 1):
            pu, pv = PS(rayos[i]), PS(rayos[i + 1])
            if not all(any(lp <= l <= lp + a[cad[i + 1]] for l in pu) for lp in pv): return False
        if cad:
            pin = PS(rayos[-1])
            if not all(any(Cs[s] <= M <= Cs[s] + fin[s] for M in pin) for s in range(k)): return False
    return True

if __name__ == "__main__":
    tipo, dirc, frac = sys.argv[1], sys.argv[2], float(sys.argv[3]); npc = int(sys.argv[4]) if len(sys.argv) > 4 else 12; ncub = int(sys.argv[5]) if len(sys.argv) > 5 else 1500
    k, largas = C.TIPOS[tipo]; rng = random.Random(11); t0 = time.time()
    archivos = sorted(glob.glob(os.path.join(dirc, "cert_*.json.gz"))); rng.shuffle(archivos); archivos = archivos[:max(1, int(len(archivos) * frac))]
    tot = dict(certs=0, cons=0, unsat=0, desac=0, dentro=0, pilas=0, ideales=0, malos=0, puntos_cub=0, sincub=0, D=0)
    for arch in archivos:
        d = json.load(gzip.open(arch, "rt")); pos = [[tuple(l) for l in grupo] for grupo in d["pos"]]
        g = GeoRL(k, largas, pos, d["nfree"]); V = {p: z3.Real(p) for p in g.points}; orden = d["orden"]
        sol = z3.Solver()
        for p in g.points: sol.add(V[p] > 0)
        o = [g.R[int(ch)] for ch in orden]
        for i in range(k - 1): sol.add(V[o[i]] >= V[o[i + 1]])
        pred = []; tot["certs"] += 1
        for c in d["construcciones"]:
            tot["cons"] += 1
            if c["familia"] == "OM":
                sigma = c["sigma"]; filas = filas_om(g, sigma, [lugar(x) for x in c["omega"]])
                F = formula_pila(filas, sigma, V); P = (lambda a, filas=filas, sigma=sigma: pila_valida(filas, sigma, a)); et = (lambda filas=filas, sigma=sigma: list(zip(sigma, filas))); tipo_c = "pila"
            elif c["familia"] == "P1":
                sigma = c["sigma"]; filas = [[frozenset(cl) for cl in f] for f in c["filas"]]
                F = formula_pila(filas, sigma, V); P = (lambda a, filas=filas, sigma=sigma: pila_valida(filas, sigma, a)); et = (lambda filas=filas, sigma=sigma: list(zip(sigma, filas))); tipo_c = "pila"
            else:
                c2 = dict(c); c2["om2"] = [lugar(x) for x in c["om2"]]; tot["D"] += 1
                c2["rayos_Z"] = [[frozenset(r) for r in ro] for ro in c["rayos_Z"]]; c2["rayos_X"] = [[frozenset(r) for r in ro] for ro in c["rayos_X"]]
                F = formula_D(g, c2, V); P = (lambda a, c2=c2: D_valida(g, c2, a)); et = (lambda c2=c2: etapas_D(g, c2)); tipo_c = "D"
            sol.add(z3.Not(F)); pred.append(P)
            for i in range(npc):
                a = {p: rng.randint(1, rng.choice([3, 6, 9])) for p in g.points}
                num = P(a); s = z3.Solver(); s.add(F)
                for p in g.points: s.add(V[p] == a[p])
                if (s.check() == z3.sat) != num: tot["desac"] += 1; print("DESACUERDO", arch, c["familia"], a, flush=True)
                if num:
                    tot["dentro"] += 1
                    if tipo_c == "pila":
                        ok, msg = check_1axis(g, a, et()); tot["pilas"] += ok
                        if not ok: tot["malos"] += 1; print("PILA MALA", arch, a, msg, flush=True)
                    elif sum(a.values()) <= 80:
                        ok, msg = full_check_3axis(g, a, et()); tot["ideales"] += 1
                        if not ok: tot["malos"] += 1; print("IDEAL MALO", arch, a, msg, flush=True)
        if sol.check() == z3.unsat: tot["unsat"] += 1
        else: print("NO ES UNSAT", arch, flush=True)
        for _ in range(ncub):
            a = {p: rng.randint(1, rng.choice([3, 6, 12, 40, 200])) for p in g.points}
            ws = sorted((a[r] for r in g.R), reverse=True)
            for r, w in zip(o, ws): a[r] = w
            tot["puntos_cub"] += 1
            if not any(P(a) for P in pred): tot["sincub"] += 1; print("SIN CUBRIR", arch, a, flush=True)
    print("validacion %s: certificados %d (unsat rehecho en %d); construcciones %d (D: %d); desacuerdos formula/predicado %d; puntos dentro de regiones %d (pilas correctas %d, ideales completos de 3 ejes %d, malos %d); cubrimiento por muestreo %d puntos, sin cubrir %d  (%.0f s)" % (tipo, tot["certs"], tot["unsat"], tot["cons"], tot["D"], tot["desac"], tot["dentro"], tot["pilas"], tot["ideales"], tot["malos"], tot["puntos_cub"], tot["sincub"], time.time() - t0), flush=True)
