# Busca N de la familia de la construcción 10.4 con pérdida° > N_par (falla real del criterio del Teorema 10.7).
# Caso extremo a0 = 0: X = una recta larga M (J+2 puntos) más z puntos; n4 rectas de cuatro puntos (tres de Z y uno de M)
# y n3 rectas de tres puntos (dos de Z y uno de M). Pares de Z usados: 3*n4 + n3 <= C(z,2).
# Todas las rectas de dos puntos de X son secantes. Entonces N_par = beta_1 = 1 + n4 + n3.
import sys
from math import comb
from base import *

mejor = []
for J in range(4, int(sys.argv[1]) + 1):
    for z in range(4, int(sys.argv[2]) + 1):
        x = J + 2 + z
        for n4 in range(0, comb(z, 2)//3 + 1):
            for n3 in range(0, comb(z, 2) - 3*n4 + 1):
                sec = [J + 2] + [4]*n4 + [3]*n3
                beta1 = len(sec)
                for t in (J + 2, J + 4, 2*J + 4):
                    ch = dprima(x + t, t, sec)
                    if ch is None:
                        continue
                    fl = pisos(x + t, t, ch, orden=True)
                    rs = [r for c, r, U in fl]
                    Us = [U for c, r, U in fl]
                    perd = sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1]))
                    if perd > beta1:
                        mejor.append((x + t, J, z, n4, n3, t, beta1, perd, ch))
mejor.sort()
print("perfiles con pérdida° > beta_1:", len(mejor))
for r in mejor[:8]:
    print(r)
