# Núcleo propio de la segunda revisión. No importa código del material.
# Geometrías ponderadas de rango 3, vector h del dual, verificador, escaleras, D' propio.
import itertools, random, pickle, os
from math import comb

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))

# ---------------------------------------------------------------- geometrías
class Geo:
    """Clases 0..m-1, rectas = frozensets (todas, incluidas las de dos clases), pesos w."""
    def __init__(self, pts, lines, w):
        self.pts = list(pts)
        S = set(self.pts)
        Ls = set()
        for L in lines:
            M = frozenset(p for p in L if p in S)
            if len(M) >= 2:
                Ls.add(M)
        cov = set()
        for L in Ls:
            for a, b in itertools.combinations(sorted(L), 2):
                assert (a, b) not in cov
                cov.add((a, b))
        for a, b in itertools.combinations(sorted(self.pts), 2):
            if (a, b) not in cov:
                Ls.add(frozenset((a, b)))
        self.lines = sorted(Ls, key=lambda L: sorted(L))
        self.w = {p: w[p] for p in self.pts}
        self.n = sum(self.w.values())
    def mass(self, L):
        return sum(self.w[p] for p in L)
    def rank3(self, sub=None):
        S = set(self.pts if sub is None else sub)
        return len(S) >= 3 and not any(S <= L for L in self.lines)
    def thru(self, p):
        return [L for L in self.lines if p in L]
    def restrict(self, sub, w=None):
        return Geo(sub, self.lines, self.w if w is None else w)

