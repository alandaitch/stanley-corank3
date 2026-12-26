"""Cuarta ronda: Teorema R-sat con bandas (TEOREMA_R_SAT_BANDAS.md). Biblioteca y tarea 2.

Uso: python3 ronda4_bandas.py
Escrito desde BANDAS.md §4 y §5 y desde la nota. No usa segmentos/rsat_bandas.py ni segmentos/residuo_bandas.py.

Para cada uno de los 36 vectores de la §4 de la nota:
- R-sat propio (nucleo.tuplas_rsat, delta libre) en el vector corrido (n, m, H, C - k, V + 2k, V3), k = 0..p-1;
- diagnóstico con k = 0: menor exceso de (S4) entre las tuplas que cumplen las otras condiciones;
- orden exacto con los nueve bloques (nucleo.tuplas_exactas) con k = 0;
- para cada k >= 1 con la hipótesis y cada tupla: arma la cuadrícula (construir) y la controla.
La comparación con la tabla de la nota va al final del registro.
"""
import re
import sys
import time
import nucleo as N

# Los 36 vectores de la §4 de la nota, en su orden.
VECTORES = [
    (5, 11, 0, 10, 0, 5), (7, 11, 0, 14, 0, 7), (7, 11, 0, 16, 0, 3), (7, 11, 1, 15, 0, 5),
    (7, 13, 0, 17, 1, 7), (7, 13, 0, 18, 0, 6), (7, 13, 0, 19, 0, 4), (7, 13, 0, 19, 1, 3),
    (7, 15, 0, 20, 2, 7), (7, 15, 0, 21, 0, 7), (7, 15, 0, 21, 1, 6),
    (9, 11, 0, 18, 0, 9), (9, 11, 0, 21, 0, 3), (9, 11, 1, 19, 0, 7), (9, 11, 2, 20, 0, 5),
    (9, 13, 0, 22, 1, 9), (9, 13, 0, 23, 0, 8), (9, 13, 0, 24, 0, 6), (9, 13, 0, 25, 0, 4),
    (9, 13, 0, 25, 1, 3), (9, 13, 1, 23, 1, 7), (9, 13, 1, 24, 0, 6), (9, 13, 1, 25, 0, 4),
    (9, 13, 2, 24, 1, 5), (9, 13, 2, 25, 0, 4),
    (11, 11, 0, 22, 0, 11), (11, 11, 0, 26, 0, 3), (11, 11, 1, 23, 0, 9), (11, 11, 2, 24, 0, 7),
    (11, 11, 3, 25, 0, 5),
    (9, 11, 0, 22, 0, 1), (9, 13, 0, 26, 0, 1), (9, 13, 0, 26, 0, 2), (9, 13, 0, 26, 1, 1),
    (11, 11, 0, 27, 0, 1), (11, 11, 1, 27, 0, 1),
]

