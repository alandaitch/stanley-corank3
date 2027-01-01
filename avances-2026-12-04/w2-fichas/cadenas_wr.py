# Familia CWR (dos escalas): la cadena del eje z empieza con p puntos pesados de R (pila de 1 eje, "la clase que muere al final")
# y sigue con puntos de L pelados; el eje x lleva puntos de L pelados; el eje y lleva la pila H2 de L mas los puntos livianos de R.
# Con p = 0 es la familia CW. Todo son cuentas; no hay busqueda exhaustiva de pilas.
# Cada certificado hallado se controla armando Gamma completo si la masa total es chica.
# Uso: python3 cadenas_wr.py SEMILLA CANTIDAD K MAXR MAXL [TOPE_SEG]
import random, sys, os, itertools, time, signal
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import cadenas_w as CW
from sondeo_general import GeoGen, config_al_azar
from gp5_4_ag_lib import full_check_3axis
from gp5_4_ag_buscar import search

class Sub:
    """Vista de la geometria g restringida a los puntos Q (se quitaron puntos de R)."""
    def __init__(self, g, quitados):
        self.g = g; self.R = [r for r in g.R if r not in quitados]; self.L = list(g.L)
        self.points = self.R + self.L; self.lines = g.lines
    def classes(self, Q, j): return self.g.classes(Q, j)
    def rank3(self, Q): return self.g.rank3(Q)

def interno(gs, a, cortes_p, m_p):
    """Como CW.certificado_cw sobre gs, mas la union con la etapa externa (cortes_p): el primer punto de Z, o la base si Z es vacia."""
    R = list(gs.R); L = list(gs.L)
    if not R: return None
    esp = [u for u in L if a[u] != 1]
    ordenes = {u: CW.datos_rayos(gs, a, u) for u in esp}
    memo = {}
    extremos = [(None, None)] if len(esp) == 0 else ([(esp[0], None), (None, esp[0])] if len(esp) == 1 else list(itertools.permutations(esp, 2)))
    aRl = sum(a[r] for r in R)
    for h1, h2 in extremos:
        resto = [u for u in esp if u not in (h1, h2)]
        for r1 in R:
            sigma = [r1] + sorted([r for r in R if r != r1], key=lambda r: -a[r])
            C = list(itertools.accumulate(a[q] for q in sigma))
            f = []; ul = []; Q = set(gs.points) - set(resto)
            for q in sigma:
                cl = gs.classes(Q, q)
                c1 = [c for c in cl if h1 in c]; c2 = [c for c in cl if h2 in c]
                f.append(sum(a[x] for x in c1[0]) if c1 else 0); ul.append(sum(a[x] for x in c2[0]) if c2 else 0); Q.discard(q)
            okx = {}; okz = {}; okini = {}
            for u in resto:
                for j, (ro, ps) in enumerate(ordenes[u]):
                    okx[(u, j)] = all(any(C[s] <= m <= C[s] + f[s] for m in ps) for s in range(len(sigma)))
                    okz[(u, j)] = all(any(C[s] <= m <= C[s] + ul[s] for m in ps) for s in range(len(sigma)))
                    okini[(u, j)] = cortes_p is None or all(any(lp <= l <= lp + a[u] for l in cortes_p) for lp in ps)
            for perm in itertools.permutations(resto):
                for corte in range(len(perm) + 1):
                    Z = list(perm[:corte]); X = list(perm[corte:])
                    if cortes_p is not None:
                        aX = sum(a[u] for u in X)
                        if not Z:
                            if not all(any(C[s] <= l <= C[s] + ul[s] for l in cortes_p) for s in range(len(sigma))): continue
                            if X and not any(aRl <= l <= m_p - aX for l in cortes_p): continue
                    sz = cadena_con_inicio(Z, ordenes, a, okz, okini if cortes_p is not None else None, memo)
                    if sz is None: continue
                    sx = CW.cadena_ok(X, ordenes, a, okx, memo)
                    if sx is None: continue
                    return {"h1": h1, "h2": h2, "sigma": sigma, "Z": Z, "X": X,
                            "rayos_Z": [ordenes[u][j][0] for u, j in zip(Z, sz)], "rayos_X": [ordenes[u][j][0] for u, j in zip(X, sx)]}
    return None

