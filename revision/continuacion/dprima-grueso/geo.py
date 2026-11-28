# Geometría propia de la revisión. No importa nada del autor.
# Espacios lineales con pesos, cuerpos finitos, PG(2,q), AG(2,q) y el vector h de N*.
import itertools, random
from math import comb

# ---------- cuerpos finitos GF(q), q = p^e ----------
_IRRED = {4: (2, [1, 1, 1]), 8: (2, [1, 1, 0, 1]), 9: (3, [1, 0, 1]), 16: (2, [1, 1, 0, 0, 1]),
          25: (5, [2, 0, 1]), 27: (3, [1, 2, 0, 1])}  # coeficientes de menor a mayor, mónicos

class GF:
    def __init__(self, q):
        self.q = q
        if q in _IRRED:
            p, f = _IRRED[q]; e = len(f) - 1
        else:
            p, f, e = q, None, 1
            assert all(q % d for d in range(2, int(q**.5) + 1)), "q primo o tabulado"
        self.p, self.e = p, e
        els = list(itertools.product(range(p), repeat=e))  # vectores de coeficientes
        self.idx = {v: i for i, v in enumerate(els)}
        def mulv(a, b):
            r = [0] * (2 * e - 1)
            for i, x in enumerate(a):
                for j, y in enumerate(b):
                    r[i + j] = (r[i + j] + x * y) % p
            for k in range(2 * e - 2, e - 1, -1):  # reducir con f mónico
                c = r[k]
                if c:
                    for t in range(e + 1):
                        r[k - e + t] = (r[k - e + t] - c * f[t]) % p
            return tuple(r[:e])
        self.add = [[self.idx[tuple((x + y) % p for x, y in zip(a, b))] for b in els] for a in els]
        self.mul = [[self.idx[mulv(a, b)] if e > 1 else (a[0] * b[0]) % p for b in els] for a in els]
        self.neg = [self.idx[tuple((-x) % p for x in a)] for a in els]
        self.inv = [None] + [next(j for j in range(q) if self.mul[i][j] == self.one) for i in range(1, q)]
        # control de cuerpo: todo no nulo invertible
        assert all(self.inv[i] is not None for i in range(1, q))
    @property
    def one(self):
        return self.idx[tuple([1] + [0] * (self.e - 1))]

def pg2(q):
    """Puntos normalizados de PG(2,q) y sus rectas (conjuntos de índices)."""
    F = GF(q); pts = []
    for a in range(q):
        for b in range(q):
            pts.append((F.one, a, b))
    for b in range(q):
        pts.append((0, F.one, b))
    pts.append((0, 0, F.one))
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for u in pts:  # recta u·x = 0
        L = frozenset(i for i, x in enumerate(pts)
                      if F.add[F.add[F.mul[u[0]][x[0]]][F.mul[u[1]][x[1]]]][F.mul[u[2]][x[2]]] == 0)
        lines.add(L)
    lines = list(lines)
    assert len(lines) == q * q + q + 1 and all(len(L) == q + 1 for L in lines)
    return F, pts, idx, lines

# ---------- espacios lineales ponderados ----------
class Esp:
    """Espacio lineal sobre puntos 0..m-1 con pesos. lines: todas las rectas (incluidas las de 2 puntos)."""
    def __init__(self, m, bloques, w):
        self.m = m; self.w = list(w)
        L = [frozenset(b) for b in bloques if len(b) >= 2]
        cub = {}
        for i, B in enumerate(L):
            for a, b in itertools.combinations(sorted(B), 2):
                assert (a, b) not in cub, "par repetido"
                cub[(a, b)] = i
        for a, b in itertools.combinations(range(m), 2):
            if (a, b) not in cub:
                L.append(frozenset((a, b)))
        self.lines = L
        assert not any(len(B) == m for B in L), "colineal"
        self.n = sum(self.w)
    def wl(self, L):
        return sum(self.w[p] for p in L)

def restringir(sub, lines):
    """Restricción a sub (lista de índices globales). Devuelve bloques en índices locales."""
    pos = {g: i for i, g in enumerate(sub)}; S = set(sub); B = set()
    for L in lines:
        I = L & S
        if len(I) >= 2:
            B.add(frozenset(pos[g] for g in I))
    return list(B)

