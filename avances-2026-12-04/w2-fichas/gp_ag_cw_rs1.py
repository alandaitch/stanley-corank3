# Familia CW' : cadenas de pelado W1 (como CW) sobre una base que es una pila (P1) cualquiera de N'' = N \ (Z ∪ X).
# Aca la base es la pila del Teorema RS1 (un punto pesado h primero, la ficha que muere ultima, resto con exceso <= 1).
# f_s y u_s son los pesos de la primera y la ultima clase de la etapa s de la base. Condiciones (C1), (C2), (C3) de CW.
# Uso: python3 gp_ag_cw_rs1.py SEMILLA CANTIDAD K MAXR MAXL
import random, sys, os, itertools, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
import cadenas_w as CW
from gp_ag_rs1 import hipotesis, pila_rs1
from gp5_4_ag_lib import full_check_3axis, check_1axis

class Sub:
    """N sin los puntos de 'fuera'."""
    def __init__(self, g, fuera):
        fuera = set(fuera)
        self.R = list(g.R); self.L = [u for u in g.L if u not in fuera]; self.points = self.R + self.L
        ls = []
        for l in g.lines:
            m = frozenset(l - fuera)
            if len(m) >= 2 and m not in ls: ls.append(m)
        self.lines = ls
    def classes(self, Q, j):
        Q = set(Q); out = []
        for l in self.lines:
            if j in l:
                c = frozenset((l & Q) - {j})
                if c: out.append(c)
        return out
    def rank3(self, Q):
        Q = set(Q); return len(Q) >= 3 and not any(Q <= l for l in self.lines)

def sigmas_dec(g, a, tope=20):
    for r1 in g.R:
        resto = [r for r in g.R if r != r1]; bl = {}
        for r in resto: bl.setdefault(a[r], []).append(r)
        ps = sorted(bl, reverse=True); c = 0
        for combo in itertools.product(*[itertools.permutations(bl[p]) for p in ps]):
            c += 1
            if c > tope: break
            yield [r1] + [x for b in combo for x in b]

def certificado(g, a):
    esp = [u for u in g.L if a[u] != 1]
    ordenes = {u: CW.datos_rayos(g, a, u) for u in g.L}
    for sigma in sigmas_dec(g, a):
        for h in [None] + esp:
            # conjunto minimo a pelar: punto fijo
            P = set()
            while True:
                gs = Sub(g, P)
                if len(gs.L) < 2: break
                if hipotesis(gs, a, sigma, h): break
                # agregar los puntos que violan
                nuevo = None
                Q = set(gs.points)
                for s, q in enumerate(sigma[:-1]):
                    cl = gs.classes(Q, q); d = a[sigma[s + 1]]
                    D = [c for c in cl if sigma[s + 1] in c][0]
                    for c in cl:
                        if c is D or (h is not None and h in c): continue
                        if sum(a[x] for x in c) > d + 1:
                            uu = [x for x in c if x in gs.L]
                            if uu: nuevo = uu[0]; break
                    if nuevo: break
                    Q.discard(q)
                if nuevo is None:
                    # viola (C): pelar el punto de L de D_s
                    Q = set(gs.points)
                    for s, q in enumerate(sigma[:-2]):
                        cl = gs.classes(Q, q)
                        D = [c for c in cl if sigma[s + 1] in c][0]
                        uu = [x for x in D if x in gs.L and x != h]
                        if uu and not hipotesis(Sub(g, P | {uu[0]}), a, sigma, h): pass
                        if uu: nuevo = uu[0]; break
                        Q.discard(q)
                if nuevo is None or nuevo == h: P = None; break
                P.add(nuevo)
            if P is None or len(Sub(g, P).L) < 2: continue
            gs = Sub(g, P)
            if not hipotesis(gs, a, sigma, h): continue
            base = pila_rs1(gs, a, sigma, h)
            C = list(itertools.accumulate(a[q] for q in sigma))
            f = [sum(a[x] for x in pi[0]) for q, pi in base]
            ul = [sum(a[x] for x in pi[-1]) for q, pi in base]
            okx = {}; okz = {}
            for u in P:
                for j, (ro, ps) in enumerate(ordenes[u]):
                    okx[(u, j)] = all(any(C[s] <= m <= C[s] + f[s] for m in ps) for s in range(len(sigma)))
                    okz[(u, j)] = all(any(C[s] <= m <= C[s] + ul[s] for m in ps) for s in range(len(sigma)))
            memo = {}
            Pl = sorted(P)
            if len(Pl) > 6: continue
            for perm in itertools.permutations(Pl):
                for corte in range(len(perm) + 1):
                    Z = list(perm[:corte]); X = list(perm[corte:])
                    sz = CW.cadena_ok(Z, ordenes, a, okz, memo)
                    if sz is None: continue
                    sx = CW.cadena_ok(X, ordenes, a, okx, memo)
                    if sx is None: continue
                    return {"sigma": sigma, "h": h, "Z": Z, "X": X, "base": base,
                            "rayos_Z": [ordenes[u][j][0] for u, j in zip(Z, sz)], "rayos_X": [ordenes[u][j][0] for u, j in zip(X, sx)]}
    return None

def etapas(g, a, c):
    setR = set(g.R); Q = set(g.points); et = []
    for u, ro in zip(c["Z"], c["rayos_Z"]):
        Lc = [x for x in g.classes(Q, u) if not (x <= setR)]
        et.append((u, 2, (0, 1), list(ro) + Lc)); Q.discard(u)
    for u, ro in zip(c["X"], c["rayos_X"]):
        Lc = [x for x in g.classes(Q, u) if not (x <= setR)]
        et.append((u, 0, (2, 1), list(ro) + Lc)); Q.discard(u)
    for q, pi in c["base"]:
        et.append((q, 1, (2, 0), pi))
    return et

if __name__ == "__main__":
    seed, cnt, k, maxr, maxl = map(int, sys.argv[1:6]); rng = random.Random(seed)
    n = cub = chk = malos = 0; t0 = time.time()
    while n < cnt:
        pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
        if len(g.L) < 3: continue
        a = {r: rng.randint(1, maxr) for r in g.R}
        esp = rng.sample(g.L, rng.randint(3, min(7, len(g.L))))
        for u in g.L: a[u] = rng.randint(2, maxl) if u in esp else 1
        if CW.certificado_cw(g, a) is not None: continue
        n += 1
        c = certificado(g, a)
        if c is None: continue
        cub += 1
        if sum(a.values()) <= 75:
            ok, msg = full_check_3axis(g, a, etapas(g, a, c)); chk += 1
            if not ok: malos += 1; print("MALO", pos, a, c["Z"], c["X"], c["h"], msg, flush=True)
    print("hueco k=%d (R 1..%d, L 2..%d): instancias sin CW %d, con certificado CW' (base RS1) %d; Gamma completos %d, malos %d (%.0f s)" % (k, maxr, maxl, n, cub, chk, malos, time.time() - t0))
