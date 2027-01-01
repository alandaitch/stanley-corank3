# Cubrimiento exacto con z3 para N = L ∪ R con R en posicion general y todos los puntos de L presentes.
# Pesos: variables reales positivas. Cada construccion aporta su region EXACTA de validez (formula lineal con "o").
# z3 busca un punto de pesos fuera de todas las regiones; el programa busca ahi una construccion y agrega su region.
# Si z3 responde unsat, las regiones cubren todos los pesos positivos de la camara.
# Familias:
#   OM  pila de recta fija (sigma, omega): Lema 4 exacto entre etapas seguidas.            1 eje, (P1).
#   P1  pila (P1) con ordenes de clases libres (hallada por el buscador exhaustivo de otra IA).   1 eje.
#   D   Teorema CW' (otra IA, revisado): cadenas de pelado W1 de puntos de L por los ejes z y x sobre una pila de recta fija
#       de N'' = N sin los puntos pelados. Condiciones (C1), (C2), (C3) con "o" sobre las sumas prefijas.      3 ejes.
# Uso: python3 cubrir_exacto.py CONFIG [ORDEN] [TOPE_SEG]
#   CONFIG: fano (cuadrangulo tipo Fano, 4 + 3) o gp5_4 (tipo Fano mas un punto, 5 + 7).
#   ORDEN: orden de pesos de R de mas pesado a mas liviano, por ejemplo 0123; "libre" = sin fijar el orden.
import z3, itertools, sys, os, time, math, random, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-04", "w2-fichas"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import recta_fija as RF, cadenas_w as CW
from sondeo_general import GeoGen
from gp5_4_ag_lib import full_check_3axis, check_1axis
from gp5_4_ag_buscar import search

CONFIGS = {
    "fano": (4, [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)]]),
    "gp5_4": (5, [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)], [(0, 4)], [(1, 4)], [(2, 4)], [(3, 4)]]),
}

class SubL:
    """Vista de g sin algunos puntos de L."""
    def __init__(self, g, quitados):
        self.g = g; self.R = list(g.R); self.L = [u for u in g.L if u not in quitados]
        self.points = self.R + self.L; self.lines = g.lines
    def classes(self, Q, j): return self.g.classes(Q, j)
    def rank3(self, Q): return self.g.rank3(Q)

def filas_simb(g2, sigma, orden_de_clases):
    """Por etapa: lista ordenada de clases (frozensets). orden_de_clases(s, lista de (lugar, clase)) -> lista de clases."""
    setR = set(g2.R); Q = set(g2.points); out = []
    for s, c in enumerate(sigma):
        fila = []
        for cl in g2.classes(Q, c):
            lp = cl - setR
            lugar = next(iter(lp)) if lp else ("v",) + tuple(sorted((c, next(iter(cl)))))
            fila.append((lugar, cl))
        out.append(orden_de_clases(s, fila)); Q.discard(c)
    return out

def suma(V, S): return z3.Sum([V[p] for p in S]) if S else z3.RealVal(0)

def prefijos(fila):
    out = []; acc = []
    for cl in fila[:-1]:
        acc = acc + sorted(cl); out.append(list(acc))
    return out

def formula_pila(filas, sigma, V):
    """Lema 4 exacto entre etapas seguidas."""
    conj = []
    for s in range(len(sigma) - 1):
        d = V[sigma[s + 1]]
        Ps = [suma(V, S) for S in prefijos(filas[s])]; Pn = [suma(V, S) for S in prefijos(filas[s + 1])]
        for lp in Pn:
            conj.append(z3.Or([z3.And(lp <= l, l <= lp + d) for l in Ps]) if Ps else z3.BoolVal(False))
    return z3.And(conj) if conj else z3.BoolVal(True)

def filas_om(g2, sigma, om):
    rango = {x: i for i, x in enumerate(om)}
    return filas_simb(g2, sigma, lambda s, fila: [cl for _, cl in sorted(fila, key=lambda x: rango[x[0]])])

def formula_D(g, c, V):
    g2 = SubL(g, set(c["P"])); sigma = c["sigma"]; k = len(sigma)
    filas = filas_om(g2, sigma, c["om2"]); conj = [formula_pila(filas, sigma, V)]
    Cs = [suma(V, sigma[:s + 1]) for s in range(k)]
    fs = [suma(V, sorted(filas[s][0])) for s in range(k)]; us = [suma(V, sorted(filas[s][-1])) for s in range(k)]
    def PS(ro):
        out = []; acc = []
        for ray in ro:
            acc = acc + sorted(ray); out.append(suma(V, acc))
        return out
    for cadena, rayos, fin in ((c["Z"], c["rayos_Z"], us), (c["X"], c["rayos_X"], fs)):
        for i in range(len(cadena) - 1):
            pu = PS(rayos[i]); pv = PS(rayos[i + 1]); v = cadena[i + 1]
            for lp in pv[:-1]:
                conj.append(z3.Or([z3.And(lp <= l, l <= lp + V[v]) for l in pu]))
        if cadena:
            pin = PS(rayos[-1])
            for s in range(k - 1):
                conj.append(z3.Or([z3.And(Cs[s] <= M, M <= Cs[s] + fin[s]) for M in pin]))
    return z3.And(conj)

