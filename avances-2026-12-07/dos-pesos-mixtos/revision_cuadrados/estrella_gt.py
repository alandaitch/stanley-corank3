# §5, "Unidades de G_T": cuadrículas de la estrella sin unidad de G_Q^0 pero con unidades de G_T.
# Comprueba si existe un G_T^0 puro con esas unidades y arma el ideal 3D.
import sys, signal
from prop_o import m0_model, check_grid
from lib import *
from estrella import star  # reutiliza el espacio lineal
signal.alarm(600)
n, m = 5, 8
for (w, a) in [(7, 2), (4, 1), (5, 1), (9, 2)]:
    st, g = m0_model(n, m, w, a, 4, 8, borders=True, gt_units=True, cT_max=2)
    print((w, a), st)
    if st != 'sat':
        continue
    for row in g: print('   ', row)
    # traducir a forma simbólica para este peso: d numérico
    d = [[None] * m for _ in range(n)]
    sym = {0: Z, a: A_, 2 * a: A2, w: W_, w + a: WA}
    for j in range(n):
        for i in range(m):
            d[j][i] = sym[g[i][j]]
    unitsT = [(0, m - 3 - i, i) for i in range(m) if d[n - 1][i] == A_ and (i == m - 1 or d[n - 1][i + 1] != Z)]
    outT = [(0, m - 3 - i, i) for i in range(m) if d[n - 1][i] == A2]
    print('   unidades de G_T pedidas', unitsT, 'excluidas', outT)
    big = star(False)
    lines = all_lines(n + m, big)
    hT = unit_hvector(list(range(n, n + m)), lines)
    hQ = unit_hvector(list(range(n)), lines)
    GT = unit_ideal(m - 3, hT, must_in=unitsT, must_out=outT)
    print('   G_T^0 con esas unidades:', 'no existe' if GT is None else ('existe' if GT != 'unknown' else 'desconocido'))
    if GT in (None, 'unknown'):
        continue
    GQ = unit_ideal(n - 3, hQ)
    wts = [w] * n + [a] * m
    S = build_ideal(n, m, w, a, d, GQ, GT)
    print('   ideal 3D:', verify_ideal(S, sum(wts), expected_third_diff(wts, lines)))
