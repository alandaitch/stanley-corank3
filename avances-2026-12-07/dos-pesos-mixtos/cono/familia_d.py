"""Familia irreducible sin eje (CONO.md, Proposición B2, §3.4).
Controla dos testigos y la cota del contenido (d) de los bloques genéricos.
Uso: python3 familia_d.py
"""
import os as _os, sys as _sys  # los módulos de la mezcla están en ../segmentos
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'segmentos'))
import bloques as bq
import induccion as ind
from eje_filas import G

for v in [(13, 9, 23, 9, 0, 0), (30, 20, 128, 51, 0, 0)]:
    n, m, H3, C, H, V = v
    carga = 3 * H3 + 4 * C + 2 * H + 2 * V
    print(v, 'en R:', ind.en_region(v), '(d):', 3 * H3 + C + H, 'de', n * (n - 1) // 2,
          'carga:', carga, 'n(m-1) =', n * (m - 1), 'nm =', n * m)
m = 9
for k in range(1, 5):
    cs = bq.Familia(bq.GEN, m, 0, k, False).conteos
    mx = max(2 * D + w for (D, W, a, w) in cs)
    print(f'm={m} ancho {k}: máximo contenido (d) = 2#2w + #w = {mx}; hace falta {78 - (13 - k) * (12 - k) // 2}')
v = (13, 9, 23, 9, 0, 0)
n, m, H3, C, H, V = v
print('fila nula:', G((n, m - 1, H3, C, H, V)))
gen = [(k, c) for k in range(1, 5) for c in bq.Familia(bq.GEN, m, 0, k, False).conteos]
print('columna:', any(G((n - k, m, H3 - D, C - W, H - (w - D - W), V - (a - W))) for k, (D, W, a, w) in gen))
print('eje1 con una 2w y una w:', G((n, m - 1, H3 - 1, C, H, V)))
