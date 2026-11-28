"""Herramientas propias del revisor. No importa código del autor.

Geometría, vector h, pilas reales, ideal Gamma y su verificación.
"""
import itertools
import random


class Geo:
    """Espacio lineal sobre 0..m-1. Las rectas largas se dan; los pares libres son rectas de 2 puntos."""

    def __init__(self, m, largas):
        self.m = m
        lin = {}
        rectas = []
        for L in largas:
            L = frozenset(L)
            for x, y in itertools.combinations(sorted(L), 2):
                assert (x, y) not in lin, "dos rectas largas comparten un par"
                lin[(x, y)] = len(rectas)
            rectas.append(L)
        for x, y in itertools.combinations(range(m), 2):
            if (x, y) not in lin:
                lin[(x, y)] = len(rectas)
                rectas.append(frozenset((x, y)))
        self.rectas = rectas
        self.lin = lin
        self.por_punto = [[i for i, L in enumerate(rectas) if p in L] for p in range(m)]

    def recta(self, x, y):
        return self.lin[(min(x, y), max(x, y))]

    def colineal(self, Q):
        Q = list(Q)
        if len(Q) <= 2:
            return True
        r = self.rectas[self.recta(Q[0], Q[1])]
        return all(z in r for z in Q)

    def bloques(self, c, Q):
        """Bloques del piso de centro c: partición de Q - c por rectas por c."""
        g = {}
        for x in Q:
            if x == c:
                continue
            g.setdefault(self.recta(c, x), []).append(x)
        return [frozenset(v) for v in g.values()]


def poly_mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                r[i + j] += x * y
    return r


def div_x_menos_1(p):
    """Divide p(x) por (x - 1). Exige resto cero."""
    # p = (x-1) q ; q_{k-1} = p_k + q_k desde arriba
    d = len(p) - 1
    q = [0] * d
    acc = 0
    for k in range(d, 0, -1):
        acc = p[k] + acc
        q[k - 1] = acc
    # control del resto: p(1) = 0
    assert sum(p) == 0, "resto no nulo"
    return q


def h_vector(geo, a, metodo="auto"):
    """h_i = coeficiente de x^(n-3-i) en T_N(1,x) = (x-1)^-3 * sum_{S de rango 3} prod (x^a_p - 1)."""
    m = geo.m
    n = sum(a)
    if metodo == "auto":
        metodo = "subconjuntos" if m <= 11 else "cerrada"
    P = [0] * (n + 1)
    if metodo == "subconjuntos":
        for mask in range(1 << m):
            S = [p for p in range(m) if mask >> p & 1]
            if len(S) < 3 or geo.colineal(S):
                continue
            t = [1]
            for p in S:
                f = [0] * (a[p] + 1)
                f[0] = -1
                f[a[p]] = 1
                t = poly_mul(t, f)
            for i, c in enumerate(t):
                P[i] += c
    else:
        # todos los subconjuntos suman x^n; resto los de rango <= 2
        P[n] += 1
        P[0] -= 1
        for p in range(m):
            P[a[p]] -= 1
            P[0] += 1
        for L in geo.rectas:
            w = sum(a[p] for p in L)
            P[w] -= 1
            P[0] += 1
            for p in L:
                P[a[p]] += 1
                P[0] -= 1
    q = P
    for _ in range(3):
        q = div_x_menos_1(q)
    # q tiene grado n-3
    q = q + [0] * (n - 2 - len(q))
    return [q[n - 3 - i] for i in range(n - 2)]


def gamma(n, taus, comps):
    """Ideal de una pila: union de E(comp_s) x [c_(s-1), c_s). taus[s] es el peso del centro del piso s."""
    G = set()
    c = 0
    for t, comp in zip(taus, comps):
        W = sum(comp)
        assert W == n - c - t, (W, n, c, t)
        acc = 0
        for w in comp[:-1]:
            acc += w
            for z in range(c, c + t):
                for u in range(W - acc):
                    for v in range(acc):
                        G.add((u, v, z))
        c += t
    return G


def verificar_ideal(G, n, h):
    """Cierre, pureza y conteo por grado. Devuelve (ok, motivo)."""
    d = n - 3
    for (u, v, z) in G:
        for q in ((u - 1, v, z), (u, v - 1, z), (u, v, z - 1)):
            if min(q) >= 0 and q not in G:
                return False, "cierre"
    for (u, v, z) in G:
        if (u + 1, v, z) in G or (u, v + 1, z) in G or (u, v, z + 1) in G:
            continue
        if u + v + z != d:
            return False, "pureza"
    cnt = [0] * (d + 1)
    for (u, v, z) in G:
        if u + v + z > d:
            return False, "grado"
        cnt[u + v + z] += 1
    if cnt != list(h):
        return False, "conteo"
    return True, "ok"


