# D' bicolor OE propio en geometrías al azar de PG(2,q). Uso: python3 azar.py semilla N
import sys, random, pickle, json
from collections import Counter
sys.path.insert(0, "../../avances-2026-11-28/m-arriba"); sys.path.insert(0, "../../avances-2026-11-28/pesos-uno-y-dos")
from nucleo import pg_lines, Geo, target_h
from dbic import correr, h_dual, verificar
from arena import pila_arena
seed, N = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed)
st = Counter(); filas = []; c0 = 0
while c0 < N:
    q = rng.choice([3, 4, 5, 7, 7, 8, 9, 11]) if False else rng.choice([3, 5, 7, 7, 11])
    P, lines = pg_lines(q)
    L0 = list(lines[rng.randrange(len(lines))])
    resto = [i for i in range(len(P)) if i not in L0]
    a = rng.sample(L0, rng.randint(2, len(L0)))
    X = rng.sample(resto, rng.randint(2, min(len(resto), 26)))
    pts = a + X; idx = {p: i for i, p in enumerate(pts)}; m = len(pts)
    nu = rng.randint(1, len(a))
    w = [2] * m
    for p in a[:nu]: w[idx[p]] = 1
    Ls = []
    for L in lines:
        S = frozenset(idx[p] for p in L if p in idx)
        if len(S) >= 2: Ls.append(S)
    L0s = frozenset(idx[p] for p in a)
    K = max(sum(w[p] for p in L) for L in Ls)
    if sum(w[p] for p in L0s) != K: continue
    if any(len(L) == m for L in Ls): continue
    c0 += 1
    # datos
    x = m - len(L0s); sec = [L for L in Ls if L != L0s]
    imp = [L for L in sec if any(w[p] == 1 for p in L)]; par = [L for L in sec if L not in imp]
    mi = [len(L) - 1 for L in imp]; me = [len(L) - 1 for L in par]
    bO, bE = len(imp), len(par); u0 = nu
    r = correr(x, K, mi, me, bO + 2 * bE)
    st["instancias"] += 1
    if r[0] is None:
        st["FALLA OE"] += 1; print("FALLA", q, pts, w, r[1], flush=True); continue
    (co, ce), _, reg = r
    st["no(F4)"] += len(co) > u0
    cad = co + ce; marca = [[1] * (x + 2) for _ in co] + [[0] * (x + 2) for _ in ce]
    n = sum(w)
    pisos, why = pila_arena(n, K, x, cad, marca, bO, bE)
    if pisos is None: st["pila: " + why[:20]] += 1
    elif m <= 17:
        ok, why = verificar(pisos, h_dual(m, Ls, w)); st["verificada" if ok else "verif: " + why] += 1
    else:
        G = Geo(range(m), Ls, {p: w[p] for p in range(m)})
        ok, why = verificar(pisos, target_h(G)); st["verificada (h por fórmula de soportes)" if ok else "verif2: " + why] += 1
    filas.append(dict(m=m, gi=q, bits=seed, x=x, K=K, u0=u0, a0=len(a) - nu, bO=bO, bE=bE, mi=mi, me=me, nO=len(co), co=co, ce=ce, reg=reg))
print(json.dumps(st))
pickle.dump(filas, open("corridas_azar_%d.pkl" % seed, "wb"))