def etapas_D(g, c):
    """Etapas para full_check_3axis."""
    setR = set(g.R); Q = set(g.points); et = []
    for u, ro in zip(c["Z"], c["rayos_Z"]):
        Lc = [x for x in g.classes(Q, u) if not (x <= setR)]; et.append((u, 2, (0, 1), list(ro) + Lc)); Q.discard(u)
    for u, ro in zip(c["X"], c["rayos_X"]):
        Lc = [x for x in g.classes(Q, u) if not (x <= setR)]; et.append((u, 0, (2, 1), list(ro) + Lc)); Q.discard(u)
    g2 = SubL(g, set(c["P"])); filas = filas_om(g2, c["sigma"], c["om2"])
    for q, fila in zip(c["sigma"], filas): et.append((q, 1, (2, 0), fila))
    return et

def bases(g2, a, sigma, rng, cuantas=4):
    """Devuelve ordenes omega validos para la pila de recta fija de (g2, sigma), con puntos pesados en los extremos primero."""
    tb = RF.tablas(g2, a, sigma); items = RF.lugares(tb); vistos = set(); out = []
    reales = sorted([x for x in items if isinstance(x, str)], key=lambda u: -a[u])
    cand = []
    for h1, h2 in itertools.permutations(reales[:3], 2):
        medio = [x for x in items if x not in (h1, h2)]
        for _ in range(3):
            rng.shuffle(medio); cand.append([h1] + medio + [h2])
    for om in cand:
        rango = {x: i for i, x in enumerate(om)}
        if RF.fallas(tb, a, sigma, rango) == 0 and tuple(om) not in vistos:
            vistos.add(tuple(om)); out.append(list(om))
            if len(out) >= cuantas: return out
    r = RF.buscar_omega(g2, a, iteraciones=1500, rng=rng, sigmas=[sigma])
    if r is not None and tuple(r[1]) not in vistos: out.append(list(r[1]))
    return out

def buscar_D(g, a, rng, sigmas):
    L = sorted(g.L, key=lambda u: -a[u]); k = len(g.R)
    ordenes = {u: CW.datos_rayos(g, a, u) for u in L}
    for tam in range(1, len(L) - 1):
        for P in itertools.combinations(L, tam):
            g2 = SubL(g, set(P))
            for sigma in sigmas:
                C = list(itertools.accumulate(a[q] for q in sigma))
                for om2 in bases(g2, a, sigma, rng):
                    filas = filas_om(g2, sigma, om2)
                    f = [sum(a[x] for x in fila[0]) for fila in filas]; ul = [sum(a[x] for x in fila[-1]) for fila in filas]
                    okx = {}; okz = {}
                    for u in P:
                        for j, (ro, ps) in enumerate(ordenes[u]):
                            okx[(u, j)] = all(any(C[s] <= m <= C[s] + f[s] for m in ps) for s in range(k))
                            okz[(u, j)] = all(any(C[s] <= m <= C[s] + ul[s] for m in ps) for s in range(k))
                    memo = {}
                    for perm in itertools.permutations(P):
                        for corte in range(len(perm) + 1):
                            Z = list(perm[:corte]); X = list(perm[corte:])
                            sz = CW.cadena_ok(Z, ordenes, a, okz, memo)
                            if sz is None: continue
                            sx = CW.cadena_ok(X, ordenes, a, okx, memo)
                            if sx is None: continue
                            return {"P": list(P), "sigma": list(sigma), "om2": om2, "Z": Z, "X": X,
                                    "rayos_Z": [ordenes[u][j][0] for u, j in zip(Z, sz)], "rayos_X": [ordenes[u][j][0] for u, j in zip(X, sx)]}
    return None

def cubrir(nombre, orden, tope, log=print):
    k, pos = CONFIGS[nombre]
    return cubrir_config(k, pos, 0, orden, tope, log, nombre)

