# Verificador independiente para CUADRADOS_UNO_TRES.md.
# Escrito desde el texto de las notas. No usa el código del autor.
from itertools import combinations
from collections import Counter
from math import ceil

# ---------------------------------------------------------------------------
# Espacios lineales
# Puntos: Q = 0..n-1, T = n..n+m-1. Rectas grandes: frozensets de >= 3 puntos.
# ---------------------------------------------------------------------------

def all_lines(npts, big):
    """Completa con rectas de dos puntos. Falla si un par está en dos rectas."""
    used = {}
    for L in big:
        assert len(L) >= 3
        for pr in combinations(sorted(L), 2):
            if pr in used:
                raise ValueError("par %s en dos rectas" % (pr,))
            used[pr] = L
    lines = [frozenset(L) for L in big]
    for pr in combinations(range(npts), 2):
        if pr not in used:
            lines.append(frozenset(pr))
    return lines


def is_rank3(pts, lines):
    pts = set(pts)
    if len(pts) < 3:
        return False
    for L in lines:
        if pts <= L:
            return False
    return True


def restrict(pts, lines):
    pts = set(pts)
    out = []
    for L in lines:
        S = L & pts
        if len(S) >= 2:
            out.append(frozenset(S))
    return out


def classify(n, m, big):
    """Cuenta H, C, V, V3 y rectas monocromas. Falla si hay un tipo mixto prohibido."""
    cnt = Counter()
    mono = Counter()
    for L in big:
        r = sum(1 for x in L if x < n)
        s = len(L) - r
        if r == 0 or s == 0:
            mono[('Q' if s == 0 else 'T', len(L))] += 1
            continue
        if (r, s) not in [(2, 2), (1, 3), (2, 1), (1, 2)]:
            raise ValueError("tipo mixto prohibido %s" % ((r, s),))
        cnt[(r, s)] += 1
    return dict(H=cnt[(2, 1)], C=cnt[(2, 2)], V=cnt[(1, 2)], V3=cnt[(1, 3)]), mono


def L3_of(pts, lines):
    return sum(1 for L in restrict(pts, lines) if len(L) == 3)

# ---------------------------------------------------------------------------
# Series por incidencias
# (1-u)^3 H(u) = 1 - sum_L u^{M-masa(L)} + sum_p (deg p - 1) u^{M-peso(p)} + c_M u^M
# ---------------------------------------------------------------------------

def expected_third_diff(weights, lines):
    M = sum(weights)
    e = [0] * (M + 1)
    e[0] += 1
    deg = Counter()
    for L in lines:
        e[M - sum(weights[x] for x in L)] -= 1
        for x in L:
            deg[x] += 1
    s = 0
    for x in range(len(weights)):
        e[M - weights[x]] += deg[x] - 1
        s += deg[x] - 1
    e[M] += (len(lines) - 1) - s
    return e


def third_diff(h, M):
    t = [0] * (M + 1)
    for k in range(M + 1):
        v = 0
        for jj, cf in enumerate((1, -3, 3, -1)):
            if 0 <= k - jj < len(h):
                v += cf * h[k - jj]
        t[k] = v
    return t


def unit_hvector(npts_list, lines):
    """h-vector unitario de la restricción a npts_list (lista de puntos)."""
    pts = list(npts_list)
    n = len(pts)
    idx = {p: i for i, p in enumerate(pts)}
    R = [frozenset(idx[x] for x in L) for L in restrict(pts, lines)]
    if not is_rank3(range(n), R):
        return []
    e = expected_third_diff([1] * n, R)
    # dividir por (1-u)^3
    h = []
    for k in range(n + 1):
        # h_k = e_k + 3h_{k-1} - 3h_{k-2} + h_{k-3}
        v = e[k]
        if k >= 1: v += 3 * h[k - 1]
        if k >= 2: v -= 3 * h[k - 2]
        if k >= 3: v += h[k - 3]
        h.append(v)
    D = n - 3
    assert all(x == 0 for x in h[D + 1:]), h
    assert all(x >= 0 for x in h)
    return h[:D + 1]

# ---------------------------------------------------------------------------
# Envolvente cóncava (TRES_MAS_UNO §3)
# ---------------------------------------------------------------------------

