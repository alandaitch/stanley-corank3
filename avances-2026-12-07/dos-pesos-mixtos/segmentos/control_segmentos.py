"""Ideales 3D completos para DS' sobre espacios lineales concretos.
Prioriza soluciones con colgante con relleno o con salto de ternas."""
import random
import signal
import sys
from collections import Counter

from ds_prima import resolver2, construir2
from ds_alineada import verificar, RAIZ  # noqa
sys.path.insert(0, RAIZ)
from control_cuadrados_uno_tres import (contar, disposicion_B, conversiones_disponibles, controlar,  # noqa
                                        espacio_aleatorio, espacio_estructurado, matriz_patron, exigir,
                                        completar_rectas, estrella_mk)

PESOS = [(1, 1), (2, 1), (3, 2), (7, 2)]


def espacio_4_10():
    """(n, m, H, C, V, V3) = (4, 10, 0, 3, 0, 9): realizable, sin solución en DS."""
    Q = [f'q{i}' for i in range(4)]
    T = [f't{i}' for i in range(10)]
    a, b, c, d, e, f, g, h, i, j = T
    q0, q1, q2, q3 = Q
    grandes = [[q1, q2, a, b], [q1, q3, c, d], [q2, q3, e, f],
               [q1, e, g, h], [q1, f, i, j], [q2, c, g, i], [q2, d, h, j],
               [q3, a, g, j], [q3, b, h, i], [q0, g, f, b], [q0, h, c, a], [q0, i, e, d]]
    return Q, T, completar_rectas(Q + T, grandes)


def probar(Q, T, L, forzados, usos, etiqueta):
    n, m = len(Q), len(T)
    H, C, V, V3, ls_Q, ls_T = contar(Q, T, L)
    sol = None
    for fz in forzados:
        sol = resolver2(n, m, H, C, V, V3, tope=60, forzar=fz)
        if isinstance(sol, dict):
            break
    exigir(isinstance(sol, dict), 'ds2_sin_solucion', n, m, H, C, V, V3, sol)
    P = construir2(sol)
    verificar(P, n, m, H, C, V, V3, sol)
    uq = bool(sol['es'] or sol['ew'])
    mon = 0
    for w, a in PESOS:
        d = matriz_patron(P, w, a)
        mon += controlar(Q, T, L, d, w, a, sol['c'][n - 1], uq, H, C, V, V3)
    rel = sum(1 for j in range(n) if sol['ga'][j] and (sol['v'][j] or sol['z'][j]))
    sal = sum(1 for j in range(n - 1) if sol['ct'][j] > sol['ct'][j + 1])
    usos['es'] += sol['es']; usos['ew'] += sol['ew']; usos['colg'] += sum(sol['g']) + sol['gl']
    usos['relleno'] += rel; usos['salto'] += sal
    print(f"OK {etiqueta} n={n} m={m} H={H} C={C} V={V} V3={V3} es={sol['es']} ew={sol['ew']} "
          f"g={sum(sol['g']) + sol['gl']} relleno={rel} salto={sal}", flush=True)
    return mon, (rel > 0 or sal > 0)


if __name__ == '__main__':
    signal.alarm(int(sys.argv[1]))
    objetivo = int(sys.argv[2])
    usos = Counter()
    tot_id = tot_mon = 0
    especiales = 0
    for et, (Q, T, L) in [('4x10', espacio_4_10()), ('MK', estrella_mk()), ('MKcol', estrella_mk(True))]:
        mon, esp = probar(Q, T, L, ['relleno', 'salto', None], usos, et)
        tot_mon += mon; tot_id += len(PESOS); especiales += esp
    vistos = set()
    semilla = 0
    while len(vistos) < objetivo and semilla < 400000:
        semilla += 1
        rng = random.Random(2 * 10 ** 6 + semilla)
        if semilla % 2:
            n = rng.randint(3, 7)
            m = rng.randint(4, 9)
            pt = [rng.randint(3, 9), rng.randint(1, 4), rng.randint(0, 2), rng.randint(0, 2),
                  rng.randint(0, 2), rng.randint(0, 2)]
            Q, T, L = espacio_aleatorio(n, m, semilla, 6 * n * m, pt)
        else:
            n = rng.randint(3, 8)
            m = rng.choice([6, 7, 7, 8, 8, 9, 9, 10])
            Q, T, L = espacio_estructurado(n, m, semilla)
        H, C, V, V3, ls_Q, ls_T = contar(Q, T, L)
        if C == 0 or V3 == 0:
            continue
        clave = (n, m, H, C, V, V3, tuple(sorted(ls_Q)), tuple(sorted(ls_T)))
        if clave in vistos:
            continue
        vistos.add(clave)
        mon, esp = probar(Q, T, L, ['relleno', 'salto', None], usos, 'azar')
        tot_mon += mon; tot_id += len(PESOS); especiales += esp
    print('--- RESUMEN ---')
    print('espacios', len(vistos) + 3, 'con relleno o salto', especiales, 'ideales', tot_id,
          'monomios', tot_mon, dict(usos))
