# Residuo por capas de d = n*mu - (2C + V + V3), con m impar y Delta >= 2.
# Con d fijo, V queda fijo: V = n*mu - d - 2C - V3. Cuenta, para d = 1, 2, 3, los vectores
# del modelo con hipótesis R y el residuo, según C - p*mu. Da hasta tres ejemplos por clase.
# Uso: python3 capas_d.py NM_MAX
import sys
from collections import Counter
import lib_r as L

tope = int(sys.argv[1])
for d in (1, 2, 3):
    tot = Counter()
    ejemplos = []
    for n in range(5, tope // 5 + 1, 2):
        p = (n - 1) // 2
        for m in range(5, tope // n + 1, 2):
            mu = (m - 1) // 2
            for C in range(1, (n * mu - d) // 2 + 1):
                for V3 in range(1, n * mu - d - 2 * C + 1):
                    V = n * mu - d - 2 * C - V3
                    if V < 0:
                        continue
                    for H in range(0, n * m // 2 + 1):
                        D = L.holgura(n, m, H, C, V, V3)
                        if D < 2:
                            break
                        if not L.lib_seg.modelo_por_punto_dp(n, m, H, C, V, V3):
                            continue
                        if L.admitidas(n, m, H, C, V, V3):
                            tot['R'] += 1
                            continue
                        k = C - p * mu
                        if k >= 2:
                            clave = 'residuo, C >= p*mu + 2'
                        elif k == 1:
                            clave = 'residuo, C = p*mu + 1'
                        elif k >= -1:
                            clave = 'residuo, C en {p*mu - 1, p*mu}'
                        else:
                            clave = 'residuo, C <= p*mu - 2'
                        tot[clave] += 1
                        if sum(1 for e in ejemplos if e[0] == clave) < 3:
                            ejemplos.append((clave, (n, m, H, C, V, V3)))
    print('d =', d, 'nm <=', tope, dict(tot), flush=True)
    for x in ejemplos:
        print('   ejemplo:', *x, flush=True)
