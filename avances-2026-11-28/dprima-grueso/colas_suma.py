# Compara A = suma_j min(r_j, r_{j-1}, u0) con cotas de E que no dependen de D'.
import sys, json, random
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict
from g0b import hipotesis, pisos_con_cola
from dprima import dprime_chains
from collections import Counter
rng = random.Random(int(sys.argv[1])); st = Counter(); peor = []
for it in range(int(sys.argv[2])):
    q = rng.choice([5, 7]); P, lines = pg_lines(q)
    inf = [i for i, p in enumerate(P) if p[0] == 0]; af = [i for i, p in enumerate(P) if p[0] == 1]
    X = rng.sample(af, rng.randint(5, min(len(af), 18)))
    dirs = rng.sample(inf, rng.randint(3, len(inf))); nu = rng.randint(1, len(dirs) - 2)
    pts = X + dirs; w = {p: 2 for p in pts}
    for d in dirs[:nu]: w[d] = 1
    try: G = Geo(pts, restrict(pts, lines), w)
    except AssertionError: continue
    L0 = hipotesis(G)
    if L0 is None: continue
    U = [p for p in L0 if G.w[p] == 1]; u0 = len(U); x = len(X)
    Lp = [L - set(U) for L in G.lines if len(L - set(U)) >= 2 and L != L0]
    n1 = x + len(L0) - u0; K1 = len(L0) - u0
    fl = pisos_con_cola(n1, K1, dprime_chains(n1, K1, [len(L) for L in Lp if len(L) >= 3])[0])
    A = 0; rp = 10**9
    for comp, r in fl: A += min(r, rp, u0); rp = r
    E = sum(1 for L in G.lines if L != L0 and G.wl(L) == 5)
    B = sum(min(u0, i) for i in range(x)); C = u0 * (x // 2)
    st["casos"] += 1; st["A>=E"] += A >= E; st["A>=B"] += A >= B; st["A>=min(B,C)"] += A >= min(B, C)
    peor.append((A - E, A - min(B, C)))
print(json.dumps(st)); print("holgura A-E min", min(p[0] for p in peor), "A-min(B,C) min", min(p[1] for p in peor))
