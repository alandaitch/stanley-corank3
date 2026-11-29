# Mide las colas r_j de D' en S' frente a cotas candidatas.
import sys, json, random
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict
from g0b import hipotesis, pisos_con_cola
from dprima import dprime_chains
from collections import Counter
rng = random.Random(int(sys.argv[1])); st = Counter(); ej = []
for it in range(int(sys.argv[2])):
    q = rng.choice([5, 7]); P, lines = pg_lines(q)
    inf = [i for i, p in enumerate(P) if p[0] == 0]; af = [i for i, p in enumerate(P) if p[0] == 1]
    X = rng.sample(af, rng.randint(5, min(len(af), 16)))
    dirs = rng.sample(inf, rng.randint(3, len(inf))); nu = rng.randint(1, len(dirs) - 2)
    pts = X + dirs; w = {p: 2 for p in pts}
    for d in dirs[:nu]: w[d] = 1
    try: G = Geo(pts, restrict(pts, lines), w)
    except AssertionError: continue
    L0 = hipotesis(G)
    if L0 is None: continue
    U = [p for p in L0 if G.w[p] == 1]
    Lp = [L - set(U) for L in G.lines if len(L - set(U)) >= 2 and L != L0]
    n1 = len(X) + len(L0) - len(U); K1 = len(L0) - len(U); k1 = n1 - K1
    ch, why = dprime_chains(n1, K1, [len(L) for L in Lp if len(L) >= 3])
    fl = pisos_con_cola(n1, K1, ch)
    st["casos"] += 1
    for j, (comp, r) in enumerate(fl, start=1):
        Uj = comp.count(1)
        st["r_j >= k'-j"] += r >= k1 - j; st["pisos"] += 1
        st["r_j >= min(u0,k'-j)"] += r >= min(len(U), k1 - j)
        st["r_j >= min(u0,k'-j+1)"] += r >= min(len(U), k1 - j + 1)
        st["r_j = U_j"] += r == Uj
        if r < min(len(U), k1 - j) and len(ej) < 5: ej.append((len(U), k1, j, r, comp))
print(json.dumps(st)); print(ej)