def cortes(comp):
    out = []
    acc = 0
    for w in comp[:-1]:
        acc += w
        out.append(acc)
    return out


def anidada(comps, taus):
    """Lema 4: cada corte l' del piso s+1 tiene un corte l del piso s con l' <= l <= l' + taus[s+1]."""
    for s in range(len(comps) - 1):
        cs = cortes(comps[s])
        t = taus[s + 1]
        for lp in cortes(comps[s + 1]):
            if not any(lp <= l <= lp + t for l in cs):
                return False
    return True


def pisos(geo, orden):
    """Bloques reales de cada piso para un orden de borrado. Controla rango 3 y fin colineal."""
    Q = set(range(geo.m))
    out = []
    for s, c in enumerate(orden):
        assert not geo.colineal(Q), "Q_s no tiene rango 3"
        out.append(geo.bloques(c, Q))
        Q.discard(c)
    assert geo.colineal(Q), "Q_(k+1) no es colineal"
    return out


def ordenes_r1(geo, a, primero, rng=None):
    """Orden de borrado R1: primer centro dado, luego un punto de peso máximo. Desempate al azar."""
    Q = set(range(geo.m))
    orden = [primero]
    Q.discard(primero)
    while not geo.colineal(Q):
        mx = max(a[x] for x in Q)
        cand = sorted(x for x in Q if a[x] == mx)
        c = rng.choice(cand) if rng else cand[0]
        orden.append(c)
        Q.discard(c)
    return orden


def todos_r1(geo, a, primero):
    """Todos los órdenes R1 con primer centro dado (todos los desempates)."""
    res = []

    def rec(Q, orden):
        if geo.colineal(Q):
            res.append(list(orden))
            return
        mx = max(a[x] for x in Q)
        for c in sorted(x for x in Q if a[x] == mx):
            rec(Q - {c}, orden + [c])
    Q = set(range(geo.m)) - {primero}
    rec(Q, [primero])
    return res


def buscar_ordenes(masas, taus, limite=None):
    """Busca órdenes de bloques anidados. masas[s]: lista de masas del piso s.
    taus[s]: peso del centro del piso s. Recorre de arriba hacia abajo con memoria.
    Devuelve la lista de composiciones o None."""
    k = len(masas)
    memo = {}

    def generar(ms, objetivos, t):
        """Composiciones de ms (sin repetir) cuyos cortes cubren cada objetivo l' con l en [l', l'+t]."""
        ms = sorted(ms)
        W = sum(ms)
        vistos = set()
        cur = []

        def rec(rest, u, i):
            # i: índice del menor objetivo no cubierto
            if not rest:
                if i == len(objetivos):
                    key = tuple(cur)
                    if key not in vistos:
                        vistos.add(key)
                        yield key
                return
            usados = set()
            for j, w in enumerate(rest):
                if w in usados:
                    continue
                usados.add(w)
                u2 = u + w
                nrest = rest[:j] + rest[j + 1:]
                if nrest:
                    if i < len(objetivos) and u2 > objetivos[i] + t:
                        continue
                    i2 = i
                    while i2 < len(objetivos) and objetivos[i2] <= u2 <= objetivos[i2] + t:
                        i2 += 1
                    if i2 < len(objetivos) and objetivos[i2] < u2 - t:
                        continue
                else:
                    i2 = i
                cur.append(w)
                yield from rec(nrest, u2, i2)
                cur.pop()
        yield from rec(ms, 0, 0)

    def resolver(s, objetivos):
        # piso s debe cubrir los cortes del piso s+1 (objetivos), con espesor taus[s+1]
        key = (s, objetivos)
        if key in memo:
            return memo[key]
        t = taus[s + 1] if s + 1 < k else 0
        res = None
        for comp in generar(masas[s], list(objetivos), t):
            if len(comp) < 2:
                continue
            if s == 0:
                res = [comp]
                break
            r = resolver(s - 1, tuple(cortes(comp)))
            if r is not None:
                res = r + [comp]
                break
        memo[key] = res
        return res

    return resolver(k - 1, ())


def lineas_aleatorias(m, tam, intentos, rng):
    """Rectas largas al azar: tamaños en tam, dos rectas comparten a lo sumo un punto."""
    largas = []
    usados = set()
    for _ in range(intentos):
        t = rng.choice(tam)
        L = rng.sample(range(m), t)
        pares = {(min(x, y), max(x, y)) for x, y in itertools.combinations(L, 2)}
        if pares & usados:
            continue
        usados |= pares
        largas.append(tuple(sorted(L)))
    return largas
