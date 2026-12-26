"""Lista los vectores de la parte 3 del residuo (holgura >= 2, no saturados) con m impar.
Usa lib_seg.modelo_por_punto_dp (coincidió con barrido.factible en residuo_rp.py).
Uso: python3 lista_otros.py n m"""
import sys
from rp_lib import hip_R, hip_Rp, holgura, lib_seg

n, m = int(sys.argv[1]), int(sys.argv[2])
p, mu = (n - 1) // 2, (m - 1) // 2
cacheO = {}
for (H, C, V, V3) in lib_seg.candidatos(n, m):
    D = holgura(n, m, H, C, V, V3)
    if D <= 1 or C >= p * mu - 1:
        continue
    if hip_R(n, m, H, C, V, V3, cacheO):
        continue
    if not lib_seg.modelo_por_punto_dp(n, m, H, C, V, V3):
        continue
    delta = 2 * (n * mu - 2 * C - V - V3)
    print((n, m, H, C, V, V3), 'Delta', D, 'delta', delta, 'mu', mu,
          'R′ cota 2:', hip_Rp(n, m, H, C, V, V3, 2), 'cota 1:', hip_Rp(n, m, H, C, V, V3, 1), flush=True)