# Tabla de la §4 de la nota: (delta, k, U mínimo, U máximo, bloques, c_F, v_F). Solo para la comparación final.
TABLA_NOTA = {
    (5, 11, 0, 10, 0, 5): (1, 1, 0, 2, 'DT DT', 1, 3),
    (7, 11, 0, 14, 0, 7): (2, 1, 2, 4, 'DT DT DT', 1, 3),
    (7, 11, 0, 16, 0, 3): (0, 1, 2, 4, 'Z0 D6 Z0', 1, 3),
    (7, 11, 1, 15, 0, 5): (1, 1, 2, 4, 'D6 H DT', 1, 3),
    (7, 13, 0, 17, 1, 7): (2, 1, 2, 4, 'DT DT DT', 1, 4),
    (7, 13, 0, 18, 0, 6): (1, 1, 2, 4, 'G0 DT DT', 1, 4),
    (7, 13, 0, 19, 0, 4): (0, 1, 2, 4, 'G0 D6 Z0', 1, 4),
    (7, 13, 0, 19, 1, 3): (0, 1, 2, 4, 'Z0 D6 Z0', 1, 4),
    (7, 15, 0, 20, 2, 7): (2, 1, 2, 4, 'DT DT DT', 1, 5),
    (7, 15, 0, 21, 0, 7): (1, 2, 0, 4, 'DT DT DT', 1, 5),
    (7, 15, 0, 21, 1, 6): (1, 1, 2, 4, 'G0 DT DT', 1, 5),
    (9, 11, 0, 18, 0, 9): (3, 1, 4, 6, 'DT DT DT DT', 1, 3),
    (9, 11, 0, 21, 0, 3): (0, 1, 4, 6, 'Z0 Z0 D6 Z0', 1, 3),
    (9, 11, 1, 19, 0, 7): (2, 1, 4, 6, 'D6 H DT DT', 1, 3),
    (9, 11, 2, 20, 0, 5): (1, 1, 4, 6, 'D6 H D6 H', 1, 3),
    (9, 13, 0, 22, 1, 9): (3, 1, 4, 6, 'DT DT DT DT', 1, 4),
    (9, 13, 0, 23, 0, 8): (2, 1, 4, 6, 'G0 DT DT DT', 1, 4),
    (9, 13, 0, 24, 0, 6): (1, 1, 4, 6, 'G0 D6 Z0 DT', 1, 4),
    (9, 13, 0, 25, 0, 4): (0, 1, 4, 6, 'Z0 G0 D6 Z0', 1, 4),
    (9, 13, 0, 25, 1, 3): (0, 1, 4, 6, 'Z0 Z0 D6 Z0', 1, 4),
    (9, 13, 1, 23, 1, 7): (2, 1, 4, 6, 'D6 H DT DT', 1, 4),
    (9, 13, 1, 24, 0, 6): (1, 1, 4, 6, 'G0 D6 H DT', 1, 4),
    (9, 13, 1, 25, 0, 4): (0, 1, 4, 6, 'G0 D6 Z0 H', 1, 4),
    (9, 13, 2, 24, 1, 5): (1, 1, 4, 6, 'D6 H D6 H', 1, 4),
    (9, 13, 2, 25, 0, 4): (0, 1, 4, 6, 'G0 D6 H H', 1, 4),
    (11, 11, 0, 22, 0, 11): (4, 1, 6, 8, 'DT DT DT DT DT', 1, 3),
    (11, 11, 0, 26, 0, 3): (0, 1, 6, 8, 'Z0 Z0 Z0 D6 Z0', 1, 3),
    (11, 11, 1, 23, 0, 9): (3, 1, 6, 8, 'D6 H DT DT DT', 1, 3),
    (11, 11, 2, 24, 0, 7): (2, 1, 6, 8, 'D6 H D6 H DT', 1, 3),
    (11, 11, 3, 25, 0, 5): (1, 1, 6, 8, 'D6 H D6 H H', 1, 3),
    (9, 11, 0, 22, 0, 1): (-1, 1, 4, 6, 'Z0 Z0 Z0 Z0', 1, 3),
    (9, 13, 0, 26, 0, 1): (-1, 1, 4, 6, 'Z0 Z0 Z0 Z0', 1, 3),
    (9, 13, 0, 26, 0, 2): (-1, 1, 4, 6, 'Z0 Z0 Z0 G0', 1, 4),
    (9, 13, 0, 26, 1, 1): (-1, 1, 4, 6, 'Z0 Z0 Z0 Z0', 1, 4),
    (11, 11, 0, 27, 0, 1): (-1, 1, 6, 8, 'Z0 Z0 Z0 Z0 Z0', 1, 3),
    (11, 11, 1, 27, 0, 1): (-1, 1, 6, 8, 'Z0 Z0 Z0 Z0 H', 1, 3),
}


# ---------------------------------------------------------------- verificador con unidades

def mio(P, n, m, H, C, V, V3, U):
    """Mi verificador (nucleo.verificar_reglas sin la unidad de DS′) con las unidades de DS″.

    Admite la pureza de la celda (j, m - 1) si j está en U, vale w y su vecina derecha vale w.
    Devuelve (errores, lista de columnas cuya unidad se usó).
    """
    err, _, _ = N.verificar_reglas(P, n, m, H, C, V, V3, unidad=False)
    resto, usadas = [], []
    for e in err:
        r = re.match(r'pureza en \((\d+), (\d+)\)$', e)
        if r:
            j, i = int(r.group(1)), int(r.group(2))
            if i == m - 1 and j in U and j + 1 < n and P[j][i] == 3 and P[j + 1][i] == 3:
                usadas.append(j)
                continue
        resto.append(e)
    return resto, usadas


