# Búsqueda de cuadrículas con z3, codificación propia desde MEZCLA §1 y TRES_MAS_UNO §1.2.
import z3
from math import comb
from nucleo import (CERO, A, W, WA, W2, REBAJAS, base, resta, no_positiva, no_negativa,
                    revisar, conteo_ok)

IDX = {r: k for k, r in enumerate(REBAJAS)}


def _grilla(s, n, m, pref, r3p, r3pp, col2w):
    """Variables y reglas de una cuadrícula n x m. col2w: columnas que admiten 2w abajo
    (None = cualquiera). Devuelve x[j][i][k]."""
    x = [[[z3.Bool('%s_%d_%d_%d' % (pref, j, i, k)) for k in range(5)] for i in range(m)] for j in range(n)]
    for j in range(n):
        for i in range(m):
            s.add(z3.PbEq([(x[j][i][k], 1) for k in range(5)], 1))
            for k, r in enumerate(REBAJAS):
                prohibida = False
                if not no_negativa(resta(base(n, m, j, i), r)):
                    prohibida = True
                if j == n - 1 and r not in (CERO, A):
                    prohibida = True
                if i == m - 1 and r not in (CERO, W, W2):
                    prohibida = True
                if i == m - 1 and r == W2 and col2w is not None and j not in col2w:
                    prohibida = True
                if prohibida:
                    s.add(z3.Not(x[j][i][k]))
    for j in range(n):
        for i in range(m):
            for k, r in enumerate(REBAJAS):
                for k2, r2 in enumerate(REBAJAS):
                    if j < n - 1 and not no_positiva(resta(resta(r, r2), W)):
                        s.add(z3.Or(z3.Not(x[j][i][k]), z3.Not(x[j + 1][i][k2])))
                    if i < m - 1 and not no_positiva(resta(resta(r, r2), A)):
                        s.add(z3.Or(z3.Not(x[j][i][k]), z3.Not(x[j][i + 1][k2])))
            for k, r in enumerate(REBAJAS):
                if r == CERO or resta(base(n, m, j, i), r) == (0, 0):
                    continue
                ops = []
                rw = resta(r, W)
                ra = resta(r, A)
                if j < n - 1 and rw in IDX:
                    ops.append(x[j + 1][i][IDX[rw]])
                if i < m - 1 and ra in IDX:
                    ops.append(x[j][i + 1][IDX[ra]])
                if r3p and i == m - 1 and r == W and j <= n - 3:
                    ops.append(z3.BoolVal(True))
                if r3pp and j == n - 1 and r == A and i <= m - 3:
                    ops.append(z3.BoolVal(True))
                s.add(z3.Implies(x[j][i][k], z3.Or(ops) if ops else z3.BoolVal(False)))
    return x


def _conteos(s, grillas, vec):
    n, m, H3, C, H, V = vec
    pedido = {W2: H3, WA: C, W: H3 + C + H, A: C + V}
    for r, c in pedido.items():
        k = IDX[r]
        s.add(z3.PbEq([(x[j][i][k], 1) for x in grillas for j in range(len(x)) for i in range(len(x[0]))], c))


def _leer(mod, x):
    n, m = len(x), len(x[0])
    d = [[None] * m for _ in range(n)]
    for j in range(n):
        for i in range(m):
            for k in range(5):
                if z3.is_true(mod.eval(x[j][i][k], model_completion=True)):
                    d[j][i] = REBAJAS[k]
    return d


