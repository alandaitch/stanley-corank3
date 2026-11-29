# ¿Vale pérdida <= beta_1 (rectas secundarias de tres o más puntos) en todo espacio simple con recta máxima?
# Catálogo, subconjuntos al azar, familia de dos rectas largas y datos numéricos.
import sys, random
from math import comb
from collections import Counter
from base import *
from explora13 import numerico

st = Counter()
peor = {}
def mira(n, K, sec, et):
    ch = dprima(n, K, sec)
    if ch is None:
        return
    big = [m for m in sec if m >= 3]
    beta1 = len(big)
    for orden in (True, False):
        fl = pisos(n, K, ch, orden=orden)
        if fl is None:
            continue
        rs = [r for c, r, U in fl]
        Us = [U for c, r, U in fl]
        perd = sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1]))
        st[(et, "casos")] += 1
        if perd > beta1:
            st[(et, "pérdida > beta_1")] += 1
        if et not in peor or beta1 - perd < peor[et][0]:
            peor[et] = (beta1 - perd, n, K, n - K, beta1, perd, sorted(big, reverse=True)[:12], ch)

if __name__ == "__main__":
    for m, L in catalogo(4, 10):
        big = max(len(y) for y in L)
        for L0 in L:
            if len(L0) == big:
                K, x, sec, b, bext = datos(m, L, L0)
                mira(m, K, sec, "catalogo")
    rng = random.Random(3)
    for it in range(4000):
        q, sub, r = azar(rng, qs=(3, 5, 7, 11), nmin=6, nmax=45)
        if r is None:
            continue
        m, L = r
        big = max(len(y) for y in L)
        L0 = rng.choice([y for y in L if len(y) == big])
        K, x, sec, b, bext = datos(m, L, L0)
        mira(m, K, sec, "azar")
    # familia de la sección 7: dos rectas de J+2 puntos, z puntos, n4 rectas de cuatro, n3 de tres
    for J in range(2, 26):
        for z in range(1, 7):
            for n4 in range(0, comb(z, 2) + 1):
                for n3 in range(0, z*(J - 1) + 1):
                    mira(2*J + 3 + z, J + 2, [J + 2] + [4]*n4 + [3]*n3, "familia")
    rng = random.Random(4)
    for it in range(40000):
        d = numerico(rng, True)
        if d:
            mira(d[0], d[1], d[2], "numerico")
    for kk in sorted(st):
        print(kk, st[kk])
    for kk in sorted(peor):
        print("mínimo de beta_1 - pérdida en", kk, peor[kk][:7])
