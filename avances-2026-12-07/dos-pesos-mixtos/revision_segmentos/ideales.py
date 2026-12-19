# Ideales 3D completos para patrones concretos.
#  1. El espacio de la §7 con la cuadrícula de unidades en la cara z = 0 de G_Q^0.
#  2. El espacio de la §5 con una solución de DS′ (colgante con relleno y salto) y con el patrón de la nota.
#  3. La estrella de Möbius–Kantor con una solución de DS′ con es y colgantes.
#  4. Espacios al azar con soluciones de DS′ que fuerzan ew, es, colgante en la libre o relleno.
# Reutiliza de revision_cuadrados/ el armado del ideal, el verificador 3D y los ideales unitarios por z3.
import sys, signal, time, random
from collections import Counter
sys.path.insert(0, '.')
sys.path.insert(1, '../revision_cuadrados')
from lib_seg import *
import lib as libc
import gen as genc
import z3

SEG = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
NAZAR = int(sys.argv[2]) if len(sys.argv) > 2 else 6
signal.alarm(SEG)
t0 = time.time()
A_TUPLA = {Z: (0, 0), A: (0, 1), A2: (0, 2), W: (1, 0), WA: (1, 1)}
tot = Counter()


def a_tuplas(d):
    return [[A_TUPLA[x] for x in col] for col in d]


def prueba(nombre, n, m, rectas, d, pesos, unidades_q=(), forzar_q=()):
    """unidades_q: columnas j que usan (j, n-3-j, 0). forzar_q: puntos que G_Q^0 debe contener."""
    f, usa = verifica(n, m, d, unidades_q=unidades_q)
    assert not f, (nombre, f)
    Qp, Tp = list(range(n)), list(range(n, n + m))
    hQ = libc.unit_hvector(Qp, rectas)
    hT = libc.unit_hvector(Tp, rectas)
    filas2a = [i for i in range(m) if d[n - 1][i] == A2]
    cT = len(filas2a)
    must_in = set(forzar_q) | {(j, n - 3 - j, 0) for (j, i) in usa}
    GQ = libc.unit_ideal(n - 3, hQ, must_in=sorted(must_in)) if hQ else set()
    GT = libc.unit_ideal(m - 3, hT, must_out=[(0, m - 3 - 3 * b, 3 * b) for b in range(cT)]) if hT else set()
    assert GQ not in (None, 'unknown') and GT not in (None, 'unknown'), (nombre, 'ideal unitario')
    assert libc.check_unit(GQ, n - 3, hQ) and libc.check_unit(GT, m - 3, hT)
    dt = a_tuplas(d)
    for (w, a) in pesos:
        wts = [w] * n + [a] * m
        M = sum(wts)
        exp = libc.expected_third_diff(wts, rectas)
        S = libc.build_ideal(n, m, w, a, dt, GQ, GT)
        ok, info = libc.verify_ideal(S, M, exp)
        print('  ', nombre, (w, a), 'ok' if ok else 'FALLA', info)
        assert ok, (nombre, (w, a), info)
        tot['ideales'] += 1
        tot['monomios'] += len(S)
    return GQ, GT