def cubrir_config(k, pos, nfree, orden, tope, log=print, nombre="config"):
    """Cubre la camara 'orden' (cadena de digitos, de mas pesado a mas liviano, o 'libre') de la configuracion (k, pos, nfree)."""
    g = GeoGen(k, pos, nfree); rng = random.Random(1)
    V = {p: z3.Real(p) for p in g.points}; sol = z3.Solver()
    for p in g.points: sol.add(V[p] > 0)
    if orden != "libre":
        o = [g.R[int(ch)] for ch in orden]
        for i in range(k - 1): sol.add(V[o[i]] >= V[o[i + 1]])
    cons = []; cuenta = {"OM": 0, "P1": 0, "D": 0}; t0 = time.time(); tz = 0.0; chk = 0
    while True:
        if time.time() - t0 > tope:
            log("%s orden %s: CORTADO por tope; construcciones %d %s; %.0f s (z3 %.0f s)" % (nombre, orden, len(cons), cuenta, time.time() - t0, tz)); return False, cons
        t1 = time.time(); r = sol.check(); tz += time.time() - t1
        if r != z3.sat:
            log("%s orden %s: CUBIERTO (%s); construcciones %d %s; ideales chequeados en el punto de muestra %d; %.0f s (z3 %.0f s)" % (nombre, orden, r, len(cons), cuenta, chk, time.time() - t0, tz))
            return r == z3.unsat, cons
        md = sol.model(); vals = [md.eval(V[p], model_completion=True).as_fraction() for p in g.points]
        den = 1
        for v in vals: den = den * v.denominator // math.gcd(den, v.denominator)
        w = [int(v * den) for v in vals]; gg = 0
        for x in w: gg = math.gcd(gg, x)
        a = {p: x // gg for p, x in zip(g.points, w)}
        dec = sorted(g.R, key=lambda r_: (-a[r_], r_))
        sig_dec = [[r1] + [r_ for r_ in dec if r_ != r1] for r1 in dec]
        otras = [list(s) for s in itertools.permutations(g.R) if list(s) not in sig_dec]; rng.shuffle(otras)
        hall = RF.buscar_omega(g, a, iteraciones=2500, rng=rng, sigmas=sig_dec)
        if hall is not None:
            sigma, om, etapas = hall; ok, msg = check_1axis(g, a, etapas); assert ok, msg
            F = formula_pila(filas_om(g, sigma, om), sigma, V); cons.append({"familia": "OM", "sigma": sigma, "omega": [str(x) for x in om], "muestra": a}); cuenta["OM"] += 1
        else:
            c = buscar_D(g, a, rng, sig_dec)
            if c is not None:
                if sum(a.values()) <= 90:
                    ok, msg = full_check_3axis(g, a, etapas_D(g, c)); chk += 1; assert ok, (a, c, msg)
                F = formula_D(g, c, V); c2 = dict(c); c2["om2"] = [str(x) for x in c["om2"]]; c2["rayos_Z"] = [[sorted(r_) for r_ in ro] for ro in c["rayos_Z"]]; c2["rayos_X"] = [[sorted(r_) for r_ in ro] for ro in c["rayos_X"]]
                c2["familia"] = "D"; c2["muestra"] = a; cons.append(c2); cuenta["D"] += 1
            else:
                hall = RF.buscar_omega(g, a, iteraciones=1500, rng=rng, sigmas=otras[:30])
                if hall is not None:
                    sigma, om, etapas = hall; ok, msg = check_1axis(g, a, etapas); assert ok, msg
                    F = formula_pila(filas_om(g, sigma, om), sigma, V); cons.append({"familia": "OM", "sigma": sigma, "omega": [str(x) for x in om], "muestra": a}); cuenta["OM"] += 1
                else:
                    rr = search(g, a) if sum(a.values()) <= 400 else None
                    if not rr:
                        log("%s orden %s: SIN CONSTRUCCION en %s (construcciones hasta ahi: %d %s)" % (nombre, orden, a, len(cons), cuenta)); return False, cons
                    sigma = list(rr[0][0]); filas = [list(pi) for _, pi in rr[0][1]]
                    F = formula_pila(filas, sigma, V); cons.append({"familia": "P1", "sigma": sigma, "filas": [[sorted(cl) for cl in f] for f in filas], "muestra": a}); cuenta["P1"] += 1
        # la region debe contener al punto de muestra
        chk_s = z3.Solver(); chk_s.add(F)
        for p in g.points: chk_s.add(V[p] == a[p])
        assert chk_s.check() == z3.sat, ("la formula no vale en la muestra", cons[-1])
        sol.add(z3.Not(F))
        if len(cons) % 25 == 0: log("   ... %d construcciones %s, %.0f s (z3 %.0f s)" % (len(cons), cuenta, time.time() - t0, tz))

if __name__ == "__main__":
    nombre = sys.argv[1]; orden = sys.argv[2] if len(sys.argv) > 2 else "libre"; tope = int(sys.argv[3]) if len(sys.argv) > 3 else 600
    ok, cons = cubrir(nombre, orden, tope, log=lambda s: print(s, flush=True))
    json.dump(cons, open(os.path.join(AQUI, "cert_%s_%s.json" % (nombre, orden)), "w"), indent=0, default=str)
