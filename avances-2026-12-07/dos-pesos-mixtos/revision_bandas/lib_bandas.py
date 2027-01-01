# Biblioteca de la revisión de BANDAS.md.
# Escrita desde el texto de BANDAS.md, SEGMENTOS.md, CUADRADOS_UNO_TRES.md y TRES_MAS_UNO.md.
# No usa ni lee el código de la instancia autora (segmentos/).
# Del código de otra instancia revisora usa solo el modelo por punto de
# ../revision_segmentos/lib_seg.py (función candidatos_por_punto).
import sys, os, random, itertools
from collections import Counter
from math import comb

AQUI = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------------
# Rebajas: cada valor es alfa*w + beta*a
# ---------------------------------------------------------------------------
Z, A, A2, W, WA = 0, 1, 2, 3, 4
AL = (0, 0, 0, 1, 1)
BE = (0, 1, 2, 0, 1)
NOM = ('0', 'A', '2A', 'W', 'WA')
DE_NOM = {x: i for i, x in enumerate(NOM)}


def nopos(al, be):
    """alfa*w + beta*a <= 0 para todo w >= a >= 1 (criterio del cono)."""
    return al <= 0 and al + be <= 0


def b2(x):
    return x * (x - 1) // 2 if x >= 2 else 0


# ---------------------------------------------------------------------------
# Espacios lineales (matroides simples de rango tres)
# ---------------------------------------------------------------------------

def completa(npts, grandes):
    """Rectas de un espacio lineal: las grandes y los pares sueltos.
    Lanza ValueError si un par está en dos rectas grandes."""
    vistos = set()
    for L in grandes:
        L = sorted(L)
        if len(L) < 3:
            raise ValueError('recta chica entre las grandes')
        for pr in itertools.combinations(L, 2):
            if pr in vistos:
                raise ValueError('par repetido %s' % (pr,))
            vistos.add(pr)
    rectas = [frozenset(L) for L in grandes]
    for pr in itertools.combinations(range(npts), 2):
        if pr not in vistos:
            rectas.append(frozenset(pr))
    return rectas


def es_espacio_lineal(npts, rectas):
    cuenta = Counter()
    for L in rectas:
        for pr in itertools.combinations(sorted(L), 2):
            cuenta[pr] += 1
    return all(cuenta[pr] == 1 for pr in itertools.combinations(range(npts), 2))


def restringe(rectas, pts):
    """Rectas de la restricción a pts (con al menos dos puntos)."""
    pts = set(pts)
    out = []
    for L in rectas:
        S = L & pts
        if len(S) >= 2:
            out.append(frozenset(S))
    return out


def recta_de(rectas):
    """Diccionario par -> recta."""
    d = {}
    for L in rectas:
        for pr in itertools.combinations(sorted(L), 2):
            d[pr] = L
    return d


def rango(S, par_recta):
    S = sorted(S)
    if len(S) <= 1:
        return len(S)
    L = par_recta[(S[0], S[1])]
    return 2 if all(x in L for x in S) else 3


def h_dual_directo(pts, rectas):
    """Vector h del dual del matroide de rango tres sobre pts, por conteo directo:
    enumera todos los subconjuntos, toma los independientes del dual (complementos de
    generadores) y pasa del vector f al vector h. Solo para pocos puntos."""
    pts = list(pts)
    n = len(pts)
    rr = restringe(rectas, pts)
    pr = recta_de(rr)
    rk_total = rango(pts, pr)
    f = [0] * (n + 1)
    for mask in range(1 << n):
        S = [pts[i] for i in range(n) if mask >> i & 1]
        if rango(S, pr) == rk_total:
            f[n - len(S)] += 1
    d = n - rk_total
    # h(x) = sum_k f_k x^k (1-x)^(d-k)
    h = [0] * (d + 1)
    for k in range(d + 1):
        for j in range(d - k + 1):
            h[k + j] += f[k] * comb(d - k, j) * (-1) ** j
    return h


def tamanos_largos(pts, rectas):
    return sorted(len(L) for L in restringe(rectas, pts) if len(L) >= 3)


def h_formula(n, tamanos):
    """Fórmula de la §1 de BANDAS: h_i = C(i+2,2) - sum C(i+s-n+2, 2), 0 <= i <= n-3."""
    return [comb(i + 2, 2) - sum(b2(i + s - n + 2) for s in tamanos) for i in range(n - 2)]


def h_prima(n, tamanos):
    """Vector h' de la §3 de BANDAS, 0 <= i <= n-4."""
    return [comb(i + 2, 2) - sum(b2(i + s - n + 3) for s in tamanos) for i in range(n - 3)]


def puntos_buenos(pts, rectas):
    rr = restringe(rectas, pts)
    malos = set()
    for L in rr:
        if len(L) >= 3:
            malos |= L
    return [x for x in pts if x not in malos]


def espacio_azar(n, rng, intentos=None, pesos_tam=None):
    """Espacio lineal al azar sobre n puntos: agrega rectas al azar sin repetir pares."""
    if intentos is None:
        intentos = rng.randint(1, 4 * n)
    if pesos_tam is None:
        tams = [3] * 6 + [4] * 3 + [5] * 2 + [6]
    else:
        tams = pesos_tam
    usados = set()
    grandes = []
    for _ in range(intentos):
        s = rng.choice(tams)
        if s > n - 1:
            continue
        L = sorted(rng.sample(range(n), s))
        prs = list(itertools.combinations(L, 2))
        if any(p in usados for p in prs):
            continue
        usados.update(prs)
        grandes.append(L)
    return grandes


# ---------------------------------------------------------------------------
# Ideales de orden en tres variables (unitarios)
# ---------------------------------------------------------------------------

