# Control del Lema sigma0 en el catálogo: con U_e par, sigma = 0 si y sólo si
# todas las unidades están en L0 o todas están en otra recta L1.
# Se prueba con toda recta L0 (no sólo las de masa máxima). También se compara sigma con la fórmula de área.
import sys, pickle, json
sys.path.insert(0, "../dprima-grueso")
from perfiles import lineas, sigma as sigma_area
from collections import Counter
mmax = int(sys.argv[1]); cat = pickle.load(open("../../catalog3_9.pkl", "rb")); st = Counter()
for m in range(4, mmax + 1):
    for trip in cat[m]:
        Ls = lineas(m, trip)
        if any(len(x) == m for x in Ls): continue
        for bits in range(1 << m):
            w = [1 + ((bits >> p) & 1) for p in range(m)]
            U = frozenset(p for p in range(m) if w[p] == 1)
            n = sum(w); masas = [sum(w[p] for p in L) for L in Ls]; K = max(masas)
            for L0, m0 in zip(Ls, masas):
                Ue = len(U - L0)
                if Ue % 2: continue
                sg = sum(len(U & L) // 2 for L in Ls if L != L0) - Ue // 2
                col = U <= L0 or any(U <= L for L in Ls if L != L0)
                st["casos"] += 1; st["sigma=0"] += sg == 0
                assert (sg == 0) == col, (m, trip, bits, sorted(L0))
                if m0 == K:
                    sec = [x for L, x in zip(Ls, masas) if L != L0 and x >= 3]
                    assert sigma_area(n, K, sec) == sg, "formula de area"
                    st["comparados con el area"] += 1
print(json.dumps(st)); open("control_sigma0.log", "w").write(json.dumps(st) + "\n")
