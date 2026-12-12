"""Compara barrido.factible (z3) con lib_seg.modelo_por_punto_dp en los vectores sin hipótesis R.

Pone un límite de tiempo a z3 por vector. Un vector sin respuesta de z3 queda listado.
Uso: python3 z3_por_vector.py n m segundos
"""
import sys
import time
from collections import Counter
import z3
from rp_lib import hip_R, lib_seg
sys.path.insert(0, lib_seg.__file__.rsplit('/', 2)[0] + '/busquedas_cuadrados')
from barrido import factible  # noqa: E402

n, m, seg = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
z3.set_param('timeout', seg * 1000)
c = Counter()
cacheO = {}
for v in lib_seg.candidatos(n, m):
    if hip_R(n, m, *v, cacheO):
        continue
    c['sin_R'] += 1
    dp = lib_seg.modelo_por_punto_dp(n, m, *v)
    t = time.time()
    f = factible(n, m, *v)
    dt = time.time() - t
    if dt >= seg - 1:
        c['z3_sin_respuesta'] += 1
        print('    z3 SIN RESPUESTA', (n, m) + tuple(v), 'dp', dp, '%.0f s' % dt, flush=True)
        continue
    c['z3_responde'] += 1
    c['coinciden' if f == dp else 'DIFIEREN'] += 1
    if f != dp:
        print('    MODELOS DIFIEREN', (n, m) + tuple(v), 'z3', f, 'dp', dp, flush=True)
    if dt > 10:
        print('    lento', (n, m) + tuple(v), f, '%.0f s' % dt, flush=True)
print('n', n, 'm', m, dict(sorted(c.items())), flush=True)
