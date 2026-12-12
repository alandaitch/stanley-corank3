"""Familia D_m: v = (2m+1, m, 1, 1, H, V) con holgura s = nm - carga y s + 2V <= m - 4.
Proposición D: ningún marco lleva una cuadrícula de tamaño cubierto a una cuadrícula de v.
Controles:
  1. D_m está en R \\ X (induccion.en_region y no_realizables.lema6), con 5 <= m <= MMAX.
  2. La cota de la prueba: para todo (h, k) con 1 <= h <= m - 2 y k <= 2h,
     2m^2 + 2m + 1 + 2V - 2h(m - floor(k/2)) < carga de v.
  3. D_m está dentro del residuo con blanco G* (cota_Gs_k10.json), con 5 <= m <= 7.
Uso: python3 familia_b8.py MMAX"""
import sys, json
from comun import *
import induccion as ind
import no_realizables as nr

MMAX = int(sys.argv[1])
res = json.load(open('cota_Gs_k10.json'))
for m in range(5, MMAX + 1):
    n = 2 * m + 1
    D = []
    for V in range(0, m):
        for H in range(0, n * m):
            v = (n, m, 1, 1, H, V)
            car = 3 + 4 + 2 * H + 2 * V
            s = n * m - car
            if s >= 0 and s + 2 * V <= m - 4:
                D.append((v, s))
    assert D, m
    for v, s in D:
        assert ind.en_region(v) and not nr.lema6(v), v
        V = v[5]
        cota = max(2 * m * m + 2 * m + 1 + 2 * V - 2 * h * (m - k // 2)
                   for h in range(1, m - 1) for k in range(0, 2 * h + 1))
        assert cota < n * m - s, (v, cota)
    dentro = ''
    if f'{m},{n}' in res:
        R = {tuple(x) for x in res[f'{m},{n}']}
        dentro = f'; dentro del residuo con G*: {all(tuple(v[2:]) in R for v, s in D)}'
    print(f'm={m}: |D_m| = {len(D)}; (H, V, s) = {[(v[4], v[5], s) for v, s in D][:6]}; '
          f'en R \\ X; cota del marco < carga{dentro}', flush=True)
