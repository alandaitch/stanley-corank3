"""Residuo de (B) con blanco G o G*: cota inferior para toda clase K contenida en ese blanco.
Inicio: R \\ X en la franja. Uso: python3 cota_G.py G|Gs KMAX m [m ...]"""
import sys, time, json
import numpy as np
import residuo as rs
import blancos as bl

cual = sys.argv[1]
kmax = int(sys.argv[2])
blanco = {'G': bl.blanco_G, 'Gs': bl.blanco_Gs_tope}[cual]
t0 = time.time()
out = {}
for a in sys.argv[3:]:
    m = int(a)
    for n in (2 * m + 1, 2 * m + 2, 2 * m + 3):
        ini = bl.inicio_RX(n, m)
        est = rs.corre(m, n, ini, blanco, kmax=kmax)
        cuenta = [int((est == j).sum()) for j in range(6)]
        res = [tuple(int(x) for x in r) for r in ini[est == 0]]
        out[f'{m},{n}'] = res
        print(f'{cual} m={m} n={n} kmax={kmax}: inicio {len(ini)}; cubre por movimiento {cuenta[1:]}; residuo {cuenta[0]} '
              f'({time.time() - t0:.0f} s); ej {res[:5]}', flush=True)
json.dump(out, open(f'cota_{cual}_k{kmax}.json', 'w'))
