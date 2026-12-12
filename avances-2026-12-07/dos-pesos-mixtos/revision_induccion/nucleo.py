"""Núcleo del verificador propio de la revisión de INDUCCION.md.

Escrito desde el texto de MEZCLA.md, §1, y de INDUCCION.md, §1. No usa el código
de segmentos/. Las rebajas son formas alfa*w + beta*a, como pares (alfa, beta).

Contenido:
- reglas (R1) a (R5), (R3') y alturas, para todo w >= a >= 1;
- verificador de cuadrículas relajadas y de ejes partidos con sigma = 0;
- el mismo verificador por columnas, sobre texto y con caché, para archivos grandes;
- h3max por programación dinámica, con una tabla para todo (C, V) y por fuerza bruta;
- la región R_m(n) de INDUCCION, §1, como lista y como generador, y claves enteras;
- el Lema 6 de INDUCCION: o(n) y el descarte;
- búsqueda exacta propia de cuadrículas relajadas, de derecha a izquierda;
- serie de Hilbert del dual de la expansión ponderada, por bases (polinomio de Tutte);
- ideal 3D de una cuadrícula única, controles de ideal, pureza y serie;
- G_Q^0 del Lema 5 de MEZCLA y G_T^0 por búsqueda.
"""
from itertools import combinations, combinations_with_replacement, product
from math import comb

# ------------------------------------------------------------------ formas

CERO, A_, W_, WA, DW = (0, 0), (0, 1), (1, 0), (1, 1), (2, 0)
TIPOS = (CERO, A_, W_, WA, DW)
NOMBRE = {CERO: '0', A_: 'a', W_: 'w', WA: 'w+a', DW: '2w'}
# Codificación entera que usa segmentos/mezcla.py (lista TIP de ese archivo).
DE_ENTERO = {0: CERO, 1: A_, 2: W_, 3: WA, 4: DW}


def suma(f, g):
    return (f[0] + g[0], f[1] + g[1])


def resta(f, g):
    return (f[0] - g[0], f[1] - g[1])


def no_positiva(f):
    """f = A w + B a <= 0 para todo w >= a >= 1. Equivale a A <= 0 y A + B <= 0."""
    A, B = f
    return A <= 0 and A + B <= 0


def no_negativa(f):
    return no_positiva((-f[0], -f[1]))


def menor_igual(f, g):
    return no_positiva(resta(f, g))


def altura(n, m, j, i, d):
    """Altura de la celda (j, i) como forma: (n-1-j) w + (m-1-i) a - d."""
    return (n - 1 - j - d[0], m - 1 - i - d[1])


def permitido(n, m, j, i, d):
    """Altura >= 0, (R4) en la columna n-1 y (R5) en la fila de abajo."""
    if not no_negativa(altura(n, m, j, i, d)):
        return False
    if j == n - 1 and d not in (CERO, A_):
        return False
    if i == m - 1 and d not in (CERO, W_, DW):
        return False
    return True


def r1(d_izq, d_der):
    """(R1): d(j, i) - d(j + 1, i) <= w."""
    return menor_igual(d_izq, suma(d_der, W_))


def r2(d_arr, d_aba):
    """(R2): d(j, i) - d(j, i + 1) <= a."""
    return menor_igual(d_arr, suma(d_aba, A_))


def pura(n, m, j, i, d, der, aba, unidad):
    """(R3) con (R3'): der y aba son las rebajas vecinas (None si no hay).
    unidad dice si G_Q^0 contiene la unidad de la columna j."""
    if d == CERO or altura(n, m, j, i, d) == (0, 0):
        return True
    if der is not None and der == resta(d, W_):
        return True
    if aba is not None and aba == resta(d, A_):
        return True
    return i == m - 1 and d == W_ and j <= n - 3 and unidad


# ------------------------------------------------------------------ verificador

