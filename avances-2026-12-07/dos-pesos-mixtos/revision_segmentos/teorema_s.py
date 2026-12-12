# Teorema S: validez local de DS′ para todo w >= a.
# A. Búsqueda z3 de una solución de DS′ cuya cuadrícula viole alguna regla.
# B. Controles negativos: quitar una condición de DS′ debe abrir violaciones.
# C. Soluciones al azar con rasgos forzados: constructor, cruce con z3 y verificador.
import sys, signal, time, random, json
from collections import Counter
sys.path.insert(0, '.')
from lib_seg import *
import z3

SEG = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 10
MMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 13
NAZAR = int(sys.argv[4]) if len(sys.argv) > 4 else 3000
signal.alarm(SEG)
t0 = time.time()

# ---------------- A ----------------
resA = Counter()
for n in range(2, NMAX + 1):
    for m in range(2, MMAX + 1):
        S, var, cnt = modelo_ds(n, m, timeout_ms=300000)
        S.add(z3.Or(reglas_z3(n, m, var)))
        r = S.check()
        resA[str(r)] += 1
        if r == z3.sat:
            sol, val = extrae(n, m, S.model(), var)
            print('A VIOLACION', n, m, sol)
            print(dibuja(val))
        elif r != z3.unsat:
            print('A SIN DECIDIR', n, m, r)
print('A tableros', dict(resA), 'n<=%d m<=%d' % (NMAX, MMAX), '%.0fs' % (time.time() - t0))
sys.stdout.flush()

# A2: la zona libre y el frente coinciden en las filas compartidas (t = 1, colgante, es).
resA2 = Counter()
for n in range(2, NMAX + 1):
    for m in range(2, MMAX + 1):
        S, var, cnt = modelo_ds(n, m, timeout_ms=300000)
        S.add(z3.Or(var['solapes']))
        r = S.check()
        resA2[str(r)] += 1
        if r == z3.sat:
            print('A2 CHOQUE', n, m, extrae(n, m, S.model(), var)[0])
print('A2 tableros', dict(resA2), '%.0fs' % (time.time() - t0))
# control negativo de A2: sin g -> t = 0 la terna colgante choca con el frente.
for (n, m) in [(2, 6), (3, 7), (4, 8)]:
    S, var, cnt = modelo_ds(n, m, timeout_ms=60000, omite=('g_t0',))
    S.add(z3.Or(var['solapes']))
    r = S.check()
    if r == z3.sat:
        sol, val = extrae(n, m, S.model(), var)
        try:
            construye(sol)
            print('A2 control: el constructor no detecta el choque', sol)
        except (AssertionError, ValueError) as e:
            print('A2 control g_t0', n, m, 'choque', sol['t'], sol['g'], repr(e)[:80])
        break
sys.stdout.flush()

# ---------------- B ----------------
controles = ['enfrentamiento', 'g_t0', 'es_g_s2', 'ultima', 'ew_pierde', 'es_termina_S', 'ew_termina_H', 'sin_unidad']
for ctl in controles:
    hallado = None
    for (n, m) in [(2, 5), (3, 6), (3, 7), (4, 6), (5, 6), (5, 8), (5, 9), (6, 8), (7, 9)]:
        if ctl == 'sin_unidad':
            S, var, cnt = modelo_ds(n, m, timeout_ms=120000)
            S.add(z3.Or(reglas_z3(n, m, var, sin_unidad=True)))
        else:
            S, var, cnt = modelo_ds(n, m, timeout_ms=120000, omite=(ctl,))
            S.add(z3.Or(reglas_z3(n, m, var)))
        if S.check() == z3.sat:
            sol, val = extrae(n, m, S.model(), var)
            uq = set() if ctl == 'sin_unidad' else ({n - 3} if sol['es'] + sol['ew'] == 1 else set())
            fallas, _ = verifica(n, m, val, unidades_q=uq)
            assert fallas, ('el verificador propio no ve la falla', ctl)
            hallado = (n, m, fallas[:3])
            print('B', ctl, 'contraejemplo', n, m, 'fallas', fallas[:3])
            print(dibuja(val))
            break
    if hallado is None:
        print('B', ctl, 'sin contraejemplo en los tableros probados')
sys.stdout.flush()

# ---------------- C ----------------
rng = random.Random(20261208)


