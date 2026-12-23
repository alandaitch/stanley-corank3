#!/usr/bin/env python3
"""Control de la nota COMPLEMENTOS_HIPOTESIS_U.md.

Solo biblioteca estándar. Python 3.9.

Tres partes.

A. Inversión de formas y de esquemas, sobre datos abstractos.
   Un dato es (N, parejas de S, huecos de Y, qué modos sirven a cada
   lugar de la frontera de S: I, II o los dos). Recorre todos los datos
   con N <= NMAX. Con NMAX = 8 cubre todo par (S, Y) con continuación y
   hasta cuatro letras de más; con NMAX = 10, hasta seis.
B. Lema de inversión sobre pares reales (S, Y), por rangos.
   Recorre todo origen con k <= KB letras de más y todo destino.
C. «Partible» bajo inversión y Corolario R, por rangos.
   Recorre toda palabra con k <= KC letras de más.

Uso: python3 control_complementos_u.py [NMAX KB KC]
Por omisión: 10 2 4. NMAX = 10 cubre pares con hasta seis letras de más.
"""

import itertools
import sys
import time

# ---------------------------------------------------------------------------
# Rangos y cuentas L_t, empaquetadas en un entero.
# Campo de 5 bits por umbral t = 1..9. El bit 4 de cada campo es de guarda.
# ---------------------------------------------------------------------------

ANCHO = 5
GUARDA = 0
for _t in range(1, 10):
    GUARDA |= 1 << (ANCHO * (_t - 1) + 4)

UNO = [0] * 10          # UNO[r] es el vector 1_c de una letra de rango r
for _r in range(10):
    _v = 0
    for _t in range(1, 10):
        if _r < _t:
            _v |= 1 << (ANCHO * (_t - 1))
    UNO[_r] = _v


def ge(x, y):
    """x >= y en cada umbral."""
    return ((x | GUARDA) - y) & GUARDA == GUARDA


ESPECIALES = (1, 3, 5, 7)
DE_MAS = (0, 2, 4, 6, 8)
PROHIBIDAS = {(1, 3), (5, 7)}
PAREJA_AB = (1, 3)
PAREJA_EF = (5, 7)

# Tipos de bloque del origen: sueltas de rango 0..8 y parejas (x, y), x <= y.
BLOQUES = [None]
for _r in range(9):
    BLOQUES.append((_r,))
for _x in range(9):
    for _y in range(_x, 9):
        if _x == _y and _x % 2 == 1:
            continue
        if (_x, _y) in PROHIBIDAS:
            continue
        BLOQUES.append((_x, _y))
COD = {b: i for i, b in enumerate(BLOQUES) if b is not None}
BASE = 64
assert len(BLOQUES) - 1 == 48 < BASE

SUELTA = [COD[(r,)] for r in range(9)]
ES_PAREJA = [False] + [len(b) == 2 for b in BLOQUES[1:]]
ES_SUELTA_DE_MAS = [False] + [len(b) == 1 and b[0] % 2 == 0 for b in BLOQUES[1:]]


def codigo(w):
    """Código de una palabra de bloques: suma de w[i] * BASE**i."""
    c = 0
    for b in reversed(w):
        c = c * BASE + b
    return c


def codigo_inversa(w):
    c = 0
    for b in w:
        c = c * BASE + b
    return c


# ---------------------------------------------------------------------------
# Palabras de rangos: todo origen con k letras de más.
# ---------------------------------------------------------------------------

def recorrer_palabras(k, visita):
    """Llama visita(tupla de códigos) para cada palabra con k letras de más."""
    pref = []

    def rec(esp, krem):
        if esp == 0 and krem == 0:
            visita(tuple(pref))
            return
        for i in range(4):
            if esp >> i & 1:
                pref.append(SUELTA[ESPECIALES[i]])
                rec(esp & ~(1 << i), krem)
                pref.pop()
        if krem:
            for r in DE_MAS:
                pref.append(SUELTA[r])
                rec(esp, krem - 1)
                pref.pop()
        letras = [(ESPECIALES[i], 1 << i, 0) for i in range(4) if esp >> i & 1]
        if krem:
            letras += [(r, 0, 1) for r in DE_MAS]
        n = len(letras)
        for a in range(n):
            for b in range(a, n):
                x, mx, kx = letras[a]
                y, my, ky = letras[b]
                if a == b and (mx or krem < 2):
                    continue
                if kx + ky > krem:
                    continue
                p = (x, y) if x <= y else (y, x)
                if p in PROHIBIDAS:
                    continue
                pref.append(COD[p])
                rec(esp & ~mx & ~my, krem - kx - ky)
                pref.pop()

    rec(15, k)


# ---------------------------------------------------------------------------
# «Tiene continuación»: búsqueda sobre el destino, lugar por lugar, con memoria.
# El destino tiene las parejas {1,3} y {5,7}; sus sueltas son las letras de
# más del origen y g, de rango 9.
# ---------------------------------------------------------------------------

SUELTAS_Y = (0, 2, 4, 6, 8, 9)
SUMA_AB = UNO[1] + UNO[3]
SUMA_EF = UNO[5] + UNO[7]


