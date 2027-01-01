"""Degeneraciones valuativas del ideal de cocircuitos K (corrango 3).

K = < prod_{p no en L} l_p^{a_p} : L recta de N >,  l_p(x) = <v_p, x>.
R/K tiene la funcion de Hilbert h(N*) (Holtz-Ron, Dahmen-Micchelli).

Trabajamos sobre Q con la valuacion p-adica.  Para w en Z^3, in_w(f) toma los
terminos c_u x^u con val(c_u) + w.u minimo y los reduce modulo p.
La fibra especial in_w(K_t) se calcula con eliminacion de Gauss con pivote de
valuacion minima (base sobre Z_(p) de K_t cap Z_(p)^m).

Ningun humano reviso este codigo.
"""
from fractions import Fraction
from itertools import combinations, product
import random

# ------------------------------------------------------------ monomios
def monos(t):
    return [(i, j, t - i - j) for i in range(t, -1, -1) for j in range(t - i, -1, -1)]

def T(j):
    return (j + 1) * (j + 2) // 2 if j >= 0 else 0

# ------------------------------------------------------------ polinomios
def pmul(f, g):
    r = {}
    for u, a in f.items():
        for v, b in g.items():
            w = (u[0] + v[0], u[1] + v[1], u[2] + v[2])
            r[w] = r.get(w, 0) + a * b
    return {k: c for k, c in r.items() if c}

def ppow(f, k):
    r = {(0, 0, 0): 1}
    for _ in range(k):
        r = pmul(r, f)
    return r

def lineal(v):
    return {k: c for k, c in {(1, 0, 0): v[0], (0, 1, 0): v[1], (0, 0, 1): v[2]}.items() if c}

# ------------------------------------------------------------ geometria
def det3(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))

def rectas(V):
    m = len(V)
    vistas = set()
    L = []
    for i, j in combinations(range(m), 2):
        if (i, j) in vistas:
            continue
        S = [k for k in range(m) if det3(V[i], V[j], V[k]) == 0]
        for a, b in combinations(S, 2):
            vistas.add((a, b))
        L.append(tuple(S))
    return L

def hvec(V, a):
    """h(N*) por la formula del numerador."""
    m = len(V)
    n = sum(a)
    L = rectas(V)
    d = [sum(1 for R in L if p in R) for p in range(m)]
    h = []
    for t in range(n - 2):
        x = T(t) - sum(T(t - n + sum(a[p] for p in R)) for R in L) \
            + sum((d[p] - 1) * T(t - n + a[p]) for p in range(m))
        h.append(x)
    return h, L

# ------------------------------------------------------------ valuacion
def val(x, p):
    if x == 0:
        return 10 ** 9
    if isinstance(x, Fraction):
        return val(x.numerator, p) - val(x.denominator, p)
    v = 0
    x = abs(x)
    while x % p == 0:
        x //= p
        v += 1
    return v

# ------------------------------------------------------------ K por grado
def generadores(V, a, L):
    m = len(V)
    gens = []
    for R in L:
        f = {(0, 0, 0): 1}
        for q in range(m):
            if q not in R:
                f = pmul(f, ppow(lineal(V[q]), a[q]))
        gens.append(f)
    return gens