def verifica(n, m, filas, v=None):
    """filas[i][j] es la forma de la celda (j, i); la fila m-1 es la de abajo.
    Controla alturas, (R1) a (R5), (R3') y, si se da v, el conteo.
    Devuelve (S, K): columnas con 2w abajo y columnas j <= n-3 con w abajo."""
    assert len(filas) == m and all(len(f) == n for f in filas)
    S = {j for j in range(n) if filas[m - 1][j] == DW}
    K = {j for j in range(n) if filas[m - 1][j] == W_ and j <= n - 3}
    for i in range(m):
        for j in range(n):
            d = filas[i][j]
            assert d in TIPOS, ('tipo', j, i, d)
            assert permitido(n, m, j, i, d), ('altura, R4 o R5', j, i, d)
            der = filas[i][j + 1] if j + 1 < n else None
            aba = filas[i + 1][j] if i + 1 < m else None
            if der is not None:
                assert r1(d, der), ('R1', j, i)
            if aba is not None:
                assert r2(d, aba), ('R2', j, i)
            assert pura(n, m, j, i, d, der, aba, j in K), ('R3', j, i)
    assert not (S & K)
    assert all(j <= n - 3 for j in S)
    if v is not None:
        cuenta = {t: sum(f.count(t) for f in filas) for t in TIPOS}
        _, _, H3, C, H, V = v
        assert (cuenta[DW], cuenta[WA], cuenta[W_], cuenta[A_]) == (H3, C, H3 + C + H, C + V), \
            ('conteo', cuenta, v)
        assert len(S) <= H3
    return S, K


def _columna(n, m, j, col, der):
    """Las reglas de verifica en la columna j: alturas, (R1) a (R5), (R3') y 2w abajo.
    col y der son cadenas de dígitos 0 a 4, de arriba abajo. der es None si j = n - 1."""
    ds = [DE_ENTERO[int(c)] for c in col]
    dd = [DE_ENTERO[int(c)] for c in der] if der is not None else None
    unidad = ds[m - 1] == W_ and j <= n - 3          # j está en K
    for i in range(m):
        d = ds[i]
        assert permitido(n, m, j, i, d), ('altura, R4 o R5', j, i, d)
        de = dd[i] if dd is not None else None
        ab = ds[i + 1] if i + 1 < m else None
        if de is not None:
            assert r1(d, de), ('R1', j, i)
        if ab is not None:
            assert r2(d, ab), ('R2', j, i)
        assert pura(n, m, j, i, d, de, ab, unidad), ('R3', j, i)
    assert ds[m - 1] != DW or j <= n - 3, ('2w abajo con j > n - 3', j)


DIGITOS = frozenset('01234')


def verifica_texto(n, m, filas, v=None, cache=None):
    """Los controles de verifica, con las filas como cadenas de dígitos 0 a 4 (DE_ENTERO).
    La fila 0 va arriba. Cada regla mira una celda, su vecina derecha, su vecina de abajo
    y la celda de abajo de su columna. Así el control de la columna j depende solo de
    (n, m, j, columna j, columna j + 1). cache es un conjunto: guarda las columnas aprobadas.
    El conteo y la cota len(S) <= H3 miran toda la cuadrícula."""
    assert len(filas) == m and all(len(f) == n for f in filas), ('forma', n, m)
    texto = ''.join(filas)
    assert set(texto) <= DIGITOS, ('tipo',)
    if cache is None:
        cache = set()
    cols = [texto[j::n] for j in range(n)]
    for j in range(n):
        clave = (n, m, j, cols[j], cols[j + 1] if j + 1 < n else None)
        if clave not in cache:
            _columna(n, m, j, clave[3], clave[4])
            cache.add(clave)
    if v is not None:
        _, _, H3, C, H, V = v
        cuenta = (texto.count('4'), texto.count('3'), texto.count('2'), texto.count('1'))
        assert cuenta == (H3, C, H3 + C + H, C + V), ('conteo', cuenta, v)
        assert filas[m - 1].count('4') <= H3


def de_enteros(filas):
    return [[DE_ENTERO[t] for t in f] for f in filas]


def verifica_estricta(n, mk, filas):
    """Una cuadrícula de mk filas de un eje partido. Controla alturas con mk filas,
    (R1) a (R5) y (R3) sin unidades: ni (R3') ni (R3'').
    Devuelve las columnas con 2w en su fila de abajo."""
    assert len(filas) == mk and all(len(f) == n for f in filas), ('forma', mk)
    for i in range(mk):
        for j in range(n):
            d = filas[i][j]
            assert d in TIPOS, ('tipo', j, i, d)
            assert permitido(n, mk, j, i, d), ('altura, R4 o R5', j, i, d)
            der = filas[i][j + 1] if j + 1 < n else None
            aba = filas[i + 1][j] if i + 1 < mk else None
            if der is not None:
                assert r1(d, der), ('R1', j, i)
            if aba is not None:
                assert r2(d, aba), ('R2', j, i)
            assert pura(n, mk, j, i, d, der, aba, False), ('R3 sin unidades', j, i)
    return {j for j in range(n) if filas[mk - 1][j] == DW}