def caja_bandas(P, n, m, H, C, V, V3, cF, U):
    """bandas.verificar_cuadricula como caja negra. Devuelve True o el texto del rechazo."""
    from bandas import verificar_cuadricula
    filas2a = tuple(3 * b for b in range(cF))
    try:
        return verificar_cuadricula([list(c) for c in P], n, m, H, C, V, V3, filas2a, set(U)) is True
    except Exception as e:   # noqa: BLE001
        return 'rechaza: %s' % (e,)


# ---------------------------------------------------------------- bandas y DS″

def poner_banda(P, m, j, fila=None):
    """Banda en el par j: las filas fila y fila + 1 de R_j pasan de (a, 0) a (w + a, w).

    Por defecto fila = m - 2 (BANDAS §4).
    """
    i = m - 2 if fila is None else fila
    R = P[2 * j + 1]
    N.exigir(R[i] == 1 and R[i + 1] == 0, 'banda: R_%d no tiene (a, 0) en las filas %d y %d' % (j, i, i + 1))
    R[i], R[i + 1] = 4, 3


def termina_en_S(sol, k):
    return sol['s'][k] >= 1 and sol['h'][k] == sol['t'][k]


def control_ds2(sol, b, H, C, V, V3):
    """Condiciones propias de DS″ (BANDAS §4) sobre las variables.

    sol: variables de DS′ con la cadena es. b: banda de cada par.
    La forma y la altura de cada columna se controlan aparte con nucleo.control_ds.
    Devuelve (errores, U formal, modo de cada banda).
    """
    n, m = sol['n'], sol['m']
    p, eps = divmod(n, 2)
    es, ew, gl = sol['es'], sol['ew'], sol['gl']
    err, U, modos = [], set(), {}
    if eps == 1 and b[p - 1] != es:
        err.append('la banda del par p - 1 no es la cadena es')
    if eps == 0 and b[p - 1]:
        err.append('banda en el último par con n par')
    if ew and b[p - 1]:
        err.append('ew con banda en el par p - 1')
    for k in range(p):
        if not b[k]:
            continue
        if not termina_en_S(sol, k):
            err.append('par %d: L no termina en S' % k)
        if sol['g'][k] == 1 and sol['s'][k] < 2:
            err.append('par %d: colgante con s < 2' % k)
        U.add(2 * k)
        if k == p - 1:
            modos[k] = 3
        elif termina_en_S(sol, k + 1):
            modos[k] = 1
            U.add(2 * k + 1)
        elif (2 * sol['s'][k + 1] + sol['h'][k + 1] == 0 and sol['z'][2 * k + 2] == 0
              and sol['v'][2 * k + 2] + sol['ct'][2 * k + 2] >= 1):
            modos[k] = 2
        else:
            err.append('par %d: la columna %d no da ningún modo' % (k, 2 * k + 2))
    if ew:
        U.add(n - 3)
    nb = sum(b)
    if sum(sol['s']) + nb != C:
        err.append('conteo C de DS″')
    if sum(sol['h']) + ew != H:
        err.append('conteo H')
    if sum(sol['ct']) + sum(sol['ga']) != V3:
        err.append('conteo V3')
    if sum(sol['v']) != V + sum(sol['g']) + gl + 2 * nb - (1 if eps == 1 and b[p - 1] else 0):
        err.append('conteo V de DS″')
    return err, sorted(U), modos


def cF_vF(n, m, V, V3, k, tupla):
    """c_F y v_F de la columna libre, con (B2) y (B3) de la nota."""
    G, kT, k6, k5, k4, k2, k0 = tupla
    return V3 - G - 2 * kT - 2 * k6 - k5, V + 2 * k + 1 + G - k5 - 2 * k4 - k2


