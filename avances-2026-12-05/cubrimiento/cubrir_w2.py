# Cubrimiento exacto con pelado de puntos de R (motor general). Para geometrias N = L ∪ R con muchos puntos en R y pocos en L.
# Familias, en este orden de busqueda:
#   OM   pila de recta fija.                                   D    cadenas de pelado de puntos de L (cubrir_rl).
#   W1g  un punto de R pelado por el eje z, y una pila (P1) de lo que queda por el eje y.
#   W2g  dos puntos de R pelados por los ejes z y x, y una pila (P1) de lo que queda por el eje y.
#   P1   pila (P1) libre, con sigma = (r_1; resto decreciente).
# La base de W1g y W2g es una pila de recta fija o, si no hay, una pila (P1) hallada por el buscador exhaustivo de otra IA.
# Region de W1g y W2g: formula exacta del motor general (pelado_general.formula).
# Geometrias: "pg23m1" = PG(2,3) menos un punto afin (12 puntos; R = 8, L = 4). "pg23" = PG(2,3) completo (R = 9, L = 4).
# Uso: python3 cubrir_w2.py GEOMETRIA ORDEN [TOPE]
import z3, itertools, sys, os, time, math, random, json, gzip
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import cubrir_rl as C, prueba_pg23 as PG, pelado_general as M
from cubrir_rl import GeoRL, filas_om, buscar_omega, formula_pila
from gp5_4_ag_lib import check_1axis, full_check_3axis
from gp5_4_ag_buscar import search

def geometria(nombre):
    if nombre == "pg23": return 9, PG.LARGAS, PG.CLASES
    if nombre == "pg23m1":                                   # se quita el punto afin 8
        largas = [l for l in PG.LARGAS if 8 not in l]
        pos = [[tuple(x for x in l if x != 8) for l in cl] for cl in PG.CLASES]
        return 8, largas, pos
    raise ValueError(nombre)

class SinR:
    """Vista de g sin algunos puntos de R."""
    def __init__(self, g, quitados):
        self.g = g; self.R = [r for r in g.R if r not in quitados]; self.L = list(g.L); self.points = self.R + self.L; self.setR = set(self.R); self.lines = g.lines
    def classes(self, Q, j): return self.g.classes(Q, j)
    def rank3(self, Q): return self.g.rank3(Q)
    def lugar(self, c, cl):
        l = self.g.linea(c, next(iter(cl))); lp = l & self.g.setL
        return next(iter(lp)) if lp else ("v",) + tuple(sorted(l & self.g.setR))

def bases(g2, a, rng):
    """Pilas (P1) de g2: primero recta fija, despues el buscador exhaustivo. Devuelve lista de (sigma, filas)."""
    dec = sorted(g2.R, key=lambda r: (-a[r], r)); sig = [[r1] + [r for r in dec if r != r1] for r1 in dec]; out = []
    h = buscar_omega(g2, a, 600, rng, sig)
    if h is not None: out.append((h[0], filas_om(g2, h[0], h[1])))
    rr = search(g2, a, sigmas=sig)
    if rr: out.append((list(rr[0][0]), [list(pi) for _, pi in rr[0][1]]))
    return out

def buscar_pelado_R(g, a, rng, cuantos):
    """cuantos = 1 (W1g) o 2 (W2g). Devuelve la lista de etapas o None."""
    Rp = sorted(g.R, key=lambda r: (-a[r], r))
    elecciones = [(p,) for p in Rp] if cuantos == 1 else [(p1, p2) for p1 in Rp for p2 in Rp if p1 != p2]
    for pel in elecciones:
        g2 = SinR(g, set(pel))
        for sigma, filas in bases(g2, a, rng):
            for ef_b in ((2, 0), (0, 2)):
                cola = [(q, 1, ef_b, fila) for q, fila in zip(sigma, filas)]
                if cuantos == 2:
                    p1, p2 = pel; cl2 = g.classes(set(g.points) - {p1}, p2); mitad = []
                    for pi2 in itertools.permutations(cl2):
                        for ef2 in ((1, 2), (2, 1)):
                            et2 = [(p2, 0, ef2, list(pi2))] + cola
                            if M.valido_num(et2, a): mitad.append(et2)
                else:
                    p1 = pel[0]; mitad = [cola]
                cl1 = g.classes(set(g.points), p1)
                for et2 in mitad:
                    for pi1 in itertools.permutations(cl1):
                        for ef1 in ((0, 1), (1, 0)):
                            et = [(p1, 2, ef1, list(pi1))] + et2
                            if M.valido_num(et, a): return et
    return None