def verifica_partido(n, m, m1, q1, q2, filas1, filas2, v=None, sigma=0):
    """Eje partido Gamma(m1, m - m1) de TRES_MAS_UNO, §1.2, como en MEZCLA, §1.
    Cada cuadrícula cumple las reglas estándar sin unidades. Los 2w de abajo van en
    las columnas 3t, t < q1 (cuadrícula 1), y 3u + sigma, u < q2 (cuadrícula 2).
    Controla las hipótesis del Lema 3 de TRES_MAS_UNO con q1 + q2 <= H3 <= L3
    y, si se da v, el conteo conjunto. Devuelve (S1, S2)."""
    m2 = m - m1
    assert m1 >= 1 and m2 >= 1, ('m1', m1)
    assert n >= 4
    S1 = verifica_estricta(n, m1, filas1)
    S2 = verifica_estricta(n, m2, filas2)
    assert 0 <= q1 <= n // 3, ('q1', q1)
    assert q2 == 0 or 0 < q2 <= n // 3 - 1, ('q2', q2)
    assert S1 <= {3 * t for t in range(q1)}, ('columnas de 2w, cuadrícula 1', sorted(S1))
    assert S2 <= {3 * u + sigma for u in range(q2)}, ('columnas de 2w, cuadrícula 2', sorted(S2))
    if v is not None:
        todas = list(filas1) + list(filas2)
        cuenta = {t: sum(f.count(t) for f in todas) for t in TIPOS}
        _, _, H3, C, H, V = v
        assert (cuenta[DW], cuenta[WA], cuenta[W_], cuenta[A_]) == (H3, C, H3 + C + H, C + V), \
            ('conteo', cuenta, v)
        assert q1 + q2 <= H3, ('q1 + q2 > H3', q1, q2, H3)
    return S1, S2


# ------------------------------------------------------------------ h3max y región

def opciones(n, m):
    """Pares (c, v) admisibles para un punto t: c + v <= m - 1 y 2c + v <= n."""
    return [(c, v) for c in range(m) for v in range(m - c) if 2 * c + v <= n]


def h3max_dp(n, m, C, V):
    """Máximo de sum_t floor((n - 2 c_t - v_t)/3), por programación dinámica sobre t."""
    ops = opciones(n, m)
    mejor = {(0, 0): 0}
    for _ in range(m):
        sig = {}
        for (sc, sv), x in mejor.items():
            for c, v in ops:
                k = (sc + c, sv + v)
                if k[0] > 2 * C or k[1] > 2 * V:
                    continue
                y = x + (n - 2 * c - v) // 3
                if sig.get(k, -1) < y:
                    sig[k] = y
        mejor = sig
    return mejor.get((2 * C, 2 * V))



