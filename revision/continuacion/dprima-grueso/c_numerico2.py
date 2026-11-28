# Igual que c_numerico.py, con la cota por punto: cada y de X está en a lo sumo min(u0, x-1) secantes por unidades.
# Rangos mayores. Lista las fallas del voraz y si cumplen (C).
import json, sys
from math import comb
from c_numerico import voraz
X, A, U = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
fallas = []; total = 0; sinC = 0
for x in range(1, X + 1):
    for a0 in range(0, A + 1):
        for u0 in range(1 if a0 else 2, U + 1):
            Emax = min(sum(min(u0, i) for i in range(x)), x * min(u0, x - 1) // 2, u0 * x // 2)
            for E in range(Emax + 1):
                for F in range(0, (comb(x, 2) + a0 * x - E) // 3 + 1):
                    l4 = comb(x, 2) + a0 * x - E - 3 * F
                    total += 1
                    C = F == 0 or l4 + F >= x
                    sinC += not C
                    r = voraz(u0, a0, x, E, F)
                    if r != "ok": fallas.append((u0, a0, x, E, F, l4, C, r))
print(json.dumps({"rango": [X, A, U], "tuplas": total, "sin C": sinC, "fallas": len(fallas)}))
for f in fallas[:20]: print(f)
