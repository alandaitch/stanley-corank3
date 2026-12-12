# Núcleo del verificador de la revisión de MEZCLA.md.
# Escrito desde los textos: TRES_MAS_UNO §1, BANDAS §1, SEGMENTOS §1 y RESULTADO §1-§2.
# No importa control_tres_mas_uno.py ni segmentos/mezcla.py.

from itertools import combinations
from math import comb
from collections import Counter
import random

# ---------------------------------------------------------------------------
# Formas alfa*w + beta*a. Una rebaja es una forma.
CERO, A, W, WA, W2 = (0, 0), (0, 1), (1, 0), (1, 1), (2, 0)
REBAJAS = [CERO, A, W, WA, W2]
NOMBRE = {CERO: '0', A: 'a', W: 'w', WA: 'w+a', W2: '2w'}
DESDE_NOMBRE = {v: k for k, v in NOMBRE.items()}


def resta(f, g):
    return (f[0] - g[0], f[1] - g[1])


def suma(f, g):
    return (f[0] + g[0], f[1] + g[1])


def no_positiva(f):
    """f <= 0 para todo w >= a >= 0: rayos (1,0) y (1,1)."""
    return f[0] <= 0 and f[0] + f[1] <= 0


def no_negativa(f):
    return no_positiva((-f[0], -f[1]))


def base(n, m, j, i):
    """b(j,i) = (n-1-j) w + (m-1-i) a."""
    return (n - 1 - j, m - 1 - i)


def valor(f, w, a):
    return f[0] * w + f[1] * a


# ---------------------------------------------------------------------------
# Cuadrícula: d[j][i], columna j en 0..n-1, fila i en 0..m-1; la fila m-1 es la de abajo.

def cuadricula_desde_texto(filas):
    """filas: lista de listas de nombres, fila 0 primero. Devuelve d[j][i]."""
    m = len(filas)
    n = len(filas[0])
    return [[DESDE_NOMBRE[filas[i][j]] for i in range(m)] for j in range(n)]


def texto(d):
    n, m = len(d), len(d[0])
    return '\n'.join(' '.join('%4s' % NOMBRE[d[j][i]] for j in range(n)) for i in range(m))


def revisar(d, r3p=False, r3pp=False, columnas_2w=None):
    """Controla las reglas de MEZCLA §1 en una cuadrícula única.

    r3p: permite (R3'); r3pp: permite (R3''); columnas_2w: si no es None,
    conjunto de columnas donde la fila de abajo admite 2w.
    Devuelve (errores, S, K, P): S columnas con 2w abajo, K columnas que usan (R3'),
    P filas de la columna n-1 que usan (R3'').
    """
    n, m = len(d), len(d[0])
    err = []
    S, K, P = set(), set(), set()
    for j in range(n):
        for i in range(m):
            x = d[j][i]
            if x not in REBAJAS:
                err.append(('rebaja', j, i))
                continue
            h = resta(base(n, m, j, i), x)
            if not no_negativa(h):
                err.append(('altura', j, i))
            if j < n - 1 and not no_positiva(resta(resta(x, d[j + 1][i]), W)):
                err.append(('R1', j, i))
            if i < m - 1 and not no_positiva(resta(resta(x, d[j][i + 1]), A)):
                err.append(('R2', j, i))
    for i in range(m):
        if d[n - 1][i] not in (CERO, A):
            err.append(('R4', n - 1, i))
    for j in range(n):
        x = d[j][m - 1]
        if x not in (CERO, W, W2):
            err.append(('R5', j, m - 1))
        if x == W2:
            S.add(j)
            if columnas_2w is not None and j not in columnas_2w:
                err.append(('R5col', j, m - 1))
    # (R3) pureza, con (R3') y (R3'') si se permiten.
    for j in range(n):
        for i in range(m):
            x = d[j][i]
            if x == CERO:
                continue
            h = resta(base(n, m, j, i), x)
            if h == (0, 0):
                continue
            ok = False
            if j < n - 1 and d[j + 1][i] == resta(x, W):
                ok = True
            if i < m - 1 and d[j][i + 1] == resta(x, A):
                ok = True
            if not ok and r3p and i == m - 1 and x == W and j <= n - 3:
                ok = True
                K.add(j)
            if not ok and r3pp and j == n - 1 and x == A and i <= m - 3:
                ok = True
                P.add(i)
            if not ok:
                err.append(('R3', j, i))
    if S & K:
        err.append(('SK', tuple(sorted(S & K))))
    return err, S, K, P


