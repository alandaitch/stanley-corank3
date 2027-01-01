# Verificador de certificados de 1 eje, escrito aparte de los programas de busqueda.
# 1. Arma la geometria de la configuracion desde sus rectas (no usa GeoGen).
# 2. Expande cada construccion en su lista explicita de pilas de 1 eje (orden de borrado + orden de clases por etapa):
#    OM: una pila. LF e IR: todas las elecciones de la regla en las etapas de L (rayos por el orden de R; clase de L primera o ultima).
#    G1: la pila guardada.
# 3. Controla las clases de cada pila con la biblioteca de otra IA (gp5_4_ag_lib.check_stack_classes).
# 4. Escribe con codigo propio el Lema 4 de cada pila y pide a z3 un punto de la camara fuera de todas: espera unsat.
# 5. Muestreo: puntos enteros al azar de la camara; si caen en una pila, check_1axis y, con masa <= 110, el ideal completo (otra IA).
# Uso: python3 verificar.py CERT.json.gz [MUESTRAS]
import sys, os, gzip, json, itertools, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
sys.path.insert(0, os.path.join(AQUI, "..", "recta-liviana"))
import z3
from gp5_4_ag_lib import check_stack_classes, check_1axis, full_check_1axis
import barrer_liviano as BL      # solo para la lista de configuraciones (enumeracion ya verificada por otra IA)

class Geo:
    """Geometria desde sus rectas. largas: rectas de R con 3 o mas puntos (tuplas de indices). pos: por cada anfitrion, sus rectas de R."""
    def __init__(self, k, pos, nfree, largas=()):
        self.R = ["r%d" % i for i in range(k)]
        self.L = ["u%d" % i for i in range(len(pos))] + ["f%d" % i for i in range(nfree)]
        self.points = self.R + self.L
        rect = []
        if len(self.L) >= 2: rect.append(frozenset(self.L))
        host = {}
        for i, grupo in enumerate(pos):
            for l in grupo: host[tuple(sorted(l))] = "u%d" % i
        rR = [tuple(sorted(l)) for l in largas]
        for x, y in itertools.combinations(range(k), 2):
            if not any(x in l and y in l for l in rR): rR.append((x, y))
        for l in rR:
            s_ = set("r%d" % x for x in l)
            if l in host: s_.add(host[l])
            rect.append(frozenset(s_))
        for p, q in itertools.combinations(self.points, 2):
            if not any(p in l and q in l for l in rect): rect.append(frozenset((p, q)))
        for l1, l2 in itertools.combinations(rect, 2): assert len(l1 & l2) <= 1
        self.lines = rect
    def classes(self, Q, j):
        return [frozenset((l & set(Q)) - {j}) for l in self.lines if j in l and (l & set(Q)) - {j}]
    def rank3(self, Q):
        Q = set(Q); return len(Q) >= 3 and not any(Q <= l for l in self.lines)
    def recta(self, p, q):
        return next(l for l in self.lines if p in l and q in l)

def filas_pila_rf(g, orden, omega):
    """Pila con etapas de R ordenadas por omega (lugares: punto de L presente de la recta, o ('v', ri, rj)) y etapas de L sin fijar."""
    setR = set(g.R); Q = set(g.points); out = []
    rango = {x: i for i, x in enumerate(omega)}
    for p in orden:
        if p in setR:
            fila = []
            for cl in g.classes(Q, p):
                l = g.recta(p, next(iter(cl))); lp = (l & Q) - setR
                lugar = next(iter(lp)) if lp else ("v",) + tuple(sorted(l & setR))
                fila.append((rango[str(lugar)], cl))
            out.append([[cl for _, cl in sorted(fila, key=lambda x: x[0])]])
        else:
            cl = g.classes(Q, p); rayos = [c for c in cl if c <= setR]; resto = [c for c in cl if not c <= setR]
            sR = [x for x in orden if x in setR]; pos = {r: i for i, r in enumerate(sR)}
            ro = sorted(rayos, key=lambda c: min(pos[x] for x in c))
            ops = [resto + ro, ro + resto] if resto else [ro]
            out.append([list(f) for f in {tuple(f): 1 for f in ops}])
        Q.discard(p)
    return out

