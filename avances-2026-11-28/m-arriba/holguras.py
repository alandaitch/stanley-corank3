# Mide desigualdades candidatas para un D' bicolor, con unidades en L0 de masa máxima.
# S = b_E + b_O/2 es la arena en filas finas. J_O y J_E son los niveles de cada color.
import sys, json, pickle, random
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo, pg_lines, restrict
from perfiles import lineas
from math import comb
from collections import Counter
def medir(G, L0):
    X = [p for p in G.pts if p not in L0]; x = len(X)
    sec = [L for L in G.lines if L != L0]
    imp = [len(L) - 1 for L in sec if any(G.w[p] == 1 for p in L)]
    par = [len(L) - 1 for L in sec if not any(G.w[p] == 1 for p in L)]
    JO = max(imp + [1]) - 1; JE = max(par + [1]) - 1
    S2 = 2 * len(par) + len(imp)                       # arena en filas unitarias
    c1 = S2 - 2 * (x // 2 + comb(JO + JE, 2) + JO + JE)
    c2 = S2 - 2 * (x // 2 + comb(JO, 2) + JO + comb(JE, 2) + JE)
    c3 = S2 - 2 * (x // 2 + comb(max(JO, JE), 2) + max(JO, JE))
    return c1, c2, c3, (x, JO, JE, len(imp), len(par), G.wl(L0))
mins = {}; neg = Counter(); tot = 0
def anotar(G, L0, tag):
    global tot
    c1, c2, c3, d = medir(G, L0); tot += 1
    for nombre, v in (("C1 cruda", c1), ("C2 separada", c2), ("C3 maximo", c3)):
        if v < 0: neg[nombre] += 1
        if nombre not in mins or v < mins[nombre][0]: mins[nombre] = (v, tag, d)
cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
for m in range(4, 10):
    for gi, trip in enumerate(cat[m]):
        Ls = lineas(m, trip)
        if any(len(x) == m for x in Ls): continue
        for bits in range(1 << m):
            w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
            U = set(p for p in range(m) if w[p] == 1)
            if not U: continue
            ms = [sum(w[p] for p in L) for L in Ls]; K = max(ms)
            C = [L for L, mm in zip(Ls, ms) if mm == K and U <= L]
            if not C: continue
            G = Geo(range(m), [set(x) for x in Ls], w)
            anotar(G, [L for L in G.lines if L == C[0]][0], ("cat", m, gi, bits))
print("catalogo:", tot, dict(neg)); print(mins)
rng = random.Random(5); c0 = 0
while c0 < 1500:
    q = rng.choice([3, 5, 7, 7, 11]); P, lines = pg_lines(q)
    L0 = lines[rng.randrange(len(lines))]
    resto = [i for i in range(len(P)) if i not in L0]
    a = rng.sample(L0, rng.randint(2, len(L0))); X = rng.sample(resto, rng.randint(2, min(len(resto), 30)))
    pts = a + X; nu = rng.randint(1, len(a)); U = a[:nu]
    w = {p: 2 for p in pts}; w.update({p: 1 for p in U})
    try: G = Geo(pts, restrict(pts, lines), w)
    except AssertionError: continue
    K = max(G.wl(L) for L in G.lines)
    C = [L for L in G.lines if G.wl(L) == K and set(U) <= L]
    if not C: continue
    c0 += 1; anotar(G, C[0], ("azar", q, len(X), len(C[0]) - nu, nu))
print("con azar:", tot, dict(neg)); print(mins)
