# Cobertura de las hipótesis cerradas.
# U1 (u0=1): b_E >= floor(x/2) + C(J_E,2) + J_O*J_E.   14.5 de dos-capas: b_E >= floor(x/2) + C(J_E,2) + J_E*(J_O+1).
# (B3*) cerrada: b_O >= x, o u0 <= 1.
import pickle, sys
from math import comb
for fn in sys.argv[1:]:
    F = pickle.load(open(fn, "rb"))
    n1 = u1 = d1 = 0; tot = b3c = b3n = 0
    for f in F:
        x = f["x"]; JO = max([m for m in f["mi"] if m >= 2], default=1) - 1; JE = max([m for m in f["me"] if m >= 2], default=1) - 1
        tot += 1
        b3c += (f["bO"] >= x) or f["u0"] <= 1
        if f["u0"] == 1:
            n1 += 1
            u1 += f["bE"] >= x // 2 + comb(JE, 2) + JO * JE
            d1 += f["bE"] >= x // 2 + comb(JE, 2) + JE * (JO + 1)
    print(fn, "| total", tot, "| (B3*) por cota cerrada:", b3c, "| u0=1:", n1, "con U1:", u1, "con 14.5:", d1)