def rasgo_z3(nombre, var, n, m):
    p = n // 2
    val = var['val']
    if nombre == 'relleno':
        return z3.Or([z3.And(var['gam'][j] == 1, var['z'][j] >= 1) for j in range(n)])
    if nombre == 'colgante_vert':
        return z3.Or([z3.And(var['gam'][j] == 1, var['v'][j] >= 1) for j in range(n)])
    if nombre == 'dos_colgantes':
        return z3.Sum(var['gam']) >= 2
    if nombre == 'es':
        return var['es'] == 1
    if nombre == 'es_colgante':
        return z3.And(var['es'] == 1, var['g'][p - 1] == 1)
    if nombre == 'gl':
        return var['gl'] == 1
    if nombre == 'ew':
        return var['ew'] == 1
    if nombre == 'ew_pierde':
        k = p - 1
        return z3.And(var['ew'] == 1, 2 * var['s'][k] + var['h'][k] == 1, var['t'][k] == 1)
    if nombre == 'salto_a':
        return z3.Or([z3.And(val[j][i] == A2, val[j + 1][i] == A) for j in range(n - 1) for i in range(m)])
    if nombre == 'salto_alta':
        return z3.Or([z3.And(val[j][i] == A2, z3.Or(val[j + 1][i] == W, val[j + 1][i] == WA))
                      for j in range(n - 1) for i in range(m)])
    if nombre == 'colgante_ultima':
        return var['gam'][n - 1] == 1
    if nombre == 't1_S':
        return z3.Or([z3.And(var['t'][k] == 1, var['s'][k] >= 1) for k in range(p)])
    raise KeyError(nombre)


IMPARES_SOLO = {'es', 'es_colgante', 'gl', 'ew', 'ew_pierde'}
RASGOS = ['relleno', 'colgante_vert', 'dos_colgantes', 'es', 'es_colgante', 'gl', 'ew', 'ew_pierde',
          'salto_a', 'salto_alta', 'colgante_ultima', 't1_S']
tot = Counter()
pedidos = Counter()
logrados = Counter()
ej = 0
while ej < NAZAR and time.time() - t0 < SEG - 60:
    n = rng.randint(2, 9)
    m = rng.randint(3, 12)
    posibles = [r for r in RASGOS if not (r in IMPARES_SOLO and n % 2 == 0) and not (r == 'colgante_ultima' and n % 2 == 1)]
    if n % 2 == 1 and 'colgante_ultima' in posibles:
        posibles.remove('colgante_ultima')
    pide = rng.sample(posibles, rng.randint(1, min(3, len(posibles))))
    if 'gl' in pide:
        m = 3 * rng.randint(2, 4)
    S, var, cnt = modelo_ds(n, m, seed=rng.randint(0, 10**6), timeout_ms=20000)
    for r in pide:
        S.add(rasgo_z3(r, var, n, m))
    # diversidad: fija al azar algunos números
    for k in range(n // 2):
        if rng.random() < 0.4:
            S.add(var['s'][k] == rng.randint(0, m // 2))
        if rng.random() < 0.3:
            S.add(var['h'][k] == rng.randint(0, 3))
    for j in range(n):
        if rng.random() < 0.3:
            S.add(var['c'][j] == rng.randint(0, m // 3))
    for r in pide:
        pedidos[r] += 1
    res = S.check()
    tot['corridas'] += 1
    if res != z3.sat:
        tot[str(res)] += 1
        S, var, cnt = modelo_ds(n, m, seed=rng.randint(0, 10**6), timeout_ms=20000)
        for r in pide:
            S.add(rasgo_z3(r, var, n, m))
        res = S.check()
        if res != z3.sat:
            tot['sin_rasgos_' + str(res)] += 1
            continue
    sol, val = extrae(n, m, S.model(), var)
    d, fallas, usa = comprueba_sol(sol, val)
    if fallas:
        print('C FALLA', sol, fallas)
        print(dibuja(d))
        tot['fallas'] += 1
    tot['soluciones'] += 1
    if usa:
        tot['usan_unidad'] += 1
    for r in pide:
        logrados[r] += 1
    for k_, v_ in rasgos(sol, d).items():
        if v_:
            tot['con_' + k_] += 1
    ej += 1
print('C', dict(tot))
print('C pedidos', dict(pedidos))
print('C logrados', dict(logrados))
print('FIN %.0fs' % (time.time() - t0))
