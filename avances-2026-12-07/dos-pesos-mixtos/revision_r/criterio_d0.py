# Criterio con d = 0 de la revisión (O2), fuera de los rangos de la nota.
# Recorre solo los vectores con m impar, d = n*mu - (2C + V + V3) = 0 y Delta >= 2.
# Allí V queda fijo: V = n*mu - 2C - V3. Compara la hipótesis R con el criterio
# V >= mu - 1 y (m <= 7 o V3 <= 3).
# Uso: python3 criterio_d0.py NM_MAX   (recorre n impar >= 5 y m impar >= 5 con n*m <= NM_MAX)
import sys
from collections import Counter
import lib_r as L

tope = int(sys.argv[1])
tot = Counter()
for n in range(5, tope // 5 + 1, 2):
    for m in range(5, tope // n + 1, 2):
        mu = (m - 1) // 2
        cnt = Counter()
        for C in range(1, n * mu // 2 + 1):
            for V3 in range(1, n - 1):
                V = n * mu - 2 * C - V3
                if V < 0:
                    continue
                for H in range(0, (n - 2 - V3) // 2 + 1):
                    D = L.holgura(n, m, H, C, V, V3)
                    assert D == n - 2 * H - V3 and D >= 2
                    if not L.lib_seg.modelo_por_punto_dp(n, m, H, C, V, V3):
                        continue
                    r = bool(L.admitidas(n, m, H, C, V, V3))
                    pred = V >= mu - 1 and (m <= 7 or V3 <= 3)
                    assert r == pred, ('criterio d = 0', n, m, H, C, V, V3, r)
                    cnt['R' if r else 'residuo'] += 1
        tot.update(cnt)
        print('n', n, 'm', m, dict(cnt), flush=True)
print('TOTAL', dict(tot), 'el criterio coincide en todos')
