"""Cuenta colgantes y tipos finales en las soluciones del Teorema R′ (corolario de O1).
Uso: python3 colgantes.py n mmin mmax"""
import sys
from collections import Counter
from rp_lib import vectores, hip_Rp, holgura, empaque_justo, resolver_N, estado_info, armar, completar, verificar_todo

n, m0, m1 = map(int, sys.argv[1:4])
N = n - 1
c = Counter()
for m in range(m0, m1 + 1, 2):
    for (H, C, V, V3) in vectores(n, m):
        for F in hip_Rp(n, m, H, C, V, V3, cota=1):
            cF, vF, zF = F
            perfil = empaque_justo(N, m, H, C, V - vF, V3 - cF, holgura(n, m, H, C, V, V3) - zF)
            via, solN, d = resolver_N(N, m, perfil, 'no_dador', {})
            c['soluciones'] += 1
            c['con_colgante'] += (sum(solN['g']) > 0)
            for t in d.get('tipos_fin', []):
                c['tipo_fin_' + t] += 1
print('n', n, 'm', m0, '..', m1, dict(sorted(c.items())))
