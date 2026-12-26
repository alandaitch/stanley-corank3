# Familia saturada (m impar, C >= p*mu - 1): hipótesis R según C - p*mu.
# Uso: python3 saturados.py   (n = 5, m <= 13; n = 7, m <= 11; n = 9, m <= 9)
# Modelo por punto por programación dinámica de lib_seg.
from collections import Counter
import lib_r as L

for n, mmax in ((5, 13), (7, 11), (9, 9)):
    p = (n - 1) // 2
    cnt = Counter()
    for m in range(5, mmax + 1, 2):
        mu = (m - 1) // 2
        for C in range(max(1, p * mu - 1), p * mu + 2):
            for V3 in range(1, (n * m - 4 * C) // 3 + 1):
                for H in range(0, (n * m - 4 * C - 3 * V3) // 2 + 1):
                    for V in range(0, (n * m - 4 * C - 3 * V3 - 2 * H) // 2 + 1):
                        if not L.lib_seg.modelo_por_punto_dp(n, m, H, C, V, V3):
                            continue
                        r = bool(L.admitidas(n, m, H, C, V, V3))
                        cnt[(C - p * mu, 'R' if r else 'residuo')] += 1
    print('n', n, 'm impar <=', mmax, dict(sorted(cnt.items())))
