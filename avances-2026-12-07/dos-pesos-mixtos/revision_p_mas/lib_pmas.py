# Revisión independiente del Teorema P+ (TEOREMA_P_MAS.md).
# Escrita desde el texto de la nota. No usa segmentos/p_mas.py ni
# segmentos/tablas_p_mas.py.
#
# Contenido:
#   - tabla de tipos de la §3, leída fila por fila;
#   - columnas L y R de un par, armadas con la geometría de DS′ (SEGMENTOS §2);
#   - acceso, salida, clase y enfrentamiento calculados sobre las columnas;
#   - la construcción de las §4 a §9, con una aserción por afirmación;
#   - un constructor propio de la cuadrícula de DS′ (n par) y un verificador
#     propio de las reglas locales para todo w >= a (SEGMENTOS §1).
import random
from collections import Counter

Z, A, A2, W, WA = 0, 1, 2, 3, 4
ALFA = (0, 0, 0, 1, 1)
BETA = (0, 1, 2, 0, 1)
NOM = ('0', 'A', '2A', 'W', 'WA')
INF = 10 ** 9
CLASE_TABLA = {'Z': 'A', 'Q': 'A', 'S': 'D', 'P': 'D', 'W': 'A', 'U-': 'A', 'U': 'A',
               'U1': 'A', 'Y': 'A', 'Y1': 'A', 'T': 'D', 'G': 'G', 'F': 'A'}


class Falla(Exception):
    """Una afirmación de la nota no se cumplió."""


def exige(cond, *info):
    if not cond:
        raise Falla(info)


def le0(al, be):
    """alfa*w + beta*a <= 0 para todo w >= a >= 1."""
    return al <= 0 and al + be <= 0


# ---------------------------------------------------------------------------
# §3. Tabla de tipos
# ---------------------------------------------------------------------------

_tabla = {}


