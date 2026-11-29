"""Biblioteca propia del revisor. No importa codigo del autor.

Geometria de rango 3 con rectas de 3 puntos como maximo.
Pisos, ordenes, anidamiento, ideal de la pila y h(N*) por Tutte.
"""
import itertools
import pickle
import os

BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))


class Geo:
    def __init__(self, m, rectas):
        self.m = m
        self.rectas = [tuple(sorted(L)) for L in rectas if len(L) == 3]
        self.tercero = {}
        for (x, y, z) in self.rectas:
            for (u, v, w) in ((x, y, z), (x, z, y), (y, z, x)):
                assert (u, v) not in self.tercero
                self.tercero[(u, v)] = w
                self.tercero[(v, u)] = w
        self.lineset = set(self.rectas)

    def rango3(self, Q):
        Q = list(Q)
        if len(Q) <= 2:
            return False
        if len(Q) == 3:
            return tuple(sorted(Q)) not in self.lineset
        return True

    def bloques(self, c, Q):
        """Bloques del piso de centro c: particion de Q - c."""
        R = set(Q) - {c}
        out = []
        vis = set()
        for y in sorted(R):
            if y in vis:
                continue
            z = self.tercero.get((c, y))
            if z is not None and z in R:
                B = (y, z) if y < z else (z, y)
                vis.update(B)
            else:
                B = (y,)
                vis.add(y)
            out.append(B)
        return out

    def todas_rectas(self):
        """Rectas con 2 o 3 puntos."""
        L = [set(r) for r in self.rectas]
        cub = set()
        for r in self.rectas:
            for a, b in itertools.combinations(r, 2):
                cub.add((a, b))
        for a, b in itertools.combinations(range(self.m), 2):
            if (a, b) not in cub:
                L.append({a, b})
        return L


def fano():
    return Geo(7, [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6), (4, 5, 0), (5, 6, 1), (6, 0, 2)])


def ag23():
    pts = [(x, y) for x in range(3) for y in range(3)]
    idx = {p: i for i, p in enumerate(pts)}
    R = set()
    for p, q in itertools.combinations(pts, 2):
        r = ((-p[0] - q[0]) % 3, (-p[1] - q[1]) % 3)
        R.add(tuple(sorted((idx[p], idx[q], idx[r]))))
    return Geo(9, sorted(R))


def ciclico(n, bases):
    return Geo(n, sorted({tuple(sorted((x + g) % n for x in B)) for B in bases for g in range(n)}))


def sts13():
    return ciclico(13, ([0, 1, 4], [0, 2, 7]))


def sts15():
    R = set()
    for a, b in itertools.combinations(range(1, 16), 2):
        R.add(tuple(sorted((a - 1, b - 1, (a ^ b) - 1))))
    return Geo(15, sorted(R))


def catalogo(m):
    """catalog3_m.pkl: dict n -> lista de listas de rectas. Filtro rectas <= 3 y rango 3."""
    out = []
    for f in ("catalog3_8.pkl", "catalog3_9.pkl", "catalog3_10.pkl"):
        p = os.path.join(BASE, f)
        if not os.path.exists(p):
            continue
        d = pickle.load(open(p, "rb"))
        if m in d:
            for rs in d[m]:
                if all(len(L) <= 3 for L in rs):
                    g = Geo(m, rs)
                    if g.rango3(range(m)):
                        out.append(g)
            break
    return out


# ---------- ordenes y anidamiento ----------

def cortes(orden, a):
    s = 0
    out = []
    for B in orden[:-1]:
        s += sum(a[x] for x in B)
        out.append(s)
    return out


def anida(inf, sup, tau, a):
    """sup anidado en inf: cada corte superior l' tiene un corte inferior en [l', l'+tau]."""
    ci = cortes(inf, a)
    for l in cortes(sup, a):
        if not any(l <= u <= l + tau for u in ci):
            return False
    return True