def h3max_tabla(n, m):
    """h3max(n, m, C, V) para todo (C, V) a la vez: la misma programación dinámica sobre
    los m puntos de T, sin fijar el destino. Devuelve un arreglo A con A[2C, 2V] = h3max,
    o -1 si no hay reparto con esas sumas."""
    import numpy as np
    L = 2 * comb(m, 2) + 1
    NEG = -10 ** 9
    mejor = np.full((L, L), NEG, dtype=np.int64)
    mejor[0, 0] = 0
    ops = opciones(n, m)
    for _ in range(m):
        sig = np.full((L, L), NEG, dtype=np.int64)
        for c, v in ops:
            dst = sig[c:, v:]
            np.maximum(dst, mejor[:L - c, :L - v] + (n - 2 * c - v) // 3, out=dst)
        mejor = sig
    mejor[mejor < 0] = -1
    return mejor


def h3_por_tabla():
    """Una función (n, m, C, V) -> h3max con una tabla por (n, m), como h3max_dp."""
    import functools

    @functools.lru_cache(None)
    def tabla(n, m):
        return h3max_tabla(n, m)

    def h3(n, m, C, V):
        x = tabla(n, m)[2 * C, 2 * V]
        return None if x < 0 else int(x)
    return h3

def h3max_bruto(n, m):
    """Tabla {(C, V): h3max} por fuerza bruta sobre multiconjuntos de m pares (c, v)."""
    tabla = {}
    for ms in combinations_with_replacement(opciones(n, m), m):
        sc = sum(c for c, _ in ms)
        sv = sum(v for _, v in ms)
        if sc % 2 or sv % 2:
            continue
        x = sum((n - 2 * c - v) // 3 for c, v in ms)
        k = (sc // 2, sv // 2)
        if tabla.get(k, -1) < x:
            tabla[k] = x
    return tabla


def en_region(v, h3=None):
    """Condiciones (a) a (f) de INDUCCION, §1. h3 es una función (n, m, C, V) -> h3max."""
    n, m, H3, C, H, V = v
    h3 = h3 or h3max_dp
    if not (n >= 4 and H3 >= 1 and C >= 1 and H >= 0 and V >= 0):
        return False
    if C + V > comb(m, 2):
        return False
    if 2 * C + V > n * (m // 2):
        return False
    if 3 * H3 + C + H > comb(n, 2):
        return False
    if 3 * H3 + 4 * C + 2 * H + 2 * V > n * m:
        return False
    hm = h3(n, m, C, V)
    return hm is not None and hm >= H3


def region(n, m, h3=None):
    """Recorrido de una caja que contiene la región, con filtro por en_region."""
    out = []
    for C in range(1, comb(m, 2) + 1):
        for V in range(0, comb(m, 2) + 1):
            for H3 in range(1, n * m // 3 + 1):
                for H in range(0, n * m // 2 + 1):
                    v = (n, m, H3, C, H, V)
                    if en_region(v, h3):
                        out.append(v)
    return out



def region_iter(n, m, h3=None):
    """El conjunto de region, recorrido con cotas en vez de una caja: (b) y (c) para C y V,
    (f) para H3, y (d) y (e) para H. Las cotas son monótonas: no omite vectores.
    Cada vector pasa en_region. Gasta poca memoria: es un generador."""
    h3 = h3 or h3max_dp
    K = comb(m, 2)
    for C in range(1, K + 1):
        for V in range(0, K - C + 1):
            if 2 * C + V > n * (m // 2):
                continue
            hm = h3(n, m, C, V)
            if hm is None:
                continue
            for H3 in range(1, hm + 1):
                Hmax = min(comb(n, 2) - C - 3 * H3, (n * m - 4 * C - 2 * V - 3 * H3) // 2)
                for H in range(0, Hmax + 1):
                    v = (n, m, H3, C, H, V)
                    assert en_region(v, h3), v
                    yield v


def clave(v):
    """Un entero por vector, para guardar muchos vectores en poca memoria."""
    n, m, H3, C, H, V = v
    return ((((n * 64 + m) * 1024 + H3) * 1024 + C) * 4096 + H) * 1024 + V


def de_clave(k):
    k, V = divmod(int(k), 1024)
    k, H = divmod(k, 4096)
    k, C = divmod(k, 1024)
    k, H3 = divmod(k, 1024)
    n, m = divmod(k, 64)
    return (n, m, H3, C, H, V)


def o_de(n):
    """Mayor entero <= n/3 con la paridad de n."""
    k = n // 3
    if (n - k) % 2:
        k -= 1
    return k


def lema6(v):
    """El Lema 6 de INDUCCION descarta v: carga nm, V = 0 y H3 > m o(n)."""
    n, m, H3, C, H, V = v
    return V == 0 and 3 * H3 + 4 * C + 2 * H + 2 * V == n * m and H3 > m * o_de(n)

# ------------------------------------------------------------------ búsqueda propia

def columnas(n, m, j):
    """Columnas admisibles en j: tuplas de formas (fila 0 arriba) con alturas, (R4),
    (R5) y (R2)."""
    doms = [[d for d in TIPOS if permitido(n, m, j, i, d)] for i in range(m)]
    out = []
    for col in product(*doms):
        if all(r2(col[i], col[i + 1]) for i in range(m - 1)):
            out.append(col)
    return out


def encaja(n, m, j, col, der):
    """col en la columna j, der en la j+1 (None si j = n-1): (R1) y pureza de col.
    Las unidades de G_Q^0 son libres: una w de abajo con j <= n-3 es pura por (R3')."""
    for i in range(m):
        if der is not None and not r1(col[i], der[i]):
            return False
        aba = col[i + 1] if i + 1 < m else None
        if not pura(n, m, j, i, col[i], None if der is None else der[i], aba, True):
            return False
    return True


def cuenta_col(col):
    return (col.count(DW), col.count(WA), col.count(A_), col.count(W_))


def busqueda(n, m, Cmax=None, aMax=None, guardar=False):
    """Programación dinámica de derecha a izquierda. Estado: (índice de la columna j,
    #2w, #(w+a), #a) -> bits de #w, sobre las columnas j..n-1.
    Devuelve (conjunto de vectores con cuadrícula, capas si guardar)."""
    K = comb(m, 2)
    Cmax = K if Cmax is None else Cmax
    aMax = K if aMax is None else aMax
    cols = [columnas(n, m, j) for j in range(n)]
    datos = [[cuenta_col(c) for c in cols[j]] for j in range(n)]
    capas = [None] * n
    est = {}
    for k, c in enumerate(cols[n - 1]):
        if encaja(n, m, n - 1, c, None):
            d2, dc, da, dw = datos[n - 1][k]
            if dc <= Cmax and da <= aMax:
                clave = (k, d2, dc, da)
                est[clave] = est.get(clave, 0) | (1 << dw)
    capas[n - 1] = est
    for j in range(n - 2, -1, -1):
        compat = {}
        nuevo = {}
        for (kd, s2, sc, sa), bits in est.items():
            if kd not in compat:
                der = cols[j + 1][kd]
                compat[kd] = [k for k, c in enumerate(cols[j]) if encaja(n, m, j, c, der)]
            for k in compat[kd]:
                d2, dc, da, dw = datos[j][k]
                a2, ac, aa = s2 + d2, sc + dc, sa + da
                if ac > Cmax or aa > aMax:
                    continue
                clave = (k, a2, ac, aa)
                nuevo[clave] = nuevo.get(clave, 0) | (bits << dw)
        est = nuevo
        capas[j] = est
    vec = set()
    for (k, s2, sc, sa), bits in est.items():
        x = 0
        while bits >> x:
            if (bits >> x) & 1:
                H = x - s2 - sc
                V = sa - sc
                if s2 >= 1 and sc >= 1 and H >= 0 and V >= 0:
                    vec.add((n, m, s2, sc, H, V))
            x += 1
    return vec, ((cols, datos, capas) if guardar else None)


def testigo(n, m, v, guardado):
    """Reconstruye una cuadrícula para v desde las capas de busqueda(guardar=True)."""
    cols, datos, capas = guardado
    _, _, H3, C, H, V = v
    meta = (H3, C, C + V, H3 + C + H)
    actual = None
    for (k, s2, sc, sa), bits in capas[0].items():
        if (s2, sc, sa) == meta[:3] and (bits >> meta[3]) & 1:
            actual = k
            break
    if actual is None:
        return None
    elegidas = [cols[0][actual]]
    r2w, rc, ra, rw = meta
    for j in range(1, n):
        d2, dc, da, dw = datos[j - 1][actual]
        r2w, rc, ra, rw = r2w - d2, rc - dc, ra - da, rw - dw
        izq = cols[j - 1][actual]
        sig = None
        for k, c in enumerate(cols[j]):
            bits = capas[j].get((k, r2w, rc, ra))
            if bits is not None and rw >= 0 and (bits >> rw) & 1 and encaja(n, m, j - 1, izq, c):
                sig = k
                break
        assert sig is not None, ('testigo', v, j)
        actual = sig
        elegidas.append(cols[j][actual])
    return [[elegidas[j][i] for j in range(n)] for i in range(m)]


# ------------------------------------------------------------------ serie de Hilbert

def serie_dual(pesos, rectas):
    """h-vector del dual de la expansión ponderada de un espacio lineal de rango 3.
    pesos: dict punto -> peso. rectas: lista de conjuntos (todas, con las de 2 puntos).
    Usa h(t) = sum_k s_k t^(M-k) (1-t)^(k-3), con s_k = bases generadoras de tamaño k."""
    M = sum(pesos.values())
    masa = [sum(pesos[p] for p in L) for L in rectas]
    no_gen = [0] * (M + 1)
    for k in range(1, M + 1):
        x = sum(comb(pesos[p], k) for p in pesos)
        for L, ml in zip(rectas, masa):
            x += comb(ml, k) - sum(comb(pesos[p], k) for p in L)
        no_gen[k] = x
    h = [0] * (M - 2)
    for k in range(3, M + 1):
        s = comb(M, k) - no_gen[k]
        if s == 0:
            continue
        # t^(M-k) (1-t)^(k-3)
        for e in range(k - 2):
            g = M - k + e
            h[g] += s * comb(k - 3, e) * (-1) ** e
    return h


def es_espacio_lineal(puntos, rectas):
    vistos = set()
    for L in rectas:
        assert len(L) >= 2
        for p, q in combinations(sorted(L), 2):
            assert (p, q) not in vistos, ('par repetido', p, q)
            vistos.add((p, q))
    assert len(vistos) == comb(len(puntos), 2)
    return True


# ------------------------------------------------------------------ ideales 3D

def ideal_3d(n, m, filas, GQ0, GT0, w, a):
    """Cuadrícula única de TRES_MAS_UNO, §1.1: celda (j, i) en x de jw a (j+1)w,
    z de ia a (i+1)a, y de 0 a la altura. G_Q dilatado por w sobre z = ma.
    G_T dilatado por a sobre x = nw."""
    G = set()
    for i in range(m):
        for j in range(n):
            al, be = filas[i][j]
            h = (n - 1 - j) * w + (m - 1 - i) * a - (al * w + be * a)
            assert h >= 0
            for x in range(j * w, (j + 1) * w):
                for z in range(i * a, (i + 1) * a):
                    for y in range(h):
                        G.add((x, y, z))
    for (x0, y0, z0) in GQ0:
        for dx, dy, dz in product(range(w), repeat=3):
            G.add((x0 * w + dx, y0 * w + dy, z0 * w + dz + m * a))
    for (x0, y0, z0) in GT0:
        for dx, dy, dz in product(range(a), repeat=3):
            G.add((x0 * a + dx + n * w, y0 * a + dy, z0 * a + dz))
    return G


def controla_ideal(G, grado_tope, h):
    """Ideal de orden, puro de grado grado_tope y con función de Hilbert h."""
    hist = [0] * (grado_tope + 1)
    for (x, y, z) in G:
        assert (x == 0 or (x - 1, y, z) in G) and (y == 0 or (x, y - 1, z) in G) \
            and (z == 0 or (x, y, z - 1) in G), ('no es ideal', x, y, z)
        g = x + y + z
        assert g <= grado_tope, ('grado', x, y, z)
        if g < grado_tope:
            assert (x + 1, y, z) in G or (x, y + 1, z) in G or (x, y, z + 1) in G, \
                ('maximal bajo', x, y, z, g)
        hist[g] += 1
    assert hist == list(h), ('serie', hist, list(h))
    return True


def simplice(d):
    return {(x, y, d0 - x - y) for d0 in range(d + 1) for x in range(d0 + 1) for y in range(d0 + 1 - x)}


def lema5(n, L3, S, K):
    """G_Q^0 del Lema 5 de MEZCLA, escrito desde su prueba. Devuelve el conjunto."""
    d = n - 3
    S, K = set(S), set(K)
    assert not (S & K) and len(S) <= L3 and all(0 <= j <= d for j in S | K)
    A = [(x, y, z) for x in range(d + 1) for y in range(d + 1) for z in range(1, d + 1)
         if x + y + z == d]
    clases = {r: [p for p in A if (p[1] - p[2]) % 3 == r] for r in range(3)}
    R = min(range(3), key=lambda r: len(clases[r]))
    X = {(x, d - 1 - x, 1) for x in S if x + 1 in S}
    borrar = {(j, d - j, 0) for j in S}
    libres = [p for p in A if (p[1] - p[2]) % 3 != R and p not in X]
    falta = L3 - len(S)
    assert falta <= len(libres), ('Lema 5 sin lugar', n, L3, S)
    borrar |= set(libres[:falta])
    G = simplice(d) - borrar
    assert all((j, d - j, 0) not in G for j in S)
    assert all((j, d - j, 0) in G for j in K)
    return G


def ideal_puro_con_serie(h):
    """Busca un ideal de orden puro en N^3 con función de Hilbert h (grado len(h)-1).
    Búsqueda por niveles con vuelta atrás. Sirve para G_T^0 con m <= 6."""
    D = len(h) - 1
    niveles = [[(x, y, g - x - y) for x in range(g + 1) for y in range(g + 1 - x)] for g in range(D + 1)]

    def baja(p, G):
        x, y, z = p
        return all(q in G for q in ((x - 1, y, z), (x, y - 1, z), (x, y, z - 1)) if min(q) >= 0)

    def rec(g, G):
        if g > D:
            for p in G:
                if sum(p) < D:
                    x, y, z = p
                    if not ((x + 1, y, z) in G or (x, y + 1, z) in G or (x, y, z + 1) in G):
                        return None
            return G
        cand = [p for p in niveles[g] if baja(p, G)]
        for elec in combinations(cand, h[g]):
            r = rec(g + 1, G | set(elec))
            if r is not None:
                return r
        return None
    return rec(0, set())
