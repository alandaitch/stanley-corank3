"""Clasifica el residuo con m impar como la tabla de la §6 de la nota.

Usa lib_seg.modelo_por_punto_dp; residuo_rp.py lo comparó con barrido.factible (z3)
en todo vector sin hipótesis R, sin diferencias.
Cuenta los vectores que quedan tras R′ (cota 2) en las dos familias:
holgura <= 1 y saturada (C >= p*mu - 1). Cuenta aparte los que están en las dos.
Controla además las frases de la §6 sobre lo que queda.
Uso: python3 clasifica_residuo.py n mmin mmax
"""
import sys
from collections import Counter
from rp_lib import hip_R, hip_Rp, holgura, lib_seg

n, m0, m1 = map(int, sys.argv[1:4])
p = (n - 1) // 2
cacheO = {}
tot = Counter()
for m in range(m0, m1 + 1, 2):
    mu = (m - 1) // 2
    c = Counter()
    for (H, C, V, V3) in lib_seg.candidatos(n, m):
        if hip_R(n, m, H, C, V, V3, cacheO):
            continue
        if not lib_seg.modelo_por_punto_dp(n, m, H, C, V, V3):
            continue
        c['residuo'] += 1
        D = holgura(n, m, H, C, V, V3)
        sat = C >= p * mu - 1
        if hip_Rp(n, m, H, C, V, V3, cota=2):
            c['Rp2'] += 1
            continue
        c['Rp1_extra'] += bool(hip_Rp(n, m, H, C, V, V3, cota=1))
        c['queda'] += 1
        c['queda_V<=3'] += (V <= 3)
        if D <= 1 and sat:
            c['ambas'] += 1
        elif D <= 1:
            c['solo_D<=1'] += 1
        elif sat:
            c['solo_sat'] += 1
        else:
            c['otro'] += 1
            print('    OTRO', (n, m, H, C, V, V3), flush=True)
        if D <= 1 and not sat:
            # frases de la §6 sobre la holgura <= 1 (convención de la nota: los dos a saturados)
            chico = V <= 1 and m % 3 != 0
            c['D1_V<=1_y_3nodivm'] += chico
            hay1 = any(3 * cc + 2 * vv <= m and m - 3 * cc - 2 * vv <= 1
                       for cc in range(0, V3 + 1) for vv in range(0, V + 1))
            hayD = any(3 * cc + 2 * vv <= m and m - 3 * cc - 2 * vv <= D
                       for cc in range(0, V3 + 1) for vv in range(0, V + 1))
            c['D1_hay_F_z<=1'] += hay1
            c['D1_hay_F_z<=Delta'] += hayD
            c['D1_chico_hay_F_z<=1'] += (chico and hay1)
            c['D1_chico_hay_F_z<=Delta'] += (chico and hayD)
            c['D1_Delta%d' % D] += 1
            if not chico:
                print('    D<=1 NO CHICO', (n, m, H, C, V, V3), 'Delta', D, flush=True)
            if chico and hay1 and not hayD and 'ej_z1' not in c:
                c['ej_z1'] = 1
                print('    EJEMPLO z<=1 sí, z<=Delta no', (n, m, H, C, V, V3), 'Delta', D, flush=True)
    print('n', n, 'm', m, dict(sorted(c.items())), flush=True)
    tot.update(c)
print('TOTAL n', n, dict(sorted(tot.items())), flush=True)