def Km(m):
    q = m // 3
    if m % 2 == 0:
        return 2 * (q // 2)
    return q - (1 - (q % 2))


def omega(m, n, C3):
    K = Km(m)
    if m % 2 == 0:
        if C3 <= K * n:
            return C3 % 2
        return C3 - K * n
    if C3 <= n:
        return n - C3
    if C3 <= K * n:
        return (C3 - n) % 2
    return C3 - K * n


def Phi(m, n, C3):
    x = n * m - 3 * C3 - omega(m, n, C3)
    assert x % 2 == 0
    return x // 2


def opt_vector(nc, m, B):
    """Vector no decreciente de nc columnas de altura m, suma B, con omega restos impares.
    Empaqueta de a 2 desde la derecha dentro de [0,K] (m par) o [1,K] (m impar)."""
    q = m // 3
    K = Km(m)
    assert 0 <= B <= q * nc
    if nc == 0:
        return []
    c = [0] * nc
    if m % 2 == 1 and B <= nc:
        for j in range(nc - B, nc):
            c[j] = 1
        return c
    base = 0 if m % 2 == 0 else 1
    c = [base] * nc
    rest = B - base * nc
    if B > K * nc:
        c = [K] * nc
        e = B - K * nc
        for j in range(nc - e, nc):
            c[j] = q
        assert q == K + 1
        return c
    j = nc - 1
    while rest >= 2:
        add = min(rest // 2 * 2, K - c[j])
        add -= add % 2
        if add <= 0:
            j -= 1
            continue
        c[j] += add
        rest -= add
        if c[j] == K:
            j -= 1
    if rest == 1:
        # sumar 1 a la columna parcial o a la primera de valor base
        k = 0
        while k < nc and c[k] == base:
            k += 1
        # k = primera columna no base; la parcial está en k si c[k] < K
        if k < nc and c[k] < K:
            c[k] += 1
        else:
            c[k - 1] += 1
    assert sum(c) == B and all(c[i] <= c[i + 1] for i in range(nc - 1)), (nc, m, B, c)
    assert all(0 <= x <= q for x in c)
    return c


def odd_count(heights, c):
    return sum(1 for E, x in zip(heights, c) if (E - 3 * x) % 2 == 1)

# ---------------------------------------------------------------------------
# Teorema B (TRES_MAS_UNO §5)
# ---------------------------------------------------------------------------

def balanced(A, caps):
    """Reparto no decreciente y parejo de A con topes caps (no decrecientes)."""
    p = len(caps)
    assert all(caps[i] <= caps[i + 1] for i in range(p - 1))
    assert 0 <= A <= sum(caps), (A, caps)
    if p == 0:
        return []
    lam = 0
    while sum(min(cc, lam + 1) for cc in caps) <= A and lam + 1 <= max(caps):
        lam += 1
    S = [min(cc, lam) for cc in caps]
    rem = A - sum(S)
    idx = [k for k in range(p) if caps[k] > lam]
    assert rem <= len(idx)
    for k in idx[len(idx) - rem:]:
        S[k] += 1
    assert sum(S) == A and all(S[i] <= S[i + 1] for i in range(p - 1))
    assert all(S[k] <= caps[k] for k in range(p))
    return S


def lemma6_pair(S, l):
    u = S // 2
    if S % 2 == 0:
        return (u, u)
    if u % 2 == l % 2:
        return (u, u + 1)
    return (u + 1, u)


def heights_E(n, m, r, ew):
    p = n // 2
    E = [0] * n
    zb = 0
    for k in range(p):
        l = m - r[k]
        E[2 * k] = l
        if r[k] >= 1 and not (ew == 1 and k == p - 1 and r[k] == 1):
            E[2 * k + 1] = l + 1
            zb += 1
        else:
            E[2 * k + 1] = l
    if n % 2 == 1:
        E[n - 1] = m
    return E, zb


def fill3(r, total, m):
    """Reparte total en bloques de 3 de izquierda a derecha (hasta m) y un resto."""
    r = list(r)
    t, rho = divmod(total, 3)
    for k in range(len(r)):
        b = min(t, (m - r[k]) // 3)
        r[k] += 3 * b
        t -= b
    assert t == 0, "no caben los bloques"
    if rho:
        for k in range(len(r)):
            if r[k] + rho <= m:
                r[k] += rho
                break
        else:
            raise AssertionError("no cabe el resto")
    return r


def fill3_balanced(r, total, m):
    """Variante: bloques de 3 repartidos en ronda (para estudiar la ambigüedad de K)."""
    r = list(r)
    t, rho = divmod(total, 3)
    k = 0
    while t > 0:
        progressed = False
        for k in range(len(r)):
            if t > 0 and r[k] + 3 <= m:
                r[k] += 3
                t -= 1
                progressed = True
        assert progressed
    if rho:
        # resto en el primer par donde quepa sin romper la monotonía
        for k in range(len(r)):
            if r[k] + rho <= m and (k == 0 or r[k - 1] >= r[k] + rho):
                r[k] += rho
                break
        else:
            for k in range(len(r)):
                if r[k] + rho <= m:
                    r[k] += rho
                    break
            else:
                raise AssertionError
    return sorted(r, reverse=True)


def theorem_B(n, m, H, V3, V, fill='greedy'):
    """Devuelve dict con r, ew, c, v, rama, ord (si usó el respaldo ordenado)."""
    q, d = divmod(m, 3)
    p, eps = divmod(n, 2)
    assert V3 >= 1 and q >= 1
    Delta = n * m - 2 * H - 3 * V3 - 2 * V
    assert Delta >= 0
    F3 = fill3 if fill == 'greedy' else fill3_balanced
    ew = 0
    caps_override = None
    plan = None  # ('p',) s=p ; ('s', s, A, B) ; ('B5', ...)
    if H == 0:
        branch = 'H0'
        r = [0] * p
        c = opt_vector(n, m, V3)
        E, zb = heights_E(n, m, r, 0)
        return finish(n, m, H, V3, V, r, 0, c, E, zb, branch)
    if d == 0:
        if H >= 3 * p:
            branch = 'B1'
            r = F3([3] * p, H - 3 * p, m)
            plan = 'p'
        elif m % 2 == 1 and V3 < n - 2 * ceil(H / m):
            branch = 'B2'
            if H < p:
                r = [1] * H + [0] * (p - H)
            else:
                r = [1] * p
                t2, rho = divmod(H - p, 2)
                for k in range(t2):
                    r[k] += 2
                if rho:
                    r[t2] += 1
            plan = 'p' if min(r) >= 1 else 's'
        else:
            branch = 'B3'
            s = ceil(H / m)
            r = [m] * (s - 1) + [H - (s - 1) * m] + [0] * (p - s)
            plan = 'p' if s == p else 's'
    else:
        if H >= p:
            branch = 'B4'
            R = max(0, H - p * d)
            if eps == 1 and R >= 1 and V3 > n * q - ceil(2 * R / 3):
                ew = 1
            Heff = H - ew
            if Heff >= p * d:
                r = F3([d] * p, Heff - p * d, m)
            else:
                r = [1] * p
                for k in range(Heff - p):
                    r[k] += 1
            plan = 'p'
        else:
            branch = 'B5'
            r = [1] * H + [0] * (p - H)
            plan = 'B5'
    assert sum(r) + ew == H
    assert all(r[k] >= r[k + 1] for k in range(p - 1))
    assert all(0 <= x <= m for x in r)
    E, zb = heights_E(n, m, r, ew)
    Mj = [x // 3 for x in E]
    s = sum(1 for x in r if x >= 1)
    caps = [Mj[2 * k] + Mj[2 * k + 1] for k in range(s)]
    if plan == 'p':
        assert s == p
        cl = min(q, V3) if eps else 0
        A = V3 - cl
        S = balanced(A, caps)
        c = []
        for k in range(p):
            c += list(lemma6_pair(S[k], m - r[k]))
        if eps:
            c.append(cl)
    elif plan == 's':
        nprime = n - 2 * s
        B = min(V3, q * nprime)
        A = V3 - B
        S = balanced(A, caps)
        c = []
        for k in range(s):
            c += list(lemma6_pair(S[k], m - r[k]))
        c += opt_vector(nprime, m, B)
    else:  # B5
        nprime = n - 2 * s
        K = Km(m)
        Astar = s * min(2 * q, 2 * K + 1)
        if V3 <= K * nprime:
            A, B = 0, V3
            S = [0] * s
            branch += '.1'
        elif V3 <= K * nprime + Astar:
            B = K * nprime
            A = V3 - B
            S = balanced(A, [min(2 * q, 2 * K + 1)] * s)
            branch += '.2'
        elif V3 <= q * nprime + Astar:
            assert K == q - 1
            A = s * (2 * q - 1)
            B = V3 - A
            S = [2 * q - 1] * s
            branch += '.3'
        else:
            assert K == q - 1
            t = V3 - (n * q - s)
            assert 1 <= t <= s
            B = q * nprime
            A = s * (2 * q - 1) + t
            S = [2 * q - 1] * (s - t) + [2 * q] * t
            branch += '.4'
        assert all(S[k] <= caps[k] for k in range(s))
        c = []
        for k in range(s):
            c += list(lemma6_pair(S[k], m - r[k]))
        if B == K * nprime and branch.endswith('.2'):
            c += [K] * nprime
        else:
            c += opt_vector(nprime, m, B)
    return finish(n, m, H, V3, V, r, ew, c, E, zb, branch)


def hor_value(n, m, r, ew, j, i):
    """Rebaja del tramo horizontal en (j,i): 'w', '0' o None si es parte libre."""
    p = n // 2
    if ew and j == n - 2 and i == m - 1:
        return 'w'
    if j < 2 * p:
        k = j // 2
        if i >= m - r[k]:
            return 'w' if j % 2 == 0 else '0'
    if ew and j == n - 1 and i == m - 1:
        return '0'
    return None


def req_cols(n, m, r, ew, c):
    out = []
    for j in range(1, n):
        if c[j - 1] == c[j] + 1:
            if hor_value(n, m, r, ew, j, 3 * c[j]) != 'w':
                out.append(j)
        elif c[j - 1] > c[j] + 1:
            out.append(('salto', j))
    return out


def finish(n, m, H, V3, V, r, ew, c, E, zb, branch):
    Mj = [x // 3 for x in E]
    assert len(c) == n and sum(c) == V3, (c, V3)
    used_ord = False

    def vmax_of(cc):
        return [(E[j] - 3 * cc[j]) // 2 for j in range(n)]

    ok_c = all(0 <= c[j] <= Mj[j] for j in range(n))
    assert ok_c, ('c > M', c, Mj, branch)
    rq = req_cols(n, m, r, ew, c)
    vm = vmax_of(c)
    bad = any(isinstance(x, tuple) for x in rq)
    anom = []
    if bad:
        anom.append(('salto>1', list(c)))
    if sum(vm) < V:
        anom.append(('Vmax(c)<V', list(c), V, sum(vm)))
    if any(vm[j] < 1 for j in rq if not isinstance(j, tuple)):
        anom.append(('req sin lugar', list(c)))
    if bad or not (len(rq) <= V <= sum(vm)) or any(vm[j] < 1 for j in rq):
        co = sorted(c)
        assert all(co[j] <= Mj[j] for j in range(n)), ('orden', c, co, Mj, branch)
        rq2 = req_cols(n, m, r, ew, co)
        vm2 = vmax_of(co)
        assert not rq2 or (len(rq2) <= V and all(vm2[j] >= 1 for j in rq2 if not isinstance(j, tuple))), \
            ('respaldo', c, co, rq2, branch)
        assert sum(vm2) >= V, ('Vmax respaldo', c, co, V, vm2, branch)
        c, rq, vm = co, rq2, vm2
        used_ord = True
    # (11)
    imp = odd_count(E, c)
    Delta = n * m - 2 * H - 3 * V3 - 2 * V
    assert (sum(vm) >= V) == (imp <= Delta + zb + 2 * ew), ('(11)', imp, Delta, zb, ew)
    assert sum(vm) >= V, ('capacidad V', branch, r, ew, c, E, V, vm)
    v = [0] * n
    for j in rq:
        v[j] = 1
    rest = V - sum(v)
    for j in range(n - 1, -1, -1):
        add = min(rest, vm[j] - v[j])
        v[j] += add
        rest -= add
    assert rest == 0
    return dict(r=r, ew=ew, c=c, v=v, E=E, zb=zb, branch=branch, ord=used_ord, anom=anom)


def K_of(n, r, ew):
    p = n // 2
    K = 0
    for k in range(p):
        if r[k] >= 1:
            e = 1 if (ew == 1 and k == p - 1) else 0
            K += max(0, r[k] - 1 - e) // 2
    return K

# ---------------------------------------------------------------------------
# Cuadrícula simbólica: cada rebaja es (alfa, beta) = alfa*w + beta*a
# ---------------------------------------------------------------------------
Z, A_, A2, W_, WA = (0, 0), (0, 1), (0, 2), (1, 0), (1, 1)


def grid_B(n, m, sol):
    r, ew, c, v, E = sol['r'], sol['ew'], sol['c'], sol['v'], sol['E']
    p = n // 2
    d = [[Z] * m for _ in range(n)]
    for k in range(p):
        for i in range(m - r[k], m):
            d[2 * k][i] = W_
    if ew:
        d[n - 2][m - 1] = W_
    for j in range(n):
        assert 3 * c[j] + 2 * v[j] <= E[j], (j, c, v, E)
        for b in range(c[j]):
            for t, val in enumerate((A2, A_, Z)):
                assert d[j][3 * b + t] == Z
                d[j][3 * b + t] = val
        base = 3 * c[j]
        for b in range(v[j]):
            assert d[j][base + 2 * b] == Z and d[j][base + 2 * b + 1] == Z
            d[j][base + 2 * b] = A_
    return d


def convert(n, m, d, sol, C, order=None):
    """Conversión de §2.2. order: orden de los pares."""
    r, ew = sol['r'], sol['ew']
    p = n // 2
    done = 0
    ks = list(range(p)) if order is None else order
    for k in ks:
        if r[k] < 1:
            continue
        e = 1 if (ew == 1 and k == p - 1) else 0
        l = m - r[k]
        i = l + 1
        while done < C and i + 1 <= m - 1 - e:
            assert d[2 * k][i] == W_ and d[2 * k][i + 1] == W_
            assert d[2 * k + 1][i] == Z and d[2 * k + 1][i + 1] == Z
            d[2 * k][i] = WA
            d[2 * k + 1][i] = A_
            done += 1
            i += 2
    return done


def universal_le0(f):
    al, be = f
    return al <= 0 and al + be <= 0


def sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def check_symbolic(n, m, d, unitQ_cols=(), cT=0, allow_GT_units=()):
    """Reglas locales para todo w >= a. Devuelve lista de fallas.
    unitQ_cols: columnas j de la fila m-1 que pueden usar la unidad (j, n-3-j, 0) de G_Q^0.
    cT: filas 3b (b < cT) de la columna n-1 pueden llevar 2a."""
    errs = []
    for j in range(n):
        for i in range(m):
            x = d[j][i]
            b = (n - 1 - j, m - 1 - i)
            if x[0] < 0 or x[1] < 0:
                errs.append(('neg', j, i))
            if not universal_le0(sub(x, b)):
                errs.append(('h<0', j, i))
            if j < n - 1 and not universal_le0(sub(sub(x, d[j + 1][i]), W_)):
                errs.append(('cierre_x', j, i))
            if i < m - 1 and not universal_le0(sub(sub(x, d[j][i + 1]), A_)):
                errs.append(('cierre_z', j, i))
            if i == m - 1 and not universal_le0(sub(x, W_)):
                errs.append(('borde_fila', j, i))
            if j == n - 1:
                if not (universal_le0(sub(x, A_)) or (x == A2 and i % 3 == 0 and i // 3 < cT)):
                    errs.append(('borde_col', j, i))
            if x != Z and sub(b, x) != (0, 0):
                ok = False
                if j < n - 1 and sub(x, d[j + 1][i]) == W_:
                    ok = True
                if i < m - 1 and sub(x, d[j][i + 1]) == A_:
                    ok = True
                if i == m - 1 and x == W_ and j in unitQ_cols:
                    ok = True
                if j == n - 1 and x == A_ and i in allow_GT_units:
                    ok = True
                if not ok:
                    errs.append(('pureza', j, i, x))
    return errs


def multiset(d):
    cnt = Counter()
    for col in d:
        for x in col:
            if x != Z:
                cnt[x] += 1
    return cnt

# ---------------------------------------------------------------------------
# Ideales unitarios por SAT (z3)
# ---------------------------------------------------------------------------

def unit_ideal(D, h, must_in=(), must_out=(), timeout_ms=120000, seed=0):
    import z3
    if not h:
        assert not must_in
        return set()
    assert len(h) == D + 1
    monos = [(x, y, s - x - y) for s in range(D + 1) for x in range(s + 1) for y in range(s + 1 - x)]
    B = {mo: z3.Bool('b_%d_%d_%d' % mo) for mo in monos}
    S = z3.Solver()
    S.set('timeout', timeout_ms)
    S.set('random_seed', seed)
    for mo in monos:
        for t in range(3):
            if mo[t] > 0:
                lo = list(mo); lo[t] -= 1
                S.add(z3.Implies(B[mo], B[tuple(lo)]))
        if sum(mo) < D:
            ups = []
            for t in range(3):
                hi = list(mo); hi[t] += 1
                ups.append(B[tuple(hi)])
            S.add(z3.Implies(B[mo], z3.Or(ups)))
    for k in range(D + 1):
        S.add(z3.PbEq([(B[mo], 1) for mo in monos if sum(mo) == k], h[k]))
    for mo in must_in:
        S.add(B[tuple(mo)])
    for mo in must_out:
        if tuple(mo) in B:
            S.add(z3.Not(B[tuple(mo)]))
    res = S.check()
    if res != z3.sat:
        return None if res == z3.unsat else 'unknown'
    mdl = S.model()
    G = {mo for mo in monos if z3.is_true(mdl.eval(B[mo]))}
    return G


def check_unit(G, D, h):
    """Comprueba cierre, pureza y h-vector de un ideal unitario."""
    if not h:
        return len(G) == 0
    for mo in G:
        for t in range(3):
            if mo[t] > 0:
                lo = list(mo); lo[t] -= 1
                if tuple(lo) not in G:
                    return False
        if sum(mo) < D:
            if not any(tuple(mo[:t] + (mo[t] + 1,) + mo[t + 1:]) in G for t in range(3)):
                return False
        if sum(mo) > D:
            return False
    cnt = Counter(sum(mo) for mo in G)
    return all(cnt[k] == h[k] for k in range(D + 1))

# ---------------------------------------------------------------------------
# Ideal 3D completo
# ---------------------------------------------------------------------------

def num(x, w, a):
    return x[0] * w + x[1] * a


def build_ideal(n, m, w, a, d, GQ0, GT0):
    W = n * w
    A = m * a
    S = set()
    for j in range(n):
        for i in range(m):
            h = (n - 1 - j) * w + (m - 1 - i) * a - num(d[j][i], w, a)
            if h < 0:
                raise ValueError('altura negativa')
            for x in range(j * w, (j + 1) * w):
                for z in range(i * a, (i + 1) * a):
                    for y in range(h):
                        S.add((x, y, z))
    n1 = len(S)
    cntQ = 0
    for (x0, y0, z0) in GQ0:
        for x in range(x0 * w, (x0 + 1) * w):
            for y in range(y0 * w, (y0 + 1) * w):
                for z in range(A + z0 * w, A + (z0 + 1) * w):
                    S.add((x, y, z)); cntQ += 1
    cntT = 0
    for (x0, y0, z0) in GT0:
        for x in range(W + x0 * a, W + (x0 + 1) * a):
            for y in range(y0 * a, (y0 + 1) * a):
                for z in range(z0 * a, (z0 + 1) * a):
                    S.add((x, y, z)); cntT += 1
    assert len(S) == n1 + cntQ + cntT, 'piezas solapadas'
    return S


def verify_ideal(S, M, expected):
    top = M - 3
    hist = Counter()
    for (x, y, z) in S:
        dg = x + y + z
        if dg > top:
            return False, 'grado > M-3'
        if x > 0 and (x - 1, y, z) not in S:
            return False, ('cierre', (x, y, z))
        if y > 0 and (x, y - 1, z) not in S:
            return False, ('cierre', (x, y, z))
        if z > 0 and (x, y, z - 1) not in S:
            return False, ('cierre', (x, y, z))
        if dg < top and (x + 1, y, z) not in S and (x, y + 1, z) not in S and (x, y, z + 1) not in S:
            return False, ('maximal de grado bajo', (x, y, z), dg)
        hist[dg] += 1
    h = [hist[k] for k in range(top + 1)]
    t = third_diff(h, M)
    if t != expected:
        diffs = [(k, t[k], expected[k]) for k in range(M + 1) if t[k] != expected[k]]
        return False, ('serie', diffs[:6])
    return True, len(S)
