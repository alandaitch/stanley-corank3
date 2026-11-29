"""Ideales iniciales de K (Stanley-Reisner artiniano) y J (potencias centrales).

Campos: primo p (aritmetica modular numpy) o GF(4), GF(8), GF(9) (tablas).
Ideal homogeneo: in(K)_t = monomios lideres de K_t. Se calcula K_t por grado.
deglex coincide con lex en cada grado; por eso solo se usan lex y degrevlex.
"""
import itertools
import os
import sys
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, "..", "..", "avances-2026-11-28", "estrategia")))
from geom import Geo, hvec_subsets  # noqa: E402


# ------------------------------------------------------------------ campos
class Campo:
    def __init__(self, q):
        self.q = q
        primos = {2: (2, 1), 3: (3, 1), 5: (5, 1), 7: (7, 1), 4: (2, 2), 8: (2, 3), 9: (3, 2)}
        if q in primos:
            p, k = primos[q]
        else:
            p, k = q, 1
        self.p, self.k = p, k
        self.tabla = k > 1
        if self.tabla:
            mod = {4: [1, 1, 1], 8: [1, 1, 0, 1], 9: [1, 0, 1]}[q]  # x^2+x+1, x^3+x+1, x^2+1
            # elementos: enteros base p, coeficientes c0 + c1 a + ...
            def dig(x):
                return [(x // p ** i) % p for i in range(k)]

            def und(d):
                return sum(c * p ** i for i, c in enumerate(d))

            def mulp(a, b):
                da, db = dig(a), dig(b)
                r = [0] * (2 * k - 1)
                for i, x in enumerate(da):
                    for j, y in enumerate(db):
                        r[i + j] = (r[i + j] + x * y) % p
                for i in range(2 * k - 2, k - 1, -1):
                    c = r[i]
                    if c:
                        r[i] = 0
                        for j in range(k):
                            r[i - k + j] = (r[i - k + j] - c * mod[j]) % p
                return und(r[:k])
            self.ADD = np.array([[und([(x + y) % p for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)], dtype=np.int64)
            self.SUB = np.array([[und([(x - y) % p for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)], dtype=np.int64)
            self.MUL = np.array([[mulp(a, b) for b in range(q)] for a in range(q)], dtype=np.int64)
            self.INV = np.zeros(q, dtype=np.int64)
            for a in range(1, q):
                for b in range(1, q):
                    if self.MUL[a, b] == 1:
                        self.INV[a] = b

    def add(self, a, b):
        return self.ADD[a, b] if self.tabla else (a + b) % self.p

    def sub(self, a, b):
        return self.SUB[a, b] if self.tabla else (a - b) % self.p

    def mul(self, a, b):
        return self.MUL[a, b] if self.tabla else (a * b) % self.p

    def inv(self, a):
        return int(self.INV[a]) if self.tabla else pow(int(a), self.p - 2, self.p)

    def elems(self):
        return range(self.q)


def det3(F, u, v, w):
    def m(a, b):
        return int(F.mul(a, b))
    t1 = F.sub(m(v[1], w[2]), m(v[2], w[1]))
    t2 = F.sub(m(v[0], w[2]), m(v[2], w[0]))
    t3 = F.sub(m(v[0], w[1]), m(v[1], w[0]))
    return int(F.add(F.sub(m(u[0], int(t1)), m(u[1], int(t2))), m(u[2], int(t3))))


def cruz(F, u, v):
    def m(a, b):
        return int(F.mul(a, b))
    return (int(F.sub(m(u[1], v[2]), m(u[2], v[1]))), int(F.sub(m(u[2], v[0]), m(u[0], v[2]))),
            int(F.sub(m(u[0], v[1]), m(u[1], v[0]))))


def normal(F, v):
    for c in v:
        if c:
            i = F.inv(c)
            return tuple(int(F.mul(x, i)) for x in v)
    return None


def matroide(F, pts):
    """Rectas de 3 o mas puntos de una lista de vectores."""
    m = len(pts)
    big = set()
    for i, j in itertools.combinations(range(m), 2):
        L = [k for k in range(m) if det3(F, pts[i], pts[j], pts[k]) == 0]
        if len(L) >= 3:
            big.add(tuple(sorted(L)))
    return sorted(big)


# ------------------------------------------------------------- monomios
class Monos:
    def __init__(self, D):
        self.D = D
        self.lista = []   # lista[t] = lista de exponentes
        self.idx = []
        for t in range(D + 2):
            L = [(a, b, t - a - b) for a in range(t, -1, -1) for b in range(t - a, -1, -1)]
            self.lista.append(L)
            self.idx.append({e: i for i, e in enumerate(L)})
        self.sh = []  # sh[t][v] = indices en grado t+1 de m*x_v
        for t in range(D + 1):
            s = []
            for v in range(3):
                arr = []
                for e in self.lista[t]:
                    f = list(e)
                    f[v] += 1
                    arr.append(self.idx[t + 1][tuple(f)])
                s.append(np.array(arr, dtype=np.int64))
            self.sh.append(s)


def por_lineal(F, MN, t, vec, l):
    out = np.zeros(len(MN.lista[t + 1]), dtype=np.int64)
    for v in range(3):
        if l[v]:
            idx = MN.sh[t][v]
            out[idx] = F.add(out[idx], F.mul(np.int64(l[v]), vec))
    return out


def potencia_producto(F, MN, formas):
    """Producto de una lista de formas lineales (con repeticion)."""
    vec = np.array([1], dtype=np.int64)
    t = 0
    for l in formas:
        vec = por_lineal(F, MN, t, vec, l)
        t += 1
    return t, vec


def escalonar(F, M, pivotes=False):
    """Forma escalonada por filas; devuelve filas independientes y columnas pivote."""
    M = M.copy()
    r, c = M.shape
    fila = 0
    piv = []
    for j in range(c):
        if fila >= r:
            break
        nz = np.nonzero(M[fila:, j])[0]
        if len(nz) == 0:
            continue
        k = fila + nz[0]
        if k != fila:
            M[[fila, k]] = M[[k, fila]]
        inv = F.inv(int(M[fila, j]))
        M[fila] = F.mul(np.int64(inv), M[fila])
        resto = fila + 1 + np.nonzero(M[fila + 1:, j])[0]
        if len(resto):
            f = M[resto, j]
            if F.tabla:
                M[resto] = F.SUB[M[resto], F.MUL[f[:, None], M[fila][None, :]]]
            else:
                M[resto] = (M[resto] - f[:, None] * M[fila][None, :]) % F.p
        piv.append(j)
        fila += 1
    return M[:fila], piv


def bases_por_grado(F, MN, gens, D):
    """gens: lista (grado, vector). Devuelve B[t] (filas base de I_t) para t<=D."""
    B = []
    prev = None
    for t in range(D + 1):
        filas = []
        if prev is not None and len(prev):
            for v in range(3):
                Z = np.zeros((len(prev), len(MN.lista[t])), dtype=np.int64)
                Z[:, MN.sh[t - 1][v]] = prev
                filas.append(Z)
        for (g, vec) in gens:
            if g == t:
                filas.append(vec[None, :])
        if filas:
            M = np.vstack(filas)
            E, _ = escalonar(F, M)
        else:
            E = np.zeros((0, len(MN.lista[t])), dtype=np.int64)
        B.append(E)
        prev = E
    return B


def clave(orden, perm):
    """Funcion que da la clave descendente de un exponente (mayor primero)."""
    if isinstance(orden, tuple):  # orden por peso, desempate lex
        w = orden[1]
        return lambda e: (w[0] * e[0] + w[1] * e[1] + w[2] * e[2], e[0], e[1], e[2])
    if orden == "lex":
        return lambda e: (e[perm[0]], e[perm[1]], e[perm[2]])
    # degrevlex en grado fijo: menor exponente de la ultima variable es mayor
    return lambda e: (-e[perm[2]], -e[perm[1]], e[perm[0]])


def estandar(F, MN, B, orden, perm, d):
    """Monomios estandar de grado <= d (conjunto de exponentes)."""
    key = clave(orden, perm)
    S = set()
    for t in range(d + 1):
        L = MN.lista[t]
        ordc = sorted(range(len(L)), key=lambda i: key(L[i]), reverse=True)
        if len(B[t]) == 0:
            S.update(L)
            continue
        _, piv = escalonar(F, B[t][:, ordc])
        lid = {ordc[j] for j in piv}
        S.update(L[i] for i in range(len(L)) if i not in lid)
    return S


def es_puro(S, d):
    for e in S:
        if sum(e) < d:
            if not any(tuple(e[i] + (i == v) for i in range(3)) in S for v in range(3)):
                return False
    return True


def defecto(S, d):
    """Cantidad de monomios estandar maximales de grado < d."""
    c = 0
    for e in S:
        if sum(e) < d:
            if not any(tuple(e[i] + (i == v) for i in range(3)) in S for v in range(3)):
                c += 1
    return c


def hilbert_de(S, d):
    h = [0] * (d + 1)
    for e in S:
        h[sum(e)] += 1
    return h


# ---------------------------------------------------------- generadores
def gens_K(F, MN, g, vecs):
    out = []
    for L in g.lines:
        formas = []
        for p in range(g.m):
            if p not in L:
                formas += [vecs[p]] * g.a[p]
        out.append(potencia_producto(F, MN, formas))
    return out


def gens_J(F, MN, g, vecs):
    out = []
    for L in g.lines:
        p, q = sorted(L)[:2]
        lL = cruz(F, vecs[p], vecs[q])
        e = g.n - g.w(sum(1 << i for i in L))
        out.append(potencia_producto(F, MN, [lL] * e))
    return out


def transformar(F, vecs, marco):
    """marco = tres vectores independientes b0,b1,b2. Nuevas coordenadas: v -> V^{-1} v."""
    b = marco
    # inversa por adjunta
    dt = det3(F, b[0], b[1], b[2])
    assert dt != 0
    c0, c1, c2 = cruz(F, b[1], b[2]), cruz(F, b[2], b[0]), cruz(F, b[0], b[1])
    idt = F.inv(dt)
    out = []
    for v in vecs:
        w = []
        for c in (c0, c1, c2):
            s = 0
            for i in range(3):
                s = int(F.add(s, F.mul(c[i], v[i])))
            w.append(int(F.mul(s, idt)))
        out.append(tuple(w))
    return out


PESOS = [("w", (7, 3, 0)), ("w", (5, 0, 2)), ("w", (0, 4, 9)), ("w", (11, 6, 1)), ("w", (2, 9, 4)),
         ("w", (3, 0, 8)), ("w", (1, 1, 0)), ("w", (0, 1, 1)), ("w", (1, 0, 1)), ("w", (13, 2, 7))]
ORDENES = ("lex", "degrevlex") + tuple(PESOS)


def todos_los_ordenes(D):
    """Un vector de pesos por cada clase de orden monomial restringido a grados <= D.

    En grado fijo, un orden monomial coincide sobre un conjunto finito con un orden por
    pesos genericos w (modulo (1,1,1)). Las clases son los sectores del arreglo central de
    rectas u.w = 0, con u = e - e' (|e| = |e'| <= D), en el plano w.(1,1,1) = 0.
    """
    import math
    e1 = (1 / math.sqrt(2), -1 / math.sqrt(2), 0.0)
    e2 = (1 / math.sqrt(6), 1 / math.sqrt(6), -2 / math.sqrt(6))
    angs = set()
    for a in range(-D, D + 1):
        for b in range(-D, D + 1):
            c = -a - b
            if (a, b) == (0, 0) or abs(c) > D:
                continue
            A = a * e1[0] + b * e1[1] + c * e1[2]
            B = a * e2[0] + b * e2[1] + c * e2[2]
            th = math.atan2(-A, B)  # A cos + B sin = 0
            for k in (0, 1):
                angs.add(round((th + k * math.pi) % (2 * math.pi), 12))
    angs = sorted(angs)
    out = []
    for i, t in enumerate(angs):
        t2 = angs[(i + 1) % len(angs)] + (2 * math.pi if i + 1 == len(angs) else 0)
        m = (t + t2) / 2
        w = tuple(math.cos(m) * e1[j] + math.sin(m) * e2[j] for j in range(3))
        out.append(("w", w))
    return out


def medir(F, g, vecs, marco, tipo="K", ordenes=ORDENES, MN=None):
    """Para un marco, devuelve {(orden, perm): (puro, S)} y el control de Hilbert."""
    d = g.n - 3
    if MN is None:
        MN = Monos(d + 1)
    w = transformar(F, vecs, marco)
    gens = gens_K(F, MN, g, w) if tipo == "K" else gens_J(F, MN, g, w)
    B = bases_por_grado(F, MN, gens, d + 1)
    hil = [len(MN.lista[t]) - len(B[t]) for t in range(d + 2)]
    res = {}
    for o in ordenes:
        perms = [(0, 1, 2)] if isinstance(o, tuple) else itertools.permutations(range(3))
        for perm in perms:
            S = estandar(F, MN, B, o, perm, d)
            res[(o, perm)] = (es_puro(S, d), S)
    return res, hil
