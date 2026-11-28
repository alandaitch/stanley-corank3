# Perfiles numéricos del catálogo con pesos 1 y 2.
# El vector h depende sólo de (n, K, masas >= 3). Agrupamos instancias por perfil.
import pickle, itertools, sys, json
from math import comb
from collections import defaultdict

def lineas(m, trip):
    L = [frozenset(x) for x in trip]
    cub = set()
    for x in L:
        for a, b in itertools.combinations(sorted(x), 2): cub.add((a, b))
    for a, b in itertools.combinations(range(m), 2):
        if (a, b) not in cub: L.append(frozenset((a, b)))
    return L

def perfil(lines, w):
    ws = sorted((sum(w[p] for p in L) for L in lines), reverse=True)
    n = sum(w)
    return n, ws[0], tuple(x for x in ws[1:] if x >= 3)

def bprima(n, K, sec):
    k = n - K
    return K*k + comb(k, 2) - sum(comb(x, 2) - 1 for x in sec)

def tau(x):
    m = x // 2
    return m*(m-1) if x % 2 == 0 else m*m

def sigma(n, K, sec):
    # Proposición 9.1: sigma = 2 (área gruesa - suma de tau), con h = floor(H/2).
    h = (n - K)//2
    return 2*(sum(n - 2*j for j in range(1, h+1)) - sum(tau(x) for x in sec))

if __name__ == "__main__":
    mmax = int(sys.argv[1])
    cat = pickle.load(open("../../catalog3_10.pkl" if mmax == 10 else "../../catalog3_9.pkl", "rb"))
    prof = defaultdict(lambda: [0, None])
    for m in range(4, mmax+1):
        for gi, trip in enumerate(cat[m]):
            lines = lineas(m, trip)
            if any(len(L) == m for L in lines): continue
            for bits in range(1 << m):
                w = [1 + ((bits >> p) & 1) for p in range(m)]
                P = perfil(lines, w)
                e = prof[P]; e[0] += 1
                if e[1] is None: e[1] = (m, gi, bits)
    out = []
    for P, (c, ej) in prof.items():
        n, K, sec = P
        out.append({"n": n, "K": K, "sec": list(sec), "bp": bprima(n, K, sec),
                    "sigma_area": sigma(n, K, sec), "inst": c, "ej": ej})
    json.dump(out, open("perfiles_%d.json" % mmax, "w"))
    neg = [o for o in out if o["bp"] < 0]
    print("perfiles", len(out), "con b'<0", len(neg))
    from collections import Counter
    print(Counter(((o["n"]-o["K"]) % 2, o["sigma_area"] == 0) for o in neg))
    print("n max con b'<0", max(o["n"] for o in neg))