def monomios(D):
    out = []
    for d in range(D + 1):
        for x in range(d + 1):
            for y in range(d - x + 1):
                out.append((x, y, d - x - y))
    return out


def busca_ideal(D, h, must_in=(), must_out=(), tiempo=120):
    """Busca un ideal de orden puro de grado D en N^3 con h_i monomios en grado i,
    que contenga must_in y evite must_out. Programación lineal entera (HiGHS de SciPy).
    Devuelve el conjunto, 'infactible' o 'sin decidir'."""
    import numpy as np
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import coo_matrix
    if D < 0:
        return set() if not must_in else 'infactible'
    if len(h) != D + 1 or any(x < 0 for x in h):
        return 'infactible'
    ms = monomios(D)
    idx = {m: i for i, m in enumerate(ms)}
    N = len(ms)
    fil, col, val, lb, ub = [], [], [], [], []
    r = 0
    for m, i in idx.items():
        for t in range(3):
            if m[t] >= 1:
                p = list(m); p[t] -= 1
                fil += [r, r]; col += [i, idx[tuple(p)]]; val += [1, -1]
                lb.append(-np.inf); ub.append(0); r += 1
        if sum(m) < D:
            fil.append(r); col.append(i); val.append(1)
            for t in range(3):
                q = list(m); q[t] += 1
                fil.append(r); col.append(idx[tuple(q)]); val.append(-1)
            lb.append(-np.inf); ub.append(0); r += 1
    for d in range(D + 1):
        for m in ms:
            if sum(m) == d:
                fil.append(r); col.append(idx[m]); val.append(1)
        lb.append(h[d]); ub.append(h[d]); r += 1
    Amat = coo_matrix((val, (fil, col)), shape=(r, N)).tocsr()
    lo = np.zeros(N); up = np.ones(N)
    for m in must_in:
        if m not in idx:
            return 'infactible'
        lo[idx[m]] = 1
    for m in must_out:
        if m in idx:
            up[idx[m]] = 0
    if (lo > up).any():
        return 'infactible'
    res = milp(c=np.zeros(N), constraints=[LinearConstraint(Amat, np.array(lb), np.array(ub))],
               integrality=np.ones(N), bounds=Bounds(lo, up), options={'time_limit': tiempo})
    if res.status == 0:
        x = np.round(res.x).astype(int)
        return {ms[i] for i in range(N) if x[i] == 1}
    if res.status == 2:
        return 'infactible'
    return 'sin decidir'


def busca_ideal_z3(D, h, must_in=(), must_out=(), tiempo_ms=120000):
    """Misma búsqueda con z3 (control cruzado)."""
    import z3
    if D < 0:
        return set() if not must_in else 'infactible'
    if len(h) != D + 1 or any(x < 0 for x in h):
        return 'infactible'
    ms = monomios(D)
    X = {m: z3.Bool('u_%d_%d_%d' % m) for m in ms}
    S = z3.Solver()
    S.set('timeout', tiempo_ms)
    for m in ms:
        for t in range(3):
            if m[t] >= 1:
                p = list(m); p[t] -= 1
                S.add(z3.Implies(X[m], X[tuple(p)]))
        if sum(m) < D:
            sucs = []
            for t in range(3):
                q = list(m); q[t] += 1
                sucs.append(X[tuple(q)])
            S.add(z3.Implies(X[m], z3.Or(sucs)))
    for d in range(D + 1):
        S.add(z3.PbEq([(X[m], 1) for m in ms if sum(m) == d], h[d]))
    for m in must_in:
        if m not in X:
            return 'infactible'
        S.add(X[m])
    for m in must_out:
        if m in X:
            S.add(z3.Not(X[m]))
    r = S.check()
    if r == z3.sat:
        M = S.model()
        return {m for m in ms if z3.is_true(M.eval(X[m], model_completion=True))}
    return 'infactible' if r == z3.unsat else 'sin decidir'


def verifica_ideal_unitario(G, D, h):
    """Cierre por divisores, pureza en grado D y conteo por grado."""
    G = set(G)
    for m in G:
        if min(m) < 0 or sum(m) > D:
            return False, ('fuera', m)
        for t in range(3):
            if m[t] >= 1:
                p = list(m); p[t] -= 1
                if tuple(p) not in G:
                    return False, ('cierre', m)
        if sum(m) < D:
            if not any(tuple(m[u] + (1 if u == t else 0) for u in range(3)) in G for t in range(3)):
                return False, ('maximal bajo', m)
    cnt = Counter(sum(m) for m in G)
    hv = [cnt[d] for d in range(D + 1)]
    if hv != list(h):
        return False, ('vector', hv, list(h))
    return True, None


def cara(n):
    """Cara F = {(x, y, 0) : x + y <= n - 3}."""
    return [(x, d - x, 0) for d in range(n - 2) for x in range(d + 1)]


def unidad(n, j):
    return (j, n - 3 - j, 0)


# ---------------------------------------------------------------------------
# Cuadrículas: verificador propio de las reglas para todo w >= a
# ---------------------------------------------------------------------------