def tipo(m, s, h, nu):
    """Fila de la tabla de la §3 para el estado (s, h, nu) con m filas.
    Devuelve None si el estado es prohibido. Lanza Falla si x < 0.
    Formato: (nombre, t, g, (cL, vL, zL), (cR, vR, zR), kappa)."""
    key = (m, s, h, nu)
    if key in _tabla:
        return _tabla[key]
    E = m - 2 * s - h
    x = E - nu
    exige(x >= 0 and min(s, h, nu) >= 0, 'x<0', key)
    res = None
    if not (x == 0 and nu % 2 == 1 and h == 0):
        r = x % 3
        if r == 0:
            q = x // 3
            if nu % 2 == 0:
                res = ('Z', 0, 0, (q, nu // 2, 0), (q, nu // 2, 0), 0)
            elif h >= 1:
                res = ('Q', 1, 0, (q, (nu - 1) // 2, 1), (q, (nu + 1) // 2, 0), 0)
            elif nu >= 3:
                res = ('S', 0, 0, (q - 1, (nu + 3) // 2, 0), (q + 1, (nu - 3) // 2, 0), 0)
            elif s >= 1:
                res = ('P', 0, 1, (q - 1, 2, 0), (q, 0, 0), 0)
            else:
                res = ('W', 0, 0, (q - 1, 1, 2), (q, 0, 1), 3)
        elif r == 1:
            a = (x - 1) // 3
            if h >= 1 and nu % 2 == 1:
                res = ('U-', 1, 0, (a, (nu + 1) // 2, 0), (a + 1, (nu - 1) // 2, 0), -1)
            elif h >= 1 and nu >= 2:
                res = ('U-', 1, 0, (a + 1, nu // 2 - 1, 0), (a, nu // 2 + 1, 0), -1)
            elif nu % 2 == 0:
                res = ('U', 0, 0, (a, nu // 2, 1), (a, nu // 2, 1), 2)
            else:
                res = ('U1', 0, 0, (a, (nu + 1) // 2, 0), (a, (nu - 1) // 2, 2), 2)
        else:
            b = (x - 2) // 3
            if nu >= 2 and nu % 2 == 0:
                res = ('Y', 0, 0, (b, nu // 2 + 1, 0), (b + 1, nu // 2 - 1, 1), 1)
            elif nu % 2 == 1:
                res = ('Y1', 0, 0, (b, (nu + 1) // 2, 1), (b + 1, (nu - 1) // 2, 0), 1)
            elif h >= 1:
                res = ('T', 1, 0, (b, 0, 2), (b + 1, 0, 0), 1)
            elif s >= 1:
                res = ('G', 0, 1, (b, 1, 0), (b, 0, 1), 1)
            else:
                res = ('F', 0, 0, (b, 0, 2), (b, 0, 2), 4)
    _tabla[key] = res
    return res


def nombre(m, st):
    ty = tipo(m, st[0], st[1], st[2])
    return 'PROH' if ty is None else ty[0]


def equis(m, st):
    return m - 2 * st[0] - st[1] - st[2]


# ---------------------------------------------------------------------------
# Columnas de un par con la geometría de DS′
# ---------------------------------------------------------------------------

def zona(alto, c, v, z, gam):
    col = []
    for _ in range(c):
        col += [A2, A, Z]
    for _ in range(v):
        col += [A, Z]
    col += [Z] * z
    if gam:
        col += [A2, A, Z]
    exige(len(col) == alto, 'altura de zona', alto, c, v, z, gam)
    return col


def columnas_par(m, s, h, t, g, L, R):
    """Columnas L y R de un par de DS′ (n par). L, R = (c, v, z).
    Lanza Falla si la zona choca con el frente o la altura no cierra."""
    exige(min(s, h) >= 0 and t in (0, 1) and g in (0, 1) and t <= h, 'datos', s, h, t, g)
    if g:
        exige(t == 0 and s >= 1, 'colgante sin S', s, t)
    ell = 2 * s + h
    exige(ell <= m, 'segmento largo', ell, m)
    E = m - ell
    seg, fre = [], []
    for ch in 'H' * t + 'S' * s + 'H' * (h - t):
        if ch == 'H':
            seg.append(W); fre.append(Z)
        else:
            seg += [WA, W]; fre += [A, Z]
    exige(min(L) >= 0 and min(R) >= 0, 'contenido negativo', L, R)
    colL = zona(E, L[0], L[1], L[2], 0) + seg
    zR = zona(E + t + 2 * g, R[0], R[1], R[2], g)
    colR = zR + fre[len(zR) - E:]
    for i in range(E, len(zR)):
        exige(zR[i] == fre[i - E], 'zona y frente chocan', i)
    exige(len(colL) == m and len(colR) == m, 'largo')
    return colL, colR


_cols = {}


def columnas_estado(m, st):
    key = (m,) + tuple(st)
    if key not in _cols:
        ty = tipo(m, *st)
        exige(ty is not None, 'estado prohibido', key)
        _cols[key] = columnas_par(m, st[0], st[1], ty[1], ty[2], ty[3], ty[4])
    return _cols[key]


def acceso(col):
    for b in range(0, len(col), 3):
        if col[b] == Z:
            return b // 3
    return INF


def filas_2a(col):
    return [i for i, x in enumerate(col) if x == A2]


def salida(col):
    f = filas_2a(col)
    if f == [3 * b for b in range(len(f))]:
        return len(f)
    return None


def enfrenta(colR, colL):
    """Toda 2a de colR tiene a su derecha (colL) una celda no nula."""
    return all(not (x == A2 and y == Z) for x, y in zip(colR, colL))


def clase_columnas(m, st):
    """Clase calculada sobre las columnas, sin la tabla."""
    colL, colR = columnas_estado(m, st)
    acc = acceso(colL)
    sal = salida(colR)
    if sal is not None:
        if sal <= acc:
            return 'A', acc, sal
        if sal == acc + 1:
            return 'D', acc, sal
        return 'X', acc, sal
    ty = tipo(m, *st)
    E = m - 2 * st[0] - st[1]
    cR = ty[4][0]
    if acc == INF and filas_2a(colR) == [3 * b for b in range(cR)] + [E - 1] and (E - 1) % 3 == 1:
        return 'G', acc, None
    return 'X', acc, None


def acepta(m, stG, stB):
    """El par B acepta al par G: L_B no es nula en las filas de 2a de R_G."""
    return enfrenta(columnas_estado(m, stG)[1], columnas_estado(m, stB)[0])


# ---------------------------------------------------------------------------
# Constructor propio de la cuadrícula de DS′ con n par, y verificador propio
# ---------------------------------------------------------------------------

def rejilla(sol):
    """Cuadrícula d[j][i] de una solución de DS′ con n par (sin es, ew, g_l)."""
    n, m = sol['n'], sol['m']
    exige(n % 2 == 0 and sol.get('es', 0) == 0 and sol.get('ew', 0) == 0 and sol.get('gl', 0) == 0,
          'n par sin es, ew ni g_l')
    d = []
    for k in range(n // 2):
        L, R = 2 * k, 2 * k + 1
        exige(sol['gam'][L] == 0 and sol['gam'][R] == sol['g'][k], 'gamma')
        colL, colR = columnas_par(m, sol['s'][k], sol['h'][k], sol['t'][k], sol['g'][k],
                                  (sol['c'][L], sol['v'][L], sol['z'][L]),
                                  (sol['c'][R], sol['v'][R], sol['z'][R]))
        d += [colL, colR]
    if sol['gam'][n - 1]:
        exige(sol['v'][n - 1] == 0 and sol['z'][n - 1] == 0, 'regla de la última columna')
    return d


def conteos(sol):
    C = sum(sol['s'])
    H = sum(sol['h'])
    V3 = sum(sol['c']) + sum(sol['gam'])
    V = sum(sol['v']) - sum(sol['g'])
    return H, C, V, V3


def verifica(d):
    """Reglas locales para todo w >= a (CUADRADOS_UNO_TRES §1, SEGMENTOS §1),
    sin unidades de G_Q^0 ni de G_T^0 salvo las 2a de la última columna en las
    filas 3b, b < c'. Devuelve la lista de fallas."""
    n, m = len(d), len(d[0])
    fallas = []
    f2 = [i for i in range(m) if d[n - 1][i] == A2]
    if f2 != [3 * b for b in range(len(f2))]:
        fallas.append(('borde_col_2a', f2))
    for j in range(n):
        for i in range(m):
            x = d[j][i]
            al, be = ALFA[x], BETA[x]
            bal, bbe = n - 1 - j, m - 1 - i
            if not le0(al - bal, be - bbe):
                fallas.append(('d>b', j, i))
            if j < n - 1:
                y = d[j + 1][i]
                if not le0(al - ALFA[y] - 1, be - BETA[y]):
                    fallas.append(('mono_h', j, i))
            if i < m - 1:
                y = d[j][i + 1]
                if not le0(al - ALFA[y], be - BETA[y] - 1):
                    fallas.append(('mono_v', j, i))
            if i == m - 1 and not le0(al - 1, be):
                fallas.append(('borde_fila', j, i))
            if j == n - 1 and x != A2 and not le0(al, be - 1):
                fallas.append(('borde_col', j, i))
            if x != Z and not (al == bal and be == bbe):
                ok = False
                if j < n - 1:
                    y = d[j + 1][i]
                    ok = ok or (al - ALFA[y] == 1 and be - BETA[y] == 0)
                if i < m - 1:
                    y = d[j][i + 1]
                    ok = ok or (al - ALFA[y] == 0 and be - BETA[y] == 1)
                if not ok:
                    fallas.append(('pureza', j, i, NOM[x]))
    return fallas


def multiconjunto(d):
    cnt = Counter()
    for col in d:
        for x in col:
            if x != Z:
                cnt[x] += 1
    return cnt


def multiconjunto_M(H, C, V, V3):
    return Counter({k: v for k, v in {W: H + C, A: V + C + V3, WA: C, A2: V3}.items() if v})


def dibuja(d):
    n, m = len(d), len(d[0])
    return '\n'.join(' '.join('%2s' % NOM[d[j][i]] for j in range(n)) for i in range(m))


# ---------------------------------------------------------------------------
# §4 a §9. La construcción
# ---------------------------------------------------------------------------

def delta_q(m, q):
    k, h, v, x = q
    return m - h - 2 * k - 2 * v - 3 * x


def clase_punto(q):
    return (q[0] % 2, q[1] % 2)


def parejas_por_clase(puntos, modo, rng):
    """Paso 1. Devuelve (regulares, cruzados). regulares: lista de pares de
    índices; cruzados: None o (A, B) con A = (i11, i10), B = (i01, i00)."""
    por = {(0, 0): [], (0, 1): [], (1, 0): [], (1, 1): []}
    for i, q in enumerate(puntos):
        por[clase_punto(q)].append(i)
    resto = {}
    regulares = []
    for cl, lst in por.items():
        lst = sorted(lst, key=lambda i: puntos[i]) if modo in ('orden', 'inverso') else list(lst)
        if modo == 'inverso':
            lst.reverse()
        if modo == 'azar':
            rng.shuffle(lst)
        if len(lst) % 2:
            resto[cl] = lst.pop()
        regulares += [(lst[2 * r], lst[2 * r + 1]) for r in range(len(lst) // 2)]
    exige(len(resto) in (0, 4), 'sobran', sorted(resto))
    cruz = None
    if resto:
        cruz = ((resto[(1, 1)], resto[(1, 0)]), (resto[(0, 1)], resto[(0, 0)]))
    return regulares, cruz


def todas_las_parejas(puntos):
    """Toda forma distinta de armar las parejas del Paso 1 (por índices)."""
    por = {(0, 0): [], (0, 1): [], (1, 0): [], (1, 1): []}
    for i, q in enumerate(puntos):
        por[clase_punto(q)].append(i)

    def emparejamientos(lst):
        if not lst:
            yield []
            return
        a = lst[0]
        for r in range(1, len(lst)):
            resto = lst[1:r] + lst[r + 1:]
            for e in emparejamientos(resto):
                yield [(a, lst[r])] + e

    def opciones(lst):
        if len(lst) % 2 == 0:
            for e in emparejamientos(lst):
                yield e, None
        else:
            for r in range(len(lst)):
                for e in emparejamientos(lst[:r] + lst[r + 1:]):
                    yield e, lst[r]

    clases = [(0, 0), (0, 1), (1, 0), (1, 1)]
    impares = sum(len(por[c]) % 2 for c in clases)
    exige(impares in (0, 4), 'sobran')

    def rec(ic):
        if ic == 4:
            yield [], {}
            return
        for e, sob in opciones(por[clases[ic]]):
            for e2, s2 in rec(ic + 1):
                d = dict(s2)
                if sob is not None:
                    d[clases[ic]] = sob
                yield e + e2, d

    for regs, sob in rec(0):
        cruz = None
        if sob:
            cruz = ((sob[(1, 1)], sob[(1, 0)]), (sob[(0, 1)], sob[(0, 0)]))
        yield regs, cruz


def kappa(m, st):
    ty = tipo(m, *st)
    exige(ty is not None, 'prohibido', st)
    return ty[5]


KAPPA_G = {('T2', 'Y1'): 2, ('T3', 'T'): 2, ('T3', 'U'): 3, ('T5', 'U'): 3, ('TC', 'U-'): 0,
           ('T5', 'U1'): 3, ('T3', 'Q'): 1, ('T5', 'Q'): 1, ('T2', 'W'): 4}


def es_flexible(st):
    return st[1] >= 1 or st[2] >= 1


def construir(n, m, puntos, rng=None, parejas='orden', opcion_primero=0, eleccion='primero',
              empates='estable', parejas_dadas=None, ev=None):
    """Construcción de la nota. Devuelve (sol, eventos). Lanza Falla si alguna
    afirmación de la nota no se cumple."""
    if rng is None:
        rng = random.Random(0)
    if ev is None:
        ev = Counter()
    exige(n % 2 == 0 and len(puntos) == n, 'n')
    p = n // 2
    for q in puntos:
        exige(min(q) >= 0 and delta_q(m, q) >= 0, 'punto', q)
    C2 = sum(q[0] for q in puntos)
    H2 = sum(q[1] for q in puntos)
    V = sum(q[2] for q in puntos)
    V3 = sum(q[3] for q in puntos)
    exige(C2 % 2 == 0 and H2 % 2 == 0 and H2 // 2 + V >= 1, 'hipótesis')
    C, H = C2 // 2, H2 // 2
    Delta = n * m - 2 * H - 4 * C - 2 * V - 3 * V3
    exige(Delta == sum(delta_q(m, q) for q in puntos), 'Delta')

    # Paso 1
    if parejas_dadas is not None:
        regulares, cruz = parejas_dadas
    else:
        regulares, cruz = parejas_por_clase(puntos, parejas, rng)
    estados = []  # [s, h, nu]
    Dt = []       # holgura del par, para el control del Paso 2
    for (i1, i2) in regulares:
        q1, q2 = puntos[i1], puntos[i2]
        exige(clase_punto(q1) == clase_punto(q2), 'clase')
        st = [(q1[0] + q2[0]) // 2, (q1[1] + q2[1]) // 2, q1[2] + q2[2]]
        x = equis(m, st)
        X, D = q1[3] + q2[3], delta_q(m, q1) + delta_q(m, q2)
        exige(2 * x - 3 * X == D, 'holgura regular')
        exige(x >= 0, 'x regular')
        # Lema D
        ty = tipo(m, *st)
        exige(ty is not None, 'Lema D: regular prohibido', q1, q2)
        exige(ty[5] <= D, 'Lema D: kappa > D', q1, q2, ty[0])
        ev['par_regular'] += 1
        estados.append(st)
        Dt.append(D)
    if cruz is not None:
        ev['cruzados'] += 1
        (a1, a2), (b1, b2) = cruz
        qa1, qa2, qb1, qb2 = puntos[a1], puntos[a2], puntos[b1], puntos[b2]
        exige(clase_punto(qa1) == (1, 1) and clase_punto(qa2) == (1, 0), 'clase A')
        exige(clase_punto(qb1) == (0, 1) and clase_punto(qb2) == (0, 0), 'clase B')
        sA, HA, nA = (qa1[0] + qa2[0]) // 2, qa1[1] + qa2[1], qa1[2] + qa2[2]
        sB, HB, nB = (qb1[0] + qb2[0]) // 2, qb1[1] + qb2[1], qb1[2] + qb2[2]
        exige(HA % 2 == 1 and HB % 2 == 1, 'cruzados impares')
        XA, DA = qa1[3] + qa2[3], delta_q(m, qa1) + delta_q(m, qa2)
        XB, DB = qb1[3] + qb2[3], delta_q(m, qb1) + delta_q(m, qb2)
        opciones = {}
        for op in (0, 1):
            hA = (HA + 1) // 2 if op == 0 else (HA - 1) // 2
            hB = (HB - 1) // 2 if op == 0 else (HB + 1) // 2
            stA, stB = [sA, hA, nA], [sB, hB, nB]
            xA, xB = equis(m, stA), equis(m, stB)
            exige(xA >= 0 and xB >= 0, 'x cruzado')
            DtA, DtB = 2 * xA - 3 * XA, 2 * xB - 3 * XB
            techoD = DA if op == 0 else DB
            exige(DtA == (DA - 1 if op == 0 else DA + 1), 'holgura A')
            exige(DtB == (DB + 1 if op == 0 else DB - 1), 'holgura B')
            tyA, tyB = tipo(m, *stA), tipo(m, *stB)
            exige(tyA is not None and tyB is not None, 'Lema X: cruzado prohibido')
            piso, techo = ((stB, tyB, DtB), (stA, tyA, DtA)) if op == 0 else ((stA, tyA, DtA), (stB, tyB, DtB))
            # Lema X (1) y (2)
            exige(piso[1][5] <= piso[2], 'Lema X(1)', piso)
            if techo[1][5] > techo[2]:
                exige(techoD == 0 and techo[0][2] == 0, 'Lema X(2)', techo)
            falla = tyA[5] + tyB[5] > DtA + DtB
            opciones[op] = (stA, stB, DtA, DtB, falla)
        orden_ops = (0, 1) if opcion_primero == 0 else (1, 0)
        elegido = None
        for op in orden_ops:
            if not opciones[op][4]:
                elegido = op
                break
        if elegido is None:
            # Lema X (3)
            ev['doble_falla'] += 1
            stA, stB, DtA, DtB, _ = opciones[0]
            exige(DA == 0 and DB == 0 and nA == 0 and nB == 0, 'Lema X(3): D y nu')
            exige(equis(m, stA) % 3 == 1 and equis(m, stB) % 3 == 2 and equis(m, stB) >= 2,
                  'Lema X(3): clases de x')
            exige(stA[0] >= 1, 'Lema X(3): s_A')
            stA = [stA[0] - 1, stA[1], stA[2]]
            stB = [stB[0] + 1, stB[1], stB[2]]
            exige(equis(m, stB) >= 0, 'Lema X(3): x_B')
            exige(nombre(m, stA) == 'Z' and nombre(m, stB) == 'Z', 'Lema X(3): tipos',
                  nombre(m, stA), nombre(m, stB))
            exige(0 <= DtA + DtB, 'Lema X(3): holgura')
        else:
            ev['opcion_%d' % elegido] += 1
            stA, stB, DtA, DtB, _ = opciones[elegido]
        estados += [stA, stB]
        Dt += [DtA, DtB]
    exige(len(estados) == p, 'p pares')
    exige(sum(Dt) == Delta, 'suma de holguras')
    exige(sum(kappa(m, st) for st in estados) <= Delta, 'Paso 2: suma de kappa')
    for st in estados:
        exige(equis(m, st) >= 0, 'x >= 0')

    def suma_kappa():
        return sum(kappa(m, st) for st in estados)

    def invariantes():
        exige(sum(st[0] for st in estados) == C and sum(st[1] for st in estados) == H
              and sum(st[2] for st in estados) == V, 'C, H, V')
        for st in estados:
            exige(min(st) >= 0 and equis(m, st) >= 0, 'x', st)
            exige(tipo(m, *st) is not None, 'estado prohibido', st)

    def elegir(lst):
        return lst[0] if eleccion == 'primero' else rng.choice(lst)

    def de_clase(cl):
        return [i for i, st in enumerate(estados) if CLASE_TABLA[nombre(m, st)] == cl]

    # Paso 3: M1
    while len(de_clase('G')) >= 2:
        gs = de_clase('G')
        if eleccion == 'primero':
            i1, i2 = gs[0], gs[1]
        else:
            i1, i2 = rng.sample(gs, 2)
        exige(kappa(m, estados[i1]) + kappa(m, estados[i2]) == 2, 'M1 kappa antes')
        estados[i1][0] -= 1
        estados[i2][0] += 1
        exige(nombre(m, estados[i1]) == 'U' and nombre(m, estados[i2]) == 'Z', 'M1 tipos')
        exige(kappa(m, estados[i1]) + kappa(m, estados[i2]) == 2, 'M1 kappa')
        invariantes()
        ev['M1'] += 1

    # Paso 4: Lema F
    def paso4():
        while len(de_clase('D')) >= 2:
            ds = de_clase('D')
            if eleccion == 'primero':
                i1, i2 = ds[0], ds[1]
            else:
                i1, i2 = rng.sample(ds, 2)
            t1, t2 = nombre(m, estados[i1]), nombre(m, estados[i2])
            e1, e2 = estados[i1], estados[i2]
            k_antes = kappa(m, e1) + kappa(m, e2)
            par = (t1, t2)
            if par == ('T', 'T'):
                e1[1] -= 1; e2[1] += 1
                esperado = ('Z', 'U'); dk = (2, 2)
            elif par in (('T', 'S'), ('S', 'T'), ('T', 'P'), ('P', 'T')):
                eT, eO = (e1, e2) if t1 == 'T' else (e2, e1)
                eO[2] -= 1; eT[2] += 1
                esperado_o = 'U'; esperado_t = 'U-'
                exige(nombre(m, eO) == esperado_o and nombre(m, eT) == esperado_t, 'Lema F tipos', par,
                      nombre(m, eO), nombre(m, eT))
                esperado = None; dk = (1, 1)
            elif par == ('S', 'S'):
                e1[2] -= 3; e2[2] += 3
                esperado = ('Z', 'Z'); dk = (0, 0)
            elif par in (('S', 'P'), ('P', 'S')):
                eS, eP = (e1, e2) if t1 == 'S' else (e2, e1)
                eS[2] -= 3; eP[2] += 3
                exige(nombre(m, eS) == 'Z' and nombre(m, eP) == 'Z', 'Lema F tipos', par)
                exige(eP[2] == 4, 'Lema F: P queda con nu = 4')
                esperado = None; dk = (0, 0)
            elif par == ('P', 'P'):
                e1[2] -= 1; e1[0] -= 1
                e2[2] += 1; e2[0] += 1
                esperado = ('Z', 'Z'); dk = (0, 0)
            else:
                raise Falla('Lema F: par no previsto', par)
            invariantes()
            if esperado is not None:
                exige((nombre(m, e1), nombre(m, e2)) == esperado, 'Lema F tipos', par,
                      nombre(m, e1), nombre(m, e2))
            k_desp = kappa(m, e1) + kappa(m, e2)
            exige(k_antes == dk[0] and k_desp == dk[1], 'Lema F kappa', par, k_antes, k_desp)
            for e in (e1, e2):
                exige(CLASE_TABLA[nombre(m, e)] == 'A', 'Lema F: queda D o G', par, nombre(m, e))
            ev['F_' + ''.join(sorted(par))] += 1

    paso4()

    # Paso 5: Lema G
    gs = de_clase('G')
    movio = False
    if gs:
        exige(len(gs) == 1, 'Paso 5: más de un G')
        iG = gs[0]
        aceptantes = [i for i in range(p) if i != iG and acepta(m, estados[iG], estados[i])]
        exige(not acepta(m, estados[iG], estados[iG]), 'G se acepta a sí mismo')
        if aceptantes:
            ev['G_con_aceptante'] += 1
        else:
            flex = [i for i in range(p) if es_flexible(estados[i])]
            exige(flex, 'Paso 5: no hay par flexible')
            exige(iG not in flex, 'G flexible')
            j = elegir(flex)
            eG, ej = estados[iG], estados[j]
            sj, hj, nj = ej
            xj = equis(m, ej)
            tj = nombre(m, ej)
            antes = suma_kappa()
            kj_antes = kappa(m, ej)
            exige(eG[1] == 0 and eG[2] == 0 and eG[0] >= 1 and equis(m, eG) % 3 == 2, 'estado G')
            if sj >= 1:
                mov = 'T4'; ej[0] -= 1; eG[0] += 1
                esp_G, esp_j = 'Z', None
            elif nj >= 2 and not (hj == 0 and nj == 2 and xj % 3 == 0):
                mov = 'T1'; ej[2] -= 2; eG[2] += 2
                esp_G, esp_j = 'Z', None
            elif hj == 0 and nj == 2 and xj % 3 == 0:
                raise Falla('Lema G: fila (0,0,2) sin aceptar', ej, eG)
            elif nj == 1 and xj % 3 == 2:
                exige(tj == 'Y1', 'Lema G: etiqueta Y1', tj)
                mov = 'T2'; ej[2] -= 1; eG[2] += 1
                esp_G, esp_j = 'U1', 'Z'
            elif nj == 0 and xj % 3 == 2:
                exige(tj == 'T', 'Lema G: etiqueta T', tj)
                mov = 'T3'; ej[1] -= 1; eG[1] += 1
                esp_G, esp_j = 'U', 'Z'
            elif nj == 0 and xj % 3 == 1 and hj >= 2:
                exige(tj == 'U', 'Lema G: etiqueta U', tj)
                mov = 'T3'; ej[1] -= 1; eG[1] += 1
                esp_G, esp_j = 'U', 'T'
            elif nj == 0 and xj % 3 == 1 and hj == 1:
                exige(tj == 'U', 'Lema G: etiqueta U', tj)
                mov = 'T5'; eG[0] -= 1; ej[0] += 1
                esp_G, esp_j = 'U', 'T'
            elif nj == 1 and xj % 3 == 1 and hj >= 1:
                exige(tj == 'U-', 'Lema G: etiqueta U-', tj)
                mov = 'TC'; ej[1] -= 1; eG[1] += 1; eG[0] -= 1; ej[0] += 1
                esp_G, esp_j = 'Z', ('Q' if hj >= 2 else 'P')
            elif nj == 1 and xj % 3 == 1 and hj == 0:
                exige(tj == 'U1', 'Lema G: etiqueta U1', tj)
                mov = 'T5'; eG[0] -= 1; ej[0] += 1
                esp_G, esp_j = 'U', 'Y1'
            elif nj == 1 and xj % 3 == 0 and hj >= 2:
                exige(tj == 'Q', 'Lema G: etiqueta Q', tj)
                mov = 'T3'; ej[1] -= 1; eG[1] += 1
                esp_G, esp_j = 'U', 'U-'
            elif nj == 1 and xj % 3 == 0 and hj == 1:
                exige(tj == 'Q', 'Lema G: etiqueta Q', tj)
                mov = 'T5'; eG[0] -= 1; ej[0] += 1
                esp_G, esp_j = 'U', 'U-'
            elif nj == 1 and xj % 3 == 0 and hj == 0:
                exige(tj == 'W', 'Lema G: etiqueta W', tj)
                mov = 'T2'; ej[2] -= 1; eG[2] += 1
                esp_G, esp_j = 'U1', 'U'
            elif nj == 0 and xj % 3 == 0:
                raise Falla('Lema G: Z con nu = 0 sin aceptar', ej, eG)
            else:
                raise Falla('Lema G: sin fila', ej)
            invariantes()
            exige(nombre(m, eG) == esp_G, 'Lema G: G queda', mov, nombre(m, eG), esp_G)
            if esp_j is not None:
                exige(nombre(m, ej) == esp_j, 'Lema G: j queda', mov, tj, nombre(m, ej), esp_j)
                exige(suma_kappa() == antes, 'Lema G: kappa', mov)
                kpar = kappa(m, eG) + kappa(m, ej)
                exige(kpar == KAPPA_G[(mov, tj)] and 1 + kj_antes == kpar, 'Lema G: columna kappa',
                      mov, tj, kpar)
            else:
                dkj = kappa(m, ej) - kj_antes
                exige(dkj in (1, -2), 'Lema G: salto de kappa_j', mov, tj, nombre(m, ej), dkj)
                exige(suma_kappa() - antes in (0, -3), 'Lema G: suma de kappa', mov)
                exige(equis(m, ej) >= 2, 'Lema G: x_j >= 2')
            exige(nombre(m, ej) != 'G', 'Lema G: j queda G')
            exige(CLASE_TABLA[nombre(m, eG)] == 'A', 'Lema G: G queda con déficit o G')
            ev['G_' + mov] += 1
            ev['G_%s_%s' % (mov, tj)] += 1
            movio = True
    if movio:
        paso4()

    # Lema N
    invariantes()
    gs, ds = de_clase('G'), de_clase('D')
    exige(len(gs) <= 1 and len(ds) <= 1, 'Lema N: cantidades', len(gs), len(ds))
    exige(suma_kappa() <= Delta, 'Lema N: suma de kappa')
    if gs:
        exige(any(acepta(m, estados[gs[0]], estados[i]) for i in range(p) if i != gs[0]),
              'Lema N: G sin aceptante')
    # La clase de la tabla coincide con la de las columnas
    for st in estados:
        cl, acc, sal = clase_columnas(m, st)
        exige(cl == CLASE_TABLA[nombre(m, st)], 'clase', st, cl, nombre(m, st))

    # Lema O: orden
    def clave(i):
        cl, acc, sal = clase_columnas(m, estados[i])
        return sal if cl == 'A' else acc + 0.5

    sinG = [i for i in range(p) if not gs or i != gs[0]]
    if empates == 'azar':
        rng.shuffle(sinG)
    sinG.sort(key=clave)
    orden = list(sinG)
    if gs:
        iG = gs[0]
        pos = next(r for r, i in enumerate(orden) if acepta(m, estados[iG], estados[i]))
        orden.insert(pos, iG)
        ev['G_en_orden'] += 1
    exige(len(orden) == p, 'orden')
    for r in range(p - 1):
        i, j = orden[r], orden[r + 1]
        exige(enfrenta(columnas_estado(m, estados[i])[1], columnas_estado(m, estados[j])[0]),
              'Lema O: R no enfrenta a la L siguiente', estados[i], estados[j])
    ult = estados[orden[-1]]
    exige(nombre(m, ult) != 'G', 'Lema O: G al final')
    tyu = tipo(m, *ult)
    exige(tyu[2] == 0 or tyu[0] == 'P', 'última columna con colgante')
    if tyu[0] == 'P':
        exige(tyu[4][1] == 0 and tyu[4][2] == 0, 'P con v_R = z_R = 0')
        ev['P_ultimo'] += 1

    # Disposición canónica
    sol = dict(n=n, m=m, s=[], h=[], t=[], g=[], c=[], v=[], z=[], gam=[], es=0, ew=0, gl=0)
    kap = 0
    for i in orden:
        st = estados[i]
        ty = tipo(m, *st)
        nm, t, g, Lc, Rc, k_ = ty
        sol['s'].append(st[0]); sol['h'].append(st[1]); sol['t'].append(t); sol['g'].append(g)
        sol['c'] += [Lc[0], Rc[0]]; sol['v'] += [Lc[1], Rc[1]]; sol['z'] += [Lc[2], Rc[2]]
        sol['gam'] += [0, g]
        kap += k_
        # identidad 3T = 2x - kappa
        T = Lc[0] + Rc[0] + g
        exige(3 * T == 2 * equis(m, st) - (Lc[2] + Rc[2] - t), 'identidad 3T')
        exige(k_ == Lc[2] + Rc[2] - t, 'kappa de la tabla')
        ev['tipo_' + nm] += 1
    Tmax = sum(sol['c']) + sum(sol['gam'])
    exige(3 * (Tmax - V3) == Delta - kap and Tmax - V3 >= 0, '§8 cuenta', Tmax, V3, Delta, kap)
    exige(conteos(sol) == (H, C, V, Tmax), 'conteos de la disposición')

    # Validez de la disposición máxima (antes de la quita)
    d0 = rejilla(sol)
    exige(not verifica(d0), 'disposición máxima inválida', verifica(d0)[:3])

    # §9: quita
    falta = Tmax - V3
    ev['quita_total'] += falta

    def soltar(jR):
        k = jR // 2
        jL = jR - 1
        exige(sol['gam'][jR] == 1 and sol['g'][k] == 1, 'soltar sin colgante')
        exige(sol['v'][jL] >= 1, 'soltar: L sin vertical')
        sol['gam'][jR] = 0; sol['g'][k] = 0
        sol['z'][jR] += 1
        sol['v'][jL] -= 1; sol['z'][jL] += 2
        ev['colgante_soltado'] += 1

    for j in range(n):
        if falta == 0:
            break
        if j == n - 1 and sol['gam'][j]:
            soltar(j); falta -= 1
            ev['soltar_ultima'] += 1
        while falta > 0 and sol['c'][j] > 0:
            sol['c'][j] -= 1; sol['z'][j] += 3; falta -= 1
        if falta > 0 and sol['gam'][j]:
            soltar(j); falta -= 1
    exige(falta == 0, 'quita incompleta')
    exige(conteos(sol) == (H, C, V, V3), 'conteos finales', conteos(sol), (H, C, V, V3))
    return sol, ev


def construir_y_verificar(n, m, puntos, **kw):
    """Construye, arma la cuadrícula propia y la verifica. Devuelve (sol, d, eventos)."""
    sol, ev = construir(n, m, puntos, **kw)
    d = rejilla(sol)
    H, C, V, V3 = conteos(sol)
    exige(multiconjunto(d) == multiconjunto_M(H, C, V, V3), 'multiconjunto')
    exige(all(not (d[j][i] == A2 and d[j + 1][i] == Z) for j in range(n - 1) for i in range(m)),
          'regla de enfrentamiento')
    f = verifica(d)
    exige(not f, 'cuadrícula inválida', f[:4])
    return sol, d, ev
