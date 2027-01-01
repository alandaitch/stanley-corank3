# Control cruzado del Teorema P con el modelo z3 de DS′ (lib_seg.py).
# Arma cada vector (n, m, 0, C, 0, V3) que cumple solo las condiciones por q:
# hay k_q, x_q >= 0 con 2k_q + 3x_q <= m, k_q <= n - 1, suma k_q = 2C, suma x_q = V3.
# Busca una solución de DS′ con z3, sin usar la construcción. La verifica para todo w >= a.
# Uso: python3 cruce_z3.py SEG RANGO PARTE PARTES SALIDA
#   RANGO: pares n:mmax separados por coma, por ejemplo 2:16,4:14,6:12,8:12,10:10.
import sys, os, signal, time, json
from collections import Counter
from itertools import combinations_with_replacement as cwr
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
from lib_seg import resuelve_ds, comprueba_sol, rasgos

SEG = int(sys.argv[1])
RANGO = [tuple(map(int, x.split(':'))) for x in sys.argv[2].split(',')]
PARTE, PARTES = int(sys.argv[3]), int(sys.argv[4])
SALIDA = sys.argv[5]
signal.alarm(SEG + 120)
t0 = time.time()


def vectores_por_q(n, m):
    kmax = min(n - 1, m // 2)
    mejor = {}
    for ks in cwr(range(kmax + 1), n):
        sk = sum(ks)
        if sk % 2 or sk < 2:
            continue
        vmax = sum((m - 2 * k) // 3 for k in ks)
        if vmax >= 1:
            mejor[sk // 2] = max(mejor.get(sk // 2, 0), vmax)
    return [(C, V3) for C in sorted(mejor) for V3 in range(1, mejor[C] + 1)]


vecs = []
for (n, mmax) in RANGO:
    for m in range(3, mmax + 1):
        vecs += [(n, m, C, V3) for (C, V3) in vectores_por_q(n, m)]
total = len(vecs)
vecs = [x for i, x in enumerate(vecs) if i % PARTES == PARTE]
print('vectores por q en el rango', total, 'en esta parte', len(vecs))
sys.stdout.flush()
cnt, rz = Counter(), Counter()
f = open(SALIDA, 'w')
for idx, (n, m, C, V3) in enumerate(vecs):
    if time.time() - t0 > SEG:
        cnt['cortados_por_tiempo'] = len(vecs) - idx
        break
    t1 = time.time()
    r = resuelve_ds(n, m, 0, C, 0, V3, timeout_ms=60000)
    if r == 'unknown':
        r = resuelve_ds(n, m, 0, C, 0, V3, timeout_ms=240000, seed=7)
    rec = dict(v=(n, m, 0, C, 0, V3), dt=round(time.time() - t1, 3))
    if r == 'unsat':
        cnt['unsat'] += 1
        rec['estado'] = 'unsat'
        print('SIN SOLUCION DS′', rec['v'])
    elif r == 'unknown':
        cnt['unknown'] += 1
        rec['estado'] = 'unknown'
        print('SIN DECIDIR', rec['v'])
    else:
        sol, val = r
        try:
            d, fallas, usa = comprueba_sol(sol, val, (0, C, 0, V3))
        except Exception as ex:
            cnt['error'] += 1
            rec['estado'] = 'error'
            rec['err'] = repr(ex)[:200]
            print('ERROR', rec['v'], rec['err'])
            f.write(json.dumps(rec) + '\n')
            continue
        if fallas or usa:
            cnt['falla'] += 1
            rec['estado'] = 'falla'
            rec['fallas'] = [list(map(str, x)) for x in fallas[:5]]
            print('FALLA', rec['v'], fallas[:5], usa[:3])
        else:
            cnt['ok'] += 1
            rec['estado'] = 'ok'
        for k_, v_ in rasgos(sol, d).items():
            if v_:
                rz[k_] += 1
        rec['sol'] = {k: sol[k] for k in ('s', 'g', 'c', 'v', 'z', 'gam')}
    cnt['dt_max_x1000'] = max(cnt['dt_max_x1000'], int(1000 * rec['dt']))
    f.write(json.dumps(rec) + '\n')
    if (idx + 1) % 250 == 0:
        print('avance', idx + 1, dict(cnt), '%.0fs' % (time.time() - t0))
        sys.stdout.flush()
f.close()
print('RANGO', RANGO, 'parte', PARTE, 'de', PARTES)
print('RESUMEN', dict(cnt))
print('RASGOS', dict(sorted(rz.items())))
print('FIN %.0fs' % (time.time() - t0))