def verifica(n, m, d, U=()):
    """d[j][i] con j columna (punto de Q) e i fila (punto de T).
    U: columnas j cuya unidad (j, n-3-j, 0) está en G_Q^0.
    Reglas: CUADRADOS_UNO_TRES §1, SEGMENTOS §1 y BANDAS §1. Sin unidades de G_T^0.
    Devuelve (fallas, columnas que usaron su unidad)."""
    fallas, usadas = [], set()
    U = set(U)
    filas2a = [i for i in range(m) if d[n - 1][i] == A2]
    cprima = len(filas2a)
    for j in range(n):
        for i in range(m):
            x = d[j][i]
            if x not in (Z, A, A2, W, WA):
                fallas.append(('valor', j, i)); continue
            al, be = AL[x], BE[x]
            bal, bbe = n - 1 - j, m - 1 - i
            if not nopos(al - bal, be - bbe):
                fallas.append(('d>b', j, i))
            if j < n - 1:
                y = d[j + 1][i]
                if not nopos(al - AL[y] - 1, be - BE[y]):
                    fallas.append(('monotonia_h', j, i))
            if i < m - 1:
                y = d[j][i + 1]
                if not nopos(al - AL[y], be - BE[y] - 1):
                    fallas.append(('monotonia_v', j, i))
            if i == m - 1 and not nopos(al - 1, be):
                fallas.append(('borde_fila', j, i))
            if j == n - 1:
                ok = nopos(al, be - 1) or (x == A2 and i % 3 == 0 and i // 3 < cprima)
                if not ok:
                    fallas.append(('borde_columna', j, i))
            vacia = (al == bal and be == bbe)
            if x != Z and not vacia:
                ok = False
                if j < n - 1:
                    y = d[j + 1][i]
                    if al - AL[y] == 1 and be - BE[y] == 0:
                        ok = True
                if i < m - 1:
                    y = d[j][i + 1]
                    if al - AL[y] == 0 and be - BE[y] == 1:
                        ok = True
                if not ok and i == m - 1 and x == W and j <= n - 3 and j in U:
                    ok = True
                    usadas.add(j)
                if not ok:
                    fallas.append(('pureza', j, i, NOM[x]))
    return fallas, usadas


def multiconjunto(d):
    c = Counter()
    for col in d:
        for x in col:
            if x != Z:
                c[x] += 1
    return c


def multiconjunto_M(H, C, V, V3):
    return Counter({k: v for k, v in {W: H + C, A: V + C + V3, WA: C, A2: V3}.items() if v})


def dibuja(d):
    n, m = len(d), len(d[0])
    return '\n'.join(' '.join('%2s' % NOM[d[j][i]] for j in range(n)) for i in range(m))


def lee(txt):
    filas = [r.split() for r in txt.strip().splitlines()]
    m, n = len(filas), len(filas[0])
    return [[DE_NOM[filas[i][j]] for i in range(m)] for j in range(n)]


# ---------------------------------------------------------------------------
# DS″: lectura propia de BANDAS §4 sobre DS′ de SEGMENTOS §2
# ---------------------------------------------------------------------------

CLAVES = ('s', 'h', 't', 'g', 'b', 'c', 'v', 'z', 'gam', 'ew', 'gl')


def palabra(sol, k):
    t, s, h = sol['t'][k], sol['s'][k], sol['h'][k]
    return 'H' * t + 'S' * s + 'H' * (h - t)


def alturas(sol):
    n, m = sol['n'], sol['m']
    p, eps = divmod(n, 2)
    E = [0] * n
    for k in range(p):
        ell = 2 * sol['s'][k] + sol['h'][k]
        E[2 * k] = m - ell
        E[2 * k + 1] = m - ell + sol['t'][k] + 2 * sol['g'][k]
        if eps and k == p - 1 and sol['ew'] and ell == 1 and sol['t'][k] == 1:
            E[2 * k + 1] -= 1
    if eps:
        es = sol['b'][p - 1] if p >= 1 else 0
        E[n - 1] = (m - 2 + 2 * sol['gl']) if es else m
    return E


def modo(sol, k):
    """Modo de la banda del par k (1, 2 o 3), o 0 si no hay banda o no cumple ninguno."""
    n, m = sol['n'], sol['m']
    p, eps = divmod(n, 2)
    if not sol['b'][k]:
        return 0
    if k == p - 1:
        return 3 if eps else 0
    s1, h1, t1 = sol['s'][k + 1], sol['h'][k + 1], sol['t'][k + 1]
    if s1 >= 1 and h1 == t1:
        return 1
    ell1 = 2 * s1 + h1
    j = 2 * k + 2
    c, v, z = sol['c'][j], sol['v'][j], sol['z'][j]
    if ell1 == 0 and z == 0 and (v >= 1 or c >= 1):
        return 2
    return 0


def unidades(sol):
    n = sol['n']
    p = n // 2
    U = set()
    for k in range(p):
        if sol['b'][k]:
            U.add(2 * k)
            if modo(sol, k) == 1:
                U.add(2 * k + 1)
    if sol['ew']:
        U.add(n - 3)
    return U


def construye(sol):
    """Cuadrícula de una solución de DS″. Lanza AssertionError o ValueError si la
    solución viola la definición o si dos piezas dan valores distintos a una celda."""
    n, m = sol['n'], sol['m']
    p, eps = divmod(n, 2)
    s, h, t, g, b = sol['s'], sol['h'], sol['t'], sol['g'], sol['b']
    c, v, z, gam = sol['c'], sol['v'], sol['z'], sol['gam']
    ew, gl = sol['ew'], sol['gl']
    d = [[None] * m for _ in range(n)]

    def pon(j, i, x):
        assert 0 <= i < m, ('fila fuera', j, i)
        if d[j][i] is not None and d[j][i] != x:
            raise ValueError(('choque', j, i, NOM[d[j][i]], NOM[x]))
        d[j][i] = x

    assert len(b) == p
    if eps == 0 and p >= 1:
        assert b[p - 1] == 0, 'n par: sin banda en el último par'
    assert ew in (0, 1) and gl in (0, 1)
    if ew or gl:
        assert eps == 1 and p >= 1
    es = b[p - 1] if (eps and p >= 1) else 0
    assert es + ew <= 1, 'ew excluye la banda del último par'
    assert gl <= es, 'colgante en la libre solo con la cadena es'
    for k in range(p):
        assert min(s[k], h[k]) >= 0 and 2 * s[k] + h[k] <= m
        assert t[k] in (0, 1) and t[k] <= h[k] and g[k] in (0, 1) and b[k] in (0, 1)
        if g[k]:
            assert t[k] == 0 and s[k] >= 1, 'colgante: t = 0 y s >= 1'
        if b[k]:
            assert s[k] >= 1 and h[k] == t[k], 'banda: L_k termina en S'
            if g[k]:
                assert s[k] >= 2, 'banda con colgante: s >= 2'
            assert modo(sol, k) in (1, 2, 3), 'banda sin modo'
    if ew:
        assert palabra(sol, p - 1)[-1:] == 'H', 'ew: L_{p-1} termina en H'
    # segmentos y frentes
    for k in range(p):
        Lc, Rc = 2 * k, 2 * k + 1
        ell = 2 * s[k] + h[k]
        i = m - ell
        for ch in palabra(sol, k):
            if ch == 'H':
                pon(Lc, i, W); pon(Rc, i, Z); i += 1
            else:
                pon(Lc, i, WA); pon(Lc, i + 1, W); pon(Rc, i, A); pon(Rc, i + 1, Z); i += 2
        assert i == m
        if b[k]:
            # la banda reemplaza el frente (a, 0) de la S de abajo
            assert d[Lc][m - 2] == WA and d[Lc][m - 1] == W
            assert d[Rc][m - 2] == A and d[Rc][m - 1] == Z
            d[Rc][m - 2] = WA
            d[Rc][m - 1] = W
    if ew:
        Rc = 2 * (p - 1) + 1
        assert d[Rc][m - 1] == Z
        d[Rc][m - 1] = W
    if es:
        pon(n - 1, m - 2, A)
        pon(n - 1, m - 1, Z)
    # zonas libres
    E = alturas(sol)
    for j in range(n):
        gj = gam[j]
        if j < 2 * p:
            assert gj == (g[j // 2] if j % 2 else 0)
        else:
            assert gj == gl
        assert min(c[j], v[j], z[j]) >= 0
        assert 3 * c[j] + 2 * v[j] + z[j] + 3 * gj == E[j], ('altura', j)
        i = 0
        for _ in range(c[j]):
            pon(j, i, A2); pon(j, i + 1, A); pon(j, i + 2, Z); i += 3
        for _ in range(v[j]):
            pon(j, i, A); pon(j, i + 1, Z); i += 2
        for _ in range(z[j]):
            pon(j, i, Z); i += 1
        if gj:
            pon(j, i, A2); pon(j, i + 1, A); pon(j, i + 2, Z); i += 3
    if gam[n - 1]:
        assert v[n - 1] == 0 and z[n - 1] == 0, 'última columna con colgante'
    for j in range(n):
        for i in range(m):
            assert d[j][i] is not None, ('celda sin valor', j, i)
    # regla de enfrentamiento
    for j in range(n - 1):
        for i in range(m):
            if d[j][i] == A2:
                assert d[j + 1][i] != Z, ('enfrentamiento', j, i)
    return d


def conteos(sol):
    n = sol['n']
    p, eps = divmod(n, 2)
    C = sum(sol['s']) + sum(sol['b'])
    H = sum(sol['h']) + sol['ew']
    V3 = sum(sol['c']) + sum(sol['gam'])
    es = sol['b'][p - 1] if (eps and p >= 1) else 0
    V = sum(sol['v']) - sum(sol['g']) - sol['gl'] - 2 * sum(sol['b']) + es
    return H, C, V, V3


def modelo_ds2(n, m, semilla=0, tiempo_ms=60000, solo_ds1=False, omite=(), U_max=None):
    """Modelo z3 de DS″. solo_ds1: sin bandas fuera del par p-1 (eso es DS′).
    omite: condiciones que se quitan (controles negativos).
    U_max: si no es None, conjunto de columnas que pueden pedir unidad."""
    import z3
    p, eps = divmod(n, 2)
    S = z3.Solver()
    S.set('timeout', tiempo_ms)
    S.set('random_seed', semilla)
    I = z3.Int
    s = [I('s%d' % k) for k in range(p)]
    h = [I('h%d' % k) for k in range(p)]
    t = [I('t%d' % k) for k in range(p)]
    g = [I('g%d' % k) for k in range(p)]
    b = [I('b%d' % k) for k in range(p)]
    hq = [I('hq%d' % k) for k in range(p)]
    hr = [I('hr%d' % k) for k in range(p)]
    c = [I('c%d' % j) for j in range(n)]
    cq = [I('cq%d' % j) for j in range(n)]
    cr = [I('cr%d' % j) for j in range(n)]
    v = [I('v%d' % j) for j in range(n)]
    z = [I('z%d' % j) for j in range(n)]
    gam = [I('gam%d' % j) for j in range(n)]
    ew, gl = I('ew'), I('gl')
    bit = lambda x: z3.Or(x == 0, x == 1)
    for k in range(p):
        S.add(s[k] >= 0, h[k] >= 0, bit(t[k]), bit(g[k]), bit(b[k]), bit(hr[k]), hq[k] >= 0,
              h[k] == 2 * hq[k] + hr[k], 2 * s[k] + h[k] <= m, t[k] <= h[k])
        S.add(z3.Implies(g[k] == 1, z3.And(t[k] == 0, s[k] >= 1)))
        if 'banda_termina_S' not in omite:
            S.add(z3.Implies(b[k] == 1, z3.And(s[k] >= 1, h[k] == t[k])))
        else:
            S.add(z3.Implies(b[k] == 1, s[k] >= 1))
        if 'banda_colgante_s2' not in omite:
            S.add(z3.Implies(z3.And(b[k] == 1, g[k] == 1), s[k] >= 2))
        if solo_ds1 and k < p - 1:
            S.add(b[k] == 0)
    for j in range(n):
        S.add(c[j] >= 0, v[j] >= 0, z[j] >= 0, bit(gam[j]), bit(cr[j]), cq[j] >= 0,
              c[j] == 2 * cq[j] + cr[j])
    S.add(bit(ew), bit(gl))
    es = b[p - 1] if (eps and p >= 1) else 0
    if p >= 1 and eps == 0 and 'n_par_sin_banda' not in omite:
        S.add(b[p - 1] == 0)
    if eps == 0 or p == 0:
        S.add(ew == 0, gl == 0)
    else:
        k = p - 1
        if 'ew_excluye_banda' not in omite:
            S.add(es + ew <= 1)
        S.add(gl <= es)
        S.add(z3.Implies(ew == 1, z3.Or(h[k] - t[k] >= 1, z3.And(s[k] == 0, h[k] >= 1))))
    ell = [2 * s[k] + h[k] for k in range(p)]
    E = [None] * n
    for k in range(p):
        E[2 * k] = m - ell[k]
        perd = 0
        if eps and k == p - 1:
            perd = z3.If(z3.And(ew == 1, ell[k] == 1, t[k] == 1), 1, 0)
        E[2 * k + 1] = m - ell[k] + t[k] + 2 * g[k] - perd
        S.add(gam[2 * k] == 0, gam[2 * k + 1] == g[k])
    if eps:
        E[n - 1] = z3.If(es == 1, m - 2 + 2 * gl, m) if p >= 1 else m
        S.add(gam[n - 1] == gl)
    for j in range(n):
        S.add(3 * c[j] + 2 * v[j] + z[j] + 3 * gam[j] == E[j])
    if 'ultima_columna' not in omite:
        S.add(z3.Implies(gam[n - 1] == 1, z3.And(v[n - 1] == 0, z[n - 1] == 0)))

    def zona(j, i):
        tri = (A2, A, Z)[i % 3]
        vert_a = (cr[j] == (i % 2))   # (i - 3c) par <=> c y i de igual paridad
        return z3.If(i < 3 * c[j], tri,
               z3.If(i < 3 * c[j] + 2 * v[j], z3.If(vert_a, A, Z),
               z3.If(i < 3 * c[j] + 2 * v[j] + z[j], Z,
               z3.If(z3.And(gam[j] == 1, i == E[j] - 3), A2,
               z3.If(z3.And(gam[j] == 1, i == E[j] - 2), A, Z)))))

    def fila_alta_S(k, i):
        # la fila i es la fila de arriba de una S del par k.
        # ini = m - 2s - h + t; (i - ini) par <=> (h - t) y (m - i) de igual paridad
        # <=> (hr + t) y (m - i) de igual paridad, con h = 2 hq + hr.
        ini = m - ell[k] + t[k]
        par = (hr[k] == t[k]) if (m - i) % 2 == 0 else (hr[k] != t[k])
        return z3.And(i >= ini, i < ini + 2 * s[k], par)

    d = [[None] * m for _ in range(n)]
    choques = []   # celdas donde una banda, ew o la cadena es pisa una zona libre
    for k in range(p):
        Lc, Rc = 2 * k, 2 * k + 1
        for i in range(m):
            enseg = (i >= m - ell[k])
            d[Lc][i] = z3.If(enseg, z3.If(fila_alta_S(k, i), WA, W), zona(Lc, i))
            fr = z3.If(enseg, z3.If(fila_alta_S(k, i), A, Z), Z)
            base = z3.If(i < E[Rc], zona(Rc, i), fr)
            # solapes de zona y frente: deben coincidir (t_k = 1 o colgante)
            S.add(z3.Implies(z3.And(i < E[Rc], enseg), zona(Rc, i) == fr))
            # la banda y ew tienen prioridad; en el modelo completo no pisan la zona
            if i == m - 2:
                d[Rc][i] = z3.If(b[k] == 1, WA, base)
                choques.append(z3.And(b[k] == 1, i < E[Rc]))
            elif i == m - 1:
                cond = (b[k] == 1)
                if eps and k == p - 1:
                    cond = z3.Or(cond, ew == 1)
                d[Rc][i] = z3.If(cond, W, base)
                choques.append(z3.And(cond, i < E[Rc]))
            else:
                d[Rc][i] = base
    if eps:
        j = n - 1
        for i in range(m):
            fr = A if i == m - 2 else Z
            if i >= m - 2 and p >= 1:
                d[j][i] = z3.If(z3.And(es == 1, i >= E[j]), fr, zona(j, i))
                S.add(z3.Implies(z3.And(es == 1, i < E[j]), zona(j, i) == fr))
            else:
                d[j][i] = zona(j, i)
    if 'sin_choques' not in omite:
        for x in choques:
            S.add(z3.Not(x))
    # modos de cada banda
    modo1 = [None] * p
    modo2 = [None] * p
    for k in range(p):
        if k < p - 1:
            j = 2 * k + 2
            if 'modo1_sin_S' in omite:
                modo1[k] = (s[k + 1] + h[k + 1] >= 1)
            else:
                modo1[k] = z3.And(s[k + 1] >= 1, h[k + 1] == t[k + 1])
            if 'modo2_sin_a0' in omite:
                modo2[k] = (ell[k + 1] == 0)
            else:
                modo2[k] = z3.And(ell[k + 1] == 0, d[j][m - 2] == A, d[j][m - 1] == Z)
            if 'modos' not in omite:
                S.add(z3.Implies(b[k] == 1, z3.Or(modo1[k], modo2[k])))
        else:
            modo1[k] = z3.BoolVal(False)
            modo2[k] = z3.BoolVal(False)
    # regla de enfrentamiento
    if 'enfrentamiento' not in omite:
        for j in range(n - 1):
            for i in range(m):
                S.add(z3.Implies(d[j][i] == A2, d[j + 1][i] != Z))
    # unidades pedidas
    Uexpr = {}
    for j in range(n):
        conds = []
        for k in range(p):
            if j == 2 * k:
                conds.append(b[k] == 1)
            if j == 2 * k + 1:
                conds.append(z3.And(b[k] == 1, modo1[k]))
        if eps and j == n - 3:
            conds.append(ew == 1)
        Uexpr[j] = z3.Or(conds) if conds else z3.BoolVal(False)
    if U_max is not None:
        for j in range(n):
            if j not in U_max:
                S.add(z3.Not(Uexpr[j]))
    sb = z3.Sum(b) if p else 0
    coef_b = 1 if 'conteo_sin_2b' in omite else 2
    cnt = dict(C=(z3.Sum(s) if p else 0) + sb,
               H=(z3.Sum(h) if p else 0) + ew,
               V3=z3.Sum(c) + z3.Sum(gam),
               V=z3.Sum(v) - (z3.Sum(g) if p else 0) - gl - coef_b * sb + es)
    var = dict(s=s, h=h, t=t, g=g, b=b, c=c, v=v, z=z, gam=gam, ew=ew, gl=gl, d=d, E=E, U=Uexpr,
               modo1=modo1, modo2=modo2)
    return S, var, cnt


def violaciones_z3(n, m, var, quita_unidades=(), cnt=None):
    """Fórmulas z3: cada una es verdadera si la cuadrícula simbólica viola una regla
    en una celda. quita_unidades: columnas cuya unidad se niega aunque DS″ la pida.
    Devuelve una lista de pares (etiqueta, fórmula)."""
    import z3
    d = var['d']
    al = lambda x: z3.If(x >= W, 1, 0)
    be = lambda x: z3.If(x == A, 1, z3.If(x == A2, 2, z3.If(x == WA, 1, 0)))
    malo = lambda x, y: z3.Or(x > 0, x + y > 0)
    c2a = z3.Sum([z3.If(d[n - 1][i] == A2, 1, 0) for i in range(m)])
    out = []
    for j in range(n):
        for i in range(m):
            x = d[j][i]
            bal, bbe = n - 1 - j, m - 1 - i
            out.append((('d>b', j, i), malo(al(x) - bal, be(x) - bbe)))
            if j < n - 1:
                y = d[j + 1][i]
                out.append((('monotonia_h', j, i), malo(al(x) - al(y) - 1, be(x) - be(y))))
            if i < m - 1:
                y = d[j][i + 1]
                out.append((('monotonia_v', j, i), malo(al(x) - al(y), be(x) - be(y) - 1)))
            if i == m - 1:
                out.append((('borde_fila', j, i), malo(al(x) - 1, be(x))))
            if j == n - 1:
                ok2a = z3.And(x == A2, c2a > i // 3) if i % 3 == 0 else z3.BoolVal(False)
                out.append((('borde_columna', j, i), z3.Not(z3.Or(x == Z, x == A, ok2a))))
            vacia = z3.And(al(x) == bal, be(x) == bbe)
            ok = [x == Z, vacia]
            if j < n - 1:
                y = d[j + 1][i]
                ok.append(z3.And(al(x) - al(y) == 1, be(x) - be(y) == 0))
            if i < m - 1:
                y = d[j][i + 1]
                ok.append(z3.And(al(x) - al(y) == 0, be(x) - be(y) == 1))
            if i == m - 1 and j <= n - 3 and j not in quita_unidades:
                ok.append(z3.And(x == W, var['U'][j]))
            out.append((('pureza', j, i), z3.Not(z3.Or(ok))))
    if cnt is not None:
        cuenta = lambda val: z3.Sum([z3.If(d[j][i] == val, 1, 0) for j in range(n) for i in range(m)])
        out.append((('multiconjunto', 'WA'), cuenta(WA) != cnt['C']))
        out.append((('multiconjunto', 'W'), cuenta(W) != cnt['H'] + cnt['C']))
        out.append((('multiconjunto', 'A'), cuenta(A) != cnt['V'] + cnt['C'] + cnt['V3']))
        out.append((('multiconjunto', '2A'), cuenta(A2) != cnt['V3']))
    return out


def extrae(n, m, M, var):
    import z3
    ev = lambda x: M.eval(x, model_completion=True).as_long() if not isinstance(x, int) else x
    sol = dict(n=n, m=m)
    for k in ('s', 'h', 't', 'g', 'b', 'c', 'v', 'z', 'gam'):
        sol[k] = [ev(x) for x in var[k]]
    sol['ew'] = ev(var['ew'])
    sol['gl'] = ev(var['gl'])
    val = [[ev(var['d'][j][i]) for i in range(m)] for j in range(n)]
    Uz3 = {j for j in range(n) if z3.is_true(M.eval(var['U'][j], model_completion=True))}
    return sol, val, Uz3


def resuelve(n, m, H, C, V, V3, tiempo_ms=60000, semilla=0, solo_ds1=False, extra=None, U_max=None):
    """Busca una solución de DS″ (o DS′ si solo_ds1). Devuelve (sol, val, U), 'unsat' o 'unknown'."""
    import z3
    S, var, cnt = modelo_ds2(n, m, semilla=semilla, tiempo_ms=tiempo_ms, solo_ds1=solo_ds1, U_max=U_max)
    S.add(cnt['H'] == H, cnt['C'] == C, cnt['V'] == V, cnt['V3'] == V3)
    if extra:
        for f in extra(var):
            S.add(f)
    r = S.check()
    if r == z3.sat:
        return extrae(n, m, S.model(), var)
    return 'unsat' if r == z3.unsat else 'unknown'


def comprueba(sol, val=None, Uz3=None, vector=None):
    """Construye, compara con el modelo z3 y verifica para todo w >= a.
    Devuelve (d, fallas, U, usadas)."""
    n, m = sol['n'], sol['m']
    d = construye(sol)
    if val is not None:
        assert d == val, 'el constructor difiere del modelo z3'
    U = unidades(sol)
    if Uz3 is not None:
        assert U == Uz3, ('unidades distintas', U, Uz3)
    H, C, V, V3 = conteos(sol)
    assert multiconjunto(d) == multiconjunto_M(H, C, V, V3), (multiconjunto(d), (H, C, V, V3))
    if vector is not None:
        assert (H, C, V, V3) == tuple(vector), ((H, C, V, V3), vector)
    fallas, usadas = verifica(n, m, d, U)
    return d, fallas, U, usadas


# ---------------------------------------------------------------------------
# Buscador general: cuadrícula válida para todo w >= a con unidades U
# ---------------------------------------------------------------------------

def busca_cuadricula(n, m, H, C, V, V3, U=(), tiempo_ms=120000, semilla=0, extra=None):
    """z3 sobre los valores de cada celda. Reglas para todo w >= a por el criterio del cono.
    Pureza: igualdad universal o unidad en (j, m-1) con j en U. Última columna:
    2a solo en las filas 3b con b menor que la cantidad de 2a de esa columna."""
    import z3
    S = z3.Solver()
    S.set('timeout', tiempo_ms)
    S.set('random_seed', semilla)
    U = set(U)
    d = [[z3.Int('x_%d_%d' % (j, i)) for i in range(m)] for j in range(n)]
    al = lambda x: z3.If(x >= W, 1, 0)
    be = lambda x: z3.If(x == A, 1, z3.If(x == A2, 2, z3.If(x == WA, 1, 0)))
    le0 = lambda x, y: z3.And(x <= 0, x + y <= 0)
    cnt = lambda val: z3.Sum([z3.If(d[j][i] == val, 1, 0) for j in range(n) for i in range(m)])
    S.add(cnt(WA) == C, cnt(W) == H + C, cnt(A) == V + C + V3, cnt(A2) == V3)
    c2a = z3.Sum([z3.If(d[n - 1][i] == A2, 1, 0) for i in range(m)])
    for j in range(n):
        for i in range(m):
            x = d[j][i]
            S.add(x >= 0, x <= 4)
            bal, bbe = n - 1 - j, m - 1 - i
            S.add(le0(al(x) - bal, be(x) - bbe))
            if j < n - 1:
                y = d[j + 1][i]
                S.add(le0(al(x) - al(y) - 1, be(x) - be(y)))
            if i < m - 1:
                y = d[j][i + 1]
                S.add(le0(al(x) - al(y), be(x) - be(y) - 1))
            if i == m - 1:
                S.add(le0(al(x) - 1, be(x)))
            if j == n - 1:
                ok2a = z3.And(x == A2, c2a > i // 3) if i % 3 == 0 else z3.BoolVal(False)
                S.add(z3.Or(x == Z, x == A, ok2a))
            vacia = z3.And(al(x) == bal, be(x) == bbe)
            okp = [x == Z, vacia]
            if j < n - 1:
                y = d[j + 1][i]
                okp.append(z3.And(al(x) - al(y) == 1, be(x) - be(y) == 0))
            if i < m - 1:
                y = d[j][i + 1]
                okp.append(z3.And(al(x) - al(y) == 0, be(x) - be(y) == 1))
            if i == m - 1 and j <= n - 3 and j in U:
                okp.append(x == W)
            S.add(z3.Or(okp))
    if extra:
        for f in extra(d):
            S.add(f)
    r = S.check()
    if r == z3.sat:
        M = S.model()
        return [[M.eval(d[j][i], model_completion=True).as_long() for i in range(m)] for j in range(n)]
    return 'unsat' if r == z3.unsat else 'unknown'


# ---------------------------------------------------------------------------
# Ideal 3D completo y su control
# ---------------------------------------------------------------------------

def arma_ideal(n, m, w, a, d, GQ, GT):
    """G = cuadrícula ∪ (G_Q + A e_z) ∪ (G_T + W e_x) de CUADRADOS_UNO_TRES §1.
    G_Q dilata G_Q^0 por w; G_T dilata G_T^0 por a."""
    Wt, At = n * w, m * a
    S = set()
    for j in range(n):
        for i in range(m):
            x = d[j][i]
            dv = AL[x] * w + BE[x] * a
            hgt = (n - 1 - j) * w + (m - 1 - i) * a - dv
            assert hgt >= 0
            for X in range(j * w, (j + 1) * w):
                for Zc in range(i * a, (i + 1) * a):
                    for Y in range(hgt):
                        S.add((X, Y, Zc))
    for (x0, y0, z0) in GQ:
        for X in range(x0 * w, (x0 + 1) * w):
            for Y in range(y0 * w, (y0 + 1) * w):
                for Zc in range(z0 * w, (z0 + 1) * w):
                    S.add((X, Y, At + Zc))
    for (x0, y0, z0) in GT:
        for X in range(x0 * a, (x0 + 1) * a):
            for Y in range(y0 * a, (y0 + 1) * a):
                for Zc in range(z0 * a, (z0 + 1) * a):
                    S.add((Wt + X, Y, Zc))
    return S


def h_expansion(pesos, rectas):
    """Vector h del dual de la expansión ponderada (cada punto p se vuelve una clase
    paralela de tamaño pesos[p]). Por incidencias: cuenta los generadores con la
    función generatriz de los conjuntos contenidos en una recta."""
    E = sum(pesos)

    def pol_uno_mas_t(k):
        return [comb(k, i) for i in range(k + 1)]

    def suma(p1, p2, sg=1):
        out = [0] * max(len(p1), len(p2))
        for i, x in enumerate(p1):
            out[i] += x
        for i, x in enumerate(p2):
            out[i] += sg * x
        return out

    total = pol_uno_mas_t(E)
    nogen = [1]
    for p, wp in enumerate(pesos):
        q = pol_uno_mas_t(wp); q[0] -= 1
        nogen = suma(nogen, q)
    for L in rectas:
        tot = pol_uno_mas_t(sum(pesos[p] for p in L))
        tot[0] -= 1
        for p in L:
            q = pol_uno_mas_t(pesos[p]); q[0] -= 1
            tot = suma(tot, q, -1)
        nogen = suma(nogen, tot)
    gen = suma(total, nogen, -1)       # gen[s] = generadores de tamaño s
    dd = E - 3
    f = [0] * (dd + 1)                 # independientes del dual de tamaño k
    for k in range(dd + 1):
        f[k] = gen[E - k] if E - k < len(gen) else 0
    h = [0] * (dd + 1)
    for k in range(dd + 1):
        for j in range(dd - k + 1):
            h[k + j] += f[k] * comb(dd - k, j) * (-1) ** j
    return h


def verifica_ideal_3d(S, M, h_esperado):
    """Cierre por divisores, pureza en grado M - 3 y serie exacta."""
    for (x, y, z) in S:
        if x and (x - 1, y, z) not in S:
            return False, ('cierre', (x, y, z))
        if y and (x, y - 1, z) not in S:
            return False, ('cierre', (x, y, z))
        if z and (x, y, z - 1) not in S:
            return False, ('cierre', (x, y, z))
    maxg = M - 3
    for (x, y, z) in S:
        if (x + 1, y, z) in S or (x, y + 1, z) in S or (x, y, z + 1) in S:
            continue
        if x + y + z != maxg:
            return False, ('maximal de grado %d' % (x + y + z), (x, y, z))
    cnt = Counter(x + y + z for (x, y, z) in S)
    hv = [cnt[k] for k in range(maxg + 1)]
    if hv != list(h_esperado):
        return False, ('serie', [(k, hv[k], h_esperado[k]) for k in range(maxg + 1) if hv[k] != h_esperado[k]][:5])
    return True, len(S)


# ---------------------------------------------------------------------------
# Espacios de SEGMENTOS (transcritos del texto)
# ---------------------------------------------------------------------------

def espacio_5_11():
    """SEGMENTOS §10 (antes §9): (n, m, H, C, V, V3) = (5, 11, 0, 10, 0, 5).
    Q = q1..q5 -> 0..4; T: t0 -> 5, u_k -> 4 + 2k, u_k' -> 5 + 2k."""
    q = {k: k - 1 for k in range(1, 6)}
    t0 = 5
    u = {k: 4 + 2 * k for k in range(1, 6)}
    up = {k: 5 + 2 * k for k in range(1, 6)}
    grandes = [[q[k], t0, u[k], up[k]] for k in range(1, 6)]
    cuad = [(4, 5, u[1], u[3]), (2, 3, u[1], up[4]), (2, 4, up[1], up[5]), (3, 5, up[1], u[2]),
            (1, 4, u[2], up[3]), (3, 4, up[2], u[5]), (1, 5, up[2], up[4]), (1, 2, u[3], u[5]),
            (2, 5, up[3], u[4]), (1, 3, u[4], up[5])]
    for (a1, a2, x, y) in cuad:
        grandes.append([q[a1], q[a2], x, y])
    return 5, 11, completa(16, grandes)


def espacio_9_11():
    """SEGMENTOS §7: (9, 11, 0, 22, 0, 1). Q = 0..8, T = 0..10 -> 9..19."""
    T = lambda x: 9 + x
    grandes = [[0, T(0), T(1), T(2)]]
    tabla = [((0, 1), (6, 8)), ((0, 4), (4, 9)), ((0, 6), (5, 10)), ((0, 8), (3, 7)),
             ((1, 2), (1, 7)), ((1, 4), (0, 10)), ((1, 7), (3, 4)), ((1, 8), (2, 5)),
             ((2, 3), (2, 6)), ((2, 5), (3, 10)), ((2, 7), (5, 9)), ((2, 8), (0, 4)),
             ((3, 4), (7, 8)), ((3, 5), (0, 5)), ((3, 6), (1, 4)), ((3, 8), (9, 10)),
             ((4, 6), (2, 3)), ((4, 7), (1, 6)), ((5, 6), (6, 9)), ((5, 7), (2, 7)),
             ((5, 8), (1, 8)), ((6, 7), (0, 8))]
    for (qq, tt) in tabla:
        grandes.append([qq[0], qq[1], T(tt[0]), T(tt[1])])
    return 9, 11, completa(20, grandes)


def tipos_mixtos(n, rectas):
    c = Counter()
    for L in rectas:
        r = sum(1 for x in L if x < n)
        s = len(L) - r
        if r and s and r + s >= 3:
            c[(r, s)] += 1
    return c


# ---------------------------------------------------------------------------
# Modelo por punto (reutiliza ../revision_segmentos/lib_seg.py, de otra revisora)
# ---------------------------------------------------------------------------

def candidatos_por_punto(n, m, holgura_max):
    sys.path.insert(0, os.path.join(AQUI, '..', 'revision_segmentos'))
    import lib_seg
    out = []
    for vec in lib_seg.candidatos(n, m, holgura_max):
        if lib_seg.modelo_por_punto_dp(n, m, *vec):
            out.append(vec)
    return out
