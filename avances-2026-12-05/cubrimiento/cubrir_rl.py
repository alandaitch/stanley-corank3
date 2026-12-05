# Cubrimiento exacto con z3 para N = L ∪ R con R CUALQUIERA (puede tener ternas colineales).
# Igual que cubrir_exacto.py, con una geometria general: las rectas de R se dan de forma explicita.
# Un lugar es un punto de L, o un lugar virtual por cada recta de R sin punto en L. Una clase puede llevar varias fichas.
# Familias: OM (pila de recta fija), P1 (pila (P1) libre, por el buscador exhaustivo de otra IA) y D (cadenas de pelado W1 sobre una pila de recta fija).
# La familia D usa el Teorema CW' de otra IA. Su enunciado pide R en posicion general; su prueba solo usa W1 y las paredes de la base.
# Aca se controla caso por caso: cada construccion D se arma como ideal completo en puntos de muestra (validar_rl.py).
# Uso: python3 cubrir_rl.py TIPO INDICE_DE_CONFIGURACION ORDEN [TOPE]      (TIPO: una clave de TIPOS)
import z3, itertools, sys, os, time, math, random, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-04", "w2-fichas"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import recta_fija as RF, cadenas_w as CW
from gp5_4_ag_lib import full_check_3axis, check_1axis
from gp5_4_ag_buscar import search
sys.path.insert(0, AQUI)
from cubrir_exacto import suma, prefijos, formula_pila

TIPOS = {                     # rectas de R con 3 o mas puntos; el resto de los pares son rectas de 2 puntos
    "gp5": (5, []), "c3a": (5, [(0, 1, 2)]), "c3b": (5, [(0, 1, 2), (0, 3, 4)]), "c4": (5, [(0, 1, 2, 3)]), "c5": (5, [(0, 1, 2, 3, 4)]),
    "gp4": (4, []), "k1": (4, [(0, 1, 2)]), "c4r4": (4, [(0, 1, 2, 3)]),
    "gp3": (3, []), "c3": (3, [(0, 1, 2)]), "gp2": (2, []), "r1": (1, []),
}

def rectas_de_R(k, largas):
    cub = set(); out = [tuple(l) for l in largas]
    for l in largas:
        for p, q in itertools.combinations(l, 2): cub.add((p, q))
    for p, q in itertools.combinations(range(k), 2):
        if (p, q) not in cub: out.append((p, q))
    return out

class GeoRL:
    """pos: lista de grupos; cada grupo es la lista de rectas de R (tuplas de indices) que pasan por ese punto de L."""
    def __init__(self, k, largas, pos, nfree):
        self.k = k; self.R = ["r%d" % i for i in range(k)]
        self.L = ["u%d" % i for i in range(len(pos))] + ["f%d" % i for i in range(nfree)]
        self.points = self.R + self.L; self.rl = rectas_de_R(k, largas)
        lines = [frozenset(self.L)] if len(self.L) >= 2 else []
        anf = {}
        for i, grupo in enumerate(pos):
            for l in grupo: anf[tuple(l)] = "u%d" % i
        for l in self.rl:
            s = set("r%d" % x for x in l)
            if tuple(l) in anf: s.add(anf[tuple(l)])
            lines.append(frozenset(s))
        cub = set()
        for b in lines:
            for p, q in itertools.combinations(sorted(b), 2): cub.add((p, q))
        for p, q in itertools.combinations(sorted(self.points), 2):
            if (p, q) not in cub: lines.append(frozenset((p, q)))
        for l1, l2 in itertools.combinations(lines, 2): assert len(l1 & l2) <= 1, (l1, l2)
        self.lines = lines; self.setR = set(self.R); self.setL = set(self.L)
        self._ld = {}
        for l in lines:
            for p, q in itertools.combinations(sorted(l), 2): self._ld[(p, q)] = l
    def linea(self, p, q): return self._ld[(p, q) if p < q else (q, p)]
    def classes(self, Q, j):
        Q = set(Q); out = []
        for l in self.lines:
            if j in l:
                c = frozenset((l & Q) - {j})
                if c: out.append(c)
        return out
    def rank3(self, Q):
        Q = set(Q); return len(Q) >= 3 and not any(Q <= l for l in self.lines)
    def lugar(self, c, cl):
        l = self.linea(c, next(iter(cl))); lp = l & self.setL
        return next(iter(lp)) if lp else ("v",) + tuple(sorted(l & self.setR))

class SubL:
    def __init__(self, g, quitados):
        self.g = g; self.R = list(g.R); self.L = [u for u in g.L if u not in quitados]
        self.points = self.R + self.L; self.lines = g.lines; self.setR = g.setR
    def classes(self, Q, j): return self.g.classes(Q, j)
    def rank3(self, Q): return self.g.rank3(Q)
    def lugar(self, c, cl):
        l = self.g.linea(c, next(iter(cl))); lp = (l & self.g.setL) & set(self.L)
        return next(iter(lp)) if lp else ("v",) + tuple(sorted(l & self.setR))