def pila_anidada(geo, centros, ordenes, a):
    """Verifica pila real: rangos, bloques, final colineal y anidamiento."""
    Q = set(range(geo.m))
    k = len(centros)
    for s in range(k):
        if not geo.rango3(Q):
            return False, "rango piso %d" % s
        c = centros[s]
        bl = sorted(geo.bloques(c, Q))
        if sorted(tuple(B) for B in ordenes[s]) != bl:
            return False, "bloques piso %d" % s
        Q = Q - {c}
    if geo.rango3(Q):
        return False, "no termina"
    for s in range(k - 1):
        if not anida(ordenes[s], ordenes[s + 1], a[centros[s + 1]], a):
            return False, "anida %d" % s
    return True, "ok"


# ---------- ideal de la pila y h(N*) ----------

def polymul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                r[i + j] += x * y
    return r


def h_tutte(geo, a):
    """h-vector de M = N*: T_N(1,x) = sum h_i x^(r-i), r = n-3. Por conjuntos generadores."""
    n = sum(a)
    # S(x) = sum_{A generador} (x-1)^|A| como polinomio en x
    P = [0] * (n + 1)
    P[n] += 1          # x^n
    P[0] -= 1          # vacio
    for p in range(geo.m):
        P[a[p]] -= 1
        P[0] += 1
    for L in geo.todas_rectas():
        w = sum(a[p] for p in L)
        P[w] -= 1
        P[0] += 1
        for p in L:
            P[a[p]] += 1
            P[0] -= 1
    # dividir por (x-1)^3: tres divisiones sinteticas por (x-1)
    for _ in range(3):
        # P(x) = (x-1) Q(x); coeficientes de mayor a menor
        deg = len(P) - 1
        Qc = [0] * deg
        acc = 0
        for i in range(deg, 0, -1):
            acc = P[i] + acc
            Qc[i - 1] = acc
        assert acc + P[0] == 0, "division no exacta"
        P = Qc
    # P = T(1,x) de grado <= r
    r = n - 3
    P = P + [0] * (r + 1 - len(P))
    assert all(c == 0 for c in P[r + 1:])
    return [P[r - i] for i in range(r + 1)]


def ideal_pila(geo, centros, ordenes, a):
    """Construye el ideal como alturas por columna. Devuelve (es_ideal, puro, conteo por grado)."""
    n = sum(a)
    k = len(centros)
    alturas = []
    for s in range(k):
        w = [sum(a[x] for x in B) for B in ordenes[s]]
        W = sum(w)
        f = [0] * (W + 1)
        l = 0
        for i in range(len(w) - 1):
            l += w[i]
            for u in range(W - l):
                if f[u] < l:
                    f[u] = l
        alturas.append(f)
    # ideal: E_{s+1} contenido en E_s
    es_ideal = True
    for s in range(k - 1):
        f, g = alturas[s], alturas[s + 1]
        for u in range(len(g)):
            if g[u] > (f[u] if u < len(f) else 0):
                es_ideal = False
    cnt = [0] * (n + 1)
    c = 0
    puro = True
    for s in range(k):
        c0, c1 = c, c + a[centros[s]]
        c = c1
        f = alturas[s]
        # histograma 2D por grado
        H = [0] * (len(f) * 2 + 1)
        for u in range(len(f)):
            for v in range(f[u]):
                H[u + v] += 1
        for d, x in enumerate(H):
            if x:
                for z in range(c0, c1):
                    cnt[d + z] += x
        # maximales en z = c1-1: esquinas de E_s fuera de E_{s+1}
        g = alturas[s + 1] if s + 1 < k else []
        for u in range(len(f)):
            if f[u] == 0:
                continue
            v = f[u] - 1
            nxt = f[u + 1] if u + 1 < len(f) else 0
            if nxt > v:
                continue
            gu = g[u] if u < len(g) else 0
            if v < gu:
                continue
            if u + v + c1 - 1 != n - 3:
                puro = False
    while cnt and cnt[-1] == 0:
        cnt.pop()
    return es_ideal, puro, cnt
