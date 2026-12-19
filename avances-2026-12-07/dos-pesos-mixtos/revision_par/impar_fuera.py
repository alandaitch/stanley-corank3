"""Punto 8: la observación de la §5 (m impar con delta > p).

Uso: python3 impar_fuera.py N MMAX
Recorre m impar de 5 a MMAX, con C >= 1, V3 >= 1 y delta = p*mu + 1 - C > p.
Filtra con cotas probadas del modelo: Delta >= 0, V3 <= n*floor(m/3), 2C + H <= p*m (H2),
y (N2) y (N3) de FRANJA, §1. Sin la hipótesis R consulta factible.
En los vectores del modelo sin R clasifica:
- clase 1: V <= 1 y Delta <= 1;
- clase 2: V >= 3 y delta_R <= 2, con delta_R = 2(n*mu - 2C - V - V3);
- otra.
Prueba R′ (TEOREMA_R_PRIMA, §1), R-es y R-ew (TEOREMA_R_ES, §1), con código propio.
"""
import sys
from collections import Counter
from lib_par import (holgura, hipotesis_R, todas_F, acc, admitida_es, admitida_ew, factible)


def hipotesis_R_prima(n, m, H, C, V, V3):
    N = n - 1
    D = holgura(n, m, H, C, V, V3)
    for F in todas_F(m):
        c, v, z = F
        if c > V3 or v > V:
            continue
        tau = V3 - c
        if tau > N:
            continue
        if D - z != max(0, N - tau - 2 * H):
            continue
        if acc(c, v, z) < min(1, tau):
            continue
        return F
    return None


def main():
    n, mmax = int(sys.argv[1]), int(sys.argv[2])
    p = (n - 1) // 2
    tot = Counter()
    for m in range(5, mmax + 1, 2):
        mu = (m - 1) // 2
        c = Counter()
        for C in range(1, p * mu - p + 1):
            dF = p * mu + 1 - C
            for H in range(0, min(p * m - 2 * C, p - 2 + 2 * dF) + 1):
                for V3 in range(1, n * (m // 3) + 1):
                    for V in range(0, mu - 2 + 2 * dF - V3 + 1):
                        vec = (n, m, H, C, V, V3)
                        D = holgura(*vec)
                        if D < 0:
                            break
                        c['vectores filtrados'] += 1
                        if hipotesis_R(*vec) is not None:
                            c['R'] += 1
                            continue
                        if not factible(*vec):
                            c['sin R, fuera del modelo'] += 1
                            continue
                        dR = 2 * (n * mu - 2 * C - V - V3)
                        if V <= 1 and D <= 1:
                            clase = 'clase 1'
                        elif V >= 3 and dR <= 2:
                            clase = 'clase 2'
                        else:
                            clase = 'otra'
                        rp = hipotesis_R_prima(*vec) is not None
                        es = admitida_es(*vec) is not None
                        ew = admitida_ew(*vec) is not None
                        c['%s: R′ %s, R-es %s, R-ew %s' % (clase, rp, es, ew)] += 1
                        if clase == 'otra' or not (rp or es or ew):
                            print('VECTOR', clase, vec, 'Delta', D, 'delta_R', dR, rp, es, ew, flush=True)
        print('n', n, 'm', m, dict(sorted(c.items())), flush=True)
        tot.update(c)
    print('TOTAL n', n, dict(sorted(tot.items())), flush=True)


if __name__ == '__main__':
    main()
