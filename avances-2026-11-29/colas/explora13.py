# ¿Vale W <= beta_1 (rectas secundarias de tres o más puntos)? ¿Y W <= número de etiquetas o de cadenas?
# Catálogo, azar y datos numéricos.
import sys, random
from math import comb
from collections import Counter
from base import *

def numerico(rng, hip):
    """Dato numérico al azar: (n, K, tamaños, b) con (1) y (2) si hip."""
    K = rng.randint(3, 30)
    k = rng.randint(2, 40)
    area = k*K + comb(k, 2)
    left = area
    big = []
    tope = min(K, k + 1)
    estilo = rng.random()
    while True:
        if estilo < 0.3:
            m = rng.randint(3, max(3, tope))
        elif estilo < 0.6:
            m = rng.choice([3, 3, 4, 4, 5, tope])
        else:
            m = max(3, min(tope, int(rng.expovariate(0.5)) + 3))
        if comb(m, 2) > left or rng.random() < 0.02:
            break
        big.append(m)
        left -= comb(m, 2)
    if not big:
        return None
    big.sort(reverse=True)
    J = big[0] - 2
    if J > min(K - 2, k - 1):
        return None
    ms = [m - 1 for m in big]
    b = len(ms) + area - sum(comb(m + 1, 2) for m in ms)
    if hip:
        h1 = all(sum(max(0, m - i) for m in ms) - k <= comb(B, 2) - i*B
                 for i in range(1, J + 1) for B in [sum(1 for m in ms if m >= i + 1)])
        h2 = b >= k//2 + comb(J, 2) + J
        if not (h1 and h2):
            return None
    return K + k, K, big, b

if __name__ == "__main__":
    st = Counter()
    peor = {}
    def mira(n, K, sec, b, et):
        k = n - K
        tr = []
        ch = dprima(n, K, sec, tr)
        if ch is None:
            return
        libres = tr[-1]["final_libres"] if tr else sorted([k]*K + list(range(1, k)))
        W = b - sum(libres)
        big = [m for m in sec if m >= 3]
        beta1 = len(big)
        J = max(big) - 2 if big else 0
        st[(et, "casos")] += 1
        nlab = sum(len(c) for c in ch)
        for nombre, cota in (("beta_1", beta1), ("etiquetas", nlab), ("cadenas+J", len(ch) + J), ("R_1", sum(m - 2 for m in big))):
            if W > cota:
                st[(et, "W > " + nombre)] += 1
            key = (et, nombre)
            if key not in peor or cota - W < peor[key][0]:
                peor[key] = (cota - W, n, K, k, J, W, cota, sorted(big, reverse=True)[:10], ch)

    for m, L in catalogo(4, 10):
        big = max(len(y) for y in L)
        for L0 in L:
            if len(L0) == big:
                K, x, sec, b, bext = datos(m, L, L0)
                mira(m, K, sec, b, "catalogo")
    rng = random.Random(3)
    for it in range(3000):
        q, sub, r = azar(rng, qs=(3, 5, 7, 11), nmin=6, nmax=45)
        if r is None:
            continue
        m, L = r
        big = max(len(y) for y in L)
        L0 = rng.choice([y for y in L if len(y) == big])
        K, x, sec, b, bext = datos(m, L, L0)
        mira(m, K, sec, b, "azar")
    rng = random.Random(4)
    for it in range(40000):
        d = numerico(rng, True)
        if d:
            mira(*d, "numerico")
    for kk in sorted(st):
        print(kk, st[kk])
    for kk in sorted(peor):
        print("peor", kk, peor[kk][:8])