def tiene_continuacion(w):
    A = [0]
    pide = [False]
    cnt = [0] * 6
    acc = 0
    for b in w:
        for r in BLOQUES[b]:
            acc += UNO[r]
            A.append(acc)
            pide.append(False)
            if r % 2 == 0:
                cnt[r // 2] += 1
        pide[-1] = True
    N = len(A) - 1
    pide[N] = False
    A.append(0)
    pide.append(False)
    pide.append(False)
    cnt[5] = 1
    base = [0] * 6
    nb = 1
    for i in range(6):
        base[i] = nb
        nb *= cnt[i] + 1
    fallos = set()

    def dfs(m, v, usadas, pu, f):
        if m == N + 1:
            return True
        clave = (usadas * 4 + pu) * 2 + f
        if clave in fallos:
            return False
        for i in range(6):
            if (usadas // base[i]) % (cnt[i] + 1) < cnt[i]:
                v2 = v + UNO[SUELTAS_Y[i]]
                if f and not ge(v2, A[m]):
                    continue
                f2 = 1 if (pide[m + 1] and not ge(A[m + 1], v2)) else 0
                if dfs(m + 1, v2, usadas + base[i], pu, f2):
                    return True
        if not f and m + 2 <= N + 1:
            for q in (0, 1):
                if not (pu >> q & 1):
                    v2 = v + (SUMA_EF if q else SUMA_AB)
                    if pide[m + 1] and not ge(v2, A[m + 1]):
                        continue
                    f2 = 1 if (pide[m + 2] and not ge(A[m + 2], v2)) else 0
                    if dfs(m + 2, v2, usadas, pu | (1 << q), f2):
                        return True
        fallos.add(clave)
        return False

    return dfs(0, 0, 0, 0, 0)


# ---------------------------------------------------------------------------
# Parte A: formas y esquemas sobre datos abstractos.
# ---------------------------------------------------------------------------

MI, MII = 1, 2
NOMBRE_MODO = {MI: 'I', MII: 'II'}


def otro(M):
    return 3 - M


TABLA_TIPOS = {
    (None, MI, MII): 'H',
    ('h', MI, MI): 'AI',
    ('h', MI, MII): 'KP',
    ('h-1', MI, MII): 'KP',
    ('h-1', MII, MII): 'AII',
}
BARRA = {'H': 'H', 'AI': 'AII', 'AII': 'AI', 'KP': 'KP'}
MODOS_CENTRO = {'c1': (MI, MI), 'c2': (MII, MII), 'c3': (MII, MI), 'c4': (MI, MII)}

LISTA = {
    0: ['H.V.H'],
    1: ['AI.—.H', 'KP.V.H', 'AII.V.H', 'H.V.AI', 'H.V.KP', 'H.—.AII', 'H.K1.H'],
    2: ['AI.—.AI', 'AI.—.KP', 'AI.W.AII', 'KP.V.AI', 'KP.V.KP', 'KP.—.AII',
        'AII.V.AI', 'AII.V.KP', 'AII.—.AII', 'KP.K1.H', 'AII.K1.H',
        'H.K1.AI', 'H.K1.KP'],
    3: ['KP.K1.AI', 'KP.K1.KP', 'AII.K1.AI', 'AII.K1.KP', 'AI.K3.AII'],
}
FORMAS_N1 = {1: 'AI.—.H', 2: 'H.—.AII', 3: 'H.V.AI', 4: 'AII.V.H',
             5: 'KP.V.H', 6: 'H.V.KP', 7: 'H.K1.H'}
CLASES_NOTA = {
    2: ['AI.—.AI', 'AI.—.KP', 'AI.W.AII', 'KP.V.AI', 'KP.V.KP', 'AII.V.AI',
        'KP.K1.H', 'AII.K1.H'],
    3: ['KP.K1.AI', 'KP.K1.KP', 'AII.K1.AI', 'AI.K3.AII'],
}


def esquema_inverso(e):
    t1, c, t2 = e.split('.')
    return '.'.join((BARRA[t2], c, BARRA[t1]))


def parejas_de(e):
    t1, c, t2 = e.split('.')
    return (t1 != 'H') + (t2 != 'H') + (c in ('K1', 'K3'))


def ternas_por_regla():
    """Las ternas que cumplen las reglas de los modos (decimotercera, §5)."""
    post1 = {'H': MII, 'KP': MII, 'AII': MII, 'AI': MI}
    ant2 = {'H': MI, 'AI': MI, 'KP': MI, 'AII': MII}
    centros = {(MII, MI): ['V', 'K1'], (MI, MI): ['—'], (MII, MII): ['—'],
               (MI, MII): ['W', 'K3']}
    out = set()
    for t1 in ('H', 'AI', 'KP', 'AII'):
        for t2 in ('H', 'AI', 'KP', 'AII'):
            for c in centros[(post1[t1], ant2[t2])]:
                if c in ('W', 'K3') and (t1 != 'AI' or t2 != 'AII'):
                    continue
                out.add('.'.join((t1, c, t2)))
    return out


def puntas(dS, h1, h2):
    a1 = h1 - 1 if (h1 - 1) in dS else h1 - 2
    b1 = h1 if h1 in dS else h1 + 1
    a2 = h2 - 1 if (h2 - 1) in dS else h2 - 2
    b2 = h2 if h2 in dS else h2 + 1
    return a1, b1, a2, b2


def formas(N, J, h1, h2, sI, sII):
    """Lista de formas del dato: (modo inicial, centro, modo final)."""
    dS = [m for m in range(N + 1) if m not in J]
    dSc = set(dS)
    a1, b1, a2, b2 = puntas(dSc, h1, h2)

    def vale(M, x, y):
        s = sI if M == MI else sII
        for m in dS:
            if x <= m <= y and not s[m]:
                return False
        return True

    ini = [M for M in (MI, MII) if vale(M, 0, a1)]
    fin = [M for M in (MI, MII) if vale(M, b2, N)]
    cen = []
    if vale(MI, b1, a2):
        cen.append(('c1',))
    if vale(MII, b1, a2):
        cen.append(('c2',))
    medio = [m for m in dS if b1 <= m <= a2]
    for i in range(len(medio) - 1):
        pp, p = medio[i], medio[i + 1]
        if vale(MII, b1, pp) and vale(MI, p, a2):
            cen.append(('c3', pp, p))
    if b1 == h1 + 1 and a2 == h2 - 2:
        for i in range(len(medio) - 1):
            q, qq = medio[i], medio[i + 1]
            if vale(MI, b1, q) and vale(MII, qq, a2):
                cen.append(('c4', q, qq))
    return [(M1, c, M2) for M1 in ini for c in cen for M2 in fin], (a1, b1, a2, b2)


def tramos(N, F, pts):
    a1, b1, a2, b2 = pts
    M1, c, M2 = F
    t = [(0, a1, M1)]
    if c[0] == 'c1':
        t.append((b1, a2, MI))
    elif c[0] == 'c2':
        t.append((b1, a2, MII))
    elif c[0] == 'c3':
        t.append((b1, c[1], MII))
        t.append((c[2], a2, MI))
    else:
        t.append((b1, c[1], MI))
        t.append((c[2], a2, MII))
    t.append((b2, N, M2))
    return t


def alineacion(J, h):
    if h in J:
        return 'h'
    if (h - 1) in J:
        return 'h-1'
    return None


def esquema(N, J, h1, h2, F):
    """Devuelve el esquema, o None si un tipo no está en la tabla."""
    M1, c, M2 = F
    primero, ultimo = MODOS_CENTRO[c[0]]
    t1 = TABLA_TIPOS.get((alineacion(J, h1), M1, primero))
    t2 = TABLA_TIPOS.get((alineacion(J, h2), ultimo, M2))
    if c[0] in ('c1', 'c2'):
        ce = '—'
    elif c[0] == 'c3':
        ce = 'V' if c[2] - c[1] == 1 else 'K1'
    else:
        ce = 'W' if c[2] - c[1] == 1 else 'K3'
    if t1 is None or t2 is None:
        return None
    return '.'.join((t1, ce, t2))


def invertir_dato(N, J, h1, h2, sI, sII):
    JR = frozenset(N - j for j in J)
    sIR = {N - m: sII[m] for m in sI}
    sIIR = {N - m: sI[m] for m in sI}
    return JR, N + 1 - h2, N + 1 - h1, sIR, sIIR


def invertir_forma(N, F):
    M1, c, M2 = F
    if c[0] == 'c1':
        cR = ('c2',)
    elif c[0] == 'c2':
        cR = ('c1',)
    else:
        cR = (c[0], N - c[2], N - c[1])
    return (otro(M2), cR, otro(M1))


def dato_valido(N, J, h1, h2, sI, sII):
    """Reglas de servir, modos de las puntas y continuación."""
    if not (1 <= h1 and h1 + 2 <= h2 <= N):
        return False
    js = sorted(J)
    for i, j in enumerate(js):
        if not (1 <= j <= N - 1):
            return False
        if i and j < js[i - 1] + 2:
            return False
    dS = set(range(N + 1)) - set(J)
    if set(sI) != dS or set(sII) != dS:
        return False
    dY = set(range(N + 2)) - {h1, h2}
    for m in dS:
        if sI[m] and m not in dY:
            return False
        if sII[m] and (m + 1) not in dY:
            return False
        if 1 <= m <= N - 1 and not (sI[m] or sII[m]):
            return False
    if not sI[0] or sII[0] != (1 in dY):
        return False
    if not sII[N] or sI[N] != (N in dY):
        return False
    return True


def comienzos_de_parejas(N):
    """Conjuntos de comienzos j de parejas, con 1 <= j <= N-1 y saltos >= 2."""
    out = []

    def rec(desde, act):
        out.append(frozenset(act))
        for j in range(desde, N):
            act.append(j)
            rec(j + 2, act)
            act.pop()

    rec(1, [])
    return out


def parte_a(nmax, log):
    t0 = time.process_time()
    log('== Parte A: inversión de formas y de esquemas, datos abstractos')
    regla = ternas_por_regla()
    lista = set(e for n in LISTA for e in LISTA[n])
    log('Ternas por la regla: %d. Ternas de la lista: %d. Iguales: %s.'
        % (len(regla), len(lista), regla == lista))
    for n in sorted(LISTA):
        ok = all(parejas_de(e) == n for e in LISTA[n])
        log('  Lista con %d parejas: %d ternas; cuenta de parejas correcta: %s.'
            % (n, len(LISTA[n]), ok))
    cerrada = all(esquema_inverso(e) in lista for e in lista)
    log('La lista es cerrada bajo la inversión de ternas: %s.' % cerrada)
    for n in sorted(LISTA):
        clases = set()
        for e in LISTA[n]:
            clases.add(min(e, esquema_inverso(e)))
        txt = 'Clases de inversión con %d parejas: %d.' % (n, len(clases))
        if n in CLASES_NOTA:
            rep = set(CLASES_NOTA[n])
            buena = (len(rep) == len(clases) and
                     all(any(r == e or r == esquema_inverso(e) for r in rep)
                         for e in LISTA[n]) and
                     all(esquema_inverso(r) not in rep or esquema_inverso(r) == r
                         for r in rep))
            txt += ' Los representantes de la nota sirven: %s.' % buena
        log(txt)
    inv_n1 = {}
    for i, e in FORMAS_N1.items():
        ei = esquema_inverso(e)
        inv_n1[i] = [j for j, f in FORMAS_N1.items() if f == ei]
    log('Formas 1 a 7 de la duodécima, inversas: %s.'
        % ', '.join('%d->%s' % (i, inv_n1[i]) for i in sorted(inv_n1)))

    fallas = {}

    def falla(nombre, ejemplo):
        if nombre not in fallas:
            fallas[nombre] = [0, ejemplo]
        fallas[nombre][0] += 1

    total_datos = 0
    datos_un_modo = 0
    datos_con_forma = 0
    total_formas = 0
    por_esquema = {}
    juntas_todas = {}
    por_n = []
    for N in range(3, nmax + 1):
        datos_n = 0
        formas_n = 0
        for J in comienzos_de_parejas(N):
            dS = [m for m in range(N + 1) if m not in J]
            for h1 in range(1, N + 1):
                for h2 in range(h1 + 2, N + 1):
                    dY = set(range(N + 2)) - {h1, h2}
                    fijos = {}
                    opciones = []
                    lugares = []
                    imposible = False
                    for m in dS:
                        puedeI = m in dY
                        puedeII = (m + 1) in dY
                        if m == 0:
                            fijos[m] = (True, puedeII)
                        elif m == N:
                            fijos[m] = (puedeI, True)
                        else:
                            op = []
                            if puedeI:
                                op.append((True, False))
                            if puedeII:
                                op.append((False, True))
                            if puedeI and puedeII:
                                op.append((True, True))
                            if not op:
                                imposible = True
                                break
                            opciones.append(op)
                            lugares.append(m)
                    if imposible:
                        continue
                    un_modo = 1
                    for op in opciones:
                        un_modo *= sum(1 for (x, y) in op if x != y)
                    datos_un_modo += un_modo
                    for elec in itertools.product(*opciones):
                        sI = {m: fijos[m][0] for m in fijos}
                        sII = {m: fijos[m][1] for m in fijos}
                        for m, (x, y) in zip(lugares, elec):
                            sI[m] = x
                            sII[m] = y
                        total_datos += 1
                        datos_n += 1
                        dato = (N, J, h1, h2, sI, sII)
                        if not dato_valido(*dato):
                            falla('dato no válido', (N, sorted(J), h1, h2))
                            continue
                        JR, h1R, h2R, sIR, sIIR = invertir_dato(*dato)
                        if not dato_valido(N, JR, h1R, h2R, sIR, sIIR):
                            falla('inverso no válido', (N, sorted(J), h1, h2))
                            continue
                        dSc = set(dS)
                        a1, b1, a2, b2 = puntas(dSc, h1, h2)
                        if not all(x in dSc for x in (a1, b1, a2, b2)):
                            falla('puntas fuera de la frontera', (N, sorted(J), h1, h2))
                        if not (0 <= a1 < b1 <= a2 < b2 <= N):
                            falla('orden de las puntas', (N, sorted(J), h1, h2))
                        # Lema de las puntas.
                        if (a1 == h1 - 1 and not sI[a1]) or (b1 == h1 and not sII[b1]) \
                                or (a2 == h2 - 1 and not sI[a2]) or (b2 == h2 and not sII[b2]):
                            falla('Lema de las puntas', (N, sorted(J), h1, h2))
                        F1, pts = formas(*dato)
                        F2, ptsR = formas(N, JR, h1R, h2R, sIR, sIIR)
                        if ptsR != (N - pts[3], N - pts[2], N - pts[1], N - pts[0]):
                            falla('puntas de la inversa', (N, sorted(J), h1, h2))
                        imagen = set(invertir_forma(N, F) for F in F1)
                        if imagen != set(F2) or len(imagen) != len(F1):
                            falla('formas de la inversa', (N, sorted(J), h1, h2))
                        if F1:
                            datos_con_forma += 1
                        total_formas += len(F1)
                        formas_n += len(F1)
                        pares = {h1, h1 + 1, h2, h2 + 1}
                        for F in F1:
                            tr = tramos(N, F, pts)
                            # (c1) y (c2) dan sus igualdades; (c4) las pide.
                            c = F[1]
                            if c[0] == 'c1' and b1 != h1 + 1:
                                falla('(c1) sin b1 = h1+1', (N, sorted(J), h1, h2))
                            if c[0] == 'c2' and a2 != h2 - 2:
                                falla('(c2) sin a2 = h2-2', (N, sorted(J), h1, h2))
                            # (G4): los lugares sueltos de cada tramo.
                            for (x, y, M) in tr:
                                rango = range(x + 1, y + 1) if M == MI else range(x + 2, y + 2)
                                if any(z in pares for z in rango):
                                    falla('(G4)', (N, sorted(J), h1, h2, F))
                            # Todo lugar de la frontera está en un tramo.
                            for m in dS:
                                if not any(x <= m <= y for (x, y, M) in tr):
                                    falla('lugar sin tramo', (N, sorted(J), h1, h2, F))
                            e = esquema(N, J, h1, h2, F)
                            if e is None:
                                falla('tipo fuera de la tabla', (N, sorted(J), h1, h2, F))
                                continue
                            if e not in regla:
                                falla('esquema fuera de las 26 ternas', (N, sorted(J), h1, h2, F))
                            FR = invertir_forma(N, F)
                            eR = esquema(N, JR, h1R, h2R, FR)
                            if eR != esquema_inverso(e):
                                falla('esquema de la inversa', (N, sorted(J), h1, h2, F))
                            por_esquema[e] = por_esquema.get(e, 0) + 1
                            # Juntas.
                            todas = True
                            for j in J:
                                ia = [i for i, (x, y, M) in enumerate(tr) if x <= j - 1 <= y]
                                ib = [i for i, (x, y, M) in enumerate(tr) if x <= j + 1 <= y]
                                if ia == ib:
                                    todas = False
                                    continue
                                alineada = j in (h1 - 1, h1, h2 - 1, h2)
                                central = ((c[0] == 'c3' and c[2] - c[1] == 2 and j == c[2] - 1) or
                                           (c[0] == 'c4' and c[2] - c[1] == 2 and j == c[1] + 1))
                                if not (alineada or central):
                                    falla('junta que no es alineada ni central', (N, sorted(J), h1, h2, F))
                            if todas:
                                n = len(J)
                                if parejas_de(e) != n or e not in LISTA.get(n, []):
                                    falla('lista de esquemas', (N, sorted(J), h1, h2, F, e))
                                juntas_todas[e] = juntas_todas.get(e, 0) + 1
        por_n.append((N, datos_n, formas_n))
    for N, d, f in por_n:
        log('  N = %d: %d datos, %d formas.' % (N, d, f))
    log('Datos: %d. Un dato da un conjunto de modos a cada lugar: I, II o los dos.'
        % total_datos)
    log('Con un solo modo en cada lugar que pide serían %d datos.' % datos_un_modo)
    log('Datos con alguna forma: %d. Formas: %d.'
        % (datos_con_forma, total_formas))
    log('Esquemas que aparecen: %d de 26.' % len(por_esquema))
    sim = all(por_esquema.get(e, 0) == por_esquema.get(esquema_inverso(e), 0)
              for e in por_esquema)
    log('Cantidad de formas por esquema igual a la del esquema inverso: %s.' % sim)
    log('Esquemas con todas las parejas en juntas: %d de 26.' % len(juntas_todas))
    for n in sorted(LISTA):
        vistos = [e for e in LISTA[n] if e in juntas_todas]
        log('  con %d parejas: %d de %d.' % (n, len(vistos), len(LISTA[n])))
    if fallas:
        for nombre, (cuantas, ej) in sorted(fallas.items()):
            log('FALLA %s: %d. Ejemplo: %s' % (nombre, cuantas, ej))
    else:
        log('Fallas: 0.')
    log('Procesador, parte A: %.1f s.' % (time.process_time() - t0))
    return not fallas


# ---------------------------------------------------------------------------
# Parte B: Lema de inversión sobre pares reales (S, Y).
# ---------------------------------------------------------------------------

def prefijos(bloques):
    """Cuentas de los prefijos, frontera y comienzos de parejas."""
    A = [0]
    acc = 0
    frontera = {0}
    comienzos = []
    pos = 0
    for b in bloques:
        if len(b) == 2:
            comienzos.append(pos + 1)
        for r in b:
            acc += UNO[r]
            A.append(acc)
        pos += len(b)
        frontera.add(pos)
    return A, frontera, comienzos


def estados(SA, dS, YA, dY):
    sI = {}
    sII = {}
    for m in dS:
        sI[m] = (m in dY) and ge(SA[m], YA[m])
        sII[m] = ((m + 1) in dY) and ge(YA[m + 1], SA[m])
    return sI, sII


def continua(N, sI, sII):
    return all(sI[m] or sII[m] for m in sI if 1 <= m <= N - 1)


def parte_b(kb, log):
    t0 = time.process_time()
    log('== Parte B: Lema de inversión en pares reales, k <= %d' % kb)
    fallas = {}

    def falla(nombre, ejemplo):
        if nombre not in fallas:
            fallas[nombre] = [0, ejemplo]
        fallas[nombre][0] += 1

    esquemas_reales = {}
    k1_est = {'casos': 0, 'parte': 0, 'I': 0, 'II': 0, 'R3': 0, 'R3_distintos': 0}
    for k in range(kb + 1):
        palabras = {}

        def visita(w):
            clase = tuple(sorted(r for b in w for r in BLOQUES[b] if r % 2 == 0))
            palabras.setdefault(clase, []).append(w)

        recorrer_palabras(k, visita)
        pares = 0
        pares_cont = 0
        formas_k = 0
        for clase, lista in palabras.items():
            bl_y = [PAREJA_AB, PAREJA_EF] + [(r,) for r in clase] + [(9,)]
            destinos = sorted(set(itertools.permutations(bl_y)))
            datos_y = {}
            for Y in destinos:
                YA, dY, hy = prefijos(Y)
                datos_y[Y] = (YA, dY, hy)
            for w in lista:
                S = [BLOQUES[b] for b in w]
                SR = list(reversed(S))
                SA, dS, J = prefijos(S)
                SAR, dSR, JR = prefijos(SR)
                N = len(SA) - 1
                J = frozenset(J)
                JR = frozenset(JR)
                if JR != frozenset(N - j for j in J):
                    falla('parejas de la inversa', w)
                if dSR != set(N - m for m in dS):
                    falla('frontera de la inversa', w)
                for Y in destinos:
                    YA, dY, hy = datos_y[Y]
                    YAR, dYR, hyR = datos_y[tuple(reversed(Y))]
                    h1, h2 = hy
                    if (hyR[0], hyR[1]) != (N + 1 - h2, N + 1 - h1):
                        falla('huecos de la inversa', (w, Y))
                    sI, sII = estados(SA, dS, YA, dY)
                    sIR, sIIR = estados(SAR, dSR, YAR, dYR)
                    pares += 1
                    for m in dS:
                        if sIR[N - m] != sII[m] or sIIR[N - m] != sI[m]:
                            falla('Lema de inversión, modos', (w, Y, m))
                            break
                    c1 = continua(N, sI, sII)
                    c2 = continua(N, sIR, sIIR)
                    if c1 != c2:
                        falla('Lema de inversión, continuación', (w, Y))
                    if not c1:
                        continue
                    pares_cont += 1
                    # Lema K1, en general: pareja Q en p-1 y p, con p-1 y p en la
                    # frontera de Y. Se compara la búsqueda directa con la cuenta.
                    letras_y = [r for b in Y for r in b]
                    for j in J:
                        p = j + 1
                        if j not in dY or p not in dY:
                            continue
                        x = letras_y[p - 1]
                        bi = [i for i, b in enumerate(S) if len(b) == 2 and
                              sum(len(c) for c in S[:i]) == j - 1][0]
                        for u, v in (S[bi], S[bi][::-1]):
                            Sp = S[:bi] + [(u,), (v,)] + S[bi + 1:]
                            SpA, dSp, _ = prefijos(Sp)
                            sIp, sIIp = estados(SpA, dSp, YA, dY)
                            directo = continua(N, sIp, sIIp)
                            cuentaI = ge(SA[p - 2] + UNO[u], YA[p - 1])
                            cuentaII = ge(YA[p - 1] + UNO[x], SA[p - 2] + UNO[u])
                            k1_est['casos'] += 1
                            if directo != (cuentaI or cuentaII):
                                falla('Lema K1: cuenta y búsqueda directa', (w, Y, j, u))
                            if directo:
                                k1_est['parte'] += 1
                            if cuentaI:
                                k1_est['I'] += 1
                            if cuentaII:
                                k1_est['II'] += 1
                    F1, pts = formas(N, J, h1, h2, sI, sII)
                    # Corolario de la cuenta K1, que da (R3): en una forma con
                    # centro K1, una letra de la pareja central de rango mayor o
                    # igual que el de x la hace partible con la misma Y.
                    # Unidad: par de forma y letra. Se cuentan además los casos
                    # distintos de pareja y orden para este (S, Y).
                    distintos = set()
                    for F in F1:
                        c = F[1]
                        if c[0] != 'c3' or c[2] - c[1] != 2:
                            continue
                        p = c[2]
                        x = letras_y[p - 1]
                        bi = [i for i, b in enumerate(S) if len(b) == 2 and
                              sum(len(cc) for cc in S[:i]) == p - 2][0]
                        for orden, (u, v) in enumerate((S[bi], S[bi][::-1])):
                            if u < x:
                                continue
                            distintos.add((bi, orden))
                            Sp = S[:bi] + [(u,), (v,)] + S[bi + 1:]
                            SpA, dSp, _ = prefijos(Sp)
                            sIp, sIIp = estados(SpA, dSp, YA, dY)
                            k1_est['R3'] += 1
                            if not continua(N, sIp, sIIp):
                                falla('(R3) en una forma K1', (w, Y, F, u))
                    k1_est['R3_distintos'] += len(distintos)
                    F2, ptsR = formas(N, JR, hyR[0], hyR[1], sIR, sIIR)
                    if set(invertir_forma(N, F) for F in F1) != set(F2):
                        falla('formas reales de la inversa', (w, Y))
                    formas_k += len(F1)
                    for F in F1:
                        e = esquema(N, J, h1, h2, F)
                        eR = esquema(N, JR, hyR[0], hyR[1], invertir_forma(N, F))
                        if e is None or eR != esquema_inverso(e):
                            falla('esquemas reales de la inversa', (w, Y, F))
                            continue
                        esquemas_reales[e] = esquemas_reales.get(e, 0) + 1
        log('  k = %d: %d pares (S, Y); %d con continuación; %d formas.'
            % (k, pares, pares_cont, formas_k))
    sim = all(esquemas_reales.get(e, 0) == esquemas_reales.get(esquema_inverso(e), 0)
              for e in esquemas_reales)
    log('Esquemas que aparecen en pares reales: %d. Simetría de las cantidades: %s.'
        % (len(esquemas_reales), sim))
    log('Lema K1: %d casos (pareja y orden). Y continúa a S partida en %d.'
        % (k1_est['casos'], k1_est['parte']))
    log('  Vale la cuenta de I(p-1) en %d; la de II(p-1) en %d.'
        % (k1_est['I'], k1_est['II']))
    log('Corolario de la cuenta K1, que da (R3): %d pares de forma K1 y letra u\''
        ' de la pareja central, con rango de u\' mayor o igual que el de x.'
        % k1_est['R3'])
    log('  Son %d casos distintos de origen, destino, pareja y orden.'
        % k1_est['R3_distintos'])
    if fallas:
        for nombre, (cuantas, ej) in sorted(fallas.items()):
            log('FALLA %s: %d. Ejemplo: %s' % (nombre, cuantas, ej))
    else:
        log('Fallas: 0.')
    log('Procesador, parte B: %.1f s.' % (time.process_time() - t0))
    return not fallas


# ---------------------------------------------------------------------------
# Parte C: «partible» bajo inversión y Corolario R.
# ---------------------------------------------------------------------------

PUBLICADO_CONT = {0: 48, 1: 1760, 2: 38612, 3: 653192, 4: 9412864}
PUBLICADO_PALABRAS = {0: 52, 1: 1860, 2: 40020, 3: 668000, 4: 9543900}
PUBLICADO_MINIMOS = {0: (20, 0), 1: (8, 64), 2: (28, 256), 3: (16, 208), 4: (0, 16)}
PUBLICADO_UNA_SIN_PARTIBLE = {1: 64, 2: 1692, 3: 26040, 4: 303496}
PUBLICADO_K4_POR_PAREJAS = {0: 936176, 1: 3553492, 2: 3687796, 3: 1179000, 4: 56400}


def parte_c(kc, log):
    t0 = time.process_time()
    log('== Parte C: «partible» bajo inversión y Corolario R, k <= %d' % kc)
    sin = {}
    fallas = {}

    def falla(nombre, ejemplo):
        if nombre not in fallas:
            fallas[nombre] = [0, ejemplo]
        fallas[nombre][0] += 1

    pot = [BASE ** i for i in range(16)]
    todo_bien = True
    for k in range(kc + 1):
        # Primera pasada: decidir cada palabra.
        t1 = time.process_time()
        sin_k = set()
        cuenta = [0, 0]
        por_parejas = {}

        def visita1(w):
            c = tiene_continuacion(w)
            cuenta[0] += 1
            np_ = 0
            for b in w:
                if ES_PAREJA[b]:
                    np_ += 1
            fila = por_parejas.setdefault(np_, [0, 0])
            fila[0] += 1
            if c:
                cuenta[1] += 1
                fila[1] += 1
            else:
                sin_k.add(codigo(w))

        recorrer_palabras(k, visita1)
        sin[k] = sin_k
        t2 = time.process_time()

        # Segunda pasada: inversión, parejas partibles, casos mínimos.
        est = {'palabras': 0, 'inc': 0, 'partibles': 0, 'id': 0}
        sin_partible = {}
        minimos = {}
        sin_k1 = sin.get(k - 1, set())
        verificar_tuplas = k <= 3

        def visita2(w):
            r = len(w)
            c = codigo(w)
            cr = codigo_inversa(w)
            t = c not in sin_k
            tr = cr not in sin_k
            if t != tr:
                falla('Corolario R: continuación', w)
            np_ = 0
            alguna = False
            alguna_r = False
            for i in range(r):
                b = w[i]
                if not ES_PAREJA[b]:
                    continue
                np_ += 1
                x, y = BLOQUES[b]
                sx, sy = SUELTA[x], SUELTA[y]
                # Partir en S: bloque i pasa a (x)(y) o (y)(x).
                lo = c % pot[i]
                hi = c // pot[i + 1]
                cxy = lo + sx * pot[i] + sy * pot[i + 1] + hi * pot[i + 2]
                cyx = lo + sy * pot[i] + sx * pot[i + 1] + hi * pot[i + 2]
                # Partir en S^R: la misma pareja está en el bloque r-1-i.
                ir = r - 1 - i
                lor = cr % pot[ir]
                hir = cr // pot[ir + 1]
                rxy = lor + sx * pot[ir] + sy * pot[ir + 1] + hir * pot[ir + 2]
                ryx = lor + sy * pot[ir] + sx * pot[ir + 1] + hir * pot[ir + 2]
                if verificar_tuplas:
                    wxy = w[:i] + (sx, sy) + w[i + 1:]
                    wyx = w[:i] + (sy, sx) + w[i + 1:]
                    wr = tuple(reversed(w))
                    if codigo(wxy) != cxy or codigo(wyx) != cyx:
                        falla('código de una palabra partida', w)
                    if wr[:ir] + (sy, sx) + wr[ir + 1:] != tuple(reversed(wxy)):
                        falla('renglón: (S partida u,v)^R = S^R partida v,u', w)
                    if codigo(wr[:ir] + (sx, sy) + wr[ir + 1:]) != rxy:
                        falla('código de una inversa partida', w)
                    est['id'] += 1
                pxy = cxy not in sin_k
                pyx = cyx not in sin_k
                qxy = rxy not in sin_k
                qyx = ryx not in sin_k
                if pxy != qyx or pyx != qxy:
                    falla('renglón: continuación de la partida', w)
                p = pxy or pyx
                q = qxy or qyx
                if p != q:
                    falla('partible bajo inversión', w)
                est['inc'] += 1
                if p:
                    est['partibles'] += 1
                    alguna = True
                if q:
                    alguna_r = True
                if p and not t:
                    falla('partible sin continuación', w)
            est['palabras'] += 1
            if alguna != alguna_r:
                falla('sin parejas partibles bajo inversión', w)
            if t and not alguna:
                sin_partible[np_] = sin_partible.get(np_, 0) + 1
                # Casos mínimos: ninguna letra suelta de más se quita con continuación.
                def minimo(cod):
                    for i in range(r):
                        b = (cod // pot[i]) % BASE
                        if ES_SUELTA_DE_MAS[b]:
                            cq = cod % pot[i] + (cod // pot[i + 1]) * pot[i]
                            if cq not in sin_k1:
                                return False
                    return True
                m1 = minimo(c)
                m2 = minimo(cr)
                if m1 != m2:
                    falla('Corolario R: caso mínimo', w)
                if m1:
                    minimos[np_] = minimos.get(np_, 0) + 1

        recorrer_palabras(k, visita2)
        t3 = time.process_time()
        cmp_ = []
        if k in PUBLICADO_PALABRAS:
            cmp_.append('palabras %s' % (cuenta[0] == PUBLICADO_PALABRAS[k]))
            cmp_.append('con continuación %s' % (cuenta[1] == PUBLICADO_CONT[k]))
        log('  k = %d: %d palabras, %d con continuación (%s).'
            % (k, cuenta[0], cuenta[1], ', '.join(cmp_)))
        log('    Por cantidad de parejas, palabras y con continuación: %s.'
            % ', '.join('%d: %d y %d' % (n, por_parejas[n][0], por_parejas[n][1])
                        for n in sorted(por_parejas)))
        if k == 4:
            ok4 = all(por_parejas.get(n, [0, 0])[1] == v for n, v in PUBLICADO_K4_POR_PAREJAS.items())
            log('    Coincide con la tabla de la decimotercera nota, §7: %s.' % ok4)
        log('    Parejas miradas: %d. Partibles: %d. Parejas con tuplas comparadas, en un orden: %d.'
            % (est['inc'], est['partibles'], est['id']))
        log('    Con continuación y sin parejas partibles, por cantidad de parejas: %s.'
            % (', '.join('%d: %d' % (n, sin_partible[n]) for n in sorted(sin_partible)) or 'ninguno'))
        if k in PUBLICADO_UNA_SIN_PARTIBLE:
            log('    Con una pareja, coincide con lo publicado (%d): %s.'
                % (PUBLICADO_UNA_SIN_PARTIBLE[k],
                   sin_partible.get(1, 0) == PUBLICADO_UNA_SIN_PARTIBLE[k]))
        mm = (minimos.get(0, 0), minimos.get(1, 0))
        otros = sum(v for n, v in minimos.items() if n >= 2)
        log('    Casos mínimos: %d sin parejas, %d con una, %d con dos o más. Publicado: %s. Coincide: %s.'
            % (mm[0], mm[1], otros, PUBLICADO_MINIMOS.get(k), mm == PUBLICADO_MINIMOS.get(k) and otros == 0))
        log('    Procesador: decidir %.1f s; mirar parejas %.1f s.' % (t2 - t1, t3 - t2))
        if k in PUBLICADO_CONT and cuenta[1] != PUBLICADO_CONT[k]:
            todo_bien = False
    if fallas:
        for nombre, (cuantas, ej) in sorted(fallas.items()):
            log('FALLA %s: %d. Ejemplo: %s' % (nombre, cuantas, [BLOQUES[b] for b in ej] if isinstance(ej, tuple) else ej))
    else:
        log('Fallas: 0.')
    log('Procesador, parte C: %.1f s.' % (time.process_time() - t0))
    return todo_bien and not fallas


def main():
    nmax, kb, kc = 10, 2, 4
    if len(sys.argv) >= 4:
        nmax, kb, kc = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])

    def log(s):
        print(s, flush=True)

    t0 = time.process_time()
    log('control_complementos_u.py: NMAX = %d, KB = %d, KC = %d.' % (nmax, kb, kc))
    oka = parte_a(nmax, log)
    okb = parte_b(kb, log)
    okc = parte_c(kc, log)
    log('== Resumen')
    log('Parte A sin fallas: %s. Parte B sin fallas: %s. Parte C sin fallas: %s.' % (oka, okb, okc))
    log('Procesador total: %.1f s.' % (time.process_time() - t0))


if __name__ == '__main__':
    main()