def tablas(g2, a, sigma):
    Q = set(g2.points); out = []
    for c in sigma:
        out.append([(g2.lugar(c, cl), sum(a[x] for x in cl), cl) for cl in g2.classes(Q, c)]); Q.discard(c)
    return out

def filas_om(g2, sigma, om):
    rango = {x: i for i, x in enumerate(om)}; Q = set(g2.points); out = []
    for c in sigma:
        fila = [(g2.lugar(c, cl), cl) for cl in g2.classes(Q, c)]
        out.append([cl for _, cl in sorted(fila, key=lambda x: rango[x[0]])]); Q.discard(c)
    return out

def buscar_omega(g2, a, iteraciones, rng, sigmas):
    for sigma in sigmas:
        tb = tablas(g2, a, sigma); items = RF.lugares(tb)
        for intento in range(3):
            om = items[:]; rng.shuffle(om)
            rango = {x: i for i, x in enumerate(om)}; f = RF.fallas(tb, a, sigma, rango)
            for it in range(iteraciones):
                if f == 0: break
                i = rng.randrange(len(om)); j = rng.randrange(len(om))
                if i == j: continue
                x = om.pop(i); om.insert(j, x)
                rango = {y: n for n, y in enumerate(om)}; f2 = RF.fallas(tb, a, sigma, rango)
                if f2 <= f or rng.random() < 0.02: f = f2
                else: om.pop(j); om.insert(i, x)
            if f == 0: return list(sigma), om
    return None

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
            for lp in pv[:-1]: conj.append(z3.Or([z3.And(lp <= l, l <= lp + V[v]) for l in pu]))
        if cadena:
            pin = PS(rayos[-1])
            for s in range(k - 1): conj.append(z3.Or([z3.And(Cs[s] <= M, M <= Cs[s] + fin[s]) for M in pin]))
    return z3.And(conj)

def etapas_D(g, c):
    setR = set(g.R); Q = set(g.points); et = []
    for u, ro in zip(c["Z"], c["rayos_Z"]):
        Lc = [x for x in g.classes(Q, u) if not (x <= setR)]; et.append((u, 2, (0, 1), list(ro) + Lc)); Q.discard(u)
    for u, ro in zip(c["X"], c["rayos_X"]):
        Lc = [x for x in g.classes(Q, u) if not (x <= setR)]; et.append((u, 0, (2, 1), list(ro) + Lc)); Q.discard(u)
    g2 = SubL(g, set(c["P"])); filas = filas_om(g2, c["sigma"], c["om2"])
    for q, fila in zip(c["sigma"], filas): et.append((q, 1, (2, 0), fila))
    return et

def bases(g2, a, sigma, rng, cuantas=4):
    tb = tablas(g2, a, sigma); items = RF.lugares(tb); vistos = set(); out = []
    reales = sorted([x for x in items if isinstance(x, str)], key=lambda u: -a[u]); cand = []
    for h1, h2 in itertools.permutations(reales[:3], 2):
        medio = [x for x in items if x not in (h1, h2)]
        for _ in range(3):
            rng.shuffle(medio); cand.append([h1] + medio + [h2])
    for om in cand:
        rango = {x: i for i, x in enumerate(om)}
        if RF.fallas(tb, a, sigma, rango) == 0 and tuple(om) not in vistos:
            vistos.add(tuple(om)); out.append(list(om))
            if len(out) >= cuantas: return out
    r = buscar_omega(g2, a, 1500, rng, [sigma])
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

