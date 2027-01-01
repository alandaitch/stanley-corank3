# Familia CW: cadenas de pelado W1 sobre una pila H2.
# N = L ∪ R, R en posicion general. Se eligen dos extremos h1, h2 en L. Todos los demas puntos de L con peso distinto
# de 1 se pelan: una cadena por el eje z y otra por el eje x (de afuera hacia adentro). La base es la pila H2 de lo que queda.
# Condiciones (todas son cuentas con sumas prefijas de rayos; no hay busqueda de pilas):
#   - entre dos pelados seguidos del mismo eje (u afuera, v adentro): cada suma prefija l' de v tiene una l de u con l' <= l <= l' + a(v);
#   - el de mas adentro del eje x: para cada etapa s hay M con C_s <= M <= C_s + f_s (f_s = primera clase de la base);
#   - el de mas adentro del eje z: lo mismo con u_s (ultima clase de la base).
# Cada certificado hallado se controla armando Gamma (programa de otra IA) si la masa total es chica.
# Uso: python3 cadenas_w.py SEMILLA CANTIDAD MAXR MAXL [TOPE_SEG]
import random, sys, os, itertools, time, signal
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from gp5_4_ag_lib import Geo, full_check_3axis
from gp5_4_ag_buscar import search

def datos_rayos(g, a, u):
    setR = set(g.R)
    rayos = [c for c in g.classes(setR | {u}, u) if c <= setR]
    out = []
    for ro in itertools.permutations(rayos):
        ps = tuple(itertools.accumulate(sum(a[x] for x in c) for c in ro))
        out.append((ro, ps))
    # sin repetir conjuntos de sumas iguales
    vistos = {}; res = []
    for ro, ps in out:
        if ps not in vistos: vistos[ps] = 1; res.append((ro, ps))
    return res

def compat(ps_u, ps_v, av):
    return all(any(lp <= l <= lp + av for l in ps_u) for lp in ps_v)

def cadena_ok(cad, ordenes, a, final_ok, memo):
    """cad: puntos de afuera hacia adentro. Devuelve la lista de indices de orden de rayos, o None."""
    if not cad: return []
    F = [set() for _ in cad]
    F[-1] = set(j for j in range(len(ordenes[cad[-1]])) if final_ok[(cad[-1], j)])
    for i in range(len(cad) - 2, -1, -1):
        u, v = cad[i], cad[i + 1]
        for iu in range(len(ordenes[u])):
            for jv in F[i + 1]:
                key = (u, iu, v, jv)
                if key not in memo: memo[key] = compat(ordenes[u][iu][1], ordenes[v][jv][1], a[v])
                if memo[key]: F[i].add(iu); break
    if not F[0]: return None
    sel = [min(F[0])]
    for i in range(len(cad) - 1):
        u, v = cad[i], cad[i + 1]
        def c(jv, u=u, v=v):
            key = (u, sel[-1], v, jv)
            if key not in memo: memo[key] = compat(ordenes[u][sel[-1]][1], ordenes[v][jv][1], a[v])
            return memo[key]
        sel.append(next(jv for jv in sorted(F[i + 1]) if c(jv)))
    return sel

