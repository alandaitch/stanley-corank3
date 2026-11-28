# Control del Teorema F6: catálogo hasta 9 puntos, arcos al azar y parábolas en AG(2,q).
import sys, json, pickle, random, itertools
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from f6 import hipotesis_F6, pila_F6, sin_insercion
from perfiles import lineas, bprima
from collections import Counter
def perfil(G):
    ws = sorted((G.wl(L) for L in G.lines), reverse=True)
    return G.n, ws[0], [x for x in ws[1:] if x >= 3]
def resumen(G, L0):
    ok = check_ideal(stack_ideal(pila_F6(G, L0)), target_h(G))[0]
    n, K, sec = perfil(G)
    return ok, bprima(n, K, sec), sin_insercion(G), sum(1 for p in G.pts if G.w[p] == 1)
modo = sys.argv[1]; st = Counter()
if modo == "catalogo":
    cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
    for m in range(4, 10):
        for trip in cat[m]:
            L = lineas(m, trip)
            if any(len(x) == m for x in L): continue
            for bits in range(1 << m):
                w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
                G = Geo(range(m), [set(x) for x in L], w)
                L0 = hipotesis_F6(G)
                if L0 is None: continue
                ok, bp, obs, u0 = resumen(G, L0)
                st["F6"] += 1; st["ok"] += ok; st["b'<0"] += bp < 0
                st["sin Teorema I y u0>=2"] += obs and u0 >= 2
                st["con masa 6"] += any(G.wl(x) == 6 for x in G.lines if x != L0)
elif modo == "parabolas":
    for q in [5, 7, 11, 13]:
        P, lines = pg_lines(q); idx = {p: i for i, p in enumerate(P)}
        X = [idx[(1, a, (a*a) % q)] for a in range(q)]; pend = [idx[(0, 1, b)] for b in range(q)]
        for nu in [2, 3, (q - 1)//2]:
            U = pend[:nu]; D = pend[nu:]
            w = {p: 2 for p in X + D}; w.update({p: 1 for p in U})
            G = Geo(X + pend, restrict(X + pend, lines), w)
            L0 = hipotesis_F6(G); ok, bp, obs, u0 = resumen(G, L0)
            print(json.dumps({"q": q, "unidades": nu, "n": G.n, "K": G.wl(L0), "bp": bp, "ok": ok,
                              "sin Teorema I": obs}), flush=True)
            st["parabolas"] += 1; st["ok"] += ok
else:
    seed, N = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
    out = open("control_f6_azar_%d.log" % seed, "w"); c0 = 0
    while c0 < N:
        q = rng.choice([5, 7, 11]); P, lines = pg_lines(q)
        inf = [i for i, p in enumerate(P) if p[0] == 0]; af = [i for i, p in enumerate(P) if p[0] == 1]
        rng.shuffle(af); X = []; meta = rng.randint(4, q + 1)
        lin_of = {}
        for p in af:
            if len(X) >= meta: break
            if all(not ({p, a, b} <= set(L)) for a, b in itertools.combinations(X, 2) for L in lines if p in L):
                X.append(p)
        if len(X) < 3: continue
        dirs = rng.sample(inf, rng.randint(3, len(inf)))
        nu = rng.randint(1, len(dirs) - 2)
        U = dirs[:nu]; D = dirs[nu:]
        pts = X + dirs
        w = {p: 2 for p in X + D}; w.update({p: 1 for p in U})
        try: G = Geo(pts, restrict(pts, lines), w)
        except AssertionError: continue
        L0 = hipotesis_F6(G)
        if L0 is None: continue
        ok, bp, obs, u0 = resumen(G, L0)
        print(json.dumps({"q": q, "x": len(X), "u0": u0, "n": G.n, "bp": bp, "ok": ok, "sin Teorema I": obs,
                          "masa6": sum(1 for L in G.lines if L != L0 and G.wl(L) == 6)}), file=out, flush=True)
        st["total"] += 1; st["ok"] += ok; st["sin Teorema I"] += obs; c0 += 1
print(json.dumps(st))
