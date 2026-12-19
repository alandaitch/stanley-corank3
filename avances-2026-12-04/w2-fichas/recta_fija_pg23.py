# Recta fija sin posicion general: subconfiguraciones de PG(2,3) con una recta L (2 a 4 puntos) y R con ternas colineales.
# Los lugares son los 4 puntos de la recta L de PG(2,3): reales si estan en N, virtuales (peso 0) si no.
# Una clase puede llevar varias fichas. Para cada instancia y cada sigma = (r_1; resto decreciente):
#   OM = existe omega (24 ordenes) con Lema 4 exacto;  P1 = existe pila (P1) con ordenes de clases libres (programacion dinamica).
# Uso: python3 recta_fija_pg23.py SEMILLA CANTIDAD MINR MAXR MINL MAXL [RMIN RMAX]   (RMIN, RMAX: cantidad de puntos de R)
import random, sys, os, itertools
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from gp5_4_ag_lib import lema4, check_1axis, full_check_1axis
from pesos_separados import pg23, Sub

pts, lines = pg23(); nom = {p: "p%d" % i for i, p in enumerate(pts)}
LIN = [frozenset(nom[p] for p in l) for l in lines]; L0 = LIN[0]
def lugar_de(c, cl):
    l = next(l for l in LIN if c in l and cl <= l); (u,) = tuple(l & L0); return u

def etapas_sigma(g, a, sigma):
    Q = set(g.points); out = []
    for c in sigma:
        out.append([(lugar_de(c, cl), sum(a[x] for x in cl), cl) for cl in g.classes(Q, c)]); Q.discard(c)
    return out

def omega_pila(g, a, sigma, tb):
    for om in itertools.permutations(sorted(L0)):
        rango = {u: i for i, u in enumerate(om)}
        W = [[w for _, w, _ in sorted(f, key=lambda x: rango[x[0]])] for f in tb]
        if all(lema4(W[s], W[s + 1], a[sigma[s + 1]])[0] for s in range(len(W) - 1)):
            return om, [(c, [cl for _, _, cl in sorted(f, key=lambda x: rango[x[0]])]) for c, f in zip(sigma, tb)]
    return None

def p1_libre(a, sigma, tb):
    viables = set(itertools.permutations([w for _, w, _ in tb[0]]))
    for s in range(len(tb) - 1):
        d = a[sigma[s + 1]]; sig = set()
        for p2 in set(itertools.permutations([w for _, w, _ in tb[s + 1]])):
            if any(lema4(list(p1), list(p2), d)[0] for p1 in viables): sig.add(p2)
        viables = sig
        if not viables: return False
    return True

if __name__ == "__main__":
    seed, cnt, minr, maxr, minl, maxl = map(int, sys.argv[1:7]); rmin, rmax = (int(sys.argv[7]), int(sys.argv[8])) if len(sys.argv) > 8 else (4, 9)
    rng = random.Random(seed); hechas = om_si = p1_si = p1_sin_om = malos = 0; ej = []; por = {}
    resto = sorted(set(nom.values()) - L0)
    while hechas < cnt:
        Ls = rng.sample(sorted(L0), rng.randint(2, 4)); Rs = rng.sample(resto, rng.randint(rmin, rmax)); S = Ls + Rs; g = Sub(S, LIN)
        if not g.rank3(S) or not g.rank3(Rs + Ls[:1]): continue
        a = {r: rng.randint(minr, maxr) for r in Rs}; a.update({u: rng.randint(minl, maxl) for u in Ls})
        hechas += 1; nr = len(Rs); por.setdefault(nr, [0, 0, 0]); por[nr][0] += 1
        sigmas = [[r1] + sorted([r for r in Rs if r != r1], key=lambda r: (-a[r], r)) for r1 in Rs]
        hallada = None; p1 = False
        for sigma in sigmas:
            tb = etapas_sigma(g, a, sigma); r = omega_pila(g, a, sigma, tb)
            if r is not None: hallada = (sigma, r); break
        if hallada is None:
            for sigma in sigmas:
                if p1_libre(a, sigma, etapas_sigma(g, a, sigma)): p1 = True; break
        if hallada is not None:
            ok, msg = check_1axis(g, a, hallada[1][1])
            if ok and sum(a.values()) <= 100: ok, msg = full_check_1axis(g, a, hallada[1][1])
            if ok: om_si += 1; p1_si += 1; por[nr][1] += 1; por[nr][2] += 1
            else: malos += 1; print("PILA MALA", S, a, msg, flush=True)
        elif p1: p1_si += 1; p1_sin_om += 1; por[nr][2] += 1
        elif len(ej) < 4: ej.append((Ls, Rs, a))
    print("PG(2,3), R en %d..%d, L en %d..%d, |R| de %d a %d: %d instancias; con pila de recta fija %d; con pila (P1) %d (de ellas sin recta fija %d); sin pila (P1) con sigma decreciente %d; malas %d" % (minr, maxr, minl, maxl, rmin, rmax, cnt, om_si, p1_si, p1_sin_om, cnt - p1_si - malos, malos))
    print("   por |R| (instancias, recta fija, (P1)):", dict(sorted(por.items())))
    for e in ej: print("   sin (P1):", e)