def construir(n, m, H, C, V, V3, k, tupla, caja=True):
    """Teorema R-sat con k bandas, desde una tupla de R-sat del vector corrido.

    Devuelve un dict con la cuadrícula y el resultado de cada control.
    'ok' vale True si pasan todos los controles propios.
    """
    p = n // 2
    Cc, Vc = C - k, V + 2 * k
    P, sol, sec, caso = N.armar(n, m, H, Cc, Vc, V3, tupla)
    pares = list(range(p - 1 - k, p - 1))
    for j in pares:
        poner_banda(P, m, j)
    b = [1 if (p - 1 - k <= j) else 0 for j in range(p)]
    U = list(range(n - 3 - 2 * k, n - 2))
    r = dict(P=P, sol=sol, sec=sec, caso=caso, U=U, b=b, pares=pares)
    e1 = N.control_ds(sol, H, Cc, Vc, V3)
    e2, U2, modos = control_ds2(sol, b, H, C, V, V3)
    r['ds'] = e1 + e2
    r['U_formal'] = U2
    r['modos'] = modos
    modos_esperados = {j: 1 for j in pares}
    modos_esperados[p - 1] = 3
    P2 = N.armar_ds(sol)
    for j in pares:
        poner_banda(P2, m, j)
    r['igual'] = (P2 == P)
    r['sobre_banda'] = all(P[2 * j + 1][m - 3] == 0 for j in pares + [p - 1])
    err, usadas = mio(P, n, m, H, C, V, V3, set(U))
    r['err'] = err
    r['usadas'] = usadas
    cF, vF = cF_vF(n, m, V, V3, k, tupla)
    r['cF'], r['vF'] = cF, vF
    r['caja'] = caja_bandas(P, n, m, H, C, V, V3, cF, U) if caja else None
    r['ok'] = (not r['ds'] and r['U_formal'] == U and modos == modos_esperados and r['igual']
               and not err and sorted(usadas) == U)
    return r


def tuplas_k(n, m, H, C, V, V3, k):
    """Tuplas de R-sat del vector corrido con k bandas.

    Atajo: (S1) con G >= 0 pide 0 <= delta + k <= p - H. Fuera de eso no hay tuplas.
    """
    p, mu = n // 2, m // 2
    d2 = p * mu + 1 - (C - k)
    if d2 < 0 or d2 + H > p:
        return []
    return N.tuplas_rsat(n, m, H, C - k, V + 2 * k, V3, dmax=None)


def exceso_S4(n, m, H, C, V, V3):
    """Menor exceso de (S4), en celdas, entre las tuplas que cumplen (S1)-(S3), (S5) y (S6).

    None si ninguna tupla las cumple. Texto si delta < 0.
    """
    p, mu = n // 2, m // 2
    delta = p * mu + 1 - C
    if delta < 0:
        return 'delta < 0'
    mejor = None
    for G in range(p + 1):
        for (kT, k6, k5, k4, k2, k0) in N.composiciones(delta, 6):
            Z = p - delta - G - H
            cF = V3 - G - 2 * kT - 2 * k6 - k5
            vF = V + 1 + G - k5 - 2 * k4 - k2
            if Z < 0 or cF < 0 or vF < 0:
                continue
            phi = 1 if cF + vF >= 1 else 0
            if G > H + k6 + k5 + k4 + k2 + phi or (kT >= 1 and phi == 0):
                continue
            if k6 > p - delta - (1 if G >= 1 else 0):
                continue
            exc = 3 * cF + 2 * vF - (m - 2)
            if mejor is None or exc < mejor:
                mejor = exc
    return mejor


# ---------------------------------------------------------------- tarea 2

def resumen_falla(r):
    partes = []
    if r['ds']:
        partes.append('DS″: %s' % r['ds'][:3])
    if r['U_formal'] != r['U']:
        partes.append('U formal %s' % r['U_formal'])
    if not r['igual']:
        partes.append('la cuadrícula no coincide con sus variables')
    if r['err']:
        partes.append('verificador: %s' % r['err'][:3])
    if sorted(r['usadas']) != r['U']:
        partes.append('unidades usadas %s' % sorted(r['usadas']))
    return '; '.join(partes) or 'modos %s' % r['modos']


