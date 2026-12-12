# Residuo con holgura >= 2 frente a la saturación por punto.
# Con m impar, cada q cumple k + v + x <= mu = (m-1)/2. Luego 2C + V + V3 <= n*mu.
# Sea d = n*mu - (2C + V + V3). El programa recorre el modelo por punto (programación
# dinámica de lib_seg) con m impar y Delta >= 2. Hace tres cosas:
#   1. cuenta los vectores según min(d, 2) y según la hipótesis R;
#   2. con d = 0 compara la hipótesis R con el criterio
#      V >= mu - 1 y (m <= 7 o V3 <= 3);
#   3. lista el residuo con d >= 1.
# Uso: python3 conteo_punto.py
from collections import Counter
import lib_r as L

for n, mmax in ((5, 13), (7, 11), (9, 9), (11, 7)):
    p = (n - 1) // 2
    cnt = Counter()
    crit = Counter()
    lista = []
    for m in range(5, mmax + 1, 2):
        mu = (m - 1) // 2
        for C in range(1, n * m // 4 + 1):
            for V3 in range(1, (n * m - 4 * C) // 3 + 1):
                for H in range(0, (n * m - 4 * C - 3 * V3) // 2 + 1):
                    for V in range(0, (n * m - 4 * C - 3 * V3 - 2 * H) // 2 + 1):
                        D = L.holgura(n, m, H, C, V, V3)
                        if D < 2:
                            continue
                        if not L.lib_seg.modelo_por_punto_dp(n, m, H, C, V, V3):
                            continue
                        d = n * mu - (2 * C + V + V3)
                        assert d >= 0, ('cota por punto', n, m, H, C, V, V3)
                        r = bool(L.admitidas(n, m, H, C, V, V3))
                        cnt[(min(d, 2), 'R' if r else 'residuo')] += 1
                        if d == 0:
                            pred = V >= mu - 1 and (m <= 7 or V3 <= 3)
                            crit['coincide' if pred == r else 'difiere'] += 1
                            assert pred == r, ('criterio d = 0', n, m, H, C, V, V3, r)
                        elif not r:
                            lista.append(((n, m, H, C, V, V3), 'd', d, 'Delta', D, 'C - p*mu', C - p * mu))
    print('n', n, 'm impar <=', mmax, 'Delta >= 2; clave (min(d,2), estado):', dict(sorted(cnt.items())))
    print('   criterio con d = 0:', dict(crit))
    for x in lista:
        print('   residuo con d >= 1:', *x)