def conteo(d):
    c = Counter()
    for col in d:
        for x in col:
            c[x] += 1
    return c


def conteo_ok(d, H3, C, H, V):
    c = conteo(d)
    n, m = len(d), len(d[0])
    pedido = {W2: H3, WA: C, W: H3 + C + H, A: C + V}
    pedido[CERO] = n * m - sum(pedido.values())
    return all(c.get(k, 0) == v for k, v in pedido.items())


# ---------------------------------------------------------------------------
# Lema 1 (conversión).

def convertible(d, c, i):
    """Hipótesis del Lema 1 para el par en columnas c, c+1 y filas i, i+1."""
    n, m = len(d), len(d[0])
    if not (0 <= c < n - 1 and 0 <= i < m - 1):
        return False
    if (d[c][i], d[c + 1][i], d[c][i + 1], d[c + 1][i + 1]) != (W, CERO, W, CERO):
        return False
    if i >= 1 and d[c + 1][i - 1] == A:
        return False
    if i >= 1 and d[c][i - 1] == WA:
        return False
    if c >= 1 and d[c - 1][i] == W2:
        return False
    return True


def convertir(d, c, i):
    e = [col[:] for col in d]
    e[c][i] = WA
    e[c + 1][i] = A
    return e


# ---------------------------------------------------------------------------
# Ideales de orden en N^3.

def es_ideal(P):
    for p in P:
        for k in range(3):
            if p[k] > 0:
                q = list(p)
                q[k] -= 1
                if tuple(q) not in P:
                    return False, p
    return True, None


def maximales(P):
    out = []
    for p in P:
        maxi = True
        for k in range(3):
            q = list(p)
            q[k] += 1
            if tuple(q) in P:
                maxi = False
                break
        if maxi:
            out.append(p)
    return out


def es_puro(P, grado):
    for p in maximales(P):
        if sum(p) != grado:
            return False, p
    return True, None


def serie_de(P):
    c = Counter(sum(p) for p in P)
    if not c:
        return []
    top = max(c)
    return [c.get(i, 0) for i in range(top + 1)]


def simplice(d):
    return {(x, y, d0 - x - y) for d0 in range(d + 1) for x in range(d0 + 1) for y in range(d0 + 1 - x)}


# ---------------------------------------------------------------------------
# Serie de un espacio de un solo peso (BANDAS §1) y por soportes (Tutte).

def serie_bandas(npts, tamanos):
    """h_i = C(i+2,2) - sum_l C(i + s_l - npts + 2, 2), 0 <= i <= npts - 3; tamanos de rectas >= 3."""
    def c2(x):
        return comb(x, 2) if x >= 2 else 0
    return [c2(i + 2) - sum(c2(i + s - npts + 2) for s in tamanos) for i in range(npts - 2)]


# Polinomios: listas de enteros, coeficiente de u^k en la posición k.

def pmul(p, q):
    if not p or not q:
        return []
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                r[i + j] += x * y
    return r


def ppot(p, k):
    r = [1]
    for _ in range(k):
        r = pmul(r, p)
    return r


def padd(p, q, coef=1):
    r = list(p) + [0] * max(0, len(q) - len(p))
    for i, y in enumerate(q):
        r[i] += coef * y
    return r


