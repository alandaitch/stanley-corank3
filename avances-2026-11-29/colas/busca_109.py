# Busca perfiles de la familia "dos rectas largas más z puntos" con pérdida > x-1.
# L0 y L1 tienen J+2 puntos y se cortan. Z tiene z puntos fuera de ambas.
# Rectas por Z: n5 de cinco puntos (tres de Z), n4 de cuatro (dos de Z), t de tres (uno de Z).
# Realizable si 3*n5 + n4 <= C(z,2) y cada punto de Z tiene pocas rectas (se verifica al construir).
import sys
from math import comb
from base import dprima, pisos

def perdida(n, K, sec):
    ch = dprima(n, K, sec)
    if ch is None:
        return None
    fl = pisos(n, K, ch, orden=True)
    if fl is None:
        return None
    rs = [r for c, r, U in fl]
    Us = [U for c, r, U in fl]
    return sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1])), ch

mejor = []
for z in range(2, 9):
    for J in range(3, 26):
        K = J + 2
        x = J + 1 + z
        n = K + x
        if n > int(sys.argv[1]):
            continue
        for n5 in range(0, comb(z, 2)//3 + 1):
            for n4 in range(0, comb(z, 2) - 3*n5 + 1):
                for t in range(0, z*J + 1):
                    sec = [J + 2] + [5]*n5 + [4]*n4 + [3]*t
                    if max(sec) > K:
                        continue
                    res = perdida(n, K, sec)
                    if res is None:
                        continue
                    perd, ch = res
                    if perd > x - 1:
                        mejor.append((n, z, J, n5, n4, t, perd, x - 1, ch))
mejor.sort()
print("hallados", len(mejor))
for r in mejor[:15]:
    print(r)
