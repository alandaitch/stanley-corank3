# Punto 5 de la revisión (BANDAS §6, rangos): cobertura propia para n impar.
# Para cada vector del modelo por punto con C >= 1, V3 >= 1 y holgura <= HOL:
#   1. DS′ (modelo propio con bandas apagadas, salvo la cadena es);
#   2. si DS′ no tiene solución, DS″;
#   3. si DS″ no tiene solución, el buscador general con todas las unidades de la cara.
# Cada solución se construye, se cruza con z3 y se verifica para todo w >= a.
# Uso: python3 cobertura.py SEG NS MMIN MMAX HOL MUESTRA SEMILLA PARTE PARTES SALIDA
#   NS: lista de n separada por comas. MUESTRA = 0: todos los vectores.
import sys, signal, time, random, json
from collections import Counter
sys.path.insert(0, '.')
from lib_bandas import *

SEG = int(sys.argv[1])
NS = [int(x) for x in sys.argv[2].split(',')]
MMIN, MMAX, HOL, MUESTRA, SEM, PARTE, PARTES = map(int, sys.argv[3:10])
SALIDA = sys.argv[10]
signal.alarm(SEG + 300)
t0 = time.time()
vecs = []
for n in NS:
    for m in range(MMIN, MMAX + 1):
        for v in candidatos_por_punto(n, m, HOL):
            vecs.append((n, m) + tuple(v))
total = len(vecs)
rng = random.Random(SEM)
if MUESTRA:
    vecs = rng.sample(vecs, min(MUESTRA, len(vecs)))
vecs = [x for i, x in enumerate(vecs) if i % PARTES == PARTE]
print('vectores del rango', total, 'en esta parte', len(vecs))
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
    rec = dict(v=vec)
    r = resuelve(n, m, H, C, V, V3, tiempo_ms=60000, solo_ds1=True)
    if r == 'unknown':
        r = resuelve(n, m, H, C, V, V3, tiempo_ms=300000, solo_ds1=True, semilla=5)
    if isinstance(r, str):
        rec['ds1'] = r
        r2 = resuelve(n, m, H, C, V, V3, tiempo_ms=120000)
        if r2 == 'unknown':
            r2 = resuelve(n, m, H, C, V, V3, tiempo_ms=600000, semilla=5)
        if isinstance(r2, str):
            rec['ds2'] = r2
            cnt['ds2_' + r2] += 1
            print('SIN DS″', vec, r2)
            g = busca_cuadricula(n, m, H, C, V, V3, U=set(range(n - 2)), tiempo_ms=300000)
            rec['general_cara'] = g if isinstance(g, str) else 'sat'
            if not isinstance(g, str):
                fg, ug = verifica(n, m, g, set(range(n - 2)))
                rec['general_fallas'] = fg[:3]
                rec['general_U'] = sorted(ug)
            print('   buscador general con toda la cara:', rec['general_cara'])
        else:
            sol, val, U = r2
            try:
                d, fl, UU, us = comprueba(sol, val, U, (H, C, V, V3))
            except Exception as ex:
                cnt['error'] += 1
                print('ERROR', vec, repr(ex)[:200])
                rec['error'] = repr(ex)[:200]
                f.write(json.dumps(rec) + '\n')
                continue
            rec.update(ds2='sat', fallas=fl[:3], U=sorted(UU), bandas={k: modo(sol, k) for k in range(n // 2) if sol['b'][k]},
                       sol={k: sol[k] for k in CLAVES})
            if fl:
                cnt['ds2_falla'] += 1
                print('FALLA DS″', vec, fl[:3])
            else:
                cnt['ds2_ok'] += 1
                if UU <= {n - 3}:
                    cnt['ds2_ok_U_en_n-3'] += 1
                for k, mo in rec['bandas'].items():
                    rz['modo%d' % mo] += 1
            print('DS″', vec, 'U', sorted(UU), 'bandas', rec['bandas'], 'fallas', len(fl))
    else:
        sol, val, U = r
        rec['ds1'] = 'sat'
        try:
            d, fl, UU, us = comprueba(sol, val, U, (H, C, V, V3))
        except Exception as ex:
            cnt['error'] += 1
            print('ERROR', vec, repr(ex)[:200])
            rec['error'] = repr(ex)[:200]
            f.write(json.dumps(rec) + '\n')
            continue
        if fl:
            cnt['ds1_falla'] += 1
            print('FALLA DS′', vec, fl[:3])
        else:
            cnt['ds1_ok'] += 1
        if UU:
            rz['ds1_usa_n-3'] += 1
    rec['dt'] = round(time.time() - t1, 3)
    f.write(json.dumps(rec) + '\n')
    if (idx + 1) % 500 == 0:
        print('avance', idx + 1, dict(cnt), '%.0fs' % (time.time() - t0))
        sys.stdout.flush()
f.close()
print('RESUMEN', dict(cnt))
print('RASGOS', dict(rz))
print('FIN %.0fs' % (time.time() - t0))
