# Datos numéricos al azar con (1), (2) y J <= min(K-2, k-1). Mide rasgos estructurales de D':
# etiquetas regulares repetidas, nivel uno creciente, pérdida contra x-1 (con y sin G2).
import sys, random
from math import comb
from collections import Counter
from base import dprima, pisos

def hip(K, k, big):
    ms = [m - 1 for m in big]
    J = max(ms) - 1
    area = k*K + comb(k, 2)
    b = len(ms) + area - sum(comb(m + 1, 2) for m in ms)
    h1 = all(sum(max(0, m - i) for m in ms) - k <= comb(B, 2) - i*B
             for i in range(1, J + 1) for B in [sum(1 for m in ms if m >= i + 1)])
    return h1, b >= k//2 + comb(J, 2) + J, b, J

def perdida(n, K, ch, orden=True):
    fl = pisos(n, K, ch, orden=orden)
    if fl is None:
        return None
    rs = [r for c, r, U in fl]
    Us = [U for c, r, U in fl]
    return sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1])), rs, Us

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[2]))
    st = Counter()
    ej = {}
    for it in range(int(sys.argv[1])):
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
            continue
        big.sort(reverse=True)
        if big[0] - 2 > min(K - 2, k - 1):
            continue
        h1, h2, b, J = hip(K, k, big)
        if not (h1 and h2):
            st["sin hipotesis"] += 1
            continue
        g2 = b >= (K - 1)*(J + 1) + 1
        tr = []
        ch = dprima(K + k, K, big, tr)
        st["casos"] += 1
        st["G2"] += g2
        if ch is None:
            st["D' falla"] += 1
            continue
        reg = []
        niv1 = []
        for info in tr:
            if "p" not in info:
                continue
            reg += [u for (i, u, f) in info["reg"][1:] if u < k]
            if info["cadena"]:
                niv1.append(info["cadena"][0])
        if len(reg) != len(set(reg)):
            st["regulares repetidas"] += 1
            st["regulares repetidas con G2"] += g2
            ej.setdefault("reg" + ("G2" if g2 else ""), (K, k, big, ch))
        if any(niv1[i] < niv1[i + 1] for i in range(len(niv1) - 1)):
            st["nivel uno crece"] += 1
            st["nivel uno crece con G2"] += g2
            ej.setdefault("crece" + ("G2" if g2 else ""), (K, k, big, ch))
        res = perdida(K + k, K, ch)
        if res is None:
            st["sin pisos"] += 1
            continue
        perd, rs, Us = res
        if perd > k - 1:
            st["perdida > x-1"] += 1
            if g2:
                st["perdida > x-1 con G2"] += 1
                ej.setdefault("perdG2", (K, k, big, b, ch, rs, Us, perd))
    for kk in sorted(st):
        print(kk, st[kk])
    for kk in ej:
        print(kk, ej[kk])
