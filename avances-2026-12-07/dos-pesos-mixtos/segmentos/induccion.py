"""Inducción en n para la mezcla (3,1) + (2,2) con Q pavimento (INDUCCION.md).

Región R_m(n): las cotas agregadas (a) a (f) de INDUCCION, §1.
Base: una DP exacta por columnas decide qué vectores tienen cuadrícula única
relajada. Cada vector de la región recibe un testigo, controlado por
mezcla.verifica_grilla.
Paso: anteponer una terna, un par o una columna de ceros (INDUCCION, §2).

Modos:
  python3 induccion.py base m              (n de 4 a 2m + 3)
  python3 induccion.py induccion m nmax    (n de 2m + 4 a nmax, cuadrícula completa)
  python3 induccion.py reduccion m nmax    (solo el Lema de reducción, hasta nmax)
  python3 induccion.py ideal k             (k configuraciones al azar con m = 3 o 4:
                                            ideal 3D completo, controlar_ideal)
  python3 induccion.py sin_d n,m ...       (región sin (d): vectores sin cuadrícula)
  python3 induccion.py cono m              (la regla del Lema 3 con 7 <= n <= 2m + 3)
"""
import sys
import time
from functools import lru_cache
from itertools import product

import mezcla as mz

TIP, HOR, VER, resta = mz.TIP, mz.HOR, mz.VER, mz.resta


# ---------------------------------------------------------------- región

@lru_cache(None)
def h3max(n, m, C, V):
    """Máximo de sum_t floor((n - 2 c_t - v_t) / 3) sobre sucesiones con
    sum c_t = 2C, sum v_t = 2V, c_t + v_t <= m - 1 y n - 2 c_t - v_t >= 0.
    No pide que las sucesiones vengan de un grafo: es una cota más débil."""
    mejor = {(0, 0): 0}
    for _ in range(m):
        nuevo = {}
        for (sc, sv), val in mejor.items():
            for c in range(m):
                for v in range(m - c):
                    if sc + c > 2 * C or sv + v > 2 * V or n - 2 * c - v < 0:
                        continue
                    k = (sc + c, sv + v)
                    x = val + (n - 2 * c - v) // 3
                    if nuevo.get(k, -1) < x:
                        nuevo[k] = x
        mejor = nuevo
    return mejor.get((2 * C, 2 * V))


