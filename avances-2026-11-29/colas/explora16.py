# Caso extremo a0 = 0 con familias de rectas largas: X = una o dos rectas largas más z puntos y rectas cortas.
# Todas las rectas de dos puntos de X se usan como secantes: N_par = beta_1(X).
# Mide W° - beta_1 (Conjetura E) y pérdida° - beta_1 (criterio real del Teorema 10.7), para varios t.
import sys, itertools, random
from math import comb
from collections import Counter
from base import *

st = Counter()
peorW = None
peorP = None

def mira(nombre, sec, x):
    """sec: tamaños de las rectas de X con tres o más puntos. x = |X|."""
    global peorW, peorP
    beta1 = len(sec)
    J = max(sec) - 2
    for t in (J + 2, J + 3, J + 5, 2*J + 4, 4*J + 8):
        n2, K2 = x + t, t
        tr = []
        ch = dprima(n2, K2, sec, tr)
        if ch is None:
            st["D' no termina"] += 1
            continue
        libres = tr[-1]["final_libres"]
        area = K2*x + comb(x, 2)
        b_total = area - sum(comb(s, 2) - 1 for s in sec)
        W = b_total - sum(libres)
        fl = pisos(n2, K2, ch, orden=True)
        rs = [r for c, r, U in fl]
        Us = [U for c, r, U in fl]
        perd = sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1]))
        st["casos"] += 1
        st["W° > beta_1"] += W > beta1
        st["pérdida° > beta_1"] += perd > beta1
        if peorW is None or beta1 - W < peorW[0]:
            peorW = (beta1 - W, nombre, x, t, J, beta1, W, perd, ch)
        if peorP is None or beta1 - perd < peorP[0]:
            peorP = (beta1 - perd, nombre, x, t, J, beta1, W, perd, ch)

# Familia 1: una recta M de J+2 puntos, z puntos más, n3 rectas {z,z',m} (pares de Z distintos), n3b rectas {z,m,m'}: imposible (dos puntos de M).
# Sólo rectas con a lo sumo un punto de M. Tipos: {z,z',m} (tres puntos) y {z,z',z''} o más dentro de Z.
for J in range(1, 16):
    for z in range(2, 8):
        x = J + 2 + z
        for n3 in range(0, comb(z, 2) + 1):
            mira("una recta larga J=%d z=%d n3=%d" % (J, z, n3), [J + 2] + [3]*n3, x)
# Familia 2: dos rectas largas que se cortan (J+2 puntos cada una), z puntos, n4 rectas {z,z',l0,l1}, n3 rectas {z,l0,l1}.
for J in range(2, 14):
    for z in range(1, 7):
        x = 2*J + 3 + z
        for n4 in range(0, comb(z, 2) + 1):
            for n3 in range(0, z*(J - 1) + 1, max(1, J//3)):
                mira("dos rectas largas J=%d z=%d n4=%d n3=%d" % (J, z, n4, n3), [J + 2, J + 2] + [4]*n4 + [3]*n3, x)
for kk in sorted(st):
    print(kk, st[kk])
print("mínimo de beta_1 - W° (dif, familia, x, t, J, beta_1, W°, pérdida°, cadenas):", peorW)
print("mínimo de beta_1 - pérdida°:", peorP)
