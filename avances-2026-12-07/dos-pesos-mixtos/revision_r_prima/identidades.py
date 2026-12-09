"""Identidad de la §5 y Proposición R′1 (tarea 2 de la revisión).

1. Delta = n + delta - V3 - 2H, con delta = 2(n mu - 2C - V - V3), en todo vector del rango.
2. Proposición R′1: si valen sus hipótesis, F = (delta + 1, (m - 3 delta - 3)/2, 0) cumple R′.
   Cuenta además los vectores donde las cuatro hipótesis escritas valen con c < 0.
3. Signo de delta: en el modelo por punto (lib_seg.modelo_por_punto_dp), delta >= 0.

Uso: python3 identidades.py
"""
import sympy as sp
from collections import Counter
from rp_lib import vectores, hip_Rp, holgura, construir_RP, lib_seg


def simbolico():
    n, m, H, C, V, V3 = sp.symbols('n m H C V V3')
    mu = (m - 1) / 2
    delta = 2 * (n * mu - 2 * C - V - V3)
    Delta = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
    print('Delta - (n + delta - V3 - 2H) =', sp.simplify(Delta - (n + delta - V3 - 2 * H)))
    N = n - 1
    c = delta + 1
    T = V3 - c
    print('Delta - ((N - T) - 2H) =', sp.simplify(Delta - ((N - T) - 2 * H)))


def main():
    simbolico()
    c = Counter()
    for n in (5, 7, 9, 11):
        N = n - 1
        for m in range(3, 16, 2):
            if n * m > 110:
                continue
            mu = (m - 1) // 2
            for (H, C, V, V3) in vectores(n, m):
                D = holgura(n, m, H, C, V, V3)
                delta = 2 * (n * mu - 2 * C - V - V3)
                assert D == n + delta - V3 - 2 * H
                c['vectores'] += 1
                cc = delta + 1
                vv2 = m - 3 * cc
                escritas = (cc <= V3 and 3 * cc <= m and vv2 // 2 <= V and V3 - cc <= N)
                if escritas and cc < 0:
                    c['hipotesis_escritas_con_c<0'] += 1
                    if c['hipotesis_escritas_con_c<0'] == 1:
                        print('ejemplo con c < 0:', (n, m, H, C, V, V3), 'delta', delta, 'c', cc, 'v', vv2 // 2)
                if escritas and cc >= 0:
                    F = (cc, vv2 // 2, 0)
                    c['R1_aplica'] += 1
                    if F in hip_Rp(n, m, H, C, V, V3, cota=2):
                        c['R1_cumple_Rp'] += 1
                        construir_RP(n, m, H, C, V, V3, F)
                        c['R1_construida'] += 1
                    else:
                        c['R1_NO_cumple'] += 1
                        print('R′1 falla', (n, m, H, C, V, V3), F)
    print(dict(sorted(c.items())))
    # extensión con O1: F_c = (c, (m - delta - 1)/2 - c, delta + 1 - c) es justa si Delta >= z
    e = Counter()
    for n in (5, 7, 9):
        N = n - 1
        for m in range(3, 14, 2):
            if n * m > 100:
                continue
            mu = (m - 1) // 2
            for (H, C, V, V3) in vectores(n, m):
                D = holgura(n, m, H, C, V, V3)
                delta = 2 * (n * mu - 2 * C - V - V3)
                if delta < 0:
                    continue
                F1 = set(hip_Rp(n, m, H, C, V, V3, cota=1))
                for cc in range(0, delta + 2):
                    vv, zz = (m - delta - 1) // 2 - cc, delta + 1 - cc
                    if vv < 0 or cc > V3 or vv > V or V3 - cc > N or D < zz or cc + vv == 0:
                        continue
                    e['F_c'] += 1
                    e['F_c_en_cota1'] += ((cc, vv, zz) in F1)
    print('extensión de R′1 (n = 5, 7, 9; n m <= 100):', dict(e))
    # signo de delta en el modelo por punto
    s = Counter()
    for n in (5, 7):
        for m in range(3, 12, 2):
            if n == 7 and m > 9:
                continue
            mu = (m - 1) // 2
            for (H, C, V, V3) in lib_seg.candidatos(n, m):
                delta = 2 * (n * mu - 2 * C - V - V3)
                if delta >= 0:
                    continue
                s['delta<0_candidatos'] += 1
                if lib_seg.modelo_por_punto_dp(n, m, H, C, V, V3):
                    s['delta<0_modelo_por_punto'] += 1
                    print('delta < 0 en el modelo por punto', (n, m, H, C, V, V3))
    print('signo de delta (n = 5, m <= 11; n = 7, m <= 9):', dict(s))


if __name__ == '__main__':
    main()
