"""Borde de G en la dirección H: Hmax_G(H3, C, V) contra Hmax de R' (sin (e)) y de R.
Uso: python3 borde_g.py m n C V"""
import sys
from comun import *
m, n, C, V = map(int, sys.argv[1:5])
G = gdp2.G(n, m)
sel = G[(G[:, 1] == C) & (G[:, 3] == V)]
K = m * (m - 1) // 2
hm = int(h3tabla(n, m)[C, V]) if C <= K and V <= K else -1
print(f'm={m} n={n} C={C} V={V}: h3max(f) = {hm}; nm = {n*m}')
print(' H3  HmaxG  cargaG-nm  HmaxR(e)  Hmax(d)  HminG  huecos_en_H')
for H3 in range(1, sel[:, 0].max() + 1):
    Hs = sorted(sel[sel[:, 0] == H3][:, 2].tolist())
    if not Hs:
        print(f'{H3:3d}  -')
        continue
    hmaxR = (n * m - 3 * H3 - 4 * C - 2 * V) // 2
    hmaxd = n * (n - 1) // 2 - 3 * H3 - C
    hu = sorted(set(range(Hs[0], Hs[-1] + 1)) - set(Hs))
    print(f'{H3:3d}  {Hs[-1]:5d}  {3*H3+4*C+2*Hs[-1]+2*V-n*m:9d}  {hmaxR:8d}  {hmaxd:7d}  {Hs[0]:5d}  {hu}')
