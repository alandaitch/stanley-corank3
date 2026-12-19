# Cobertura: cada vector del modelo por punto (C >= 1, V3 >= 1) tiene solución de DS′.
# Cada solución se construye, se cruza con el modelo z3 y se verifica para todo w >= a.
# Uso: python3 cobertura.py SEG NMIN NMAX MMAX HOL MUESTRA SEMILLA PARTE PARTES SALIDA
#   HOL = -1: toda holgura. MUESTRA = 0: todos los vectores.
import sys, signal, time, random, json
from collections import Counter
sys.path.insert(0, '.')
from lib_seg import *

SEG, NMIN, NMAX, MMAX, HOL, MUESTRA, SEMILLA, PARTE, PARTES = map(int, sys.argv[1:10])
SALIDA = sys.argv[10]
signal.alarm(SEG + 60)
t0 = time.time()
vecs = []
for n in range(NMIN, NMAX + 1):
    for m in range(3, MMAX + 1):
        for v in candidatos(n, m, None if HOL < 0 else HOL):
            if modelo_por_punto_dp(n, m, *v):
                vecs.append((n, m) + v)
total = len(vecs)
rng = random.Random(SEMILLA)
if MUESTRA:
    vecs = rng.sample(vecs, min(MUESTRA, len(vecs)))
vecs = [x for i, x in enumerate(vecs) if i % PARTES == PARTE]
print('vectores del rango', total, 'a probar en esta parte', len(vecs))
sys.stdout.flush()
cnt = Counter()
rz = Counter()
f = open(SALIDA, 'w')
for idx, vec in enumerate(vecs):
    if time.time() - t0 > SEG:
        cnt['cortados_por_tiempo'] = len(vecs) - idx
        break
    n, m, H, C, V, V3 = vec
    t1 = time.time()
    r = resuelve_ds(n, m, H, C, V, V3, timeout_ms=60000)
    if r == 'unknown':
        r = resuelve_ds(n, m, H, C, V, V3, timeout_ms=240000, seed=7)
    rec = dict(v=vec, dt=round(time.time() - t1, 3))
    if r == 'unsat':
        cnt['unsat'] += 1
        rec['estado'] = 'unsat'
        print('SIN SOLUCION DS′', vec)
    elif r == 'unknown':
        cnt['unknown'] += 1
        rec['estado'] = 'unknown'
        print('SIN DECIDIR', vec)
    else:
        sol, val = r
        try:
            d, fallas, usa = comprueba_sol(sol, val, (H, C, V, V3))
        except Exception as ex:
            cnt['error_constructor'] += 1
            rec['estado'] = 'error'
            rec['err'] = repr(ex)[:200]
            print('ERROR', vec, repr(ex)[:200])
            f.write(json.dumps(rec) + '\n')
            continue
        if fallas:
            cnt['fallas'] += 1
            rec['estado'] = 'falla'
            rec['fallas'] = fallas[:5]
            print('FALLA', vec, fallas[:5])
        else:
            cnt['ok'] += 1
            rec['estado'] = 'ok'
        rs = rasgos(sol, d)
        for k_, v_ in rs.items():
            if v_:
                rz[k_] += 1
        if usa:
            rz['usa_unidad'] += 1
        rec['rasgos'] = dict(rs)
        rec['sol'] = {k: sol[k] for k in ('s', 'h', 't', 'g', 'c', 'v', 'z', 'gam', 'es', 'ew', 'gl')}
    f.write(json.dumps(rec) + '\n')
    if (idx + 1) % 500 == 0:
        print('avance', idx + 1, dict(cnt), '%.0fs' % (time.time() - t0))
        sys.stdout.flush()
f.close()
print('RESUMEN', dict(cnt))
print('RASGOS', dict(rz))
print('FIN %.0fs' % (time.time() - t0))