def cadena_con_inicio(cad, ordenes, a, final_ok, inicio_ok, memo):
    if not cad: return []
    if inicio_ok is None: return CW.cadena_ok(cad, ordenes, a, final_ok, memo)
    F = [set() for _ in cad]
    F[-1] = set(j for j in range(len(ordenes[cad[-1]])) if final_ok[(cad[-1], j)])
    for i in range(len(cad) - 2, -1, -1):
        u, v = cad[i], cad[i + 1]
        for iu in range(len(ordenes[u])):
            for jv in F[i + 1]:
                key = (u, iu, v, jv)
                if key not in memo: memo[key] = CW.compat(ordenes[u][iu][1], ordenes[v][jv][1], a[v])
                if memo[key]: F[i].add(iu); break
    F0 = [j for j in sorted(F[0]) if inicio_ok[(cad[0], j)]]
    if not F0: return None
    sel = [F0[0]]
    for i in range(len(cad) - 1):
        u, v = cad[i], cad[i + 1]
        def c(jv, u=u, v=v):
            key = (u, sel[-1], v, jv)
            if key not in memo: memo[key] = CW.compat(ordenes[u][sel[-1]][1], ordenes[v][jv][1], a[v])
            return memo[key]
        sel.append(next(jv for jv in sorted(F[i + 1]) if c(jv)))
    return sel

def certificado_cwr(g, a, pmax=None):
    """Devuelve (etapas completas, p) o None."""
    R = list(g.R); k = len(R)
    c0 = CW.certificado_cw(g, a)
    if c0 is not None: return CW.etapas(g, a, c0), 0
    peso = lambda c: sum(a[x] for x in c)
    for p in range(1, (pmax or k - 1) + 1):
        for r1 in R:
            pes = [r1] + sorted([r for r in R if r != r1], key=lambda r: -a[r])[:p - 1]
            Q = set(g.points); et = []; ok = True; exceso_prev = 0
            for s, q in enumerate(pes):
                cl = g.classes(Q, q)
                if s < p - 1:
                    sig = pes[s + 1]; delta = a[sig]
                    D = [c for c in cl if sig in c][0]; otros = [c for c in cl if c is not D]
                    if any(peso(c) > delta + 1 for c in otros): ok = False; break
                    if peso(D) < exceso_prev: ok = False; break          # receptora de la clase que murio antes
                    et.append((q, 2, (0, 1), sorted(otros, key=lambda c: (peso(c), sorted(c)[0])) + [D]))
                    exceso_prev = peso(D) - delta if peso(D) - delta >= 2 else 0
                else:
                    orden = sorted(cl, key=lambda c: (peso(c), sorted(c)[0]))
                    if peso(orden[-1]) < exceso_prev: ok = False; break
                    et.append((q, 2, (0, 1), orden))
                    cortes_p = list(itertools.accumulate(peso(c) for c in orden))[:-1]; m_p = sum(peso(c) for c in orden)
                Q.discard(q)
            if not ok: continue
            gs = Sub(g, set(pes))
            ci = interno(gs, a, cortes_p, m_p)
            if ci is None: continue
            return et + CW.etapas(gs, a, ci), p
    return None

class Tope(Exception): pass
def _al(sig, frm): raise Tope()

if __name__ == "__main__":
    signal.signal(signal.SIGALRM, _al)
    seed, cnt, k, maxr, maxl = map(int, sys.argv[1:6]); tope = int(sys.argv[6]) if len(sys.argv) > 6 else 5
    rng = random.Random(seed)
    res = {"CW": 0, "CWR": 0, "P1": 0, "sin_P1": 0, "tope": 0}; chk = malos = 0; ej = []; t0 = time.time(); hechas = 0
    while hechas < cnt:
        pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
        if len(g.L) < 3: continue
        a = {r: rng.randint(1, maxr) for r in g.R}
        esp = rng.sample(g.L, rng.randint(3, min(7, len(g.L))))
        for u in g.L: a[u] = rng.randint(2, maxl) if u in esp else 1
        hechas += 1
        c = certificado_cwr(g, a)
        if c is not None:
            et, p = c; res["CW" if p == 0 else "CWR"] += 1
            if sum(a.values()) <= (56 if p == 0 else 90):
                ok, msg = full_check_3axis(g, a, et); chk += 1
                if not ok: malos += 1; print("CERTIFICADO MALO p=%d" % p, pos, a, msg, flush=True)
            continue
        try:
            signal.alarm(tope); r = search(g, a); signal.alarm(0); key = "P1" if r else "sin_P1"
        except Tope: key = "tope"
        res[key] += 1
        if key != "P1" and len(ej) < 5: ej.append((key, pos, a))
    print("familia CWR, k = %d (R en 1..%d, pesados de L en 2..%d, tope %d s): %s; Gamma chequeados %d, malos %d  (%.0f s)" % (k, maxr, maxl, tope, res, chk, malos, time.time() - t0), flush=True)
    for e in ej: print("   sin CW ni CWR:", e)