def expandir(g, c):
    """Lista de pilas explicitas (orden, filas)."""
    if c["familia"] in ("G1", "P1"):
        return [(c["orden"], [[frozenset(cl) for cl in f] for f in c["filas_en_muestra"]])]
    if "orden_completo" in c: orden = list(c["orden_completo"])
    elif c["familia"] == "OM": orden = list(c["sigma"])
    else: orden = list(c["P"]) + list(c["sigma"])
    ops = filas_pila_rf(g, orden, c["omega"])
    Q = set(g.points); n = 0                     # cortar cuando lo que queda es colineal
    for p in orden:
        if not g.rank3(Q): break
        Q.discard(p); n += 1
    assert all(len(f) <= 1 for fs in ops[n:] for f in fs)
    orden, ops = orden[:n], ops[:n]
    return [(orden, list(el)) for el in itertools.product(*ops)]

def region(pila, V):
    orden, filas = pila; conj = []
    def pref(f):
        out = []; acc = z3.RealVal(0)
        for cl in f[:-1]:
            acc = acc + z3.Sum([V[x] for x in sorted(cl)]); out.append(acc)
        return out
    for s in range(len(orden) - 1):
        A = pref(filas[s]); B = pref(filas[s + 1]); d = V[orden[s + 1]]
        for lp in B: conj.append(z3.Or([z3.And(lp <= l, l <= lp + d) for l in A]) if A else z3.BoolVal(False))
    return z3.And(conj) if conj else z3.BoolVal(True)

def vale(pila, a):
    orden, filas = pila
    W = [list(itertools.accumulate(sum(a[x] for x in cl) for cl in f))[:-1] for f in filas]
    return all(all(any(lp <= l <= lp + a[orden[s + 1]] for l in W[s]) for lp in W[s + 1]) for s in range(len(orden) - 1))

if __name__ == "__main__":
    cert = json.load(gzip.open(sys.argv[1], "rt")); nmu = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    confs = BL.configuraciones(5); M, S = confs[cert["ci"]]
    pos = [[e[0], e[1]] for e in M] + [[l] for l in S]; nfree = max(0, 2 - len(pos))
    g = Geo(5, pos, nfree); V = {p: z3.Real(p) for p in g.points}
    pilas = []; malas = 0
    for c in cert["construcciones"]:
        for pila in expandir(g, c):
            ok, msg = check_stack_classes(g, list(zip(*pila)))
            if not ok: malas += 1; continue
            pilas.append(pila)
    sol = z3.Solver()
    for p in g.points: sol.add(V[p] > 0)
    o = [g.R[int(ch)] for ch in cert["orden"]]
    for i in range(len(o) - 1): sol.add(V[o[i]] >= V[o[i + 1]])
    if cert.get("restriccion") == "tercero":
        sol.add(z3.Or([V[u] >= V[o[2]] for u in g.L if u.startswith("u")]))
    for pila in pilas: sol.add(z3.Not(region(pila, V)))
    r = sol.check()
    rng = random.Random(5); dentro = completos = 0
    for _ in range(nmu):
        m = rng.choice((8, 15, 40))
        wR = sorted((rng.randint(1, m) for _ in o), reverse=True); a = dict(zip(o, wR))
        for u in g.L: a[u] = rng.randint(1, 3 * m)
        if cert.get("restriccion") == "tercero" and not any(a[u] >= wR[2] for u in g.L if u.startswith("u")): continue
        hit = next((p for p in pilas if vale(p, a)), None)
        if hit is None:
            if r == z3.unsat: print("PUNTO SIN PILA a pesar de unsat:", a); sys.exit(1)
            continue
        dentro += 1
        ok, msg = check_1axis(g, a, list(zip(*hit))); assert ok, (a, msg)
        if sum(a.values()) <= 110:
            ok, msg = full_check_1axis(g, a, list(zip(*hit))); assert ok, (a, msg); completos += 1
    print("%s: construcciones %d; pilas explicitas %d; clases mal %d; z3 %s; muestra: %d puntos en alguna pila, %d ideales completos, 0 fallas"
          % (os.path.basename(sys.argv[1]), len(cert["construcciones"]), len(pilas), malas, r, dentro, completos), flush=True)