# 1. §7
import espacios as E7
print('1. §7 con unidades de G_Q^0 en la cara z = 0')
hQ7 = libc.unit_hvector(list(range(9)), E7.rectas7)
print('   h de Q:', hQ7, ' símplice completo:', hQ7 == [(k + 1) * (k + 2) // 2 for k in range(7)])
prueba('§7', 9, 11, E7.rectas7, E7.d7, [(1, 1), (2, 1), (3, 2), (4, 1), (7, 2)], unidades_q=set(range(7)))

# 2. §5
print('2. §5 con DS′ y con el patrón de la nota')
r = resuelve_ds(4, 10, 0, 3, 0, 9, extra=lambda var: [z3.Or([z3.And(var['gam'][j] == 1, var['z'][j] >= 1) for j in range(4)])])
sol5, val5 = r
d5, f5, u5 = comprueba_sol(sol5, val5, (0, 3, 0, 9))
print(dibuja(d5))
print('   rasgos', dict(rasgos(sol5, d5)))
prueba('§5 DS′', 4, 10, E7.rectas5, d5, [(1, 1), (2, 1), (3, 2), (7, 2)])
prueba('§5 patrón', 4, 10, E7.rectas5, E7.d5, [(1, 1), (7, 2)])

# 3. Estrella de Möbius–Kantor (CUADRADOS_UNO_TRES.md, §4)
print('3. Estrella con DS′')
tt = lambda i: 5 + (i % 8)
gst = []
for hh in range(1, 5):
    b = hh - 1
    gst.append(frozenset({0, hh, tt(b), tt(b + 4)}))
    for i in (b + 2, b + 6):
        gst.append(frozenset({hh, tt(i), tt(i + 1), tt(i + 3)}))
rst = completa(13, gst)
assert tipos_mixtos(5, rst) == Counter({(2, 2): 4, (1, 3): 8})
r = resuelve_ds(5, 8, 0, 4, 0, 8, extra=lambda var: [var['es'] == 1, z3.Sum(var['gam']) >= 1])
solst, valst = r
dst, fst, ust = comprueba_sol(solst, valst, (0, 4, 0, 8))
print(dibuja(dst))
print('   rasgos', dict(rasgos(solst, dst)))
prueba('estrella DS′', 5, 8, rst, dst, [(1, 1), (2, 1), (3, 2), (7, 2)], unidades_q={2}, forzar_q=[(2, 0, 0)])

# 4. Espacios al azar
print('4. Espacios al azar')
rng = random.Random(42)
pedidos = [['ew'], ['es'], ['gl'], ['relleno'], ['ew', 'relleno'], ['es', 'relleno'], ['salto_a'], ['ew_pierde']]
hechos = 0
intentos = 0
while hechos < NAZAR and intentos < 4000 and time.time() - t0 < SEG - 300:
    intentos += 1
    pide = pedidos[hechos % len(pedidos)]
    impar = any(x in ('ew', 'es', 'gl', 'ew_pierde') for x in pide)
    n = rng.choice([3, 5, 7] if impar else [3, 4, 5, 6])
    m = rng.choice([6, 9] if 'gl' in pide else [5, 6, 7, 8])
    big, info = genc.random_space(n, m, rng)
    try:
        rectas = completa(n + m, [L for L in big if len(L) >= 3])
    except ValueError:
        continue
    tm = tipos_mixtos(n, rectas)
    if not set(tm) <= {(2, 2), (1, 3), (2, 1), (1, 2)}:
        continue
    H, C, V, V3 = tm[(2, 1)], tm[(2, 2)], tm[(1, 2)], tm[(1, 3)]
    if C < 1 or V3 < 1:
        continue

    def extra(var, pide=pide, n=n, m=m):
        out = []
        p = n // 2
        for x in pide:
            if x == 'ew':
                out.append(var['ew'] == 1)
            elif x == 'es':
                out.append(var['es'] == 1)
            elif x == 'gl':
                out.append(var['gl'] == 1)
            elif x == 'ew_pierde':
                out.append(z3.And(var['ew'] == 1, 2 * var['s'][p - 1] + var['h'][p - 1] == 1, var['t'][p - 1] == 1))
            elif x == 'relleno':
                out.append(z3.Or([z3.And(var['gam'][j] == 1, var['z'][j] >= 1) for j in range(n)]))
            elif x == 'salto_a':
                val = var['val']
                out.append(z3.Or([z3.And(val[j][i] == A2, val[j + 1][i] == A) for j in range(n - 1) for i in range(m)]))
        return out
    r = resuelve_ds(n, m, H, C, V, V3, timeout_ms=20000, extra=extra)
    if isinstance(r, str):
        continue
    sol, val = r
    d, f, u = comprueba_sol(sol, val, (H, C, V, V3))
    print('  espacio', hechos + 1, (n, m, H, C, V, V3), 'pedido', pide, 'rasgos', dict(rasgos(sol, d)))
    print('   ' + dibuja(d).replace('\n', '\n   '))
    uq = {n - 3} if sol['es'] + sol['ew'] == 1 else set()
    pesos = [(1, 1), (2, 1), (3, 2), (7, 2)]
    prueba('azar%d' % (hechos + 1), n, m, rectas, d, pesos, unidades_q=uq,
           forzar_q=[(n - 3, 0, 0)] if uq else [])
    hechos += 1
print('intentos al azar', intentos, 'espacios probados', hechos)
print('TOTAL', dict(tot), '%.0fs' % (time.time() - t0))
