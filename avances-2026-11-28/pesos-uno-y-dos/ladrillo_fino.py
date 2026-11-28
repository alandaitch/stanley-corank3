# Extensión del teorema 10.1: perfil completo del primer ladrillo, f(s) = 1 + #{i : min(R_i,k) >= s}.
# Grupos no designados en orden decreciente; designado (el mayor) al final.
# Condición: para todo Z < min(k', c_r), el primer corte >= Z+1 es <= Z+1+f(Z+1).
import random, sys
from itertools import accumulate
from nucleo import *
from dprima import profile
from insercion import base_dilated, insert, sub_geo
def data(G, x):
    rest = [p for p in G.pts if p != x]
    H = Geo(rest, sub_geo(G, rest), {p: 1 for p in rest})
    n, K, sec = profile(H); k = n - K
    J = max([m - 2 for m in sec], default=0)
    R = [sum(max(m - 1 - i, 0) for m in sec) for i in range(J + 1)]
    return n, K, k, J, R
def cond_fina(G, x):
    n, K, k, J, R = data(G, x)
    f = lambda s: 1 + sum(1 for i in range(1, J + 1) if min(R[i], k) >= s)
    gs = sorted((len(L) - 1 for L in G.lines if x in L), reverse=True)
    g_des = gs[0]; rest = gs[1:]
    if g_des > K: return False
    cuts = list(accumulate(rest))  # c_1..c_r ; c_r = n - g_des
    for Z in range(0, min(k, cuts[-1] if cuts else 0)):
        nxt = min(c for c in cuts if c >= Z + 1)
        if nxt > Z + 1 + f(Z + 1): return False
    return True
def cond_101(G, x):
    n, K, k, J, R = data(G, x)
    q1 = sum(1 for i in range(1, J + 1) if R[i] >= k)
    gs = sorted(len(L) - 1 for L in G.lines if x in L)
    return gs[-1] <= K and all(g <= q1 + 2 for g in gs[:-1])
def run(G, x, a=1, b=2):
    rest = [p for p in G.pts if p != x]
    w = {p: b for p in G.pts}; w[x] = a
    N = G.reweight(w)
    cert = base_dilated(N, rest, b)
    c2 = insert(cert, N, rest, x, first_stack=1, desc=True)
    if c2 is None: return "seccion"
    return check_ideal(c2.mons, target_h(N))[1]
if __name__ == "__main__":
    seed, N = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed); st = {"nuevos": 0, "ok": 0, "fallas": 0, "fina sin 10.1 falsa": 0, "ninguna": 0}
    tried = 0
    while st["nuevos"] < N and tried < 20000:
        tried += 1
        q = rng.choice([5, 7]); P, lines = pg_lines(q)
        m = rng.randint(14, min(len(P), 40)); sub = rng.sample(range(len(P)), m)
        try: G = geo_pg_subset(q, sub)
        except AssertionError: continue
        # elegir x en varias rectas largas
        x = max(sub, key=lambda p: sum(len(L) for L in G.lines if p in L and len(L) >= 4))
        rest = [p for p in sub if p != x]
        try: Geo(rest, [L - {x} for L in G.lines if len(L - {x}) >= 2], {p: 1 for p in rest})
        except AssertionError: continue
        c1 = cond_101(G, x); cf = cond_fina(G, x)
        if c1: continue
        if not cf: st["ninguna"] += 1; continue
        st["nuevos"] += 1
        a, b = rng.choice([(1, 2), (3, 2), (2, 1)])
        r = run(G, x, a, b)
        if r == "ok": st["ok"] += 1
        else: st["fallas"] += 1; print("FALLA", q, sorted(sub), x, a, b, r, flush=True)
    print(st, "intentos", tried)