def cubrir(nombre, orden, tope, log=print):
    k, largas, pos = geometria(nombre); g = GeoRL(k, largas, pos, 0); rng = random.Random(1)
    V = {p: z3.Real(p) for p in g.points}; sol = z3.Solver()
    for p in g.points: sol.add(V[p] > 0)
    o = [g.R[int(ch)] for ch in orden]
    for i in range(k - 1): sol.add(V[o[i]] >= V[o[i + 1]])
    cons = []; cuenta = {"OM": 0, "D": 0, "W1g": 0, "W2g": 0, "P1": 0}; t0 = time.time(); tz = 0.0; chk = 0
    while True:
        if time.time() - t0 > tope:
            log("%s orden %s: CORTADO por tope; construcciones %d %s; z3 %.0f s" % (nombre, orden, len(cons), cuenta, tz)); return False, cons
        t1 = time.time(); r = sol.check(); tz += time.time() - t1
        if r != z3.sat:
            log("%s orden %s: CUBIERTO (%s); construcciones %d %s; ideales chequeados %d; %.0f s (z3 %.0f s)" % (nombre, orden, r, len(cons), cuenta, chk, time.time() - t0, tz)); return r == z3.unsat, cons
        md = sol.model(); vals = [md.eval(V[p], model_completion=True).as_fraction() for p in g.points]
        den = 1
        for v in vals: den = den * v.denominator // math.gcd(den, v.denominator)
        w = [int(v * den) for v in vals]; gg = 0
        for x in w: gg = math.gcd(gg, x)
        a = {p: x // gg for p, x in zip(g.points, w)}
        dec = sorted(g.R, key=lambda r_: (-a[r_], r_)); sig_dec = [[r1] + [r_ for r_ in dec if r_ != r1] for r1 in dec]
        F = None; fam = None; dato = None
        h = buscar_omega(g, a, 1500, rng, sig_dec)
        if h is not None:
            filas = filas_om(g, h[0], h[1]); F = formula_pila(filas, h[0], V); fam = "OM"; dato = {"sigma": h[0], "filas": [[sorted(c) for c in f] for f in filas]}
        if F is None:
            c = C.buscar_D(g, a, rng, sig_dec)
            if c is not None:
                F = C.formula_D(g, c, V); fam = "D"; et = C.etapas_D(g, c); dato = {"etapas": [(p, d, list(ef), [sorted(x) for x in cl]) for p, d, ef, cl in et]}
        if F is None:
            rr = search(g, a, sigmas=sig_dec)
            if rr:
                sigma = list(rr[0][0]); filas = [list(pi) for _, pi in rr[0][1]]; F = formula_pila(filas, sigma, V); fam = "P1"; dato = {"sigma": sigma, "filas": [[sorted(c) for c in f] for f in filas]}
        for cuantos, nombre_f in ((1, "W1g"), (2, "W2g")):
            if F is None:
                et = buscar_pelado_R(g, a, rng, cuantos)
                if et is not None:
                    F = M.formula(et, V); fam = nombre_f; dato = {"etapas": [(p, d, list(ef), [sorted(x) for x in cl]) for p, d, ef, cl in et]}
                    if sum(a.values()) <= 80:
                        ok, msg = full_check_3axis(g, a, et); chk += 1; assert ok, (a, msg)
        if F is None:
            log("%s orden %s: SIN CONSTRUCCION en %s (construcciones hasta ahi: %d %s)" % (nombre, orden, a, len(cons), cuenta)); return False, cons
        s = z3.Solver(); s.add(F)
        for p in g.points: s.add(V[p] == a[p])
        assert s.check() == z3.sat, ("la formula no vale en la muestra", fam)
        dato["familia"] = fam; cons.append(dato); cuenta[fam] += 1; sol.add(z3.Not(F))
        if len(cons) % 50 == 0: log("   ... %d construcciones %s, %.0f s (z3 %.0f s)" % (len(cons), cuenta, time.time() - t0, tz))

if __name__ == "__main__":
    nombre, orden = sys.argv[1], sys.argv[2]; tope = int(sys.argv[3]) if len(sys.argv) > 3 else 900
    ok, cons = cubrir(nombre, orden, tope, log=lambda s: print(s, flush=True))
    with gzip.open(os.path.join(AQUI, "cert_w2_%s_%s.json.gz" % (nombre, orden)), "wt") as fh: json.dump({"geometria": nombre, "orden": orden, "cubierto": ok, "construcciones": cons}, fh, default=str)
