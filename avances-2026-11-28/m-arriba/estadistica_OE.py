# Estadística de la corrida OE del D' bicolor: cantidad de cadenas, rondas contadas, primera ronda del proceso par.
import sys, json, random
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo, pg_lines, restrict
from bicolor import Proceso
from math import comb
from collections import Counter
rng = random.Random(21); st = Counter(); c0 = 0; peor = []
while c0 < 1500:
    q = rng.choice([5, 7, 7, 11, 11]); P, lines = pg_lines(q)
    L0 = lines[rng.randrange(len(lines))]
    resto = [i for i in range(len(P)) if i not in L0]
    a = rng.sample(L0, rng.randint(2, len(L0))); X = rng.sample(resto, rng.randint(3, min(len(resto), 30)))
    pts = a + X; nu = rng.randint(1, len(a)); U = a[:nu]
    w = {p: 2 for p in pts}; w.update({p: 1 for p in U})
    try: G = Geo(pts, restrict(pts, lines), w)
    except AssertionError: continue
    K = max(G.wl(L) for L in G.lines)
    C = [L for L in G.lines if G.wl(L) == K and set(U) <= L]
    if not C: continue
    L0g = C[0]; c0 += 1; x = len(X)
    sec = [L for L in G.lines if L != L0g]
    imp = [len(L) - 1 for L in sec if any(w[p] == 1 for p in L)]
    par = [len(L) - 1 for L in sec if not any(w[p] == 1 for p in L)]
    free = sorted([x] * K + [l for l in range(1, x) for _ in range(2)])
    PO = Proceso(imp, True, x); PE = Proceso(par, False, x)
    area0 = sum(free)
    rondasO = 0
    while PO.activo():
        r = PO.ronda(free); rondasO += 1
        assert r is None, r
    completas = sum(1 for f in free if f == x)
    st["instancias"] += 1
    st["cadenas impares <= u0"] += len(PO.cadenas) <= nu
    st["proceso par con trabajo"] += PE.J >= 1
    if PE.J >= 1:
        st["par: primera ronda con ofertas x"] += completas >= 2 * PE.J + 2
        if completas < 2 * PE.J + 2: st["par: primera ronda contada, a0=%s" % min(K // 2 - nu // 2, 3)] += 1
    while PE.activo():
        r = PE.ronda(free); assert r is None, r
    usado = area0 - sum(free)
    pagado = sum(3 * c[0] + 2 * sum(c[1:]) for c in PO.cadenas) + sum(4 * c[0] + 2 * sum(c[1:]) for c in PE.cadenas)
    W = usado - pagado; S2 = 2 * len(par) + len(imp)
    JO = PO.J; JE = PE.J
    cota = 2 * (x // 2 + comb(JO, 2) + comb(JE, 2)) 
    st["W <= cota separada (celdas)"] += W <= cota + 2 * (JO + JE)
    peor.append((S2 - W, W, S2, x, JO, JE, nu, K))
print(json.dumps(st, sort_keys=True))
peor.sort(); print("menor holgura S2 - W:", peor[:5]); print("mayor W:", sorted(peor, key=lambda t: -t[1])[:5])
