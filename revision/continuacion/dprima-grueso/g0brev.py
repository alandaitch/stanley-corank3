# Teorema 9.1 (sección 9 nueva): control propio.
# Hipótesis y E propios. Pisos finos de S' por dos fuentes:
#   "dp": el D' del autor con su orden de colas (caja negra, sólo lectura);
#   "milp": una PVE fina cualquiera de S' hallada por el programa entero propio.
# La prueba del teorema sirve para cualquier PVE fina de S'. Por eso la fuente "milp" controla el argumento.
# Construcción gruesa e ideal propios. Verificación contra h de la geometría.
import sys, json, random, itertools
from geo import Esp, pg2, restringir, espacio_azar, h_dual
from pve import ideal, verificar, buscar_milp, ventanas_ok
sys.path.insert(0, "../../../avances-2026-11-28/pesos-uno-y-dos")
sys.path.insert(0, "../../../avances-2026-11-28/dprima-grueso")

def hip(E):
    U = {p for p in range(E.m) if E.w[p] == 1}
    if not U: return None
    for L0 in E.lines:
        if not U <= L0: continue
        if any(E.wl(L) > 5 for L in E.lines if L != L0 and L & U): continue
        D0 = L0 - U
        if len(D0) < 2: continue
        Lp = {frozenset(L - U) for L in E.lines if len(L - U) >= 2}
        Sp = [p for p in range(E.m) if p not in U]
        if max(len(L) for L in Lp) > len(D0): continue
        if any(set(Sp) <= L for L in Lp): continue
        return L0
    return None

def finos_dp(n1, K1, sec):
    from dprima import dprime_chains
    from g0b import pisos_con_cola
    ch, why = dprime_chains(n1, K1, sec)
    if ch is None: return None
    return pisos_con_cola(n1, K1, ch)

def finos_milp(n1, K1, sec):
    r, pis = buscar_milp(n1, K1, sec, (1,) * (n1 - K1), tl=60)
    if pis is None: return None
    out = []
    for _, c in pis:
        r = 0
        for x in reversed(c):
            if x == 1: r += 1
            else: break
        out.append((list(c), r))
    return out

def grueso(E, L0, finos):
    U = [p for p in L0 if E.w[p] == 1]; u0 = len(U)
    Ecnt = sum(1 for L in E.lines if L != L0 and E.wl(L) == 5)
    crit = 0; rprev = 10 ** 9
    for _, r in finos:
        crit += min(r, rprev, u0); rprev = r
    if crit < Ecnt: return None, "criterio", crit, Ecnt
    pisos = []; resto = Ecnt; rprev = 10 ** 9
    for comp, r in finos:
        sj = min(r, rprev, u0, resto); resto -= sj; rprev = r
        c = [2 * x for x in comp]
        for i in range(sj):
            assert c[len(c) - 1 - i] == 2
            c[len(c) - 1 - i] = 3
        pisos.append((2, c + [1] * (u0 - sj)))
    return pisos, "ok", crit, Ecnt

def caso(E, fuentes=("dp", "milp")):
    L0 = hip(E)
    if L0 is None: return None
    U = {p for p in range(E.m) if E.w[p] == 1}
    Sp = [p for p in range(E.m) if p not in U]
    Lp = {frozenset(L - U) for L in E.lines if len(L - U) >= 2 and L != L0}
    n1, K1 = len(Sp), len(L0 - U)
    sec = sorted((len(L) for L in Lp if len(L) >= 3), reverse=True)
    h = None; r = {"n": E.n, "u0": len(U), "x": n1 - K1}
    for f in fuentes:
        fin = finos_dp(n1, K1, sec) if f == "dp" else finos_milp(n1, K1, sec)
        if fin is None: r[f] = "sin pisos finos"; continue
        pis, why, crit, Ec = grueso(E, L0, fin)
        r[f + "_crit"] = [crit, Ec]
        if pis is None: r[f] = why; continue
        if h is None: h = h_dual(E)
        r[f] = verificar(ideal(E.n, pis), h)[1]
        if r[f] != "ok": r[f + "_ventanas"] = ventanas_ok(E.n, pis)
    return r

if __name__ == "__main__":
    modo, seed, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed); st = {}; c = 0; it = 0
    pgs = {q: pg2(q) for q in (4, 5, 7, 8, 9)}
    while c < N and it < 400 * N:
        it += 1
        q = rng.choice(list(pgs)); F, pts, idx, lines = pgs[q]
        af = [i for i, p in enumerate(pts) if p[0] == F.one]; inf = [i for i, p in enumerate(pts) if p[0] == 0]
        if modo == "ag":  # X al azar, direcciones al azar; unidades en direcciones con <=2 puntos de X por recta
            X = rng.sample(af, rng.randint(4, min(len(af), 16)))
        else:  # "lineas": X contiene rectas afines largas, para estresar D' con ladrillos grandes
            X = set()
            for _ in range(rng.randint(1, 3)):
                L = rng.choice([L for L in lines if not (L & set(inf)) == L])
                X |= {p for p in L if p in af and rng.random() < 0.8}
            X |= set(rng.sample(af, rng.randint(0, 5))); X = list(X)
        D = rng.sample(inf, rng.randint(2, len(inf)))
        buenos = [d for d in D if all(len((L & set(X))) <= 2 for L in lines if d in L)]
        if not buenos: continue
        Uset = set(rng.sample(buenos, rng.randint(1, len(buenos))))
        sub = X + D
        try: E = Esp(len(sub), restringir(sub, lines), [1 if g in Uset else 2 for g in sub])
        except AssertionError: continue
        if E.n > 46: continue
        r = caso(E)
        if r is None: continue
        c += 1
        k = str((r.get("dp"), r.get("milp"))); st[k] = st.get(k, 0) + 1
        if r.get("dp") != "ok" or r.get("milp") not in ("ok", "criterio"):
            r["q"] = q; r["bloques"] = sorted(sorted(L) for L in E.lines if len(L) >= 3); r["w"] = E.w
            print(json.dumps(r), flush=True)
    print(json.dumps({"modo": modo, "casos": c, "resumen": st}), flush=True)
