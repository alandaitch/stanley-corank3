# Biblioteca de la revisión de SEGMENTOS.md.
# Escrita desde el texto de las notas. No usa el código del autor.
# Valores de rebaja: 0, a, 2a, w, w+a. Cada uno es alfa*w + beta*a.
import sys, os
from collections import Counter
from itertools import combinations

Z, A, A2, W, WA = 0, 1, 2, 3, 4
ALFA = (0, 0, 0, 1, 1)
BETA = (0, 1, 2, 0, 1)
NOM = ('0', 'A', '2A', 'W', 'WA')
DE_NOM = {x: i for i, x in enumerate(NOM)}


def le0(al, be):
    """alfa*w + beta*a <= 0 para todo w >= a >= 1."""
    return al <= 0 and al + be <= 0


# ---------------------------------------------------------------------------
# Verificador propio de las reglas locales para todo w >= a
# ---------------------------------------------------------------------------

def verifica(n, m, d, unidades_q=()):
    """d[j][i]: columna j (punto de Q), fila i (punto de T).
    unidades_q: columnas j cuya celda (j, m-1) con rebaja w puede usar el punto
    (j, n-3-j, 0) de G_Q^0. Sin unidades de G_T^0.
    Devuelve (fallas, celdas que usaron una unidad de G_Q^0)."""
    fallas, usa = [], []
    cT = sum(1 for i in range(m) if d[n - 1][i] == A2)
    for j in range(n):
        for i in range(m):
            x = d[j][i]
            if x not in (Z, A, A2, W, WA):
                fallas.append(('valor', j, i))
                continue
            al, be = ALFA[x], BETA[x]
            bal, bbe = n - 1 - j, m - 1 - i
            if not le0(al - bal, be - bbe):
                fallas.append(('h<0', j, i))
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
            if j == n - 1:
                if not (le0(al, be - 1) or (x == A2 and i % 3 == 0 and i // 3 < cT)):
                    fallas.append(('borde_col', j, i))
            vacia = (al == bal and be == bbe)
            if x != Z and not vacia:
                ok = False
                if j < n - 1:
                    y = d[j + 1][i]
                    if al - ALFA[y] == 1 and be - BETA[y] == 0:
                        ok = True
                if i < m - 1:
                    y = d[j][i + 1]
                    if al - ALFA[y] == 0 and be - BETA[y] == 1:
                        ok = True
                if not ok and i == m - 1 and x == W and j in unidades_q:
                    ok = True
                    usa.append((j, i))
                if not ok:
                    fallas.append(('pureza', j, i, NOM[x]))
    return fallas, usa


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


def lee_tabla(txt):
    filas = [r.split() for r in txt.strip().splitlines()]
    m, n = len(filas), len(filas[0])
    return [[DE_NOM[filas[i][j]] for i in range(m)] for j in range(n)]


# ---------------------------------------------------------------------------
# DS′: constructor imperativo de la cuadrícula
# ---------------------------------------------------------------------------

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
        if k == p - 1 and sol['ew'] and ell == 1 and sol['t'][k] == 1:
            E[2 * k + 1] -= 1
    if eps:
        E[n - 1] = m - 2 + 2 * sol['gl'] if sol['es'] else m
    return E


def construye(sol):
    """Construye la cuadrícula de una solución de DS′. Lanza AssertionError o
    ValueError si la solución viola la definición o si dos piezas chocan."""
    n, m = sol['n'], sol['m']
    p, eps = divmod(n, 2)
    s, h, t, g = sol['s'], sol['h'], sol['t'], sol['g']
    c, v, z, gam = sol['c'], sol['v'], sol['z'], sol['gam']
    es, ew, gl = sol['es'], sol['ew'], sol['gl']
    d = [[None] * m for _ in range(n)]

    def pon(j, i, x):
        assert 0 <= i < m, ('fila fuera', j, i)
        if d[j][i] is not None and d[j][i] != x:
            raise ValueError(('choque', j, i, NOM[d[j][i]], NOM[x]))
        d[j][i] = x

    for k in range(p):
        L, R = 2 * k, 2 * k + 1
        ell = 2 * s[k] + h[k]
        assert min(s[k], h[k]) >= 0 and ell <= m
        assert t[k] in (0, 1) and t[k] <= h[k] and g[k] in (0, 1)
        if g[k]:
            assert t[k] == 0 and s[k] >= 1
        i = m - ell
        for ch in palabra(sol, k):
            if ch == 'H':
                pon(L, i, W); pon(R, i, Z); i += 1
            else:
                pon(L, i, WA); pon(L, i + 1, W); pon(R, i, A); pon(R, i + 1, Z); i += 2
        assert i == m
    assert es in (0, 1) and ew in (0, 1) and gl in (0, 1)
    if es or ew or gl:
        assert eps == 1 and p >= 1 and es + ew <= 1 and gl <= es
        k = p - 1
        L, R = 2 * k, 2 * k + 1
        if es:
            assert s[k] >= 1 and h[k] == t[k]
            if g[k]:
                assert s[k] >= 2
            assert d[L][m - 2] == WA and d[L][m - 1] == W
            d[R][m - 2] = WA
            d[R][m - 1] = W
            pon(n - 1, m - 2, A)
            pon(n - 1, m - 1, Z)
        if ew:
            assert palabra(sol, k)[-1:] == 'H'
            d[R][m - 1] = W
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
        assert v[n - 1] == 0 and z[n - 1] == 0
    for j in range(n):
        for i in range(m):
            assert d[j][i] is not None, ('celda vacía', j, i)
    return d


def enfrentamiento_ok(d):
    n, m = len(d), len(d[0])
    return all(not (d[j][i] == A2 and d[j + 1][i] == Z) for j in range(n - 1) for i in range(m))


def conteos(sol):
    p = sol['n'] // 2
    C = sum(sol['s']) + sol['es']
    H = sum(sol['h']) + sol['ew']
    V3 = sum(sol['c']) + sum(sol['gam'])
    V = sum(sol['v']) - sum(sol['g']) - sol['es'] - sol['gl']
    return H, C, V, V3


def rasgos(sol, d):
    """Rasgos de una solución: colgantes, relleno, es, ew, saltos."""
    n, m = sol['n'], sol['m']
    p = n // 2
    r = Counter()
    for j in range(n):
        if sol['gam'][j]:
            r['colgante'] += 1
            if sol['z'][j] >= 1:
                r['colgante_con_relleno'] += 1
            if sol['v'][j] >= 1:
                r['colgante_con_verticales'] += 1
    if sol['es']:
        r['es'] += 1
        if sol['g'][p - 1]:
            r['es_con_colgante'] += 1
    if sol['gl']:
        r['colgante_en_libre'] += 1
    if sol['ew']:
        r['ew'] += 1
        ell = 2 * sol['s'][p - 1] + sol['h'][p - 1]
        if ell == 1 and sol['t'][p - 1] == 1:
            r['ew_pierde_fila'] += 1
    for k in range(p):
        if sol['t'][k]:
            r['t1'] += 1
            if sol['s'][k]:
                r['t1_con_S'] += 1
    if n % 2 == 0 and sol['gam'][n - 1]:
        r['colgante_ultima_par'] += 1
    for j in range(n - 1):
        for i in range(m):
            if d[j][i] == A2 and d[j + 1][i] in (A, W, WA):
                r['salto'] += 1
                if d[j + 1][i] == A:
                    r['salto_a'] += 1
                else:
                    r['salto_alta'] += 1
    return r


# ---------------------------------------------------------------------------
# DS′: modelo declarativo en z3
# ---------------------------------------------------------------------------

def modelo_ds(n, m, seed=0, timeout_ms=60000, omite=()):
    """omite: condiciones de DS′ que se quitan (controles negativos)."""
    import z3
    p, eps = divmod(n, 2)
    S = z3.Solver()
    S.set('timeout', timeout_ms)
    S.set('random_seed', seed)
    I = z3.Int
    s = [I('s%d' % k) for k in range(p)]
    h = [I('h%d' % k) for k in range(p)]
    hq = [I('hq%d' % k) for k in range(p)]
    hr = [I('hr%d' % k) for k in range(p)]
    t = [I('t%d' % k) for k in range(p)]
    g = [I('g%d' % k) for k in range(p)]
    c = [I('c%d' % j) for j in range(n)]
    cq = [I('cq%d' % j) for j in range(n)]
    cr = [I('cr%d' % j) for j in range(n)]
    v = [I('v%d' % j) for j in range(n)]
    z = [I('z%d' % j) for j in range(n)]
    gam = [I('gam%d' % j) for j in range(n)]
    es, ew, gl = I('es'), I('ew'), I('gl')
    bit = lambda x: z3.Or(x == 0, x == 1)
    for k in range(p):
        S.add(s[k] >= 0, h[k] >= 0, bit(t[k]), bit(g[k]), bit(hr[k]), hq[k] >= 0,
              h[k] == 2 * hq[k] + hr[k], 2 * s[k] + h[k] <= m, t[k] <= h[k])
        if 'g_t0' not in omite:
            S.add(z3.Implies(g[k] == 1, t[k] == 0))
        S.add(z3.Implies(g[k] == 1, s[k] >= 1))
    for j in range(n):
        S.add(c[j] >= 0, v[j] >= 0, z[j] >= 0, bit(gam[j]), bit(cr[j]), cq[j] >= 0,
              c[j] == 2 * cq[j] + cr[j])
    S.add(bit(es), bit(ew), bit(gl))
    if eps == 0 or p == 0:
        S.add(es == 0, ew == 0, gl == 0)
    else:
        k = p - 1
        S.add(es + ew <= 1, gl <= es)
        S.add(z3.Implies(es == 1, s[k] >= 1))
        if 'es_termina_S' not in omite:
            S.add(z3.Implies(es == 1, h[k] == t[k]))
        if 'es_g_s2' not in omite:
            S.add(z3.Implies(z3.And(es == 1, g[k] == 1), s[k] >= 2))
        # ew: L_{p-1} termina en H
        if 'ew_termina_H' not in omite:
            S.add(z3.Implies(ew == 1, z3.Or(h[k] - t[k] >= 1, z3.And(s[k] == 0, h[k] >= 1))))
        else:
            S.add(z3.Implies(ew == 1, s[k] + h[k] >= 1))
    ell = [2 * s[k] + h[k] for k in range(p)]
    E = [None] * n
    for k in range(p):
        E[2 * k] = m - ell[k]
        perd = 0
        if k == p - 1 and eps == 1 and 'ew_pierde' not in omite:
            perd = z3.If(z3.And(ew == 1, ell[k] == 1, t[k] == 1), 1, 0)
        E[2 * k + 1] = m - ell[k] + t[k] + 2 * g[k] - perd
        S.add(gam[2 * k] == 0, gam[2 * k + 1] == g[k])
    if eps:
        E[n - 1] = z3.If(es == 1, m - 2 + 2 * gl, m)
        S.add(gam[n - 1] == gl)
    for j in range(n):
        S.add(3 * c[j] + 2 * v[j] + z[j] + 3 * gam[j] == E[j])
    if 'ultima' not in omite:
        S.add(z3.Implies(gam[n - 1] == 1, z3.And(v[n - 1] == 0, z[n - 1] == 0)))

    def zona(j, i):
        tri = (A2, A, Z)[i % 3]
        par_vert = (cr[j] == (i % 2))  # (i - 3c) par <=> i + c par
        return z3.If(i < 3 * c[j], tri,
               z3.If(i < 3 * c[j] + 2 * v[j], z3.If(par_vert, A, Z),
               z3.If(i < 3 * c[j] + 2 * v[j] + z[j], Z,
               z3.If(z3.And(gam[j] == 1, i == E[j] - 3), A2,
               z3.If(z3.And(gam[j] == 1, i == E[j] - 2), A, Z)))))

    def tope_S(k, i):
        # fila i es la fila superior de una S del par k
        ini = m - ell[k] + t[k]
        if (m - i) % 2 == 0:
            par = z3.Or(hr[k] + t[k] == 0, hr[k] + t[k] == 2)
        else:
            par = (hr[k] + t[k] == 1)
        return z3.And(i >= ini, i < ini + 2 * s[k], par)

    val = [[I('d_%d_%d' % (j, i)) for i in range(m)] for j in range(n)]
    solapes = []  # zona y frente distintos en una fila compartida
    for k in range(p):
        L, R = 2 * k, 2 * k + 1
        for i in range(m):
            enseg = (i >= m - ell[k])
            S.add(val[L][i] == z3.If(enseg, z3.If(tope_S(k, i), WA, W), zona(L, i)))
            frente = z3.If(tope_S(k, i), A, Z)
            if k == p - 1 and eps == 1 and i == m - 2:
                frente = z3.If(es == 1, WA, frente)
            if k == p - 1 and eps == 1 and i == m - 1:
                frente = z3.If(z3.Or(es == 1, ew == 1), W, frente)
            S.add(val[R][i] == z3.If(enseg, frente, zona(R, i)))
            solapes.append(z3.And(enseg, i < E[R], zona(R, i) != frente))
            solapes.append(z3.And(i < E[L], enseg))
    if eps:
        for i in range(m):
            esv = A if i == m - 2 else Z
            if i >= m - 2:
                S.add(val[n - 1][i] == z3.If(es == 1, esv, zona(n - 1, i)))
                solapes.append(z3.And(es == 1, i < E[n - 1], zona(n - 1, i) != esv))
            else:
                S.add(val[n - 1][i] == zona(n - 1, i))
    # regla de enfrentamiento
    if 'enfrentamiento' not in omite:
        for j in range(n - 1):
            for i in range(m):
                S.add(z3.Implies(val[j][i] == A2, val[j + 1][i] != Z))
    V = z3.Sum(v) - z3.Sum(g) - es - gl if p else z3.Sum(v) - es - gl
    cnt = dict(C=(z3.Sum(s) if p else 0) + es, H=(z3.Sum(h) if p else 0) + ew,
               V3=z3.Sum(c) + z3.Sum(gam), V=V)
    var = dict(s=s, h=h, t=t, g=g, c=c, v=v, z=z, gam=gam, es=es, ew=ew, gl=gl, val=val, E=E, solapes=solapes)
    return S, var, cnt


def extrae(n, m, mdl, var):
    import z3
    ev = lambda x: mdl.eval(x, model_completion=True).as_long()
    sol = dict(n=n, m=m)
    for key in ('s', 'h', 't', 'g', 'c', 'v', 'z', 'gam'):
        sol[key] = [ev(x) for x in var[key]]
    for key in ('es', 'ew', 'gl'):
        sol[key] = ev(var[key])
    val = [[ev(var['val'][j][i]) for i in range(m)] for j in range(n)]
    return sol, val


def reglas_z3(n, m, var, sin_unidad=False):
    """Lista de violaciones posibles (fórmulas z3) de las reglas locales."""
    import z3
    val = var['val']
    al = [[z3.If(val[j][i] >= W, 1, 0) for i in range(m)] for j in range(n)]
    be = [[z3.If(val[j][i] == A, 1, z3.If(val[j][i] == A2, 2, z3.If(val[j][i] == WA, 1, 0)))
           for i in range(m)] for j in range(n)]
    no_le0 = lambda x, y: z3.Or(x > 0, x + y > 0)
    unidad = z3.BoolVal(False) if sin_unidad else (var['es'] + var['ew'] == 1)
    cT = z3.Sum([z3.If(val[n - 1][i] == A2, 1, 0) for i in range(m)])
    viol = []
    for j in range(n):
        for i in range(m):
            x = val[j][i]
            bal, bbe = n - 1 - j, m - 1 - i
            viol.append(no_le0(al[j][i] - bal, be[j][i] - bbe))
            if j < n - 1:
                viol.append(no_le0(al[j][i] - al[j + 1][i] - 1, be[j][i] - be[j + 1][i]))
            if i < m - 1:
                viol.append(no_le0(al[j][i] - al[j][i + 1], be[j][i] - be[j][i + 1] - 1))
            if i == m - 1:
                viol.append(no_le0(al[j][i] - 1, be[j][i]))
            if j == n - 1:
                ok2a = z3.And(x == A2, cT > i // 3) if i % 3 == 0 else z3.BoolVal(False)
                viol.append(z3.And(z3.Not(z3.Or(x == Z, x == A)), z3.Not(ok2a)))
            vacia = z3.And(al[j][i] == bal, be[j][i] == bbe)
            okd = z3.BoolVal(False)
            if j < n - 1:
                okd = z3.Or(okd, z3.And(al[j][i] - al[j + 1][i] == 1, be[j][i] - be[j + 1][i] == 0))
            if i < m - 1:
                okd = z3.Or(okd, z3.And(al[j][i] - al[j][i + 1] == 0, be[j][i] - be[j][i + 1] == 1))
            if j == n - 3 and i == m - 1:
                okd = z3.Or(okd, z3.And(x == W, unidad))
            viol.append(z3.And(x != Z, z3.Not(vacia), z3.Not(okd)))
    return viol


def resuelve_ds(n, m, H, C, V, V3, timeout_ms=60000, seed=0, extra=None):
    """Busca una solución de DS′. Devuelve (sol, val), 'unsat' o 'unknown'."""
    import z3
    S, var, cnt = modelo_ds(n, m, seed=seed, timeout_ms=timeout_ms)
    S.add(cnt['H'] == H, cnt['C'] == C, cnt['V'] == V, cnt['V3'] == V3)
    if extra:
        for f in extra(var):
            S.add(f)
    r = S.check()
    if r == z3.sat:
        return extrae(n, m, S.model(), var)
    return 'unsat' if r == z3.unsat else 'unknown'


def comprueba_sol(sol, val=None, vector=None):
    """Construye, compara con el modelo z3 y verifica. Devuelve (d, fallas, usa)."""
    n, m = sol['n'], sol['m']
    d = construye(sol)
    if val is not None:
        assert d == val, 'el constructor difiere del modelo z3'
    assert enfrentamiento_ok(d)
    H, C, V, V3 = conteos(sol)
    assert multiconjunto(d) == multiconjunto_M(H, C, V, V3), (multiconjunto(d), (H, C, V, V3))
    if vector is not None:
        assert (H, C, V, V3) == tuple(vector), ((H, C, V, V3), vector)
    uq = {n - 3} if (sol['es'] + sol['ew'] == 1) else set()
    fallas, usa = verifica(n, m, d, unidades_q=uq)
    return d, fallas, usa


# ---------------------------------------------------------------------------
# Modelo por punto (CUADRADOS_UNO_TRES.md, §5)
# ---------------------------------------------------------------------------

def ternas_max(m):
    """Máximo de ternas disjuntas en aristas de K_m (número de empaquetamiento)."""
    if m < 3:
        return 0
    return (m * ((m - 1) // 2)) // 3 - (1 if m % 6 == 5 else 0)


def binom2(x):
    return x * (x - 1) // 2


def global_ok(n, m, H, C, V, V3):
    return (H + C <= binom2(n) and C + V + 3 * V3 <= binom2(m)
            and 2 * H + 4 * C + 2 * V + 3 * V3 <= n * m and V3 <= ternas_max(m))


def _tipos_T(n, m):
    out = []
    for hh in range(n // 2 + 1):
        for k in range(n // 2 + 1):
            for x in range(n + 1):
                for vv in range(n + 1):
                    if 2 * hh + 2 * k + vv + x <= n and vv + k + 2 * x <= m - 1:
                        out.append((hh, k, vv, x))
    return out


def _tipos_Q(n, m, H, C):
    out = []
    for hh in range(min(H, n - 1) + 1):
        for k in range(min(C, n - 1 - hh) + 1):
            for vv in range(m // 2 + 1):
                for x in range(m // 3 + 1):
                    if hh + 2 * k + 2 * vv + 3 * x <= m:
                        out.append((hh, k, vv, x))
    return out


def _factible(tipos, cuantos, objetivo):
    """Existen enteros y_tau >= 0 con suma 'cuantos' y suma ponderada 'objetivo'."""
    import numpy as np
    from scipy.optimize import milp, LinearConstraint, Bounds
    nt = len(tipos)
    Amat = np.zeros((5, nt))
    for col, tau in enumerate(tipos):
        Amat[0, col] = 1
        for r in range(4):
            Amat[r + 1, col] = tau[r]
    b = np.array([cuantos] + list(objetivo), dtype=float)
    res = milp(c=np.zeros(nt), constraints=[LinearConstraint(Amat, b, b)],
               integrality=np.ones(nt), bounds=Bounds(0, cuantos))
    return res.status == 0


_cacheT = {}


def modelo_por_punto(n, m, H, C, V, V3):
    if not global_ok(n, m, H, C, V, V3):
        return False
    key = (n, m)
    if key not in _cacheT:
        _cacheT[key] = _tipos_T(n, m)
    if not _factible(_cacheT[key], m, (H, 2 * C, 2 * V, 3 * V3)):
        return False
    return _factible(_tipos_Q(n, m, H, C), n, (2 * H, 2 * C, V, V3))


def candidatos(n, m, holgura_max=None):
    """Vectores con C >= 1 y V3 >= 1 que pasan las cotas globales."""
    out = []
    for C in range(1, binom2(n) + 1):
        for H in range(0, binom2(n) - C + 1):
            for V3 in range(1, ternas_max(m) + 1):
                for V in range(0, binom2(m) + 1):
                    if not global_ok(n, m, H, C, V, V3):
                        break
                    dl = n * m - 2 * H - 4 * C - 2 * V - 3 * V3
                    if holgura_max is not None and dl > holgura_max:
                        continue
                    out.append((H, C, V, V3))
    return out


# ---------------------------------------------------------------------------
# Espacios lineales
# ---------------------------------------------------------------------------

def completa(npts, grandes):
    usados = {}
    for L in grandes:
        assert len(L) >= 3
        for pr in combinations(sorted(L), 2):
            if pr in usados:
                raise ValueError('par %s en dos rectas' % (pr,))
            usados[pr] = L
    rectas = [frozenset(L) for L in grandes]
    for pr in combinations(range(npts), 2):
        if pr not in usados:
            rectas.append(frozenset(pr))
    return rectas


def tipos_mixtos(n, rectas):
    cnt = Counter()
    for L in rectas:
        r = sum(1 for x in L if x < n)
        s = len(L) - r
        if r and s and r + s >= 3:
            cnt[(r, s)] += 1
    return cnt


def por_punto_real(n, m, rectas):
    """(h, k, v, x) de cada punto de Q y de T, leídos del espacio."""
    Qd = {q: Counter() for q in range(n)}
    Td = {t: Counter() for t in range(n, n + m)}
    for L in rectas:
        r = sum(1 for x in L if x < n)
        s = len(L) - r
        tipo = {(2, 1): 'h', (2, 2): 'k', (1, 2): 'v', (1, 3): 'x'}.get((r, s))
        if tipo is None:
            continue
        for x in L:
            (Qd if x < n else Td)[x][tipo] += 1
    return Qd, Td


# ---------------------------------------------------------------------------
# Modelo por punto con programación dinámica (numpy). Mismo modelo que arriba.
# Para fijos (h, k, x) de cada punto, v se elige libre hasta su tope; por eso
# basta maximizar la suma de topes de v.
# ---------------------------------------------------------------------------

def _dp_max(npuntos, tipos, dims):
    """tipos: lista de ((dh, dk, dx), vtope). Devuelve arreglo con el máximo de
    la suma de vtope sobre npuntos puntos, por suma (h, k, x); -1 si no hay."""
    import numpy as np
    NEG = -10**6
    T = np.full(dims, NEG, dtype=np.int64)
    T[0, 0, 0] = 0
    for _ in range(npuntos):
        N = np.full(dims, NEG, dtype=np.int64)
        for (dh, dk, dx), vt in tipos:
            if dh >= dims[0] or dk >= dims[1] or dx >= dims[2]:
                continue
            src = T[:dims[0] - dh, :dims[1] - dk, :dims[2] - dx]
            dst = N[dh:, dk:, dx:]
            np.maximum(dst, src + vt, out=dst)
        T = N
    T[T < 0] = -1
    return T


_cacheTdp = {}
_cacheQdp = {}


def tabla_T(n, m):
    key = (n, m)
    if key not in _cacheTdp:
        tipos = []
        for hh in range(n // 2 + 1):
            for k in range(n // 2 + 1):
                for x in range(n + 1):
                    vt = min(n - 2 * hh - 2 * k - x, m - 1 - k - 2 * x)
                    if vt >= 0:
                        tipos.append(((hh, k, x), vt))
        dims = (binom2(n) + 1, 2 * binom2(n) + 1, 3 * ternas_max(m) + 1)
        _cacheTdp[key] = _dp_max(m, tipos, dims)
    return _cacheTdp[key]


def tabla_Q(n, m, hc, kc):
    key = (n, m, hc, kc)
    if key not in _cacheQdp:
        tipos = []
        for hh in range(hc + 1):
            for k in range(min(kc, n - 1 - hh) + 1):
                for x in range(m // 3 + 1):
                    r = m - hh - 2 * k - 3 * x
                    if r >= 0:
                        tipos.append(((hh, k, x), r // 2))
        dims = (2 * binom2(n) + 1, 2 * binom2(n) + 1, ternas_max(m) + 1)
        _cacheQdp[key] = _dp_max(n, tipos, dims)
    return _cacheQdp[key]


def modelo_por_punto_dp(n, m, H, C, V, V3):
    if not global_ok(n, m, H, C, V, V3):
        return False
    TT = tabla_T(n, m)
    if TT[H, 2 * C, 3 * V3] < 2 * V:
        return False
    TQ = tabla_Q(n, m, min(H, n - 1), min(C, n - 1))
    return TQ[2 * H, 2 * C, V3] >= V
