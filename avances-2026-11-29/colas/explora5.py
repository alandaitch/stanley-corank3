# Datos numéricos con hipótesis reforzadas. Mide la pérdida contra x-1.
# G1: b >= n-1. G2: b >= (K-1)(J+1)+1. G4: existe reparto de rectas medias (K grupos de suma k).
import sys
from math import comb
from collections import Counter
from functools import lru_cache
from base import dprima, pisos

def hip(K, k, big):
    ms = [m - 1 for m in big]
    J = max(ms) - 1
    area = k*K + comb(k, 2)
    b = len(ms) + area - sum(comb(m + 1, 2) for m in ms)
    h1 = all(sum(max(0, m - i) for m in ms) - k <= comb(B, 2) - i*B
             for i in range(1, J + 1) for B in [sum(1 for m in ms if m >= i + 1)])
    return h1, b >= k//2 + comb(J, 2) + J, b, J

st = Counter()
ej = {}
amax = int(sys.argv[1])
for K in range(3, 40):
    for k in range(1, 40):
        area = k*K + comb(k, 2)
        if area > amax:
            break
        def rec(prefix, maxsize, left):
            if prefix:
                yield prefix
            for m in range(maxsize, 2, -1):
                if comb(m, 2) <= left and m - 2 <= min(k - 1, K - 2):
                    prefix.append(m)
                    yield from rec(prefix, m, left - comb(m, 2))
                    prefix.pop()
        for big in rec([], K, area):
            h1, h2, b, J = hip(K, k, big)
            if not (h1 and h2):
                continue
            g1 = b >= K + k - 1
            g2 = b >= (K - 1)*(J + 1) + 1
            ch = dprima(K + k, K, list(big))
            if ch is None:
                continue
            fl = pisos(K + k, K, ch, orden=True)
            if fl is None:
                continue
            rs = [r for c, r, U in fl]
            Us = [U for c, r, U in fl]
            perd = sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1]))
            for nombre, cond in (("(1)(2)", True), ("G1", g1), ("G2", g2), ("G1G2", g1 and g2)):
                if cond:
                    st[(nombre, "casos")] += 1
                    if perd > k - 1:
                        st[(nombre, "perdida > x-1")] += 1
                        ej.setdefault(nombre, (K, k, list(big), b, ch, rs, Us, perd))
for kk in sorted(st, key=str):
    print(kk, st[kk])
for kk in ej:
    print(kk, ej[kk])
