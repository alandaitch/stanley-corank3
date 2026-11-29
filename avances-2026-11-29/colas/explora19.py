# Pérdida con la regla inversa (regla I) y mínimo sobre empates, contra x-1.
# Datos: catálogo, azar, familia de la sección 7 (dos rectas largas), datos numéricos con (1) y (2).
import sys, random
from math import comb
from collections import Counter
from base import *
from orden import pisos_orden, perdida, orden_103, orden_inverso, minimo_empates
from explora13 import numerico

st = Counter()
peor = {}
def mira(n, K, sec, et, fuerza=True):
    ch = dprima(n, K, sec)
    if ch is None or not ch:
        return
    x = n - K
    p103 = perdida(pisos_orden(n, K, ch, orden_103(ch)))
    pinv = perdida(pisos_orden(n, K, ch, orden_inverso(ch)))
    st[(et, "casos")] += 1
    st[(et, "10.3: pérdida > x-1")] += p103 > x - 1
    st[(et, "I: pérdida > x-1")] += pinv > x - 1
    st[(et, "I mejor que 10.3")] += pinv < p103
    st[(et, "I peor que 10.3")] += pinv > p103
    if fuerza:
        m = minimo_empates(n, K, ch, tope=720)
        if m is not None:
            st[(et, "con mínimo calculado")] += 1
            st[(et, "mínimo: pérdida > x-1")] += m[0] > x - 1
            st[(et, "I no alcanza el mínimo")] += pinv > m[0]
    key = (et, "I")
    if key not in peor or (x - 1) - pinv < peor[key][0]:
        peor[key] = ((x - 1) - pinv, n, K, x, pinv, p103, sorted([s for s in sec if s >= 3], reverse=True)[:10], ch)

if __name__ == "__main__":
    modo = sys.argv[1]
    if modo == "catalogo":
        for m, L in catalogo(4, int(sys.argv[2])):
            big = max(len(y) for y in L)
            for L0 in L:
                if len(L0) == big:
                    K, x, sec, b, bext = datos(m, L, L0)
                    mira(m, K, sec, "catalogo")
    elif modo == "azar":
        rng = random.Random(int(sys.argv[3]))
        for it in range(int(sys.argv[2])):
            q, sub, r = azar(rng, qs=(3, 5, 7, 11), nmin=6, nmax=45)
            if r is None:
                continue
            m, L = r
            big = max(len(y) for y in L)
            L0 = rng.choice([y for y in L if len(y) == big])
            K, x, sec, b, bext = datos(m, L, L0)
            mira(m, K, sec, "azar")
    elif modo == "familia":
        for J in range(2, int(sys.argv[2]) + 1):
            for z in range(1, 7):
                for n4 in range(0, comb(z, 2) + 1):
                    for n3 in range(0, z*(J - 1) + 1):
                        mira(2*J + 3 + z, J + 2, [J + 2] + [4]*n4 + [3]*n3, "familia", fuerza=(n3 % 7 == 0))
    else:
        rng = random.Random(int(sys.argv[3]))
        for it in range(int(sys.argv[2])):
            d = numerico(rng, True)
            if d:
                mira(d[0], d[1], d[2], "numerico")
    for kk in sorted(st):
        print(kk, st[kk])
    for kk in sorted(peor):
        print("mínimo de (x-1) - pérdida con regla I:", kk, peor[kk])
