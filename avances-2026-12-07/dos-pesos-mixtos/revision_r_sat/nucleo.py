"""Revisión independiente del Teorema R-sat (TEOREMA_R_SAT.md).

Escrito desde el texto de la nota, de SEGMENTOS.md §1 a §3 y de la regla de enfrentamiento de ds_prima.
No usa segmentos/saturados.py ni segmentos/ds_dp.py.

Codificación de rebajas: 0 = 0, 1 = a, 2 = 2a, 3 = w, 4 = w + a.
Filas de arriba (0) abajo (m - 1). Columnas 0 a n - 1. P[j][i] es la celda (j, i).

Contenido:
- bloques de la tabla de la §2 y control de sus columnas;
- hipótesis R-sat (S1) a (S6) y orden de la §4 (casos A y B);
- armado de la cuadrícula y variables de DS′;
- control formal de DS′ desde las variables (restricciones de ds_prima.resolver2);
- armado genérico de una cuadrícula de DS′ desde sus variables (para soluciones de z3);
- verificador propio de las reglas de SEGMENTOS §1 y §3 y de la regla de enfrentamiento.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
SEG = os.path.join(os.path.dirname(AQUI), 'segmentos')
if SEG not in sys.path:
    sys.path.insert(0, SEG)

FORMA = {0: (0, 0), 1: (0, 1), 2: (0, 2), 3: (1, 0), 4: (1, 1)}  # (alfa, beta): alfa*w + beta*a
NOMBRES = ('Z0', 'G0', 'H', 'DT', 'D6', 'D5', 'D4', 'D2', 'D0')
LLENOS = ('Z0', 'G0', 'H')


class Falla(Exception):
    pass


def exigir(cond, *msg):
    if not cond:
        raise Falla(' '.join(str(x) for x in msg))


# ---------------------------------------------------------------- bloques

def zona(ct, v, z, ga):
    """Contenido de una zona libre de arriba abajo: ternas, verticales, ceros y colgante."""
    return [2, 1, 0] * ct + [1, 0] * v + [0] * z + ([2, 1, 0] if ga else [])


def bloque(nombre, mu):
    """Devuelve (vars, L, R) de un bloque. vars = (s, h, t, g, contL, contR); cont = (ct, v, z, ga).

    Las columnas se escriben a mano desde la tabla de la §2, sin la cadena.
    """
    sg = lambda k: [4, 3] * k   # segmento S^k en L
    fr = lambda k: [1, 0] * k   # frente de S^k en R
    if nombre == 'Z0':
        return (mu, 0, 0, 0, (0, 0, 1, 0), (0, 0, 1, 0)), [0] + sg(mu), [0] + fr(mu)
    if nombre == 'G0':
        # zona de R de altura 3: el colgante; su a y su 0 son el frente de la S superior
        return (mu, 0, 0, 1, (0, 0, 1, 0), (0, 0, 0, 1)), [0] + sg(mu), [2] + fr(mu)
    if nombre == 'H':
        # segmento H S^mu; la zona de R es el cero de la fila 0
        return (mu, 1, 1, 0, (0, 0, 0, 0), (0, 0, 1, 0)), [3] + sg(mu), [0] + fr(mu)
    T, VZ, Z3 = [2, 1, 0], [1, 0, 0], [0, 0, 0]
    if nombre == 'DT':
        return (mu - 1, 0, 0, 0, (1, 0, 0, 0), (1, 0, 0, 0)), T + sg(mu - 1), T + fr(mu - 1)
    if nombre == 'D6':
        # zona de R de altura 5: V en filas 0 y 1, 2a del colgante en la fila 2, frente en 3 y 4
        return (mu - 1, 0, 0, 1, (1, 0, 0, 0), (0, 1, 0, 1)), T + sg(mu - 1), [1, 0, 2] + fr(mu - 1)
    if nombre == 'D5':
        return (mu - 1, 0, 0, 0, (1, 0, 0, 0), (0, 1, 1, 0)), T + sg(mu - 1), VZ + fr(mu - 1)
    if nombre == 'D4':
        return (mu - 1, 0, 0, 0, (0, 1, 1, 0), (0, 1, 1, 0)), VZ + sg(mu - 1), VZ + fr(mu - 1)
    if nombre == 'D2':
        return (mu - 1, 0, 0, 0, (0, 1, 1, 0), (0, 0, 3, 0)), VZ + sg(mu - 1), Z3 + fr(mu - 1)
    if nombre == 'D0':
        return (mu - 1, 0, 0, 0, (0, 0, 3, 0), (0, 0, 3, 0)), Z3 + sg(mu - 1), Z3 + fr(mu - 1)
    raise ValueError(nombre)


def tabla_nota(nombre, m):
    """Columnas 'ternas', 'verticales', 'filas no nulas de L', 'filas con 2a en R' de la tabla de la §2."""
    resto = set(range(3, m))
    t = {
        'Z0': (0, 0, set(range(1, m)), set()),
        'G0': (1, 0, set(range(1, m)), {0}),
        'H': (0, 0, set(range(m)), set()),
        'DT': (2, 0, {0, 1} | resto, {0}),
        'D6': (2, 1, {0, 1} | resto, {2}),
        'D5': (1, 1, {0, 1} | resto, set()),
        'D4': (0, 2, {0} | resto, set()),
        'D2': (0, 1, {0} | resto, set()),
        'D0': (0, 0, resto, set()),
    }
    return t[nombre]


def no_nulas(col):
    return {i for i, x in enumerate(col) if x != 0}


def filas_2a(col):
    return {i for i, x in enumerate(col) if x == 2}


# ---------------------------------------------------------------- hipótesis R-sat

def composiciones(total, partes):
    if partes == 1:
        yield (total,)
        return
    for x in range(total + 1):
        for r in composiciones(total - x, partes - 1):
            yield (x,) + r


def fuera_de_rango(delta, dmax):
    """dmax = 2: familia saturada de la primera ronda. dmax = None: todo delta >= 0 (segunda ronda)."""
    return delta < 0 or (dmax is not None and delta > dmax)


def tuplas_rsat(n, m, H, C, V, V3, dmax=2):
    """Toda tupla (G, kT, k6, k5, k4, k2, k0) que cumple (S1) a (S6).
    Lista vacía si delta queda fuera de [0, dmax]. Con dmax = None, (S1) acota delta <= p."""
    if n % 2 == 0 or m % 2 == 0 or n < 5 or m < 5:
        return []
    p, mu = n // 2, m // 2
    delta = p * mu + 1 - C
    if fuera_de_rango(delta, dmax) or H < 0:
        return []
    res = []
    for G in range(0, p + 1):
        for (kT, k6, k5, k4, k2, k0) in composiciones(delta, 6):
            Z = p - delta - G - H
            if Z < 0:
                continue                                    # (S1)
            cF = V3 - G - 2 * kT - 2 * k6 - k5
            if cF < 0:
                continue                                    # (S2)
            vF = V + 1 + G - k5 - 2 * k4 - k2
            if vF < 0:
                continue                                    # (S3)
            if 3 * cF + 2 * vF > m - 2:
                continue                                    # (S4)
            phi = 1 if cF + vF >= 1 else 0
            if G > H + k6 + k5 + k4 + k2 + phi:
                continue                                    # (S5)
            if kT >= 1 and phi == 0:
                continue                                    # (S5), segunda parte
            if k6 > p - delta - (1 if G >= 1 else 0):
                continue                                    # (S6)
            res.append((G, kT, k6, k5, k4, k2, k0))
    return res


def demanda_X(m, V, V3):
    mu = m // 2
    return 3 * V3 + 2 * V + 3 - 2 * mu


def criterio_rsat0(n, m, H, V, V3):
    """Criterio de la Proposición R-sat0 (C = p mu + 1)."""
    p = n // 2
    X = demanda_X(m, V, V3)
    return H <= p and max(0, X) <= min(V3, H + 1, p - H)


# ---------------------------------------------------------------- orden de la §4

def orden(p, delta, H, tupla):
    """Secuencia de bloques de izquierda a derecha, según la §4. Lanza Falla si el texto no alcanza."""
    G, kT, k6, k5, k4, k2, k0 = tupla
    Z = p - delta - G - H
    exigir(Z >= 0, 'Z < 0')
    casoA = (k6 == 0) or (G >= k6 + 1)
    if casoA:
        acept = ['D6'] * k6 + ['H'] * H + ['D5'] * k5 + ['D4'] * k4 + ['D2'] * k2
        M, g = [], G
        for b in acept:
            if g > 0:
                M.append('G0')
                g -= 1
            M.append(b)
        if g > 0:                    # sobra un G0: va al final de M
            M.append('G0')
            g -= 1
        exigir(g == 0, 'sobran G0 en el caso A', G, acept)
        z_resto = Z
    else:                            # caso B: G <= k6, con k6 >= 1 (incluye G = 0)
        M, zr, hr = [], Z, H
        for i in range(k6):
            if i < G:
                M.append('G0')
            M.append('D6')
            if i >= G - 1:           # este D6 no tiene un G0 detrás
                if zr > 0:
                    M.append('Z0')
                    zr -= 1
                elif hr > 0:
                    M.append('H')
                    hr -= 1
                else:
                    raise Falla('caso B: faltan pares llenos detrás de D6')
        M += ['H'] * hr + ['D5'] * k5 + ['D4'] * k4 + ['D2'] * k2
        z_resto = zr
    sec = ['D0'] * k0 + ['Z0'] * z_resto + M + ['DT'] * kT
    exigir(len(sec) == p, 'número de pares', len(sec), p)
    return sec, ('A' if casoA else 'B')


def columna_libre(m, cF, vF):
    """Columna libre con la cadena: ternas, verticales, ceros y (a, 0) en las filas m - 2 y m - 1."""
    zF = m - 2 - 3 * cF - 2 * vF
    exigir(zF >= 0, 'columna libre desborda')
    return zona(cF, vF, zF, 0) + [1, 0], (cF, vF, zF, 0)


def armar(n, m, H, C, V, V3, tupla):
    """Arma la cuadrícula de la §4. Devuelve (P, sol, secuencia, caso)."""
    p, mu = n // 2, m // 2
    delta = p * mu + 1 - C
    G, kT, k6, k5, k4, k2, k0 = tupla
    sec, caso = orden(p, delta, H, tupla)
    cF = V3 - G - 2 * kT - 2 * k6 - k5
    vF = V + 1 + G - k5 - 2 * k4 - k2
    P = []
    sol = dict(n=n, m=m, s=[], h=[], t=[], g=[], ct=[], ga=[], v=[], z=[], es=1, ew=0, gl=0)
    for b in sec:
        (s, h, t, g, cL, cR), L, R = bloque(b, mu)
        exigir(len(L) == m and len(R) == m, 'altura del bloque', b)
        P += [list(L), list(R)]
        for key, x in zip(('s', 'h', 't', 'g'), (s, h, t, g)):
            sol[key].append(x)
        for cont in (cL, cR):
            for key, x in zip(('ct', 'v', 'z', 'ga'), cont):
                sol[key].append(x)
    F, cont = columna_libre(m, cF, vF)
    P.append(F)
    for key, x in zip(('ct', 'v', 'z', 'ga'), cont):
        sol[key].append(x)
    # cadena es: filas m - 2 y m - 1 de la última R pasan de (a, 0) a (w + a, w)
    R = P[n - 2]
    exigir(R[m - 2] == 1 and R[m - 1] == 0, 'cadena: el frente de la última S no es (a, 0)')
    R[m - 2], R[m - 1] = 4, 3
    sol['c'] = [a + b for a, b in zip(sol['ct'], sol['ga'])]
    return P, sol, sec, caso


# ---------------------------------------------------------------- DS′ desde las variables

def armar_ds(sol):
    """Cuadrícula de DS′ desde sus variables (SEGMENTOS §2). Implementación propia."""
    n, m = sol['n'], sol['m']
    p, eps = divmod(n, 2)
    es, ew, gl = sol['es'], sol['ew'], sol['gl']
    P = [[0] * m for _ in range(n)]

    def llenar(col, E, ct, v, z, ga):
        cont = zona(ct, v, z, ga)
        exigir(len(cont) == E, 'altura de zona', len(cont), E)
        if ga:   # el a y el 0 del colgante deben coincidir con lo que ya hay (frente o cadena)
            exigir(E >= 3 and col[E - 2] == 1 and col[E - 1] == 0, 'colgante sin frente')
        for i, x in enumerate(cont):
            col[i] = x

    for k in range(p):
        L, R = 2 * k, 2 * k + 1
        s, h, t, g = sol['s'][k], sol['h'][k], sol['t'][k], sol['g'][k]
        seg = 2 * s + h
        top = m - seg
        i = top
        for e in ['H'] * t + ['S'] * s + ['H'] * (h - t):
            if e == 'H':
                P[L][i], P[R][i] = 3, 0
                i += 1
            else:
                P[L][i], P[L][i + 1], P[R][i], P[R][i + 1] = 4, 3, 1, 0
                i += 2
        EL, ER = top, top + t + 2 * g
        ultimo = (k == p - 1 and eps == 1)
        if ultimo and ew and seg == 1 and t == 1:
            ER -= 1
        if ultimo and es:
            P[R][m - 2], P[R][m - 1] = 4, 3
        if ultimo and ew:
            P[R][m - 1] = 3
        llenar(P[L], EL, sol['ct'][L], sol['v'][L], sol['z'][L], sol['ga'][L])
        llenar(P[R], ER, sol['ct'][R], sol['v'][R], sol['z'][R], sol['ga'][R])
    if eps == 1:
        j = n - 1
        EF = m
        if es:
            P[j][m - 2], P[j][m - 1] = 1, 0
            EF = m - 2 + 2 * gl
        llenar(P[j], EF, sol['ct'][j], sol['v'][j], sol['z'][j], sol['ga'][j])
    return P


def control_ds(sol, H, C, V, V3):
    """Restricciones de DS′ sobre las variables (las de ds_prima.resolver2 salvo el enfrentamiento)."""
    n, m = sol['n'], sol['m']
    p, eps = divmod(n, 2)
    es, ew, gl = sol['es'], sol['ew'], sol['gl']
    err = []
    for x in sol['s'] + sol['h'] + sol['ct'] + sol['v'] + sol['z']:
        if x < 0:
            err.append('negativo')
    for x in sol['t'] + sol['g'] + sol['ga'] + [es, ew, gl]:
        if x not in (0, 1):
            err.append('binaria')
    if (eps == 0 or p == 0) and (es or ew):
        err.append('es/ew con n par')
    if es + ew > 1:
        err.append('es + ew > 1')
    if es == 0 and gl == 1:
        err.append('gl sin es')
    E = [None] * n
    for k in range(p):
        s, h, t, g = sol['s'][k], sol['h'][k], sol['t'][k], sol['g'][k]
        seg = 2 * s + h
        if seg > m or t > h or g + t > 1 or g > s:
            err.append('par %d: forma' % k)
        L, R = 2 * k, 2 * k + 1
        E[L] = m - seg
        ER = m - seg + t + 2 * g
        if k == p - 1 and eps == 1:
            if ew and seg < 1:
                err.append('ew sin segmento')
            if ew and not (h - t >= 1 or (s == 0 and h >= 1)):
                err.append('ew: L no termina en H')
            if ew and seg == 1 and t == 1:
                ER -= 1
            if es and not (s >= 1 and h == t):
                err.append('es: L no termina en S')
            if es and g == 1 and s < 2:
                err.append('es con colgante y s < 2')
        E[R] = ER
        if sol['ga'][L] != 0 or sol['ga'][R] != g:
            err.append('ga del par %d' % k)
    if eps == 1:
        E[n - 1] = (m - 2 + 2 * gl) if es else m
        if sol['ga'][n - 1] != gl:
            err.append('ga de la columna libre')
    for j in range(n):
        if 3 * sol['ct'][j] + 2 * sol['v'][j] + sol['z'][j] + 3 * sol['ga'][j] != E[j]:
            err.append('altura de la columna %d' % j)
    if sol['ga'][n - 1] == 1 and (sol['v'][n - 1] or sol['z'][n - 1]):
        err.append('última columna con colgante y relleno')
    if sum(sol['s']) + es != C:
        err.append('conteo C')
    if sum(sol['h']) + ew != H:
        err.append('conteo H')
    if sum(sol['ct']) + sum(sol['ga']) != V3:
        err.append('conteo V3')
    if sum(sol['v']) != V + sum(sol['g']) + es + gl:
        err.append('conteo V')
    return err


# ---------------------------------------------------------------- verificador propio

def nopos(al, be):
    """al*w + be*a <= 0 para todo w >= a >= 1."""
    return al <= 0 and al + be <= 0


SUC_DER = {(3, 0), (4, 1)}            # (d, derecha): w - w = 0, (w + a) - w = a
SUC_ABAJO = {(1, 0), (2, 1), (4, 3)}  # (d, abajo): a - a = 0, 2a - a = a, (w + a) - a = w


def verificar_reglas(P, n, m, H, C, V, V3, unidad=True):
    """Reglas de SEGMENTOS §1 y §3 para todo w >= a, y la regla de enfrentamiento de ds_prima.

    unidad: admite la unidad (n - 3, 0, 0) de G_Q^0 para una w en (n - 3, m - 1) con w a su derecha.
    Devuelve (errores, usa_unidad, c_ultima).
    """
    err = []
    exigir(len(P) == n and all(len(col) == m for col in P), 'tamaño')
    cuenta = [0] * 5
    for col in P:
        for x in col:
            exigir(x in FORMA, 'valor', x)
            cuenta[x] += 1
    if cuenta[1:] != [V + C + V3, V3, H + C, C]:
        err.append('multiconjunto %s' % cuenta)
    usa_unidad = False
    for j in range(n):
        for i in range(m):
            d = P[j][i]
            al, be = FORMA[d]
            bj, bi = n - 1 - j, m - 1 - i
            if not nopos(al - bj, be - bi):
                err.append('d > b en (%d, %d)' % (j, i))
            if j < n - 1:
                al2, be2 = FORMA[P[j + 1][i]]
                if not nopos(al - al2 - 1, be - be2):
                    err.append('monotonía horizontal en (%d, %d)' % (j, i))
                if d == 2 and P[j + 1][i] == 0:
                    err.append('enfrentamiento en (%d, %d)' % (j, i))
            if i < m - 1:
                al2, be2 = FORMA[P[j][i + 1]]
                if not nopos(al - al2, be - be2 - 1):
                    err.append('monotonía vertical en (%d, %d)' % (j, i))
            if i == m - 1 and not nopos(al - 1, be):
                err.append('borde: fila m - 1 con rebaja > w en columna %d' % j)
            # pureza
            if d != 0 and (al, be) != (bj, bi):       # d > 0 y altura no idénticamente nula
                ok = False
                if j < n - 1 and (d, P[j + 1][i]) in SUC_DER:
                    ok = True
                if i < m - 1 and (d, P[j][i + 1]) in SUC_ABAJO:
                    ok = True
                if not ok and unidad and (j, i) == (n - 3, m - 1) and d == 3 and P[n - 2][m - 1] == 3:
                    ok = True
                    usa_unidad = True
                if not ok:
                    err.append('pureza en (%d, %d)' % (j, i))
    # borde de la última columna: rebaja <= a, salvo 2a en las filas 3b con b < c'
    ult = P[n - 1]
    dos = sorted(i for i in range(m) if ult[i] == 2)
    c_ult = len(dos)
    if dos != [3 * b for b in range(c_ult)]:
        err.append('borde: 2a de la última columna fuera de las filas 3b %s' % dos)
    for i in range(m):
        if ult[i] in (3, 4):
            err.append('borde: w en la última columna, fila %d' % i)
    if 3 * c_ult > m or c_ult > V3:
        err.append('borde: demasiadas ternas en la última columna')
    return err, usa_unidad, c_ult


def control_completo(P, sol, H, C, V, V3):
    """DS′ formal + mismas celdas que armar_ds + verificador propio + ds_alineada.verificar."""
    from ds_alineada import verificar
    err = control_ds(sol, H, C, V, V3)
    try:
        P2 = armar_ds(sol)
    except Falla as e:
        P2 = None
        err.append('armar_ds: %s' % e)
    if P2 is not None and P2 != P:
        err.append('la cuadrícula no coincide con la de DS′ para sus variables')
    e2, usa_unidad, c_ult = verificar_reglas(P, sol['n'], sol['m'], H, C, V, V3,
                                             unidad=bool(sol['es'] or sol['ew']))
    err += e2
    if c_ult != sol['ct'][-1] + sol['ga'][-1]:
        err.append('ternas de la última columna')
    try:
        verificar(P, sol['n'], sol['m'], H, C, V, V3, sol)
    except Exception as e:   # noqa: BLE001
        err.append('ds_alineada.verificar: %r' % (e,))
    return err, usa_unidad


def mostrar(P):
    simb = {0: '.', 1: 'a', 2: 'A', 3: 'w', 4: 'W'}
    n, m = len(P), len(P[0])
    return '\n'.join(' '.join(simb[P[j][i]] for j in range(n)) for i in range(m))


# ---------------------------------------------------------------- orden exacto con los mismos bloques

def _valida_ultima(b, mu):
    """Condiciones de la cadena es para el último par: termina en S, s >= 1, y s >= 2 con colgante."""
    (s, h, t, g, cL, cR), L, R = bloque(b, mu)
    return h == t and s >= 1 and (g == 0 or s >= 2)


def hay_orden(cuenta, m, F):
    """¿Hay un orden de los bloques de 'cuenta' (dict nombre -> cantidad) seguido de F que cumpla
    la regla de enfrentamiento y la cadena? Búsqueda exhaustiva con memoria. Devuelve la secuencia o None."""
    mu = m // 2
    cols = {b: bloque(b, mu) for b in NOMBRES}
    nnL = {b: no_nulas(cols[b][1]) for b in NOMBRES}
    dosR = {b: filas_2a(cols[b][2]) for b in NOMBRES}
    nnF = no_nulas(F)
    orden_n = list(NOMBRES)
    inicio = tuple(cuenta.get(b, 0) for b in orden_n)
    memo = {}

    def rec(resto, ultimo):
        clave = (resto, ultimo)
        if clave in memo:
            return memo[clave]
        if sum(resto) == 0:
            ok = ultimo is None or (dosR[ultimo] <= nnF and _valida_ultima(ultimo, mu))
            memo[clave] = [] if ok else None
            return memo[clave]
        for i, b in enumerate(orden_n):
            if resto[i] == 0:
                continue
            if ultimo is not None and not dosR[ultimo] <= nnL[b]:
                continue
            r2 = resto[:i] + (resto[i] - 1,) + resto[i + 1:]
            sub = rec(r2, b)
            if sub is not None:
                memo[clave] = [b] + sub
                return memo[clave]
        memo[clave] = None
        return None

    return rec(inicio, None)


def tuplas_exactas(n, m, H, C, V, V3, dmax=2):
    """Tuplas (G, kT, k6, k5, k4, k2, k0) con (S1) a (S4) y algún orden válido de los mismos bloques.
    Devuelve [(tupla, secuencia)]. dmax como en tuplas_rsat."""
    if n % 2 == 0 or m % 2 == 0 or n < 5 or m < 5:
        return []
    p, mu = n // 2, m // 2
    delta = p * mu + 1 - C
    if fuera_de_rango(delta, dmax) or H < 0:
        return []
    res = []
    for G in range(0, p + 1):
        for (kT, k6, k5, k4, k2, k0) in composiciones(delta, 6):
            Z = p - delta - G - H
            cF = V3 - G - 2 * kT - 2 * k6 - k5
            vF = V + 1 + G - k5 - 2 * k4 - k2
            if Z < 0 or cF < 0 or vF < 0 or 3 * cF + 2 * vF > m - 2:
                continue
            F, _ = columna_libre(m, cF, vF)
            cuenta = dict(Z0=Z, G0=G, H=H, DT=kT, D6=k6, D5=k5, D4=k4, D2=k2, D0=k0)
            sec = hay_orden(cuenta, m, F)
            if sec is not None:
                res.append(((G, kT, k6, k5, k4, k2, k0), sec))
    return res


def armar_secuencia(n, m, H, C, V, V3, tupla, sec):
    """Arma la cuadrícula de una secuencia dada de bloques (para controlar tuplas_exactas)."""
    p, mu = n // 2, m // 2
    G, kT, k6, k5, k4, k2, k0 = tupla
    cF = V3 - G - 2 * kT - 2 * k6 - k5
    vF = V + 1 + G - k5 - 2 * k4 - k2
    P = []
    sol = dict(n=n, m=m, s=[], h=[], t=[], g=[], ct=[], ga=[], v=[], z=[], es=1, ew=0, gl=0)
    for b in sec:
        (s, h, t, g, cL, cR), L, R = bloque(b, mu)
        P += [list(L), list(R)]
        for key, x in zip(('s', 'h', 't', 'g'), (s, h, t, g)):
            sol[key].append(x)
        for cont in (cL, cR):
            for key, x in zip(('ct', 'v', 'z', 'ga'), cont):
                sol[key].append(x)
    F, cont = columna_libre(m, cF, vF)
    P.append(F)
    for key, x in zip(('ct', 'v', 'z', 'ga'), cont):
        sol[key].append(x)
    R = P[n - 2]
    exigir(R[m - 2] == 1 and R[m - 1] == 0, 'cadena')
    R[m - 2], R[m - 1] = 4, 3
    sol['c'] = [a + b for a, b in zip(sol['ct'], sol['ga'])]
    return P, sol
