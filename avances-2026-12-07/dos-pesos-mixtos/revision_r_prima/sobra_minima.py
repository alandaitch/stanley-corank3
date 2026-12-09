"""Menor sobra con la que aparece cada salida de la última R (control b, detalle).
Uso: python3 sobra_minima.py n mmin mmax"""
import sys
from rp_lib import vectores, columnas, holgura, resolver_N, completar, construir2, salida_col, acc_F, enfrenta_ultima
from controles import empaque_E

n, m0, m1 = map(int, sys.argv[1:4])
N = n - 1
for m in range(m0, m1 + 1, 2):
    mins = {}
    minfalla = None
    for (H, C, V, V3) in vectores(n, m):
        D = holgura(n, m, H, C, V, V3)
        for F in columnas(m, V3, V):
            c, v, z = F
            T = V3 - c
            if T > N:
                continue
            W = D - z
            base = max(0, N - T - 2 * H)
            if W <= base:
                continue
            s = W - base
            perfil = empaque_E(N, m, H, C, V - v, T, W)
            via, solN, d = resolver_N(N, m, perfil, 'no_dador', {})
            P = construir2(completar(solN, n, m, F))
            e = salida_col(P[n - 2])
            if e not in mins or s < mins[e][0]:
                mins[e] = (s, (n, m, H, C, V, V3), F)
            if acc_F(*F) == min(2, T) and not enfrenta_ultima(P):
                if minfalla is None or s < minfalla[0]:
                    minfalla = (s, (n, m, H, C, V, V3), F, perfil)
    print('n', n, 'm', m, 'sobra mínima por salida', {e: mins[e] for e in sorted(mins)}, flush=True)
    print('    falla con acc(F) = min(2, T), sobra mínima', minfalla, flush=True)
