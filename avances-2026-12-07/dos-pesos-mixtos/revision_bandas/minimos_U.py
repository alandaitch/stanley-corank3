# Punto 5 de la revisión: para cada vector de cobertura que pide DS″,
#   1. menor |U| con z3 Optimize sobre el modelo de DS″;
#   2. si DS″ admite U contenido en {n - 3} (bastaría el Lema 4 de TRES_MAS_UNO).
# Cada solución se construye, se cruza con z3 y se verifica para todo w >= a.
# Uso: python3 minimos_U.py
import sys, os, json, glob, time
sys.path.insert(0, '.')
from lib_bandas import *
import z3

AQUI = os.path.dirname(os.path.abspath(__file__))


def min_U(n, m, H, C, V, V3, tiempo_ms=300000):
    S0, var, cnt = modelo_ds2(n, m, tiempo_ms=tiempo_ms)
    O = z3.Optimize()
    O.set('timeout', tiempo_ms)
    for f in S0.assertions():
        O.add(f)
    O.add(cnt['H'] == H, cnt['C'] == C, cnt['V'] == V, cnt['V3'] == V3)
    O.minimize(z3.Sum([z3.If(var['U'][j], 1, 0) for j in range(n)]))
    r = O.check()
    if r != z3.sat:
        return str(r), None
    sol, val, U = extrae(n, m, O.model(), var)
    return len(U), (sol, val, U)


vecs = set()
for ruta in sorted(glob.glob(os.path.join(AQUI, 'cob_*.jsonl'))):
    for linea in open(ruta):
        r = json.loads(linea)
        if r.get('ds1') != 'sat' and 'error' not in r:
            vecs.add(tuple(r['v']))
t0 = time.time()
for vec in sorted(vecs):
    n, m, H, C, V, V3 = vec
    k, info = min_U(n, m, H, C, V, V3)
    linea = '%s  menor |U| = %s' % (vec, k)
    if info:
        d, f, U, us = comprueba(*info, vector=(H, C, V, V3))
        linea += ' con U = %s, fallas %d' % (sorted(U), len(f))
    r = resuelve(n, m, H, C, V, V3, tiempo_ms=300000, U_max={n - 3})
    linea += ';  U contenido en {n-3}: %s' % ('sat' if not isinstance(r, str) else r)
    print(linea)
    sys.stdout.flush()
print('FIN %.0fs' % (time.time() - t0))
