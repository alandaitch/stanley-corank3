# Medidas en el catálogo completo de espacios lineales de 7 a 9 puntos (catalog3_*.pkl de la raíz),
# con todas las asignaciones de pesos 1 y 2: signo de sigma y de b', C6, y la vida del residuo de G.
import pickle, itertools, sys, json
from math import comb
from collections import Counter
from nucleo import Geo
from dprima import profile, bprime
from gruesos_cortos import residual, hyp_numeric
def geo_from(m, trip):
    lines = [set(L) for L in trip]
    cov = set()
    for L in lines:
        for a, b in itertools.combinations(sorted(L), 2): cov.add((a, b))
    for a, b in itertools.combinations(range(m), 2):
        if (a, b) not in cov: lines.append({a, b})
    return lines
def sigma(lines, w, n, K):
    t = sum(1 for p in w if w[p] == 2)
    s = sum(sum(1 for p in L if w[p] == 1)//2 for L in lines)
    return t + s - K//2 - (n - K)//2
m = int(sys.argv[1])
cat = pickle.load(open("../../catalog3_9.pkl", "rb"))[m]
st = Counter()
for trip in cat:
    lines = geo_from(m, trip)
    if any(len(L) == m for L in lines): continue
    for bits in range(1 << m):
        w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
        G = Geo(range(m), lines, w)
        n, K, sec = profile(G); k = n - K; H = k
        J = max([x-2 for x in sec], default=0); bp = bprime(n, K, sec)
        sg = sigma(G.lines, w, n, K)
        st["instancias"] += 1
        st["b'<0"] += bp < 0
        st["sigma<0"] += sg < 0
        st["H par, sigma=0"] += (H % 2 == 0 and sg == 0)
        st["H par, sigma>0"] += (H % 2 == 0 and sg > 0)
        st["C6"] += (J < k and bp >= k//2 + comb(J, 2) + J - 1)
        # vida del residuo de G con el mayor m posible
        best = None
        for mm in range(0, H//2 + 1):
            r = residual(n, K, sec, mm)
            if r is None: break
            thick, (n2, K2, s2), T3, T4 = r
            if n2 - K2 >= 1 and hyp_numeric(n2, K2, s2): best = mm
        st["hipotesis G para algun m"] += best is not None
        st["hipotesis G con m>=1"] += (best is not None and best >= 1)
        st["hipotesis G y b'<0"] += (best is not None and bp < 0)
        units = [p for p in w if w[p] == 1]
        if len(units) == 1:
            x = units[0]; st["una unidad"] += 1
            rest = [p for p in range(m) if p != x]
            Lr = [L - {x} for L in G.lines if len(L - {x}) >= 2]
            if not any(set(rest) <= L for L in Lr):
                S2 = Geo(rest, Lr, {p: 1 for p in rest})
                n2, K2, sec2 = profile(S2); k2 = n2 - K2
                J2 = max([y-2 for y in sec2], default=0)
                R = [sum(max(y-1-i, 0) for y in sec2) for i in range(J2+1)]
                q1 = sum(1 for i in range(1, J2+1) if R[i] >= k2)
                gs = sorted(len(L)-1 for L in G.lines if x in L)
                c101 = gs[-1] <= K2 and all(g <= q1+2 for g in gs[:-1])
                c3 = sum(1 for L in G.lines if x in L and len(L) > 3) <= 2
                st["una unidad: cond 10.1"] += c101
                st["una unidad: cond 10.1 y no C3"] += (c101 and not c3)
                st["una unidad: ni 10.1 ni C3"] += (not c101 and not c3)
print(json.dumps({"m": m, **st}))