def cubrir_config(k, largas, pos, nfree, orden, tope, log=print, nombre="config"):
    g = GeoRL(k, largas, pos, nfree); rng = random.Random(1)
    V = {p: z3.Real(p) for p in g.points}; sol = z3.Solver()
    for p in g.points: sol.add(V[p] > 0)
    if orden != "libre":
        o = [g.R[int(ch)] for ch in orden]
        for i in range(k - 1): sol.add(V[o[i]] >= V[o[i + 1]])
    cons = []; cuenta = {"OM": 0, "P1": 0, "D": 0}; t0 = time.time(); tz = 0.0; chk = 0
    while True:
        if time.time() - t0 > tope:
            log("%s orden %s: CORTADO por tope; construcciones %d %s" % (nombre, orden, len(cons), cuenta)); return False, cons
        t1 = time.time(); r = sol.check(); tz += time.time() - t1
        if r != z3.sat:
            log("%s orden %s: CUBIERTO (%s); construcciones %d %s; ideales chequeados %d; %.0f s (z3 %.0f s)" % (nombre, orden, r, len(cons), cuenta, chk, time.time() - t0, tz))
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
        F = None; hall = buscar_omega(g, a, 2500, rng, sig_dec)
        if hall is None:
            c = buscar_D(g, a, rng, sig_dec) if len(g.L) >= 3 else None
            if c is not None:
                if sum(a.values()) <= 90:
                    ok, msg = full_check_3axis(g, a, etapas_D(g, c)); chk += 1; assert ok, (a, c, msg)
                F = formula_D(g, c, V); c2 = dict(c); c2["om2"] = [str(x) for x in c["om2"]]
                c2["rayos_Z"] = [[sorted(r_) for r_ in ro] for ro in c["rayos_Z"]]; c2["rayos_X"] = [[sorted(r_) for r_ in ro] for ro in c["rayos_X"]]
                c2["familia"] = "D"; c2["muestra"] = a; cons.append(c2); cuenta["D"] += 1
            else:
                hall = buscar_omega(g, a, 1500, rng, otras[:40])
        if F is None and hall is not None:
            sigma, om = hall; filas = filas_om(g, sigma, om); ok, msg = check_1axis(g, a, list(zip(sigma, filas))); assert ok, msg
            F = formula_pila(filas, sigma, V); cons.append({"familia": "OM", "sigma": sigma, "omega": [str(x) for x in om], "muestra": a}); cuenta["OM"] += 1
        if F is None:
            rr = search(g, a) if sum(a.values()) <= 400 else None
            if not rr:
                log("%s orden %s: SIN CONSTRUCCION en %s (construcciones hasta ahi: %d %s)" % (nombre, orden, a, len(cons), cuenta)); return False, cons
            sigma = list(rr[0][0]); filas = [list(pi) for _, pi in rr[0][1]]
            F = formula_pila(filas, sigma, V); cons.append({"familia": "P1", "sigma": sigma, "filas": [[sorted(cl) for cl in f] for f in filas], "muestra": a}); cuenta["P1"] += 1
        chk_s = z3.Solver(); chk_s.add(F)
        for p in g.points: chk_s.add(V[p] == a[p])
        assert chk_s.check() == z3.sat, ("la formula no vale en la muestra", cons[-1])
        sol.add(z3.Not(F))

# ---------- enumeracion de configuraciones para un tipo de R ----------
def configuraciones(tipo):
    k, largas = TIPOS[tipo]; rl = rectas_de_R(k, largas); perms = list(itertools.permutations(range(k)))
    fl = lambda l, pm: tuple(sorted(pm[x] for x in l)); setrl = set(rl)
    auts = [pm for pm in perms if set(fl(l, pm) for l in rl) == setrl]
    aristas = [(l1, l2) for l1, l2 in itertools.combinations(rl, 2) if not set(l1) & set(l2)]
    emp = [()]
    def rec(i, act, usados):
        for j in range(i, len(aristas)):
            l1, l2 = aristas[j]
            if l1 in usados or l2 in usados: continue
            nuevo = act + (aristas[j],); emp.append(nuevo); rec(j + 1, nuevo, usados | {l1, l2})
    rec(0, (), frozenset())
    def imagen(conf, pm):
        M, S = conf
        return (tuple(sorted(tuple(sorted((fl(l1, pm), fl(l2, pm)))) for l1, l2 in M)), tuple(sorted(fl(l, pm) for l in S)))
    vistos = set(); reps = []
    for M in emp:
        usadas = set(l for e in M for l in e); libres = [l for l in rl if l not in usadas]
        for n in range(len(libres) + 1):
            for S in itertools.combinations(libres, n):
                conf = (tuple(sorted(tuple(sorted(e)) for e in M)), tuple(sorted(S)))
                if conf in vistos: continue
                orb = set(imagen(conf, pm) for pm in auts); vistos |= orb; reps.append(min(orb))
    reps.sort(key=lambda c: (len(c[0]) + len(c[1]), len(c[0]), c))
    def camaras(conf):
        G = [pm for pm in auts if imagen(conf, pm) == conf]; vis = set(); out = []
        for o in perms:
            if o in vis: continue
            out.append(o)
            for gperm in G: vis.add(tuple(gperm[x] for x in o))
        return out
    return k, largas, reps, camaras

if __name__ == "__main__":
    tipo, ci, orden = sys.argv[1], int(sys.argv[2]), sys.argv[3]; tope = int(sys.argv[4]) if len(sys.argv) > 4 else 600
    k, largas, reps, camaras = configuraciones(tipo); conf = reps[ci]; M, S = conf
    pos = [[e[0], e[1]] for e in M] + [[l] for l in S]; nfree = max(0, 2 - len(pos))
    print("tipo %s: %d configuraciones; la %d es %s" % (tipo, len(reps), ci, conf), flush=True)
    ok, cons = cubrir_config(k, largas, pos, nfree, orden, tope, log=lambda s: print(s, flush=True), nombre="%s_%d" % (tipo, ci))
