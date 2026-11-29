"""Biblioteca propia de la revision 3. No importa codigo del autor.

Geometria: m puntos 0..m-1 y una lista de ternas (rectas de 3 puntos).
Las demas parejas son rectas de 2 puntos.
"""
import itertools


class Geo:
    def __init__(self, m, ternas):
        self.m = m
        self.ternas = [tuple(sorted(t)) for t in ternas]
        self.tercero = [[None] * m for _ in range(m)]
        for t in self.ternas:
            for x, y in itertools.permutations(t, 2):
                z = [w for w in t if w != x and w != y][0]
                assert self.tercero[x][y] is None, "dos ternas comparten pareja"
                self.tercero[x][y] = z
        lin = [frozenset(t) for t in self.ternas]
        cub = set()
        for t in self.ternas:
            cub.update(itertools.combinations(t, 2))
        for p in itertools.combinations(range(m), 2):
            if p not in cub:
                lin.append(frozenset(p))
        self.rectas = lin

    def colineal(self, Q):
        Q = list(Q)
        if len(Q) <= 2:
            return True
        return any(set(Q) <= L for L in self.rectas)

    def bloques(self, c, Q):
        """Bloques del centro c en Q (Q no contiene a c)."""
        out, vis = [], set()
        for x in sorted(Q):
            if x in vis:
                continue
            z = self.tercero[c][x]
            b = (x,) if (z is None or z not in Q) else tuple(sorted((x, z)))
            vis.update(b)
            out.append(b)
        return out


def orden_borrado(g, p1, rango):
    """p1 y despues rangos crecientes, mientras Q tenga rango 3."""
    Q = set(range(g.m))
    orden = []
    sig = [p1] + [x for x in sorted(range(g.m), key=lambda x: rango[x]) if x != p1]
    for c in sig:
        if g.colineal(Q):
            break
        orden.append(c)
        Q.discard(c)
    return orden


def pisos(g, orden):
    Q = set(range(g.m))
    out = []
    for c in orden:
        Q.discard(c)
        out.append((c, g.bloques(c, Q)))
    assert g.colineal(Q)
    return out


def buscar(P, compat_factory):
    """Busca ordenes de bloques por piso. compat_factory(s, orden_inf) devuelve una funcion
    ok(S, n_usados, n_total) sobre el prefijo superior S (frozenset) del piso s+1."""
    k = len(P)
    memo = {}

    def hijos(s, o):
        bl2 = P[s + 1][1]
        ok = compat_factory(s, o)
        n = len(bl2)
        usado = [False] * n
        cur = []

        def rec(S):
            if len(cur) == n:
                yield tuple(cur)
                return
            for i in range(n):
                if usado[i]:
                    continue
                S2 = S | frozenset(bl2[i])
                if len(cur) < n - 1 and not ok(S2):
                    continue
                usado[i] = True
                cur.append(i)
                yield from rec(S2)
                cur.pop()
                usado[i] = False
        yield from rec(frozenset())

    def vivo(s, o):
        if s == k - 1:
            return [o]
        key = (s, o)
        if key in memo:
            return memo[key]
        res = None
        for o2 in hijos(s, o):
            sub = vivo(s + 1, o2)
            if sub is not None:
                res = [o] + sub
                break
        memo[key] = res
        return res

    for o in itertools.permutations(range(len(P[0][1]))):
        r = vivo(0, o)
        if r is not None:
            return r
    return None


def prefijos(bl, o):
    out, acc = [], frozenset()
    for i in o[:-1]:
        acc = acc | frozenset(bl[i])
        out.append(acc)
    return out


def compat_numerica(P, a):
    """Ventana de Lema 4: corte superior l' con corte inferior l en [l', l'+tau]."""
    def fac(s, o):
        cortes = [sum(a[x] for x in T) for T in prefijos(P[s][1], o)]
        tau = a[P[s + 1][0]]

        def ok(S):
            l2 = sum(a[x] for x in S)
            return any(l2 <= l <= l2 + tau for l in cortes)
        return ok
    return fac


def domina(X, Y, rango):
    """X domina a Y (mismo tamano): rangos ordenados de X <= los de Y, coordenada a coordenada."""
    rx = sorted(rango[x] for x in X)
    ry = sorted(rango[y] for y in Y)
    return len(rx) == len(ry) and all(u <= v for u, v in zip(rx, ry))


def compat_dom(P, rango):
    def fac(s, o):
        pref = prefijos(P[s][1], o)
        por = {len(T): T for T in pref}
        q = P[s + 1][0]

        def ok(S):
            l = len(S)
            if l in por and l + 1 in por:
                return True
            if l in por and domina(por[l], S, rango):
                return True
            if l + 1 in por and domina(S | {q}, por[l + 1], rango):
                return True
            return False
        return ok
    return fac


# ---------- control del ideal contra h(N*) ----------

def poly_mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, u in enumerate(p):
        if u:
            for j, v in enumerate(q):
                r[i + j] += u * v
    return r