def pg(q):
    pts = [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, b) for b in range(q)] + [(0, 0, 1)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = [frozenset(idx[p] for p in pts if (u[0]*p[0] + u[1]*p[1] + u[2]*p[2]) % q == 0) for u in pts]
    return list(range(len(pts))), lines

def catalogo(m):
    """Espacios simples de rango 3 con m puntos (catálogo del repositorio, sólo datos)."""
    d = pickle.load(open(os.path.join(RAIZ, "catalog3_10.pkl"), "rb"))
    return [(list(range(m)), [frozenset(H) for H in big]) for big in d[m]]

# ---------------------------------------------------------------- vector h
def _pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r

def _xpow_minus1(e):
    """Polinomio x^e - 1 en la variable x (lista de coeficientes)."""
    v = [0] * (e + 1); v[e] += 1; v[0] -= 1
    return v

def hvec(G):
    """h de N* = H_N(y) = y^n Z(1/y)/(1-y)^3, con Z(x) = suma sobre generadores de (x-1)^|A|.
    No generadores: vacío, subconjuntos de una clase, subconjuntos de una recta con dos clases o más."""
    n = G.n
    Z = [0] * (n + 1); Z[n] = 1      # suma sobre todos: x^n
    Z[0] -= 1                        # vacío
    def sub(poly):
        for i, c in enumerate(poly):
            Z[i] -= c
    for p in G.pts:
        sub(_xpow_minus1(G.w[p]))
    for L in G.lines:
        v = _xpow_minus1(G.mass(L))
        for p in L:
            u = _xpow_minus1(G.w[p])
            for i, c in enumerate(u):
                v[i] -= c
        sub(v)
    # y^n Z(1/y): coeficiente de y^i es Z[n-i]
    num = [Z[n - i] for i in range(n + 1)]
    # dividir por (1-y)^3 = multiplicar por la serie sum C(i+2,2) y^i y truncar en grado n-3
    d = n - 3
    h = [sum(num[j] * comb(i - j + 2, 2) for j in range(i + 1)) for i in range(d + 1)]
    # control: el resto debe anularse
    full = _pmul(h, [1, -3, 3, -1])
    assert full == num + [0] * (len(full) - len(num)), "división no exacta"
    while len(h) > 1 and h[-1] == 0:
        h.pop()
    return h

def hvec_def(G):
    """Por definición, para pocas clases: cuenta generadores por vectores de multiplicidad."""
    P = G.pts; n = G.n
    f = [0] * (n + 1)
    for ks in itertools.product(*[range(G.w[p] + 1) for p in P]):
        sup = frozenset(p for p, k in zip(P, ks) if k)
        if not G.rank3(sup):
            continue
        c = 1
        for p, k in zip(P, ks):
            c *= comb(G.w[p], k)
        f[n - sum(ks)] += c      # complemento: independiente del dual
    d = n - 3
    h = [0] * (d + 1)
    for i in range(d + 1):
        for j in range(d - i + 1):
            h[i + j] += f[i] * comb(d - i, j) * (-1) ** j
    while len(h) > 1 and h[-1] == 0:
        h.pop()
    return h

# ---------------------------------------------------------------- verificador
def verificar(I, h):
    I = set(I)
    for m in I:
        if min(m) < 0:
            return False, "negativo"
        for i in range(3):
            if m[i]:
                v = list(m); v[i] -= 1
                if tuple(v) not in I:
                    return False, "no cerrado"
    cnt = {}
    gmax = set()
    for m in I:
        d = sum(m)
        cnt[d] = cnt.get(d, 0) + 1
        if not any(tuple(m[j] + (j == i) for j in range(3)) in I for i in range(3)):
            gmax.add(d)
    D = max(cnt) if cnt else -1
    hv = [cnt.get(i, 0) for i in range(D + 1)]
    if hv != list(h):
        return False, "hilbert"
    if len(gmax) != 1:
        return False, "no puro"
    return True, "ok"

# ---------------------------------------------------------------- escaleras y pilas
def cortes(comp):
    return list(itertools.accumulate(comp))[:-1]

def escalera(comp):
    W = sum(comp)
    return {(x, y) for l in cortes(comp) for x in range(W - l) for y in range(l)}

def pila(pisos):
    """pisos = [(espesor, composición)] de abajo hacia arriba."""
    I, z0 = set(), 0
    for a, comp in pisos:
        E = escalera(comp)
        for z in range(z0, z0 + a):
            I.update((x, y, z) for (x, y) in E)
        z0 += a
    return I

def dilatar(I, b):
    return {(b*u[0]+v[0], b*u[1]+v[1], b*u[2]+v[2]) for u in I for v in itertools.product(range(b), repeat=3)}

# ---------------------------------------------------------------- D' propio (informe, secciones 2 y 4)
def dprima_cadenas(n, K, mL):
    """mL = lista de m_L = w(L)-1 de las rectas secundarias. Devuelve (cadenas, k) o (None, motivo)."""
    k = n - K
    J = max(mL) - 1 if mL else 0
    if J <= 0:
        return [], k
    R = [0] + [sum(max(m - i, 0) for m in mL) for i in range(1, J + 1)]
    nu = R[:]  # nu[i], i=1..J
    filas = [(k, ('K', i)) for i in range(K)] + [(l, ('C', l)) for l in range(1, k)]
    libres = sorted(filas, key=lambda r: -r[0])
    p = J
    cadenas = []
    while any(nu[i] for i in range(1, p + 1)):
        if len(libres) <= p:
            return None, "sin f_p"
        f = [r[0] for r in libres]
        u = [min(k, f[p] + p - i) for i in range(p + 1)]
        q = 0
        while q + 1 <= p and nu[q + 1] >= u[q + 1]:
            q += 1
        cad = []
        if q > 0:
            for i in range(1, q + 1):
                nu[i] -= u[i]
                cad.append(u[i])
            libres = libres[q + 1:]
        for i in range(q + 1, p + 1):
            if nu[i] > 0:
                v = nu[i]
                cad.append(v)
                nu[i] = 0
                need = 2 if i == 1 else 1
                for _ in range(need):
                    cand = [r for r in libres if r[0] >= v]
                    if not cand:
                        return None, "sin fila para salida"
                    r = min(cand, key=lambda r: r[0])
                    libres.remove(r)
        if cad:
            cadenas.append(cad)
        p = q
    return cadenas, k

def dprima_pisos(n, K, mL):
    """Pisos finos s=1..k de D' (sección 4). Devuelve lista de composiciones o (None)."""
    cad, k = dprima_cadenas(n, K, mL)
    if cad is None:
        return None
    for c in cad:
        for a, b in zip(c, c[1:]):
            if not (a > b or a == b == k):
                return None
    def tam(c, s):
        return 1 + sum(1 for l in c if l >= s) if c[0] >= s else 1
    # piso 1
    toks = [('B', i) for i in range(len(cad))]
    sizes = {i: tam(cad[i], 1) for i in range(len(cad))}
    W1 = n - 1
    resto = W1 - sum(sizes.values())
    if resto < 0:
        return None
    toks += [('U', None)] * resto
    comps = []
    def comp_actual():
        return [sizes[t[1]] if t[0] == 'B' else 1 for t in toks]
    comps.append(comp_actual())
    for s in range(1, k):
        nuevo = {i: tam(cad[i], s + 1) for i in sizes}
        afect = [j for j, t in enumerate(toks) if t[0] == 'B' and nuevo[t[1]] < sizes[t[1]]]
        for i in sizes:
            if sizes[i] - nuevo[i] > 1:
                return None
        if afect:
            last = afect[-1]
            nt = []
            for j, t in enumerate(toks):
                if j in afect:
                    i = t[1]
                    if nuevo[i] >= 2:
                        nt.append(('B', i))
                    else:
                        nt.append(('U', None))
                    if j != last:
                        nt.append(('U', None))
                else:
                    nt.append(t)
            toks = nt
            sizes = {i: nuevo[i] for i in nuevo if nuevo[i] >= 2}
            toks = [t for t in toks if t[0] == 'U' or t[1] in sizes]
        else:
            js = [j for j, t in enumerate(toks) if t[0] == 'U']
            if not js:
                return None
            del toks[js[-1]]
        comps.append(comp_actual())
        if sum(comps[-1]) != n - s - 1:
            return None
    for c in comps:
        if len(c) < 2:
            return None
    return comps

def perfil(G):
    """(n, K, L0, mL) con L0 una recta de masa máxima."""
    L0 = max(G.lines, key=lambda L: G.mass(L))
    K = G.mass(L0)
    mL = [G.mass(L) - 1 for L in G.lines if L != L0]
    return G.n, K, L0, mL

def gamma_simple(G):
    """Gamma de D' para un espacio (pesos usados como masas). Devuelve ideal o None."""
    n, K, L0, mL = perfil(G)
    comps = dprima_pisos(n, K, mL)
    if comps is None:
        return None
    return pila([(1, c) for c in comps])
