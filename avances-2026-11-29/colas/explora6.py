# Datos numéricos con G2. Holgura mínima de la pérdida por x, y descomposición de la pérdida.
import sys
from math import comb
from collections import Counter, defaultdict
from base import dprima, pisos

def gen(amax, filtro):
    for K in range(3, 60):
        for k in range(1, 60):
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
                ms = [m - 1 for m in big]
                J = max(ms) - 1
                b = len(ms) + area - sum(comb(m + 1, 2) for m in ms)
                h1 = all(sum(max(0, m - i) for m in ms) - k <= comb(B, 2) - i*B
                         for i in range(1, J + 1) for B in [sum(1 for m in ms if m >= i + 1)])
                h2 = b >= k//2 + comb(J, 2) + J
                g2 = b >= (K - 1)*(J + 1) + 1
                if filtro(h1, h2, g2):
                    yield K, k, list(big), b, J

if __name__ == "__main__":
    amax = int(sys.argv[1])
    mejor = {}
    for K, k, big, b, J in gen(amax, lambda h1, h2, g2: h1 and h2 and g2):
        ch = dprima(K + k, K, big)
        if ch is None:
            continue
        fl = pisos(K + k, K, ch, orden=True)
        rs = [r for c, r, U in fl]
        Us = [U for c, r, U in fl]
        mid = sum(U - r for U, r in zip(Us, rs))
        sub = sum(max(0, rs[i + 1] - rs[i]) for i in range(len(rs) - 1))
        hol = k - 1 - mid - sub
        if k not in mejor or hol < mejor[k][0]:
            mejor[k] = (hol, K, k, big, b, J, ch, rs, Us, mid, sub)
    for k in sorted(mejor):
        print(k, mejor[k])