def espacio_azar(m, rng, p3=0.6, p4=0.25, intentos=400):
    """Espacio lineal abstracto al azar: bloques de 3 y 4 puntos con pares disjuntos."""
    cub = set(); B = []
    for _ in range(intentos):
        k = 4 if rng.random() < p4 else 3
        S = rng.sample(range(m), k)
        pares = {tuple(sorted(x)) for x in itertools.combinations(S, 2)}
        if pares & cub:
            continue
        if rng.random() < p3:
            B.append(S); cub |= pares
    return B

# ---------- vector h de M = N* ----------
def h_dual(E):
    """h de N* por conteo de subconjuntos generadores de N (polinomio de Tutte T_N(1,y))."""
    n = E.n
    clases = [E.w[p] for p in range(E.m)]
    def bajo(m):  # subconjuntos de rango <= 2 de tamaño m
        if m == 0: return 1
        r = sum(comb(a, m) for a in clases)
        for L in E.lines:
            r += comb(E.wl(L), m) - sum(comb(E.w[p], m) for p in L)
        return r
    s = [comb(n, m) - bajo(m) for m in range(n + 1)]
    # sum_m s_m (x-1)^(m-3) = sum_i h_i x^(n-3-i)
    d = n - 3; coef = [0] * (d + 1)  # coef[j] de x^j
    for m in range(3, n + 1):
        e = m - 3
        for j in range(e + 1):
            coef[j] += s[m] * comb(e, j) * (-1) ** (e - j)
    return [coef[d - i] for i in range(d + 1)]

def h_fuerza(E):
    """h de N* por enumeración de elementos (sólo n chico). Rango por incidencia directa."""
    elems = [p for p in range(E.m) for _ in range(E.w[p])]
    n = len(elems); d = n - 3
    linea_de = {}
    for i, L in enumerate(E.lines):
        for a, b in itertools.combinations(sorted(L), 2):
            linea_de[(a, b)] = i
    def rango(A):
        P = sorted({elems[i] for i in A})
        if len(P) <= 1: return len(P)
        l = linea_de[(P[0], P[1])]
        return 2 if all(x in E.lines[l] for x in P) else 3
    f = [0] * (d + 1)
    for mask in range(1 << n):
        A = [i for i in range(n) if not mask >> i & 1]  # complemento
        if rango(A) == 3:
            k = n - len(A)
            f[k] += 1
    coef = [0] * (d + 1)
    for k in range(d + 1):
        e = d - k
        for j in range(e + 1):
            coef[j] += f[k] * comb(e, j) * (-1) ** (e - j)
    return [coef[d - i] for i in range(d + 1)]

# ---------- datos numéricos ----------
def tau(w):
    m = w // 2
    return m * (m - 1) if w % 2 == 0 else m * m

def datos(E, L0=None):
    """Perfil respecto de L0 (por defecto, una recta de masa máxima)."""
    if L0 is None:
        L0 = max(E.lines, key=E.wl)
    K = E.wl(L0); n = E.n; H = n - K
    sec = sorted((E.wl(L) for L in E.lines if L != L0 and E.wl(L) >= 3), reverse=True)
    t = sum(1 for p in range(E.m) if E.w[p] == 2)
    hh = H // 2
    uL = lambda L: sum(1 for p in L if E.w[p] == 1)
    sigma = t + sum(uL(L) // 2 for L in E.lines) - K // 2 - hh  # definición geométrica (Prop. 9.1)
    # b' = #rectas - 1 - sum_dobles (d_p - 1)
    dp = {p: 0 for p in range(E.m)}
    for L in E.lines:
        for p in L: dp[p] += 1
    bp = len(E.lines) - 1 - sum(dp[p] - 1 for p in range(E.m) if E.w[p] == 2)
    return dict(n=n, K=K, H=H, sec=sec, sigma=sigma, bp=bp, L0=L0)

def bprima_num(n, K, sec):
    k = n - K
    return K * k + comb(k, 2) - sum(comb(x, 2) - 1 for x in sec)