def main():
    t0 = time.time()
    mios = {}
    tot = dict(cuadriculas=0, fallas=0, caja_rechaza=0, sobre_banda_no_nula=0)
    for v in VECTORES:
        n, m, H, C, V, V3 = v
        p, mu = n // 2, m // 2
        delta = p * mu + 1 - C
        hol = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
        por_k = {k: tuplas_k(*v, k) for k in range(p)}
        kmin = min((k for k in range(1, p) if por_k[k]), default=None)
        exactas0 = N.tuplas_exactas(n, m, H, C, V, V3, dmax=None)
        print('vector %s delta %d holgura %d' % (v, delta, hol), flush=True)
        print('   k = 0: tuplas R-sat %d, orden exacto %d, menor exceso de (S4) %s' % (
            len(por_k[0]), len(exactas0), exceso_S4(*v)), flush=True)
        if kmin is not None and kmin >= 2:
            for k in range(1, kmin):
                w = (n, m, H, C - k, V + 2 * k, V3)
                print('   k = %d: tuplas R-sat %d, orden exacto %d, menor exceso de (S4) %s' % (
                    k, len(por_k[k]), len(N.tuplas_exactas(*w, dmax=None)), exceso_S4(*w)), flush=True)
        print('   tuplas por k: %s; menor k >= 1: %s' % (
            ' '.join('%d:%d' % (k, len(por_k[k])) for k in range(p)), kmin), flush=True)
        filas = []
        for k in range(1, p):
            for tupla in por_k[k]:
                try:
                    r = construir(*v, k, tupla)
                except N.Falla as e:
                    tot['fallas'] += 1
                    print('   FALLA armado k %d %s: %s' % (k, tupla, e), flush=True)
                    continue
                tot['cuadriculas'] += 1
                if not r['ok']:
                    tot['fallas'] += 1
                    print('   FALLA k %d %s: %s' % (k, tupla, resumen_falla(r)), flush=True)
                if r['caja'] is not True:
                    tot['caja_rechaza'] += 1
                    print('   caja negra k %d %s: %s' % (k, tupla, r['caja']), flush=True)
                if not r['sobre_banda']:
                    tot['sobre_banda_no_nula'] += 1
                if k == kmin:
                    filas.append((tupla, r))
        for tupla, r in filas:
            print('   k %d tupla %s caso %s bloques %s c_F %d v_F %d U %s modos %s: %s' % (
                kmin, tupla, r['caso'], ' '.join(r['sec']), r['cF'], r['vF'],
                '{%d..%d}' % (r['U'][0], r['U'][-1]), ''.join(str(r['modos'][j]) for j in sorted(r['modos'])),
                'pasa' if r['ok'] else 'FALLA'), flush=True)
        if v in ((7, 15, 0, 21, 0, 7), (9, 11, 0, 22, 0, 1)) and filas:
            print('   cuadrícula de la primera tupla (columnas 0 a n - 1, filas de arriba abajo):')
            for linea in N.mostrar(filas[0][1]['P']).splitlines():
                print('      ' + linea)
        mios[v] = (delta, kmin, filas)
    print('total: %s (%.1f s)' % (tot, time.time() - t0), flush=True)

    # ------------------------------------------------ comparación con la tabla de la nota
    print('\ncomparación con la tabla de la §4 de la nota', flush=True)
    dif = 0
    todas_1 = True
    for v in VECTORES:
        n, m = v[0], v[1]
        mu = m // 2
        delta, kmin, filas = mios[v]
        d0, k0, u0, u1, bl, c0, v0 = TABLA_NOTA[v]
        secs = {' '.join(r['sec']) for _, r in filas}
        cfs = sorted({(r['cF'], r['vF']) for _, r in filas})
        U = filas[0][1]['U'] if filas else []
        notas = []
        if d0 != delta:
            notas.append('delta %d / %d' % (delta, d0))
        if k0 != kmin:
            notas.append('k %s / %d' % (kmin, k0))
        if not U or (U[0], U[-1]) != (u0, u1):
            notas.append('U')
        if bl not in secs:
            notas.append('bloques de la nota fuera de mis tuplas')
        if cfs != [(c0, v0)]:
            notas.append('(c_F, v_F) %s / %s' % (cfs, (c0, v0)))
        if any((c, w) != (1, mu - 2) for c, w in cfs):
            todas_1 = False
        dif += bool(notas)
        print('   %s: k %s, U {%s..%s}, %d tuplas, bloques de la nota %s, (c_F, v_F) %s: %s' % (
            v, kmin, U[0] if U else '-', U[-1] if U else '-', len(filas),
            'entre las mías' if bl in secs else 'NO', cfs, '; '.join(notas) or 'coincide'), flush=True)
    print('vectores con diferencias: %d; toda tupla del menor k tiene c_F = 1 y v_F = mu - 2: %s' % (
        dif, todas_1), flush=True)


if __name__ == '__main__':
    main()
