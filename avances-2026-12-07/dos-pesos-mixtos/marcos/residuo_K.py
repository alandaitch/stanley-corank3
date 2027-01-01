"""(A) y (B) para una clase K. (A): |K \\ G| en la franja. (B): residuo con blanco K, inicio K en la franja.
Uso: python3 residuo_K.py NOMBRE KMAX m [m ...]
NOMBRE: R (beta 0), B3 (beta 3), B5 (beta n - 2m + 2), L1 / L2 (lam 1 o 2 con beta 3)."""
import sys, time, json
import numpy as np
import residuo as rs
import kclase as kc
from comun import *

CLASES = {
    'R': (lambda n, m: 0, 0),
    'B3': (lambda n, m: 3, 0),
    'B5': (lambda n, m: n - 2 * m + 2, 0),
    'L1': (lambda n, m: 3, 1),
    'L2': (lambda n, m: 3, 2),
}
nombre = sys.argv[1]
kmax = int(sys.argv[2])
bfn, lam = CLASES[nombre]
fab = kc.FabricaK(bfn, lam)
t0 = time.time()
out = {}
for a in sys.argv[3:]:
    m = int(a)
    for n in (2 * m + 1, 2 * m + 2, 2 * m + 3):
        mk, _ = fab(n, m)
        ini = np.argwhere(mk)
        G = Gset(n, m)
        sinG = [tuple(int(x) for x in r) for r in ini if tuple(int(x) for x in r) not in G]
        est = rs.corre(m, n, ini, fab, kmax=kmax)
        cuenta = [int((est == j).sum()) for j in range(6)]
        res = [tuple(int(x) for x in r) for r in ini[est == 0]]
        R, X = tf.region_mask(n, m)
        enR = int(sum(1 for v in res if R[v]))
        out[f'{m},{n}'] = res
        print(f'{nombre} m={m} n={n} kmax={kmax}: |K|={len(ini)} |K\\G|={len(sinG)} {sinG[:3]}; '
              f'cubre por movimiento {cuenta[1:]}; residuo {cuenta[0]} (en R: {enR}) ({time.time() - t0:.0f} s)', flush=True)
json.dump(out, open(f'residuo_K_{nombre}_k{kmax}.json', 'w'))