def base_Q(filas, mon):
    """Base (sobre Q) del espacio generado; filas enteras primitivas."""
    idx = {u: i for i, u in enumerate(mon)}
    M = []
    for f in filas:
        r = [Fraction(0)] * len(mon)
        for u, c in f.items():
            r[idx[u]] = Fraction(c)
        M.append(r)
    # eliminacion simple sobre Q
    base = []
    piv = []
    for r in M:
        r = r[:]
        for (pc, b) in zip(piv, base):
            if r[pc] != 0:
                c = r[pc] / b[pc]
                r = [x - c * y for x, y in zip(r, b)]
        nz = [i for i, x in enumerate(r) if x != 0]
        if nz:
            base.append(r)
            piv.append(nz[0])
    # volver a polinomios enteros
    out = []
    from math import gcd
    for r in base:
        den = 1
        for x in r:
            den = den * x.denominator // gcd(den, x.denominator)
        ent = [int(x * den) for x in r]
        g = 0
        for x in ent:
            g = gcd(g, x)
        ent = [x // g for x in ent]
        out.append({mon[i]: c for i, c in enumerate(ent) if c})
    return out

def K_por_grado(V, a, L, n):
    gens = generadores(V, a, L)
    Kt = {}
    previo = []
    for t in range(0, n - 1):
        mon = monos(t)
        filas = [g for g in gens if sum(next(iter(g))) == t]
        for f in previo:
            for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                filas.append(pmul(f, {e: 1}))
        base = base_Q(filas, mon) if filas else []
        Kt[t] = base
        previo = base
    return Kt

# ------------------------------------------------------------ fibra especial
def fibra(base, mon, w, p):
    """Fibra especial de span(base) con peso w. Devuelve lista de filas mod p (RREF)."""
    if not base:
        return []
    pesos = [w[0] * u[0] + w[1] * u[1] + w[2] * u[2] for u in mon]
    mn = min(pesos)
    esc = [p ** (x - mn) for x in pesos]
    idx = {u: i for i, u in enumerate(mon)}
    filas = []
    for f in base:
        r = [Fraction(0)] * len(mon)
        for u, c in f.items():
            r[idx[u]] = Fraction(c * esc[idx[u]])
        filas.append(r)
    resto = list(range(len(filas)))
    pivcols = []
    hechos = []
    libres = set(range(len(mon)))
    while resto:
        mejor = None
        for i in resto:
            for c in libres:
                x = filas[i][c]
                if x != 0:
                    v = val(x, p)
                    if mejor is None or v < mejor[0]:
                        mejor = (v, i, c)
        if mejor is None:
            break
        v, i, c = mejor
        piv = filas[i][c]
        fi = [x / piv for x in filas[i]]
        filas[i] = fi
        for j in range(len(filas)):
            if j != i and filas[j][c] != 0:
                k = filas[j][c]
                filas[j] = [x - k * y for x, y in zip(filas[j], fi)]
        resto.remove(i)
        libres.discard(c)
        pivcols.append(c)
        hechos.append(i)
    # reducir mod p
    red = []
    for i in hechos:
        r = []
        for x in filas[i]:
            if x == 0:
                r.append(0)
            else:
                if val(x, p) < 0:
                    raise ValueError("fila no entera")
                num, den = x.numerator, x.denominator
                r.append((num * pow(den, -1, p)) % p)
        red.append(r)
    return red

def es_monomial(red):
    """El espacio fila (mod p) es generado por vectores unitarios?"""
    # RREF mod p
    if not red:
        return True, set()
    p_ = None
    M = [r[:] for r in red]
    return M

def rref_mod(M, p):
    M = [r[:] for r in M]
    filas, cols = len(M), len(M[0]) if M else 0
    piv = []
    r = 0
    for c in range(cols):
        k = None
        for i in range(r, filas):
            if M[i][c] % p:
                k = i
                break
        if k is None:
            continue
        M[r], M[k] = M[k], M[r]
        inv = pow(M[r][c], -1, p)
        M[r] = [(x * inv) % p for x in M[r]]
        for i in range(filas):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == filas:
            break
    return M[:r], piv

def ideal_inicial(Kt, w, p, n):
    """Devuelve (monomial?, conjunto de monomios iniciales por grado) para t <= n-2."""
    ini = {}
    for t in range(0, n - 1):
        mon = monos(t)
        red = fibra(Kt[t], mon, w, p)
        if not red:
            ini[t] = set()
            continue
        R, piv = rref_mod(red, p)
        if len(R) != len(Kt[t]):
            raise ValueError("rango perdido")
        for fila in R:
            if sum(1 for x in fila if x) != 1:
                return False, None
        ini[t] = {mon[c] for c in piv}
    return True, ini

def estandar(ini, n):
    est = {}
    for t in range(0, n - 2):
        est[t] = [u for u in monos(t) if u not in ini[t]]
    return est

def defecto(est, n):
    """Cantidad de estandar maximales de grado < n-3."""
    top = n - 3
    malos = []
    for t in range(0, top):
        S1 = set(est[t + 1])
        for u in est[t]:
            if not any((u[0] + e[0], u[1] + e[1], u[2] + e[2]) in S1
                       for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))):
                malos.append(u)
    return malos

# ------------------------------------------------------------ controles
def controles(ini, h, n):
    """(1) ideal: x_i * in_t contenido en in_{t+1}; (2) Hilbert = h; (3) K_{n-2} todo."""
    for t in range(0, n - 2):
        for u in ini[t]:
            for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                if (u[0] + e[0], u[1] + e[1], u[2] + e[2]) not in ini[t + 1]:
                    return 'no es ideal en grado %d' % t
    for t in range(0, n - 2):
        if T(t) - len(ini[t]) != h[t]:
            return 'Hilbert falla en grado %d' % t
    if len(ini[n - 2]) != T(n - 2):
        return 'no artiniano'
    return 'ok'