def en_region(v):
    n, m, H3, C, H, V = v
    K = m * (m - 1) // 2
    if n < 4 or H3 < 1 or C < 1 or H < 0 or V < 0:                 # (a)
        return False
    if C + V > K:                                                    # (b)
        return False
    if 2 * C + V > n * (m // 2):                                     # (c)
        return False
    if 3 * H3 + C + H > n * (n - 1) // 2:                            # (d)
        return False
    if 3 * H3 + 4 * C + 2 * H + 2 * V > n * m:                       # (e)
        return False
    hm = h3max(n, m, C, V)                                           # (f)
    return hm is not None and H3 <= hm


def region(n, m):
    K = m * (m - 1) // 2
    out = []
    for C in range(1, K + 1):
        for V in range(0, K - C + 1):
            for H3 in range(1, n * m):
                if 3 * H3 + 4 * C + 2 * V > n * m:
                    break
                for H in range(0, n * m):
                    v = (n, m, H3, C, H, V)
                    if 3 * H3 + 4 * C + 2 * H + 2 * V > n * m:
                        break
                    if en_region(v):
                        out.append(v)
    return out


# ---------------------------------------------------------------- DP exacta

def dominio(n, m, j, i):
    hA, hB = n - 1 - j, m - 1 - i
    dom = {t for t in range(5) if hA - TIP[t][0] >= 0 and hA - TIP[t][0] + hB - TIP[t][1] >= 0}
    if j == n - 1:
        dom &= {0, 1}
    if i == m - 1:
        dom &= {0, 2, 4}
    return dom


@lru_cache(None)
def columnas(n, m, j):
    doms = [sorted(dominio(n, m, j, i)) for i in range(m)]
    return tuple(col for col in product(*doms)
                 if all((col[i], col[i + 1]) in VER for i in range(m - 1)))


def pura(n, m, j, i, col, der):
    """Pureza de la celda (j, i), con der la columna de la derecha (None si no hay).
    Una w de la fila de abajo en la columna j <= n - 3 es pura por su unidad (R3')."""
    t = col[i]
    if t == 0:
        return True
    hA, hB = n - 1 - j, m - 1 - i
    if (hA - TIP[t][0], hB - TIP[t][1]) == (0, 0):
        return True
    r = resta(t, 0, 1)
    if r is not None and i + 1 < m and col[i + 1] == r:
        return True
    r = resta(t, 1, 0)
    if r is not None and der is not None and der[i] == r:
        return True
    return i == m - 1 and t == 2 and j <= n - 3


def cuenta(col):
    return (col.count(4), col.count(3), col.count(1), col.count(2))


def compatibles(n, m, j, prev, col):
    """¿Puede ir col en la columna j a la derecha de prev?"""
    return (all((prev[i], col[i]) in HOR for i in range(m))
            and all(pura(n, m, j - 1, i, prev, col) for i in range(m)))


def dp_capas(n, m, Wmax, amax, Dmax):
    """Estados por columna: (columna, #2w, #(w+a), #a) -> bits de #w alcanzables."""
    capas = []
    est = {}
    for col in columnas(n, m, 0):
        nD, nW, na, nw = cuenta(col)
        if nD <= Dmax and nW <= Wmax and na <= amax:
            k = (col, nD, nW, na)
            est[k] = est.get(k, 0) | (1 << nw)
    capas.append(est)
    for j in range(1, n):
        datos = [(c, cuenta(c)) for c in columnas(n, m, j)]
        compat = {}
        nuevo = {}
        for (prev, nD, nW, na), bits in est.items():
            if prev not in compat:
                compat[prev] = [(c, cc) for c, cc in datos if compatibles(n, m, j, prev, c)]
            for c, (dD, dW, da, dw) in compat[prev]:
                a, b, e = nD + dD, nW + dW, na + da
                if a > Dmax or b > Wmax or e > amax:
                    continue
                k = (c, a, b, e)
                nuevo[k] = nuevo.get(k, 0) | (bits << dw)
        est = nuevo
        capas.append(est)
    return capas


def testigo(capas, n, m, v):
    """Cuadrícula (lista de filas) para v, reconstruida desde las capas, o None."""
    _, _, H3, C, H, V = v
    obj = (H3, C, C + V, H3 + C + H)
    col = None
    for (c, a, b, e), bits in capas[-1].items():
        if (a, b, e) == obj[:3] and (bits >> obj[3]) & 1 and \
           all(pura(n, m, n - 1, i, c, None) for i in range(m)):
            col = c
            break
    if col is None:
        return None
    cols = [col]
    nD, nW, na, nw = obj
    for j in range(n - 1, 0, -1):
        dD, dW, da, dw = cuenta(col)
        nD, nW, na, nw = nD - dD, nW - dW, na - da, nw - dw
        previa = None
        for pc in columnas(n, m, j - 1):
            bits = capas[j - 1].get((pc, nD, nW, na))
            if bits is not None and nw >= 0 and (bits >> nw) & 1 and compatibles(n, m, j, pc, col):
                previa = pc
                break
        assert previa is not None, ('testigo', v, j)
        col = previa
        cols.append(col)
    cols.reverse()
    return [[cols[j][i] for j in range(n)] for i in range(m)]


# ---------------------------------------------------------------- control y paso

def controla(v, filas):
    """(R1) a (R5) y (R3') con mezcla.verifica_grilla, el conteo y los datos del Lema 5."""
    n, m, H3 = v[0], v[1], v[2]
    S = {j for j in range(n) if filas[m - 1][j] == 4}
    K = {j for j in range(n) if filas[m - 1][j] == 2 and j <= n - 3}
    mz.verifica_conteo(mz.verifica_grilla(n, m, filas, S, K), v)
    assert not (S & K) and len(S) <= H3 and max(S | K | {0}) <= n - 3
    return True


def reducir(v):
    """Lema 3: el paso y el vector reducido."""
    n, m, H3, C, H, V = v
    if H3 >= m + 1:
        return 'terna', (n - 3, m, H3 - m, C, H, V)
    if H >= m:
        return 'par', (n - 2, m, H3, C, H - m, V)
    return 'cero', (n - 1, m, H3, C, H, V)


BLOQUE = {'terna': lambda m: [[4] * m, [2] * m, [0] * m],
          'par': lambda m: [[2] * m, [0] * m],
          'cero': lambda m: [[0] * m]}


def anteponer(paso, filas, m):
    bloque = BLOQUE[paso](m)
    return [[col[i] for col in bloque] + filas[i] for i in range(m)]


_capas = {}


def base(v):
    n, m = v[0], v[1]
    if (n, m) not in _capas:
        K = m * (m - 1) // 2
        _capas[(n, m)] = dp_capas(n, m, K, K, m * n)
    return testigo(_capas[(n, m)], n, m, v)


def construir(v):
    n, m = v[0], v[1]
    if n <= 2 * m + 3:
        f = base(v)
        assert f is not None, ('sin base', v)
        return f
    paso, w = reducir(v)
    assert en_region(w), ('reducción fuera de la región', v, paso, w)
    return anteponer(paso, construir(w), m)


# ---------------------------------------------------------------- modos

def modo_base(m):
    total = 0
    for n in range(4, 2 * m + 4):
        t = time.time()
        R = region(n, m)
        for v in R:
            f = base(v)
            assert f is not None, ('sin cuadrícula', v)
            controla(v, f)
        total += len(R)
        _capas.pop((n, m), None)
        print(f'base m={m} n={n}: {len(R)} vectores con testigo controlado ({time.time() - t:.1f} s)', flush=True)
    print(f'base m={m}: {total} vectores, todos con cuadrícula', flush=True)


def modo_induccion(m, nmax):
    total = 0
    for n in range(2 * m + 4, nmax + 1):
        R = region(n, m)
        for v in R:
            controla(v, construir(v))
        total += len(R)
        print(f'inducción m={m} n={n}: {len(R)} cuadrículas controladas', flush=True)
    print(f'inducción m={m}: {total} cuadrículas, todas válidas', flush=True)


def modo_reduccion(m, nmax):
    total = 0
    for n in range(2 * m + 4, nmax + 1):
        for v in region(n, m):
            paso, w = reducir(v)
            assert en_region(w), (v, paso, w)
            total += 1
    print(f'reducción m={m}, 2m+4 <= n <= {nmax}: {total} vectores, todos caen en la región', flush=True)


# ---------------------------------------------------------------- ideales 3D

def configuracion_azar(n, m, rng, intentos=300):
    """Rectas mixtas al azar, de a pares con a lo sumo un punto común.
    Agrega también rectas (3,0) de Q. Así Q es pavimento por construcción.
    Prueba los tipos por fases, en un orden al azar, para variar el vector."""
    Q, T = list(range(n)), list(range(n, n + m))
    usados = set()
    rectas = []
    fases = [(3, 1), (2, 2), (3, 0), (2, 1), (1, 2)]
    rng.shuffle(fases)
    fases = [(3, 1)] + fases
    for (r, s_) in fases:
        for _ in range(rng.randint(0, intentos)):
            L = rng.sample(Q, r) + rng.sample(T, s_)
            pares = {(x, y) for x in L for y in L if x < y}
            if pares & usados:
                continue
            usados |= pares
            rectas.append(L)
    return rectas


def construccion_inductiva(v):
    filas = construir(v)
    n, m = v[0], v[1]
    S = [j for j in range(n) if filas[m - 1][j] == 4]
    K = [j for j in range(n) if filas[m - 1][j] == 2 and j <= n - 3]
    return filas, S, K


def modo_ideal(cantidad, semilla=1):
    import random
    rng = random.Random(semilla)
    hechos = 0
    while hechos < cantidad:
        m = rng.choice([3, 3, 4])
        n = rng.randint(2 * m + 4, 2 * m + 7)
        rectas = configuracion_azar(n, m, rng)
        Qs, Ts = set(range(n)), set(range(n, n + m))
        tipos = [(len(set(L) & Qs), len(set(L) & Ts)) for L in rectas]
        if tipos.count((3, 1)) < 1 or tipos.count((2, 2)) < 1:
            continue
        v = mz.controlar_configuracion(n, m, rectas, construccion=construccion_inductiva)[0]
        assert en_region(v), v
        hechos += 1
        print(f'ideal {hechos}: vector {v}, controlado con {len(mz.PARES_PESOS)} pares (w, a)', flush=True)
    print(f'ideales: {hechos} configuraciones al azar, todas aprobadas', flush=True)


# ---------------------------------------------------------------- el cono (INDUCCION, §5)

def con_cuadricula(n, m):
    """Vectores (n, m, H3, C, H, V) con H3, C >= 1 que tienen cuadrícula relajada (DP exacta)."""
    K = m * (m - 1) // 2
    capas = dp_capas(n, m, K, K, n * m)
    out = set()
    for (c, nD, nW, na), bits in capas[-1].items():
        if nD < 1 or nW < 1 or na < nW or not all(pura(n, m, n - 1, i, c, None) for i in range(m)):
            continue
        nw = 0
        while bits >> nw:
            if (bits >> nw) & 1 and nw - nD - nW >= 0:
                out.add((n, m, nD, nW, nw - nD - nW, na - nW))
            nw += 1
    return out


def modo_sin_d(pares):
    """Vectores que cumplen (a), (b), (c), (e) y (f), sin (d), y no tienen cuadrícula."""
    for (n, m) in pares:
        K = m * (m - 1) // 2
        cand = []
        for C in range(1, K + 1):
            for V in range(0, K - C + 1):
                for H3 in range(1, n * m):
                    if 3 * H3 + 4 * C + 2 * V > n * m:
                        break
                    for H in range(0, n * m):
                        if 3 * H3 + 4 * C + 2 * H + 2 * V > n * m:
                            break
                        if 2 * C + V <= n * (m // 2):
                            hm = h3max(n, m, C, V)
                            if hm is not None and H3 <= hm:
                                cand.append((n, m, H3, C, H, V))
        G = con_cuadricula(n, m)
        sin = [v for v in cand if v not in G]
        violan = [v for v in sin if 3 * v[2] + v[3] + v[4] > n * (n - 1) // 2]
        print(f'sin (d), n={n} m={m}: {len(cand)} vectores, {len(sin)} sin cuadrícula, '
              f'{len(violan)} de ellos violan (d); ejemplos {sin[:3]}', flush=True)


def modo_cono(m):
    """La regla del Lema 3 en el cono 7 <= n <= 2m + 3: cuántos vectores reducidos salen
    de la región y cuántos no tienen cuadrícula."""
    G = {}
    for n in range(7, 2 * m + 4):
        fuera, sin, ej = 0, 0, []
        for v in region(n, m):
            paso, w = reducir(v)
            if en_region(w):
                continue
            fuera += 1
            if w[0] not in G:
                G[w[0]] = con_cuadricula(w[0], m)
            if w[2] < 1 or w not in G[w[0]]:
                sin += 1
                if len(ej) < 2:
                    ej.append((v, paso))
        print(f'cono m={m} n={n}: {fuera} reducidos fuera de la región, {sin} sin cuadrícula; {ej}', flush=True)


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'base':
        modo_base(int(sys.argv[2]))
    elif modo == 'induccion':
        modo_induccion(int(sys.argv[2]), int(sys.argv[3]))
    elif modo == 'reduccion':
        modo_reduccion(int(sys.argv[2]), int(sys.argv[3]))
    elif modo == 'ideal':
        modo_ideal(int(sys.argv[2]))
    elif modo == 'sin_d':
        modo_sin_d([tuple(int(x) for x in a.split(',')) for a in sys.argv[2:]])
    elif modo == 'cono':
        modo_cono(int(sys.argv[2]))
