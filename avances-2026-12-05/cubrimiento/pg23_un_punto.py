# Demostracion del motor general en PG(2,3): en el punto de pesos donde las familias OM, P1 y D no dan construccion,
# busca un certificado con dos puntos de R pelados (ejes z y x) y una pila de recta fija de lo que queda (eje y).
# Uso: python3 pg23_un_punto.py
import sys, os, itertools, random, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import cubrir_rl as C, prueba_pg23 as PG, pelado_general as M
from gp5_4_ag_lib import hvec
g = C.GeoRL(9, PG.LARGAS, PG.CLASES, 0)
a = dict(zip(g.R, (36, 36, 36, 36, 36, 34, 12, 9, 8))); a.update(dict(zip(g.L, (16, 1, 51, 21))))
rng = random.Random(1); t0 = time.time()

class SinR:
    """Vista de g sin algunos puntos de R."""
    def __init__(self, g, quitados):
        self.g = g; self.R = [r for r in g.R if r not in quitados]; self.L = list(g.L); self.points = self.R + self.L; self.setR = set(self.R)
    def classes(self, Q, j): return self.g.classes(Q, j)
    def rank3(self, Q): return self.g.rank3(Q)
    def lugar(self, c, cl):
        l = self.g.linea(c, next(iter(cl))); lp = l & self.g.setL
        return next(iter(lp)) if lp else ("v",) + tuple(sorted(l & self.g.setR))

hallado = None
pares = [(p1, p2) for p1 in g.R for p2 in g.R if p1 != p2]; rng.shuffle(pares)
for p1, p2 in pares:
    g2 = SinR(g, {p1, p2}); dec = sorted(g2.R, key=lambda r: (-a[r], r))
    sigmas = [[r1] + [r for r in dec if r != r1] for r1 in dec]
    base = C.buscar_omega(g2, a, 800, rng, sigmas)
    if base is None: continue
    sigma, om = base; filas = C.filas_om(g2, sigma, om)
    for ef_b in ((2, 0), (0, 2)):
        et_base = [(q, 1, ef_b, fila) for q, fila in zip(sigma, filas)]
        cl2 = g.classes(set(g.points) - {p1}, p2)
        for pi2 in itertools.permutations(cl2):
            for ef2 in ((1, 2), (2, 1)):
                et2 = [(p2, 0, ef2, list(pi2))] + et_base
                if not M.valido_num(et2, a): continue
                cl1 = g.classes(set(g.points), p1)
                for pi1 in itertools.permutations(cl1):
                    for ef1 in ((0, 1), (1, 0)):
                        et = [(p1, 2, ef1, list(pi1))] + et2
                        if M.valido_num(et, a): hallado = et; break
                    if hallado: break
                if hallado: break
            if hallado: break
        if hallado: break
    if hallado: break
print("PG(2,3), punto sin construccion OM/P1/D: certificado con dos puntos de R pelados %s  (%.0f s)" % ("HALLADO" if hallado else "no hallado", time.time() - t0))
if hallado:
    for st in hallado: print("   ", st[0], "eje", st[1], st[2], [sorted(c) for c in st[3]])
    # control con masa chica: el mismo certificado con los pesos divididos no se puede; se controla la formula en el punto
    import z3
    V = {p: z3.Real(p) for p in g.points}; F = M.formula(hallado, V); s = z3.Solver(); s.add(F)
    for p in g.points: s.add(V[p] == a[p])
    print("    la formula vale en el punto:", s.check() == z3.sat)
