# La construcción del Teorema R con n = 3 (p = 1), fuera de su hipótesis n >= 5.
# Uso: python3 n3.py MMAX. Cuenta fallas por vía (P, P+, C).
import sys
from collections import Counter
import lib_r as L

mmax = int(sys.argv[1])
cnt = Counter()
ej = {}
n = 3
for m in range(4, mmax + 1):
    for C in range(1, n * m // 4 + 1):
        for V3 in range(1, (n * m - 4 * C) // 3 + 1):
            for H in range(0, (n * m - 4 * C - 3 * V3) // 2 + 1):
                for V in range(0, (n * m - 4 * C - 3 * V3 - 2 * H) // 2 + 1):
                    if not L.factible(n, m, H, C, V, V3):
                        continue
                    cnt['vectores'] += 1
                    for F in L.admitidas(n, m, H, C, V, V3):
                        c, v, z = F
                        via = 'P+' if H + V - v >= 1 else ('P' if V3 - c >= 1 else 'C')
                        try:
                            L.control_completo(n, m, H, C, V, V3, F)
                            cnt[('pasa', via)] += 1
                        except Exception as e:
                            cnt[('falla', via)] += 1
                            ej.setdefault(via, ((n, m, H, C, V, V3), F, str(e)[:120]))
print('n = 3, m <=', mmax, dict(cnt))
for k, v in ej.items():
    print('   ejemplo', k, v)