def certificado_cw(g, a):
    R = list(g.R); L = list(g.L); setR = set(R)
    esp = [u for u in L if a[u] != 1]
    ordenes = {u: datos_rayos(g, a, u) for u in esp}
    memo = {}
    extremos = [(None, None)] if len(esp) == 0 else ([(esp[0], None)] if len(esp) == 1 else list(itertools.permutations(esp, 2)))
    for h1, h2 in extremos:
        resto = [u for u in esp if u not in (h1, h2)]
        for r1 in R:
            sigma = [r1] + sorted([r for r in R if r != r1], key=lambda r: -a[r])
            C = list(itertools.accumulate(a[q] for q in sigma))
            f = []; ul = []; Q = set(g.points) - set(resto)
            for q in sigma:
                cl = g.classes(Q, q)
                c1 = [c for c in cl if h1 in c]; c2 = [c for c in cl if h2 in c]
                f.append(sum(a[x] for x in c1[0]) if c1 else 0); ul.append(sum(a[x] for x in c2[0]) if c2 else 0); Q.discard(q)
            okx = {}; okz = {}
            for u in resto:
                for j, (ro, ps) in enumerate(ordenes[u]):
                    okx[(u, j)] = all(any(C[s] <= m <= C[s] + f[s] for m in ps) for s in range(len(sigma)))
                    okz[(u, j)] = all(any(C[s] <= m <= C[s] + ul[s] for m in ps) for s in range(len(sigma)))
            for perm in itertools.permutations(resto):
                for corte in range(len(perm) + 1):
                    Z = list(perm[:corte]); X = list(perm[corte:])
                    sz = cadena_ok(Z, ordenes, a, okz, memo)
                    if sz is None: continue
                    sx = cadena_ok(X, ordenes, a, okx, memo)
                    if sx is None: continue
                    return {"h1": h1, "h2": h2, "sigma": sigma, "Z": Z, "X": X,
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
    for q in c["sigma"]:
        cl = g.classes(Q, q)
        c1 = [x for x in cl if c["h1"] in x]; c2 = [x for x in cl if c["h2"] in x]
        medio = [x for x in cl if c["h1"] not in x and c["h2"] not in x]
        et.append((q, 1, (2, 0), c1 + medio + c2)); Q.discard(q)
    return et

class Tope(Exception): pass
def _alarma(sig, frm): raise Tope()

if __name__ == "__main__":
    signal.signal(signal.SIGALRM, _alarma)
    seed, cnt, maxr, maxl = map(int, sys.argv[1:5]); tope = int(sys.argv[5]) if len(sys.argv) > 5 else 10
    rng = random.Random(seed)
    res = {"CW": 0, "RP": 0, "P1": 0, "sin_P1": 0, "tope": 0}; chk = malos = 0; ej = []; por_n = {}; t0 = time.time()
    for it in range(cnt):
        g = Geo({"A", "B", "C", "h1", "h2", "h3", "h4"}, 0)
        a = {r: rng.randint(1, maxr) for r in g.R}
        nesp = rng.randint(3, 7); esp = rng.sample(g.L, nesp)
        for u in g.L: a[u] = rng.randint(2, maxl) if u in esp else 1
        aR = sum(a[r] for r in g.R); mx = max(a[r] for r in g.R)
        por_n.setdefault(nesp, {"CW": 0, "RP": 0, "P1": 0, "sin_P1": 0, "tope": 0})
        c = certificado_cw(g, a)
        if c is not None:
            res["CW"] += 1; por_n[nesp]["CW"] += 1
            if sum(a.values()) <= 60:
                ok, msg = full_check_3axis(g, a, etapas(g, a, c)); chk += 1
                if not ok: malos += 1; print("CERTIFICADO MALO", a, c, msg, flush=True)
            continue
        if sum(1 for u in g.L if a[u] < aR - mx) <= 1: res["RP"] += 1; por_n[nesp]["RP"] += 1; continue
        try:
            signal.alarm(tope); r = search(g, a); signal.alarm(0)
            k = "P1" if r else "sin_P1"
            if not r and len(ej) < 8: ej.append({x: a[x] for x in a})
        except Tope:
            k = "tope"
        res[k] += 1; por_n[nesp][k] += 1
    print("familia CW (R en 1..%d, especiales en 2..%d, tope %d s): %s; Gamma chequeados %d, malos %d  (%.0f s)" % (maxr, maxl, tope, res, chk, malos, time.time() - t0))
    for n in sorted(por_n): print("   %d puntos de L con peso distinto de 1: %s" % (n, por_n[n]))
    for e in ej: print("   sin CW, sin RP y sin pila (P1):", e)