def unica(vec, modo, ms=60000, extra=None):
    """modo: 'una' (estándar, 2w en 3t con t < min(H3, n//3)), 'libre' (estándar, 2w en
    cualquier columna), 'relajada' (con R3', sin R3''), 'valida' (con R3' y R3'').
    Devuelve (estado, d)."""
    n, m, H3, C, H, V = vec
    s = z3.Solver()
    s.set('timeout', ms)
    if modo == 'una':
        col2w = {3 * t for t in range(min(H3, n // 3))}
        r3p = r3pp = False
    elif modo == 'libre':
        col2w, r3p, r3pp = None, False, False
    elif modo == 'relajada':
        col2w, r3p, r3pp = None, True, False
    elif modo == 'valida':
        col2w, r3p, r3pp = None, True, True
    else:
        raise ValueError(modo)
    x = _grilla(s, n, m, 'g', r3p, r3pp, col2w)
    _conteos(s, [x], vec)
    if extra:
        extra(s, x)
    r = s.check()
    if r == z3.sat:
        d = _leer(s.model(), x)
        err, S, K, P = revisar(d, r3p=r3p, r3pp=r3pp, columnas_2w=col2w)
        if err or not conteo_ok(d, H3, C, H, V):
            raise RuntimeError('z3 dio una cuadrícula que no pasa el control directo: %s' % (err,))
        return 'sat', d
    return ('unsat' if r == z3.unsat else 'unknown'), None


def eje(vec, m1, sigma, ms=60000, libre=False):
    """Eje partido Gamma(m1, m - m1) con reglas estándar.
    Sin libre: 2w abajo de la cuadrícula 1 en columnas 3t, t < n//3; de la 2 en 3u + sigma,
    u < n//3 - 1; y las hipótesis del Lema 3: q1 + q2 <= H3, con q1, q2 los índices usados.
    Con libre: 2w en cualquier columna. Devuelve (estado, (d1, d2, q2))."""
    n, m, H3, C, H, V = vec
    m2 = m - m1
    s = z3.Solver()
    s.set('timeout', ms)
    if libre:
        c1 = c2 = None
    else:
        c1 = {3 * t for t in range(n // 3)}
        c2 = {3 * u + sigma for u in range(max(0, n // 3 - 1))}
    x1 = _grilla(s, n, m1, 'p', False, False, c1)
    x2 = _grilla(s, n, m2, 'q', False, False, c2)
    _conteos(s, [x1, x2], vec)
    q1 = z3.Int('q1')
    q2 = z3.Int('q2')
    k2w = IDX[W2]
    if not libre:
        for t in range(n // 3):
            s.add(z3.Implies(x1[3 * t][m1 - 1][k2w], q1 >= t + 1))
        for u in range(max(0, n // 3 - 1)):
            s.add(z3.Implies(x2[3 * u + sigma][m2 - 1][k2w], q2 >= u + 1))
        s.add(q1 >= 0, q2 >= 0, q1 + q2 <= H3, q1 <= n // 3)
        s.add(z3.Or(q2 == 0, q2 <= n // 3 - 1))
    r = s.check()
    if r == z3.sat:
        mod = s.model()
        d1 = _leer(mod, x1)
        d2 = _leer(mod, x2)
        for d, cc in ((d1, c1), (d2, c2)):
            err, S, K, P = revisar(d, columnas_2w=cc)
            if err:
                raise RuntimeError('eje: control directo falla %s' % (err,))
        usa2 = any(d2[j][m2 - 1] == W2 for j in range(n))
        return 'sat', (d1, d2, usa2)
    return ('unsat' if r == z3.unsat else 'unknown'), None


def eje_sin_q2(vec, m1, ms=60000):
    """Eje partido estándar sin 2w en la fila de abajo de la cuadrícula 2 (q2 = 0)."""
    n, m, H3, C, H, V = vec
    m2 = m - m1
    s = z3.Solver()
    s.set('timeout', ms)
    x1 = _grilla(s, n, m1, 'p', False, False, {3 * t for t in range(min(H3, n // 3))})
    x2 = _grilla(s, n, m2, 'q', False, False, set())
    _conteos(s, [x1, x2], vec)
    r = s.check()
    return 'sat' if r == z3.sat else ('unsat' if r == z3.unsat else 'unknown')


# ---------------------------------------------------------------------------
# Conteos de pares y modelo por punto (MEZCLA §6).

def conteos_pares(n, m, H3, C, H, V):
    return (3 * H3 + 4 * C + 2 * H + 2 * V <= n * m and
            3 * H3 + C + H <= comb(n, 2) and
            C + V <= comb(m, 2))


def vectores(n, m, h3min=1, h3max=None):
    out = []
    H3 = h3min
    while True:
        if h3max is not None and H3 > h3max:
            break
        if 3 * H3 + 4 > n * m or 3 * H3 + 1 > comb(n, 2):
            break
        C = 1
        while 3 * H3 + 4 * C <= n * m and C <= comb(m, 2):
            H = 0
            while 3 * H3 + 4 * C + 2 * H <= n * m and 3 * H3 + C + H <= comb(n, 2):
                V = 0
                while conteos_pares(n, m, H3, C, H, V):
                    out.append((n, m, H3, C, H, V))
                    V += 1
                H += 1
            C += 1
        H3 += 1
    return out


def _lado(npts, objetivos, opciones):
    """¿Hay npts vectores de 'opciones' (4-uplas) que sumen 'objetivos'? Programación dinámica."""
    alcanzables = {(0, 0, 0, 0)}
    for _ in range(npts):
        nuevo = set()
        for s in alcanzables:
            for o in opciones:
                t = (s[0] + o[0], s[1] + o[1], s[2] + o[2], s[3] + o[3])
                if t[0] <= objetivos[0] and t[1] <= objetivos[1] and t[2] <= objetivos[2] and t[3] <= objetivos[3]:
                    nuevo.add(t)
        alcanzables = nuevo
    return tuple(objetivos) in alcanzables


def modelo_por_punto(n, m, H3, C, H, V):
    opT = [(h3, c, h, v) for h3 in range(n // 3 + 1) for c in range(m) for h in range(n // 2 + 1) for v in range(m)
           if 3 * h3 + 2 * c + 2 * h + v <= n and c + v <= m - 1]
    opQ = [(h3, c, h, v) for h3 in range(m + 1) for c in range(m // 2 + 1) for h in range(m + 1) for v in range(m // 2 + 1)
           if h3 + 2 * c + h + 2 * v <= m and 2 * h3 + c + h <= n - 1]
    return (_lado(m, (H3, 2 * C, H, 2 * V), opT) and
            _lado(n, (3 * H3, 2 * C, 2 * H, V), opQ))


def modelo_por_punto_z3(n, m, H3, C, H, V, ms=60000):
    s = z3.Solver()
    s.set('timeout', ms)
    T = [[z3.Int('t%d_%d' % (p, k)) for k in range(4)] for p in range(m)]
    Q = [[z3.Int('q%d_%d' % (p, k)) for k in range(4)] for p in range(n)]
    for h3, c, h, v in T:
        s.add(h3 >= 0, c >= 0, h >= 0, v >= 0, 3 * h3 + 2 * c + 2 * h + v <= n, c + v <= m - 1)
    for h3, c, h, v in Q:
        s.add(h3 >= 0, c >= 0, h >= 0, v >= 0, h3 + 2 * c + h + 2 * v <= m, 2 * h3 + c + h <= n - 1)
    for k, tot in enumerate((H3, 2 * C, H, 2 * V)):
        s.add(z3.Sum([T[p][k] for p in range(m)]) == tot)
    for k, tot in enumerate((3 * H3, 2 * C, 2 * H, V)):
        s.add(z3.Sum([Q[p][k] for p in range(n)]) == tot)
    r = s.check()
    return 'sat' if r == z3.sat else ('unsat' if r == z3.unsat else 'unknown')