def poly_add(p, q, sh=0):
    n = max(len(p), len(q) + sh)
    r = list(p) + [0] * (n - len(p))
    for j, v in enumerate(q):
        r[j + sh] += v
    return r


def h_vector(g, a):
    """h_i de M = N*, por el polinomio de Tutte T_N(1,x) con rectas y pesos.
    sum_{A, r(A)=3} (x-1)^{|A|-3} = (x^n - sum_{r(A)<=2} (x-1)^{|A|}) / (x-1)^3."""
    n = sum(a)
    def xp(e):
        return [0] * e + [1]
    num = xp(n)
    rk1 = [1]  # conjunto vacio
    for p in range(g.m):
        rk1 = poly_add(rk1, poly_add(xp(a[p]), [-1]))
    num = poly_add(num, [-c for c in rk1])
    for L in g.rectas:
        aL = sum(a[p] for p in L)
        t = poly_add(xp(aL), [-1])
        for p in L:
            t = poly_add(t, [-c for c in poly_add(xp(a[p]), [-1])])
        num = poly_add(num, [-c for c in t])
    # dividir por (x-1) tres veces (division sintetica)
    for _ in range(3):
        d = len(num) - 1
        qq = [0] * d
        acc = 0
        for i in range(d, 0, -1):
            acc = num[i] + acc
            qq[i - 1] = acc
        assert acc + num[0] == 0, "resto no nulo"
        num = qq
    T = num + [0] * (n - 2 - len(num))  # grado n-3
    # h_N(y) = y^{n-3} T(1, 1/y): h_i = coef de x^{n-3-i}
    return [T[n - 3 - i] for i in range(n - 2)]


def en_escalera(u, v, w):
    W = sum(w)
    l = 0
    for i in range(len(w) - 1):
        l += w[i]
        if u < W - l and v < l:
            return True
    return False


def esquinas(w):
    W = sum(w)
    out, l = [], 0
    for i in range(len(w) - 1):
        l += w[i]
        out.append((W - l - 1, l - 1))
    return out


def verificar_ideal(g, a, P, ords, explicito_hasta=60):
    """Devuelve (ok, detalle). Comprueba orden ideal, pureza y conteo por grado."""
    n = sum(a)
    ws = []
    for (c, bl), o in zip(P, ords):
        ws.append([sum(a[x] for x in bl[i]) for i in o])
    cs = [0]
    for c, _ in P:
        cs.append(cs[-1] + a[c])
    k = len(P)
    # orden ideal: E_{s+1} contenido en E_s (esquinas de E_{s+1} en E_s)
    for s in range(k - 1):
        for (u, v) in esquinas(ws[s + 1]):
            if not en_escalera(u, v, ws[s]):
                return False, "no anidada en piso %d" % (s + 1)
    # funcion generatriz de Gamma
    gf = [0]
    for s in range(k):
        w = ws[s]
        W = sum(w)
        e = [0]
        l = 0
        for i in range(len(w) - 1):
            # franja: v en [l, l+w_i), u en [0, W-l-w_i)
            f = poly_mul([0] * l + [1] * w[i], [1] * (W - l - w[i]))
            e = poly_add(e, f)
            l += w[i]
        tr = poly_mul(e, [0] * cs[s] + [1] * (cs[s + 1] - cs[s]))
        gf = poly_add(gf, tr)
    while len(gf) > 1 and gf[-1] == 0:
        gf.pop()
    h = h_vector(g, a)
    while len(h) > 1 and h[-1] == 0:
        h.pop()
    if gf != h:
        return False, "conteo distinto"
    # pureza: maximales = esquinas de E_s no contenidas en E_{s+1}, en z = c_s - 1
    for s in range(k):
        for (u, v) in esquinas(ws[s]):
            if s < k - 1 and en_escalera(u, v, ws[s + 1]):
                continue
            if u + v + cs[s + 1] - 1 != n - 3:
                return False, "maximal de grado malo"
    if n <= explicito_hasta:
        G = set()
        for s in range(k):
            w = ws[s]
            W = sum(w)
            for u in range(W):
                for v in range(W):
                    if en_escalera(u, v, w):
                        for z in range(cs[s], cs[s + 1]):
                            G.add((u, v, z))
        for (u, v, z) in G:
            for d in ((u - 1, v, z), (u, v - 1, z), (u, v, z - 1)):
                if min(d) >= 0 and d not in G:
                    return False, "explicito: no es ideal"
        mx = [p for p in G if all(q not in G for q in ((p[0] + 1, p[1], p[2]), (p[0], p[1] + 1, p[2]), (p[0], p[1], p[2] + 1)))]
        if any(sum(p) != n - 3 for p in mx):
            return False, "explicito: no puro"
        cnt = [0] * (n - 2)
        for p in G:
            cnt[sum(p)] += 1
        while len(cnt) > 1 and cnt[-1] == 0:
            cnt.pop()
        if cnt != h:
            return False, "explicito: conteo"
    return True, "ok"


# ---------- geometrias ----------

def fano():
    return Geo(7, [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)])


