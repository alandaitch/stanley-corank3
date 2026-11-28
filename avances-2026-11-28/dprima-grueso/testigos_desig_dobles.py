# Igual que testigos_desig.py, pero sólo con al menos un doble.
import pickle, json
from math import comb
from perfiles import lineas
cat = pickle.load(open("../../catalog3_9.pkl", "rb")); vistos = set()
for m in range(4, 10):
    for gi, trip in enumerate(cat[m]):
        L = lineas(m, trip)
        if any(len(x) == m for x in L): continue
        for bits in range(1 << m):
            w = [1 + ((bits >> p) & 1) for p in range(m)]
            if 2 not in w: continue
            ws = sorted(((sum(w[p] for p in x), x) for x in L), key=lambda t: -t[0])
            K = ws[0][0]; n = sum(w); k = n - K; h = k // 2
            sec = [a for a, _ in ws[1:]]; big = [a for a in sec if a >= 3]
            if not big: continue
            JT = -(-max(sec)//2) - 2; Lam3 = len(big)
            for nom, ok in [("2T", Lam3 >= h//2 + comb(JT, 2) + JT), ("2d", Lam3 >= h)]:
                if not ok and nom not in vistos:
                    vistos.add(nom)
                    print(json.dumps({"desigualdad": nom, "m": m, "indice": gi, "dobles": [p for p in range(m) if w[p] == 2],
                                      "n": n, "K": K, "h": h, "Lambda3": Lam3, "masa max sec": max(sec)}))
