# Observación de la §2: las disposiciones del Teorema I son soluciones de DS′.
# Toma disposiciones del Teorema B con conversiones (código de revision_cuadrados/),
# las traduce a incógnitas de DS′ con t_k = 1 en los pares activos y sin colgante,
# y comprueba que el constructor propio da la misma cuadrícula, la regla de enfrentamiento y las cuentas.
# Una muestra se pasa además por el modelo z3 de DS′ con todas las incógnitas fijas.
# Uso: python3 obs_teoI.py SEG NMAX MMAX NZ3
import sys, signal, time, random
from collections import Counter
sys.path.insert(0, '.')
sys.path.insert(1, '../revision_cuadrados')
from lib_seg import *
import lib as libc
import z3

SEG, NMAX, MMAX, NZ3 = map(int, sys.argv[1:5])
signal.alarm(SEG + 60)
t0 = time.time()
COD = {(0, 0): Z, (0, 1): A, (0, 2): A2, (1, 0): W, (1, 1): WA}
rng = random.Random(5)
cnt = Counter()
fallas = []


def a_ds(n, m, sol, d):
    p = n // 2
    s = [sum(1 for i in range(m) if d[2 * k][i] == WA) for k in range(p)]
    h = [sol['r'][k] - 2 * s[k] for k in range(p)]
    t = [1 if sol['r'][k] >= 1 else 0 for k in range(p)]
    ds = dict(n=n, m=m, s=s, h=h, t=t, g=[0] * p, c=list(sol['c']), v=list(sol['v']),
              gam=[0] * n, es=0, ew=sol['ew'], gl=0)
    E = alturas(ds)
    ds['z'] = [E[j] - 3 * ds['c'][j] - 2 * ds['v'][j] for j in range(n)]
    return ds


def fija_z3(ds):
    n, m = ds['n'], ds['m']
    S, var, cnt_ = modelo_ds(n, m, timeout_ms=60000)
    for key in ('s', 'h', 't', 'g', 'c', 'v', 'z', 'gam'):
        for x, y in zip(var[key], ds[key]):
            S.add(x == y)
    for key in ('es', 'ew', 'gl'):
        S.add(var[key] == ds[key])
    if S.check() != z3.sat:
        return None
    return extrae(n, m, S.model(), var)[1]


casos = []
for n in range(3, NMAX + 1):
    for m in range(4, MMAX + 1):
        p = n // 2
        for V3 in range(1, n * (m // 3) + 1):
            for Hp in range(1, m * p + 1):
                if 3 * V3 + 2 * Hp > n * m:
                    break
                for V in range(0, libc.Phi(m, n, V3) + 1):
                    if 3 * V3 + 2 * Hp + 2 * V > n * m:
                        break
                    casos.append((n, m, Hp, V3, V))
rng.shuffle(casos)
print('vectores (n, m, H\', V3, V):', len(casos))
nz3 = 0
for (n, m, Hp, V3, V) in casos:
    if time.time() - t0 > SEG:
        cnt['cortado_por_tiempo'] = 1
        break
    for fill in ('greedy', 'balanced'):
        try:
            sol = libc.theorem_B(n, m, Hp, V3, V, fill=fill)
        except AssertionError:
            cnt['teorema_B_no_aplica'] += 1
            continue
        dB = libc.grid_B(n, m, sol)
        K = libc.K_of(n, sol['r'], sol['ew'])
        for C in sorted({1, K}):
            if C < 1 or C > K:
                continue
            for orden in (None, list(range(n // 2))[::-1]):
                dt = [col[:] for col in dB]
                assert libc.convert(n, m, dt, sol, C, order=orden) == C
                d = [[COD[x] for x in col] for col in dt]
                ds = a_ds(n, m, sol, d)
                try:
                    assert min(ds['z']) >= 0, 'z negativo'
                    d2 = construye(ds)
                    assert d2 == d, 'cuadrícula distinta'
                    assert enfrentamiento_ok(d), 'enfrentamiento'
                    assert conteos(ds) == (Hp - 2 * C, C, V, V3), 'cuentas'
                    uq = {n - 3} if ds['ew'] else set()
                    fl, usa = verifica(n, m, d, unidades_q=uq)
                    assert not fl, ('reglas', fl[:3])
                    cnt['ok'] += 1
                    if ds['ew']:
                        cnt['con_ew'] += 1
                    if any(ds['t'][k] == 0 for k in range(n // 2)):
                        cnt['con_par_inactivo_t0'] += 1
                    if any(d[j][i] == A2 and d[j + 1][i] in (A, W, WA) for j in range(n - 1) for i in range(m)):
                        cnt['con_salto'] += 1
                    if nz3 < NZ3:
                        val = fija_z3(ds)
                        assert val == d, 'el modelo z3 rechaza o difiere'
                        nz3 += 1
                        cnt['z3_ok'] += 1
                except AssertionError as ex:
                    cnt['falla'] += 1
                    if len(fallas) < 20:
                        fallas.append(((n, m, Hp, V3, V), fill, C, orden, repr(ex)[:200]))
print('RESUMEN', dict(cnt), '%.0fs' % (time.time() - t0))
for x in fallas:
    print('FALLA', x)