def precortar(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def serie_esperada(n, m, lineas, w, a):
    """Serie del dual de la expansión ponderada.

    RESULTADO §2: u^M/(1-u)^3 sum_{S generador} (u^{-1}-1)^{|S|} sobre copias.
    Agrupando las copias por punto queda
    sum_{P de rango 3} u^{M - sum wt} (1-u)^{|P|-3} prod [wt].
    Agrupamos además por (r, s) = (|P cap Q|, |P cap T|).
    lineas: listas de puntos con tres o más puntos (Q = 0..n-1, T = n..n+m-1).
    """
    M = n * w + m * a
    caras = [(sum(1 for p in L if p < n), sum(1 for p in L if p >= n)) for L in lineas]
    tot = []
    pw = [1] * w
    pa = [1] * a
    for r in range(n + 1):
        for s in range(m + 1):
            if r + s < 3:
                continue
            N3 = comb(n, r) * comb(m, s) - sum(comb(q, r) * comb(t, s) for q, t in caras)
            if N3 == 0:
                continue
            term = [0] * (M - r * w - s * a) + [1]
            term = pmul(term, ppot([1, -1], r + s - 3))
            term = pmul(term, ppot(pw, r))
            term = pmul(term, ppot(pa, s))
            tot = padd(tot, term, N3)
    return precortar(tot)


def serie_un_peso(npts, lineas):
    """Lo mismo con un solo color y peso 1 (control de la fórmula de BANDAS)."""
    return serie_esperada(npts, 0, lineas, 1, 1)


# ---------------------------------------------------------------------------
# Espacios lineales.

def espacio(n, m, lineas):
    """Controla que las rectas (de 3 o más puntos) formen un espacio lineal
    sobre Q = 0..n-1 y T = n..n+m-1, y calcula datos."""
    N = n + m
    vistos = {}
    for k, L in enumerate(lineas):
        if len(set(L)) != len(L) or len(L) < 3 or min(L) < 0 or max(L) >= N:
            return None, 'recta mal formada %s' % (L,)
        for p, q in combinations(sorted(L), 2):
            if (p, q) in vistos:
                return None, 'el par %s está en dos rectas' % ((p, q),)
            vistos[(p, q)] = k
    # rango 3: no todos colineales
    todos = set(range(N))
    if any(set(L) == todos for L in lineas) or N < 3:
        return None, 'rango menor que tres'
    tipos = Counter()
    for L in lineas:
        r = sum(1 for p in L if p < n)
        s = len(L) - r
        if r >= 1 and s >= 1:
            tipos[(r, s)] += 1
    lq = [sorted(p for p in L if p < n) for L in lineas]
    lq = [L for L in lq if len(L) >= 3]
    lt = [sorted(p for p in L if p >= n) for L in lineas]
    lt = [L for L in lt if len(L) >= 3]
    datos = {
        'tipos': dict(tipos),
        'vector': (n, m, tipos[(3, 1)], tipos[(2, 2)], tipos[(2, 1)], tipos[(1, 2)]),
        'mixtas_ok': all(k in ((3, 1), (2, 2), (2, 1), (1, 2)) for k in tipos),
        'lineas_Q': lq,
        'lineas_T': lt,
        'L3': sum(1 for L in lq if len(L) == 3),
        'pavimento': all(len(L) <= 3 for L in lq),
        'rango_Q': rango_tres(n, lq),
        'rango_T': rango_tres(m, lt) if m >= 3 else None,
    }
    return datos, None


def rango_tres(npts, lineas):
    if npts < 3:
        return False
    return not any(len(L) == npts for L in lineas)


# ---------------------------------------------------------------------------
# Lema 5 (patrones de unidades), escrito desde MEZCLA §5.

def unidad(n, j):
    return (j, n - 3 - j, 0)


def lema5(n, L3, S, rng=None):
    """Devuelve G_Q^0 o None si faltan puntos. rng: elige al azar la clase mínima
    y los puntos borrados; sin rng, elige el primero en orden."""
    d = n - 3
    G = simplice(d)
    Aset = [p for p in G if sum(p) == d and p[2] >= 1]
    clases = {0: [], 1: [], 2: []}
    for p in Aset:
        clases[(p[1] - p[2]) % 3].append(p)
    minimo = min(len(v) for v in clases.values())
    candidatas = [r for r in range(3) if len(clases[r]) == minimo]
    R = rng.choice(candidatas) if rng else candidatas[0]
    S = set(S)
    X = {(x, d - 1 - x, 1) for x in S if x + 1 in S}
    for j in S:
        G.discard(unidad(n, j))
    libres = sorted(p for p in Aset if (p[1] - p[2]) % 3 != R and p not in X)
    falta = L3 - len(S)
    if falta < 0 or falta > len(libres):
        return None
    if rng:
        borrar = rng.sample(libres, falta)
    else:
        borrar = libres[:falta]
    for p in borrar:
        G.discard(p)
    return G


def controlar_GQ(n, L3, G, S, K):
    """Ideal de orden, puro de grado n-3, serie de Q pavimento, patrón de unidades."""
    d = n - 3
    ok, p = es_ideal(G)
    if not ok:
        return 'no es ideal en %s' % (p,)
    ok, p = es_puro(G, d)
    if not ok:
        return 'maximal %s de grado bajo' % (p,)
    serie = serie_de(G)
    pedida = [comb(i + 2, 2) for i in range(d + 1)]
    pedida[d] -= L3
    if serie != pedida:
        return 'serie %s, pedida %s' % (serie, pedida)
    for j in S:
        if unidad(n, j) in G:
            return 'contiene la unidad de %d en S' % j
    for j in K:
        if unidad(n, j) not in G:
            return 'omite la unidad de %d en K' % j
    return None


# ---------------------------------------------------------------------------
# G_T^0: cualquier ideal puro con la serie de T (búsqueda directa, m pequeño).

def ideal_puro_con_serie(h):
    """Busca un ideal puro en N^3 con serie h (h[e] en grado tope e)."""
    if not h:
        return set()
    e = len(h) - 1
    top = [p for p in simplice(e) if sum(p) == e]
    top.sort()
    for elec in combinations(top, h[e]):
        G = set()
        for p in elec:
            for x in range(p[0] + 1):
                for y in range(p[1] + 1):
                    for z in range(p[2] + 1):
                        G.add((x, y, z))
        if serie_de(G) == h:
            return G
    return None


def GT0_para(m, lineas_T):
    if m <= 2:
        return set()
    h = serie_bandas(m, [len(L) for L in lineas_T])
    return ideal_puro_con_serie(h)


# ---------------------------------------------------------------------------
# Ideal 3D (RESULTADO §1, TRES_MAS_UNO §1.1) para una cuadrícula única.

def ideal_3d(n, m, w, a, d, GQ0, GT0):
    W_, A_ = n * w, m * a
    P = set()
    for j in range(n):
        for i in range(m):
            h = valor(base(n, m, j, i), w, a) - valor(d[j][i], w, a)
            if h < 0:
                return None
            for x in range(j * w, (j + 1) * w):
                for z in range(i * a, (i + 1) * a):
                    for y in range(h):
                        P.add((x, y, z))
    for (x0, y0, z0) in GQ0:
        for x in range(x0 * w, (x0 + 1) * w):
            for y in range(y0 * w, (y0 + 1) * w):
                for z in range(z0 * w, (z0 + 1) * w):
                    P.add((x, y, z + A_))
    for (x0, y0, z0) in GT0:
        for x in range(x0 * a, (x0 + 1) * a):
            for y in range(y0 * a, (y0 + 1) * a):
                for z in range(z0 * a, (z0 + 1) * a):
                    P.add((x + W_, y, z))
    return P


def controlar_3d(n, m, lineas, w, a, d, GQ0, GT0):
    """Devuelve (None, tamaño) si el ideal es de orden, puro y con la serie exacta."""
    P = ideal_3d(n, m, w, a, d, GQ0, GT0)
    if P is None:
        return 'altura negativa', 0
    M = n * w + m * a
    ok, p = es_ideal(P)
    if not ok:
        return 'no es ideal en %s' % (p,), len(P)
    ok, p = es_puro(P, M - 3)
    if not ok:
        return 'maximal %s de grado %d < %d' % (p, sum(p), M - 3), len(P)
    s = serie_de(P)
    e = serie_esperada(n, m, lineas, w, a)
    if s != e:
        return 'serie distinta', len(P)
    return None, len(P)


PARES = [(1, 1), (2, 1), (3, 1), (3, 2), (4, 1), (5, 3), (6, 5), (7, 2)]
