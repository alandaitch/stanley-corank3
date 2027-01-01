"""¿Cuánto se puede relajar (e)? R' = cotas (a), (b), (c), (d), (f), sin (e).
Para cada exceso x = carga - nm, cuenta los vectores de R' con ese exceso y cuántos no están en G.
Uso: python3 beta.py m n [n ...]"""
import sys
from collections import Counter
from comun import *


def Rprima(n, m, xmax):
    """Vectores de R' con carga <= nm + xmax, como (H3, C, H, V)."""
    K = m * (m - 1) // 2
    tab = h3tabla(n, m)
    out = []
    for C in range(1, K + 1):
        for V in range(0, K - C + 1):
            if 2 * C + V > n * (m // 2):
                continue
            hm = int(tab[C, V])
            if hm < 1:
                continue
            for H3 in range(1, hm + 1):
                top = min((n * m + xmax - 3 * H3 - 4 * C - 2 * V) // 2, n * (n - 1) // 2 - 3 * H3 - C)
                for H in range(0, top + 1):
                    out.append((H3, C, H, V))
    return out


if __name__ == '__main__':
    m = int(sys.argv[1])
    for a in sys.argv[2:]:
        n = int(a)
        G = Gset(n, m)
        R, X = Rset(n, m)
        Rp = Rprima(n, m, n + 4)
        tot, sin = Counter(), Counter()
        ej = {}
        for v in Rp:
            x = carga(v) - n * m
            tot[x] += 1
            if v not in G:
                sin[x] += 1
                ej.setdefault(x, []).append(v)
        xs = sorted(tot)
        primero = min([x for x in xs if sin[x]], default=None)
        print(f'm={m} n={n}: |X|={len(X)}, X en G: {sum(1 for v in X if v in G)}; '
              f'primer exceso con vectores sin cuadrícula: {primero}', flush=True)
        for x in xs:
            if x >= -2:
                print(f'   exceso {x:+d}: {tot[x]} en R\', {sin[x]} sin cuadrícula; ej {ej.get(x, [])[:6]}', flush=True)
