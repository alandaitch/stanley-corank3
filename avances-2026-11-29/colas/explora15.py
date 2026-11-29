# Caso extremo de (H4): a0 = 0 y todas las rectas de dos puntos de X usadas como secantes.
# Entonces N_par = beta_1(X), la cantidad de rectas de X con tres o más puntos.
# Para cada espacio X del catálogo y cada t >= J+2 mide W°(t) - beta_1 y la pérdida real menos beta_1.
import sys
from math import comb
from collections import Counter
from base import *

st = Counter()
peorW = None
peorP = None
for m, L in catalogo(4, int(sys.argv[1])):
    sec = [len(y) for y in L if len(y) >= 3]
    beta1 = len(sec)
    if not sec:
        continue
    J = max(sec) - 2
    x = m
    for t in range(J + 2, J + 2 + int(sys.argv[2])):
        n2, K2 = x + t, t
        tr = []
        ch = dprima(n2, K2, sec, tr)
        if ch is None:
            st["D' no termina"] += 1
            continue
        libres = tr[-1]["final_libres"]
        # b de S° con todas las rectas de dos puntos como secantes: beta1 + E + t*x; W no depende de E
        slots = sum(len(c) + 1 for c in ch)
        area = K2*x + comb(x, 2)
        demanda = sum(comb(s, 2) - 1 for s in sec)       # 2R_1 + R_2 + ... = suma de C(m_L+1,2) - 1
        b_total = area - demanda                          # rectas secundarias de S° en total
        W = b_total - sum(libres)
        fl = pisos(n2, K2, ch, orden=True)
        rs = [r for c, r, U in fl]
        Us = [U for c, r, U in fl]
        perd = sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1]))
        st["casos"] += 1
        if W > beta1:
            st["W° > beta_1"] += 1
        if perd > beta1:
            st["pérdida > beta_1"] += 1
        if peorW is None or beta1 - W < peorW[0]:
            peorW = (beta1 - W, m, t, J, beta1, W, perd, sorted(sec, reverse=True))
        if peorP is None or beta1 - perd < peorP[0]:
            peorP = (beta1 - perd, m, t, J, beta1, W, perd, sorted(sec, reverse=True))
for kk in sorted(st):
    print(kk, st[kk])
print("mínimo de beta_1 - W° (dif, puntos de X, t, J, beta_1, W°, pérdida, rectas):", peorW)
print("mínimo de beta_1 - pérdida:", peorP)
