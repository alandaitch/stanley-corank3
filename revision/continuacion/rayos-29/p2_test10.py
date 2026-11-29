"""Q colineal (casi lápiz con p fuera de la recta): tablero de una parte por piso, Teorema 1.
pi_s = (W - s, a). Verifica contra h por bases."""
from p2_core import *
res = []
for W in range(2, 9):
    m = W + 1
    rectas = completar(m, [tuple(range(W))] if W >= 3 else [])
    p = W
    for a in (1, 2, 3, 5):
        pisos = [[W - s, a] for s in range(1, W)]
        pes = [1] * m; pes[p] = a
        h = h_dual_bases(m, rectas, pes)
        res.append((W, a, verificar(ideal_de_pisos(pisos), h, W + a - 3) if pisos else h))
print(res)