def ag23_ternas():
    pts = [(i, j) for i in range(3) for j in range(3)]
    idx = {p: k for k, p in enumerate(pts)}
    L = set()
    for p, q in itertools.combinations(pts, 2):
        r = ((-p[0] - q[0]) % 3, (-p[1] - q[1]) % 3)
        L.add(tuple(sorted((idx[p], idx[q], idx[r]))))
    return sorted(L)


def ag23():
    return Geo(9, ag23_ternas())


def restringir(ternas, quitar, m):
    keep = [x for x in range(m) if x not in quitar]
    ren = {x: i for i, x in enumerate(keep)}
    return Geo(len(keep), [tuple(ren[x] for x in t) for t in ternas if not set(t) & set(quitar)])


def no_neg_en_cono(coef, rango):
    """Lema U1: sum c_x a_x >= 0 en G_rho si y solo si las sumas parciales por rango son >= 0."""
    acc = 0
    for x in sorted(coef, key=lambda x: rango[x]):
        pass
    # recorrer todos los puntos por rango (los que no estan tienen coeficiente 0)
    return all(v >= 0 for v in _parciales(coef, rango))


def _parciales(coef, rango):
    acc = 0
    out = []
    for x in sorted(coef, key=lambda x: rango[x]):
        acc += coef[x]
        out.append(acc)
    return out


def compat_unif(P, rango):
    """Testigo uniforme: T prefijo inferior con a(T)-a(S) >= 0 y a(S)+a_q-a(T) >= 0 en todo G_rho."""
    def fac(s, o):
        pref = prefijos(P[s][1], o)
        q = P[s + 1][0]

        def ok(S):
            for T in pref:
                c1 = {}
                for x in T:
                    c1[x] = c1.get(x, 0) + 1
                for x in S:
                    c1[x] = c1.get(x, 0) - 1
                if not no_neg_en_cono(c1, rango):
                    continue
                c2 = {x: -v for x, v in c1.items()}
                c2[q] = c2.get(q, 0) + 1
                if no_neg_en_cono(c2, rango):
                    return True
            return False
        return ok
    return fac


def buscar_dom2(P, rango):
    """Pila D con busqueda invertida en el piso 1: primero los ordenes vivos del piso 2,
    despues, para cada uno, un orden del piso 1 armado bloque a bloque."""
    k = len(P)
    if k == 1:
        return [tuple(range(len(P[0][1])))]
    fac = compat_dom(P, rango)
    memo = {}

    def hijos(s, o):
        bl2 = P[s + 1][1]
        ok = fac(s, o)
        n = len(bl2)
        usado = [False] * n
        cur = []

        def rec(S):
            if len(cur) == n:
                yield tuple(cur)
                return
            for i in range(n):
                if usado[i]:
                    continue
                S2 = S | frozenset(bl2[i])
                if len(cur) < n - 1 and not ok(S2):
                    continue
                usado[i] = True
                cur.append(i)
                yield from rec(S2)
                cur.pop()
                usado[i] = False
        yield from rec(frozenset())

    def vivo(s, o):
        if s == k - 1:
            return [o]
        key = (s, o)
        if key in memo:
            return memo[key]
        res = None
        for o2 in hijos(s, o):
            sub = vivo(s + 1, o2)
            if sub is not None:
                res = [o] + sub
                break
        memo[key] = res
        return res

    bl1, bl2, q = P[0][1], P[1][1], P[1][0]
    n1 = len(bl1)
    tot = sum(len(b) for b in bl1)
    vistos = set()
    for o2 in itertools.permutations(range(len(bl2))):
        Ss = tuple(prefijos(bl2, o2))
        if Ss in vistos:
            continue
        sub = vivo(1, o2)
        if sub is None:
            continue
        vistos.add(Ss)
        # armar o1: cada S de tamano l se controla cuando el prefijo inferior llega a tamano >= l+1
        por_l = {}
        for S in Ss:
            por_l.setdefault(len(S), []).append(S)
        usado = [False] * n1
        cur = []
        pref = {}

        def chequear(l):
            for S in por_l.get(l, []):
                okS = (l in pref and l + 1 in pref) or \
                      (l in pref and domina(pref[l], S, rango)) or \
                      (l + 1 in pref and domina(S | {q}, pref[l + 1], rango))
                if not okS:
                    return False
            return True

        def rec(acc, size):
            if len(cur) == n1:
                return True
            for i in range(n1):
                if usado[i]:
                    continue
                acc2 = acc | frozenset(bl1[i])
                s2 = size + len(bl1[i])
                if s2 < tot:
                    pref[s2] = acc2
                # tamanos l ya decididos: l + 1 <= s2 (y l + 1 > size)
                bien = all(chequear(l) for l in range(max(1, size), s2) )
                if bien:
                    usado[i] = True
                    cur.append(i)
                    if rec(acc2, s2):
                        return True
                    cur.pop()
                    usado[i] = False
                if s2 < tot:
                    del pref[s2]
            return False

        if rec(frozenset(), 0):
            return [tuple(cur)] + sub
    return None
