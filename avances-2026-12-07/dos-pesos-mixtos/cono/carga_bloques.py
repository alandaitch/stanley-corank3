"""Máximos de carga de los bloques genéricos (Lema B5 de CONO.md, §3.5).

Para cada ancho k <= 4 y alto m:
  L1 = max (#2w + 2#w + 2#a)            carga del contenido
  L2 = max (#2w + 2#w + 2#(w+a))        cota que usa la Proposición B6
  L3 = max (#2w + 2#w + 2#a) con #a <= #(w+a), es decir dV <= 0
y una cota vieja, B_k = 2(k - 1)(m - 1) + 2k. El Lema B5 la mejora.
"""
import os
import sys
sys.dont_write_bytecode = True
SEG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'segmentos')
sys.path.insert(0, SEG)
import bloques as bq

for m in map(int, sys.argv[1:]):
    fila = []
    for k in range(1, 5):
        cs = bq.Familia(bq.GEN, m, 0, k, False).conteos
        L1 = max(D + 2 * w + 2 * a for (D, W, a, w) in cs)
        L2 = max(D + 2 * w + 2 * W for (D, W, a, w) in cs)
        L3 = max(D + 2 * w + 2 * a for (D, W, a, w) in cs if a <= W)
        B = 2 * (k - 1) * (m - 1) + 2 * k
        fila.append(f'k={k}: L1={L1} ({L1 - k * m:+d}) L2={L2} ({L2 - k * m:+d}) L3={L3} ({L3 - k * m:+d}) B={B}')
    print(f'm={m}: ' + ' | '.join(fila), flush=True)
