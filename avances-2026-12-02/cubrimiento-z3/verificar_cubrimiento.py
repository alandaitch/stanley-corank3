#!/usr/bin/env python3
"""Verificador independiente de los certificados de cubrimiento (cert_*.json).

Sale de las definiciones del enunciado. No importa los programas de busqueda.
Las funciones de Hilbert (formula cerrada y borrado-contraccion) y el simplex
exacto con fracciones vienen de control_resultado4.py (otro verificador).
Bloques:
  V0  autocontrol del simplex exacto contra z3
  V1  cono y camara implican validez (z3) y condicion combinatoria
  V2  cubrimiento de cada camara (z3 y metodo exacto propio)
  V3  grupo de la configuracion y orbitas de camaras
  V4  ideales 3D explicitos con pesos enteros
  V5  anfitriones de peso 0
"""
import ast
import itertools
import json
import math
import os
import random
import sys
import time
from collections import Counter
from fractions import Fraction

import z3

SEMILLA = 20261202
AQUI = os.path.dirname(os.path.abspath(__file__))
CERTS = ["gp4_0", "gp4_1", "gp4_2", "gp4_3", "k1_0", "c4_0"]
T0 = time.time()
LINEAS_LOG = []


def log(msg):
    print(msg)
    sys.stdout.flush()


class Bloque:
    def __init__(self, nombre):
        self.nombre = nombre
        self.fallas = 0
        self.avisos = 0
        self.ejemplos = []

    def falla(self, msg):
        self.fallas += 1
        if len(self.ejemplos) < 6:
            self.ejemplos.append(msg)

    def volcar(self):
        for e in self.ejemplos:
            log("    FALLA %s: %s" % (self.nombre, e))


# ---------------------------------------------------------------------------
# Configuracion, geometria y construcciones
# ---------------------------------------------------------------------------

class Cfg:
    """Configuracion de un certificado: rectas de R, fusiones, anfitriones."""

    def __init__(self, cert):
        self.nombre = cert["nombre"]
        self.k = cert["k"]
        self.rectas = [tuple(sorted(r)) for r in cert["rectas"]]
        self.patron = [list(g) for g in cert["patron"]]
        k = self.k
        self.pares = {}
        for i, r in enumerate(self.rectas):
            for p, q in itertools.combinations(r, 2):
                if (p, q) in self.pares:
                    raise ValueError("par en dos rectas")
                self.pares[(p, q)] = i
        for p, q in itertools.combinations(range(k), 2):
            if (p, q) not in self.pares:
                raise ValueError("par sin recta")
        host = [None] * len(self.rectas)
        x = 0
        for g in self.patron:
            for i in g:
                if host[i] is not None:
                    raise ValueError("recta en dos grupos")
                host[i] = x
            x += 1
        for i in range(len(self.rectas)):
            if host[i] is None:
                host[i] = x
                x += 1
        self.host = host
        self.nh = x
        self.nw = k + x
        for h in range(self.nh):
            ls = [i for i in range(len(self.rectas)) if host[i] == h]
            for i, j in itertools.combinations(ls, 2):
                if set(self.rectas[i]) & set(self.rectas[j]):
                    raise ValueError("rectas fusionadas con un punto comun")
        self.hp = [[None] * k for _ in range(k)]
        for (p, q), i in self.pares.items():
            self.hp[p][q] = self.hp[q][p] = host[i]

    def recta_de(self, p, q):
        return self.pares[(min(p, q), max(p, q))]


class Geom:
    """N = L u R. Puntos de R: enteros. Anfitriones presentes: cadenas 'h<x>'."""

    def __init__(self, L, R, lineas):
        self.L = list(L)
        self.R = list(R)
        self.Lset = frozenset(self.L)
        self.lineas = [frozenset(x) for x in lineas]
        self.pares = {}
        for ln in self.lineas:
            for p, q in itertools.combinations(sorted(ln, key=str), 2):
                kk = frozenset((p, q))
                if kk in self.pares:
                    raise ValueError("dos rectas comparten un par")
                self.pares[kk] = ln
        self.puntos = self.L + self.R

    def recta(self, p, q):
        kk = frozenset((p, q))
        return self.pares.get(kk, kk)

    def todas_las_rectas(self):
        res = list(self.lineas)
        for p, q in itertools.combinations(self.puntos, 2):
            kk = frozenset((p, q))
            if kk not in self.pares:
                res.append(kk)
        return res

    def valida(self):
        if len(self.L) >= 3 and self.Lset not in self.lineas:
            return False
        for ln in self.lineas:
            if ln != self.Lset and len(ln & self.Lset) > 1:
                return False
        for a, b in itertools.combinations(self.lineas, 2):
            if len(a & b) > 1:
                return False
        return len(self.L) >= 2 and len(self.R) >= 1


def hname(x):
    return "h%d" % x


def armar_geom(cfg, w):
    """Geometria N con los anfitriones de peso > 0 (los de peso 0 se omiten).
    Devuelve (geom, a) con a: punto -> peso."""
    k = cfg.k
    pres = [x for x in range(cfg.nh) if w[k + x] > 0]
    L = [hname(x) for x in pres]
    lineas = []
    for i, r in enumerate(cfg.rectas):
        pts = set(r)
        if cfg.host[i] in pres:
            pts.add(hname(cfg.host[i]))
        if len(pts) >= 3:
            lineas.append(pts)
    if len(L) >= 3:
        lineas.append(set(L))
    g = Geom(L, list(range(k)), lineas)
    a = {}
    for p in range(k):
        a[p] = w[p]
    for x in pres:
        a[hname(x)] = w[k + x]
    return g, a


def cortes(pesos):
    res = []
    acc = 0
    for x in pesos[:-1]:
        acc += x
        res.append(acc)
    return res


def parsear(cfg, desc):
    t = ast.literal_eval(desc)
    c = {"tipo": t[0], "desc": desc}
    if t[0] == "A":
        c["sigma"] = list(t[1])
        c["ordenes"] = [list(t[2])] * len(t[1])
    elif t[0] == "A2":
        c["sigma"] = list(t[1])
        c["ordenes"] = [list(o) for o in t[2]]
    elif t[0] == "C":
        c["p"] = tuple(t[1])
        c["sigma"] = list(t[2])
        c["ordenes"] = [list(t[3])] * len(t[2])
        c["ch2"] = list(t[4])
        c["ch1"] = list(t[5])
    else:
        raise ValueError("tipo desconocido %r" % (t[0],))
    return c


def rayos(cfg, c, pidx):
    """Rayos de p (pidx 0 -> p1, 1 -> p2): lista de listas de indices de peso, y lista de anfitriones."""
    p1, p2 = c["p"]
    p = (p1, p2)[pidx]
    k0 = cfg.hp[p1][p2]
    rr = [q for q in range(cfg.k) if q not in (p1, p2)]
    on_k0 = {q for q in rr if cfg.hp[p1][q] == k0}
    res, hs = [], []
    for x in range(cfg.nh):
        if x == k0:
            continue
        idx = [cfg.k + x] + [q for q in rr if q not in on_k0 and cfg.hp[p][q] == x]
        res.append(idx)
        hs.append(x)
    return res, hs


def k0pts(cfg, c):
    p1, p2 = c["p"]
    k0 = cfg.hp[p1][p2]
    return [q for q in range(cfg.k) if q not in (p1, p2) and cfg.hp[p1][q] == k0]


def etapas_idx(cfg, c):
    """Por etapa, lista de clases; cada clase = lista de indices de peso (anfitrion + fichas)."""
    sigma = c["sigma"]
    res = []
    for s, r in enumerate(sigma):
        post = sigma[s + 1:]
        orden = c["ordenes"][s]
        res.append([[cfg.k + x] + [q for q in post if cfg.hp[r][q] == x] for x in orden])
    return res


def estructura_ok(cfg, c):
    """Condiciones combinatorias (incluye (ii) de C). Devuelve lista de errores."""
    err = []
    k, nh = cfg.k, cfg.nh
    sigma = c["sigma"]
    if c["tipo"] in ("A", "A2"):
        if sorted(sigma) != list(range(k)):
            err.append("sigma no es permutacion de R")
    else:
        p1, p2 = c["p"]
        if p1 == p2 or not (0 <= p1 < k and 0 <= p2 < k):
            err.append("p1,p2 invalidos")
        elif sorted(sigma) != [q for q in range(k) if q not in (p1, p2)]:
            err.append("sigma no es permutacion de R''")
    if len(c["ordenes"]) != len(sigma):
        err.append("cantidad de ordenes != largo de sigma")
    for o in c["ordenes"]:
        if sorted(o) != list(range(nh)):
            err.append("orden de anfitriones no es permutacion")
            break
    if c["tipo"] == "C" and not err:
        nr = nh - 1
        for nombre in ("ch2", "ch1"):
            ch = c[nombre]
            if len(ch) != len(sigma):
                err.append("%s de largo distinto de sigma" % nombre)
                continue
            for m in ch:
                if m < 0 or m >= (1 << nr):
                    err.append("%s con bit fuera de rango" % nombre)
            for s in range(len(ch) - 1):
                if ch[s] & ~ch[s + 1]:
                    err.append("%s no anidada en s=%d" % (nombre, s))
    return err


def suma_mask(clases_w, mask):
    return sum(clases_w[i] for i in range(len(clases_w)) if (mask >> i) & 1)


# --- validez numerica (independiente de la version z3) ---------------------

def validez_num(cfg, c, w):
    """True si la construccion es valida en el peso w (entero o Fraction)."""
    sigma = c["sigma"]
    et = [[sum(w[i] for i in cl) for cl in st] for st in etapas_idx(cfg, c)]
    for s in range(len(sigma) - 1):
        delta = w[sigma[s + 1]]
        if sum(et[s]) != sum(et[s + 1]) + delta:
            return False
        cp = cortes(et[s])
        for lp in cortes(et[s + 1]):
            if not any(lp <= l <= lp + delta for l in cp):
                return False
    if c["tipo"] == "C":
        if estructura_ok(cfg, c):
            return False
        r2, _ = rayos(cfg, c, 1)
        r1, _ = rayos(cfg, c, 0)
        w2 = [sum(w[i] for i in cl) for cl in r2]
        w1 = [sum(w[i] for i in cl) for cl in r1]
        acc = 0
        for s, q in enumerate(sigma):
            acc += w[q]
            f = et[s][0]
            u = et[s][-1]
            if not (acc <= suma_mask(w2, c["ch2"][s]) <= acc + f):
                return False
            if not (acc <= suma_mask(w1, c["ch1"][s]) <= acc + u):
                return False
    return True


def validez_z3(cfg, c, W):
    """Validez como formula z3 sobre las variables reales W."""
    sigma = c["sigma"]
    et = [[z3.Sum([W[i] for i in cl]) for cl in st] for st in etapas_idx(cfg, c)]
    conj = []
    for s in range(len(sigma) - 1):
        delta = W[sigma[s + 1]]
        conj.append(z3.Sum(et[s]) == z3.Sum(et[s + 1]) + delta)
        cp = cortes(et[s]) if len(et[s]) > 1 else []
        for lp in (cortes(et[s + 1]) if len(et[s + 1]) > 1 else []):
            conj.append(z3.Or([z3.And(lp <= l, l <= lp + delta) for l in cp]))
    if c["tipo"] == "C":
        r2, _ = rayos(cfg, c, 1)
        r1, _ = rayos(cfg, c, 0)
        w2 = [z3.Sum([W[i] for i in cl]) for cl in r2]
        w1 = [z3.Sum([W[i] for i in cl]) for cl in r1]
        acc = 0
        for s, q in enumerate(sigma):
            acc = acc + W[q]
            f = et[s][0]
            u = et[s][-1]
            S2 = z3.Sum([w2[i] for i in range(len(w2)) if (c["ch2"][s] >> i) & 1] + [z3.RealVal(0)])
            S1 = z3.Sum([w1[i] for i in range(len(w1)) if (c["ch1"][s] >> i) & 1] + [z3.RealVal(0)])
            conj += [acc <= S2, S2 <= acc + f, acc <= S1, S1 <= acc + u]
    return z3.And(conj) if conj else z3.BoolVal(True)


# ---------------------------------------------------------------------------
# Ideales 3D
# ---------------------------------------------------------------------------

def gamma_pila(etapas, a_sigma, masa):
    """Union sobre etapas s y cortes l: x<l, C_{s-1}<=y<C_s, z<M_s-l."""
    gam = set()
    C = 0
    for s, cl in enumerate(etapas):
        Cs = C + a_sigma[s]
        Ms = masa - Cs
        if sum(cl) != Ms:
            raise ValueError("masa de la etapa %d distinta de M_s" % s)
        for l in cortes(cl):
            for x in range(l):
                for y in range(C, Cs):
                    for z in range(Ms - l):
                        gam.add((x, y, z))
        C = Cs
    return gam


def orden_rayos(nr, ch):
    vistos = set()
    orden = []
    for m in ch:
        for i in range(nr):
            if (m >> i) & 1 and i not in vistos:
                vistos.add(i)
                orden.append(i)
    for i in range(nr):
        if i not in vistos:
            orden.append(i)
    return orden


def gamma_construccion(cfg, c, w):
    n = sum(w)
    sigma = c["sigma"]
    et = [[sum(w[i] for i in cl) for cl in st] for st in etapas_idx(cfg, c)]
    if c["tipo"] in ("A", "A2"):
        return gamma_pila(et, [w[q] for q in sigma], n)
    p1, p2 = c["p"]
    a1, a2 = w[p1], w[p2]
    m2 = n - a1 - a2
    m1 = m2 + a2
    g2 = gamma_pila(et, [w[q] for q in sigma], m2)
    r2, _ = rayos(cfg, c, 1)
    r1, _ = rayos(cfg, c, 0)
    w2 = [sum(w[i] for i in cl) for cl in r2]
    w1 = [sum(w[i] for i in cl) for cl in r1]
    Ms = []
    acc = 0
    for i in orden_rayos(len(w2), c["ch2"]):
        acc += w2[i]
        Ms.append(acc)
    Ls = []
    acc = 0
    for i in orden_rayos(len(w1), c["ch1"]):
        acc += w1[i]
        Ls.append(acc)
    gam = set()
    for Lr in Ls:
        for z in range(a1):
            for y in range(Lr):
                for x in range(m1 - Lr):
                    gam.add((x, y, z))
    for Mt in Ms:
        for x in range(a2):
            for y in range(Mt):
                for z in range(m2 - Mt):
                    gam.add((x, y, z + a1))
    for (x, y, z) in g2:
        gam.add((x + a2, y, z + a1))
    return gam


# --- funciones de Hilbert (de control_resultado4.py) ------------------------

def T_polinomio(j):
    return (j + 1) * (j + 2) // 2 if j >= 0 else 0


def h_cerrada(geom, a):
    n = sum(a[p] for p in geom.puntos)
    rectas = geom.todas_las_rectas()
    grado = Counter()
    for ln in rectas:
        for p in ln:
            grado[p] += 1
    res = []
    for t in range(0, n - 2):
        v = T_polinomio(t)
        for ln in rectas:
            v -= T_polinomio(t - n + sum(a[p] for p in ln))
        for p in geom.puntos:
            v += (grado[p] - 1) * T_polinomio(t - n + a[p])
        res.append(v)
    return res


def poly_suma(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def poly_mul_geom(p, a):
    res = [0] * (len(p) + a - 1) if p else []
    for i, c in enumerate(p):
        if c:
            for j in range(a):
                res[i + j] += c
    return res


def escalera_hilbert(pesos):
    W = sum(pesos)
    cs = cortes(pesos)
    cuenta = Counter()
    for y in range(W):
        xmax = 0
        for c in cs:
            if y < c:
                xmax = max(xmax, W - c)
        for x in range(xmax):
            cuenta[x + y] += 1
    if not cuenta:
        return []
    return [cuenta.get(t, 0) for t in range(max(cuenta) + 1)]


def h_borrado(geom, a, rng):
    def colineal(S):
        if len(S) <= 2:
            return True
        Ss = set(S)
        return any(Ss <= ln for ln in geom.lineas)

    def H(S):
        if colineal(S):
            return []
        p = S[rng.randrange(len(S))]
        grupos = {}
        for q in S:
            if q != p:
                grupos.setdefault(geom.recta(p, q), []).append(q)
        pesos = [sum(a[q] for q in mem) for mem in grupos.values()]
        rng.shuffle(pesos)
        parte1 = poly_mul_geom(escalera_hilbert(pesos), a[p])
        resto = [q for q in S if q != p]
        parte2 = [0] * a[p] + H(resto)
        return poly_suma(parte1, parte2)

    res = H(list(geom.puntos))
    while res and res[-1] == 0:
        res.pop()
    return res


def chequear_ideal(gam, n, geom, a, rng):
    """Devuelve lista de errores: ideal de orden, puro de grado n-3, Hilbert."""
    err = []
    if not gam:
        return ["Gamma vacio"]
    hil = Counter()
    for (x, y, z) in gam:
        if (x > 0 and (x - 1, y, z) not in gam) or (y > 0 and (x, y - 1, z) not in gam) \
                or (z > 0 and (x, y, z - 1) not in gam):
            return ["no es ideal de orden en (%d,%d,%d)" % (x, y, z)]
        hil[x + y + z] += 1
        if (x + 1, y, z) not in gam and (x, y + 1, z) not in gam and (x, y, z + 1) not in gam:
            if x + y + z != n - 3:
                return ["maximal (%d,%d,%d) de grado %d, se esperaba %d" % (x, y, z, x + y + z, n - 3)]
    if max(hil) > n - 3:
        return ["hay elementos de grado mayor que n-3"]
    h_gam = [hil.get(t, 0) for t in range(n - 2)]
    h1 = h_cerrada(geom, a)
    h2 = h_borrado(geom, a, rng)
    if len(h2) > n - 2:
        return ["h por borrado-contraccion de grado mayor que n-3"]
    h2p = h2 + [0] * (n - 2 - len(h2))
    if h1 != h2p:
        err.append("formula cerrada %s distinta de borrado-contraccion %s" % (h1, h2p))
    if h_gam != h1:
        err.append("Hilbert(Gamma) %s distinta de la formula cerrada %s" % (h_gam, h1))
    return err


def verificar_construccion(cfg, c, w, rng):
    """Construye Gamma con el peso w (anfitriones de peso 0 permitidos) y lo verifica."""
    geom, a = armar_geom(cfg, w)
    if not geom.valida():
        return ["geometria invalida"]
    try:
        gam = gamma_construccion(cfg, c, w)
    except ValueError as e:
        return [str(e)]
    return chequear_ideal(gam, sum(w), geom, a, rng)


# ---------------------------------------------------------------------------
# Simplex exacto con fracciones (de control_resultado4.py, devolviendo el punto)
# ---------------------------------------------------------------------------

def lp_punto(restr, nv):
    """Punto con variables >= 0 que cumple restr = (coef, '<=' o '>=', rhs); None si no hay."""
    A, sen, rhs = [], [], []
    for c, s, r in restr:
        if r < 0:
            c = [-x for x in c]
            r = -r
            s = '>=' if s == '<=' else '<='
        A.append([Fraction(x) for x in c])
        sen.append(s)
        rhs.append(Fraction(r))
    m = len(A)
    na = sum(1 for s in sen if s == '>=')
    if na == 0:
        return [Fraction(0)] * nv
    ncols = nv + m + na
    T = []
    base = []
    ai = 0
    for i in range(m):
        fila = A[i] + [Fraction(0)] * (m + na) + [rhs[i]]
        if sen[i] == '<=':
            fila[nv + i] = Fraction(1)
            base.append(nv + i)
        else:
            fila[nv + i] = Fraction(-1)
            fila[nv + m + ai] = Fraction(1)
            base.append(nv + m + ai)
            ai += 1
        T.append(fila)
    red = [Fraction(0)] * nv + [Fraction(0)] * m + [Fraction(1)] * na
    val = Fraction(0)
    for i in range(m):
        if base[i] >= nv + m:
            for j in range(ncols):
                red[j] -= T[i][j]
            val += T[i][ncols]
    while val != 0:
        ent = -1
        for j in range(ncols):
            if red[j] < 0:
                ent = j
                break
        if ent < 0:
            break
        sal = -1
        mejor = None
        for i in range(m):
            if T[i][ent] > 0:
                q = T[i][ncols] / T[i][ent]
                if mejor is None or q < mejor or (q == mejor and base[i] < base[sal]):
                    mejor = q
                    sal = i
        if sal < 0:
            break
        p = T[sal][ent]
        T[sal] = [x / p for x in T[sal]]
        nz = [(j, v) for j, v in enumerate(T[sal]) if v != 0]
        for i in range(m):
            if i != sal:
                f = T[i][ent]
                if f != 0:
                    fila = T[i]
                    for j, v in nz:
                        fila[j] -= f * v
        f = red[ent]
        for j, v in nz:
            if j < ncols:
                red[j] -= f * v
        val += f * T[sal][ncols]
        base[sal] = ent
    if val != 0:
        return None
    x = [Fraction(0)] * nv
    for i in range(m):
        if base[i] < nv:
            x[base[i]] = T[i][ncols]
    for c, s, r in restr:
        v = sum(Fraction(ci) * xi for ci, xi in zip(c, x))
        if (s == '<=' and v > r) or (s == '>=' and v < r):
            raise AssertionError("el simplex devolvio un punto no factible")
    return x


# ---------------------------------------------------------------------------
# V0: autocontrol del simplex contra z3
# ---------------------------------------------------------------------------

def bloque_v0(rng):
    b = Bloque("V0")
    casos = 0
    for _ in range(300):
        nv = rng.randint(2, 5)
        m = rng.randint(2, 7)
        restr = []
        for _ in range(m):
            c = [rng.randint(-3, 3) for _ in range(nv)]
            restr.append((c, rng.choice(['<=', '>=']), rng.randint(-4, 4)))
        X = [z3.Real("x%d" % i) for i in range(nv)]
        s = z3.Solver()
        s.add([x >= 0 for x in X])
        for c, sg, r in restr:
            e = z3.Sum([ci * xi for ci, xi in zip(c, X)])
            s.add(e <= r if sg == '<=' else e >= r)
        zr = s.check()
        mio = lp_punto(restr, nv)
        casos += 1
        if (zr == z3.sat) != (mio is not None):
            b.falla("simplex y z3 discrepan en %r (z3=%s, simplex=%s)" % (restr, zr, mio))
    return b, "%d sistemas al azar, simplex = z3" % casos


# ---------------------------------------------------------------------------
# Camaras y formas
# ---------------------------------------------------------------------------

def cadena_camara(o, W):
    return [W[o[i]] >= W[o[i + 1]] for i in range(len(o) - 1)]


def en_camara_num(o, w):
    return all(w[o[i]] >= w[o[i + 1]] for i in range(len(o) - 1))


def en_cono_num(cono, w):
    return all(sum(vi * wi for vi, wi in zip(v, w)) >= 0 for v in cono)


# ---------------------------------------------------------------------------
# V1
# ---------------------------------------------------------------------------

def bloque_v1(cfg, cert):
    b = Bloque("V1")
    k, nw = cfg.k, cfg.nw
    W = [z3.Real("w%d" % i) for i in range(nw)]
    pos = [x > 0 for x in W]
    total = 0
    solo_cono_mal = 0
    tipos = Counter()
    parseadas = []
    for cam in cert["camaras"]:
        o = cam["orden"]
        for desc, cono in cam["cons"]:
            total += 1
            c = parsear(cfg, desc)
            parseadas.append(c)
            tipos[c["tipo"]] += 1
            err = estructura_ok(cfg, c)
            if err:
                b.falla("%s %s: %s" % (cfg.nombre, desc, err))
                continue
            if any(len(v) != nw for v in cono):
                b.falla("%s %s: vector de cono con largo distinto de k+nh" % (cfg.nombre, desc))
                continue
            cono_f = [z3.Sum([int(vi) * W[i] for i, vi in enumerate(v)]) >= 0 for v in cono]
            neg = z3.Not(validez_z3(cfg, c, W))
            s = z3.Solver()
            s.add(pos + cono_f + [neg])
            r = s.check()
            if r == z3.unsat:
                continue
            solo_cono_mal += 1
            s2 = z3.Solver()
            s2.add(pos + cono_f + cadena_camara(o, W) + [neg])
            r2 = s2.check()
            if r2 == z3.unsat:
                b.avisos += 1
                continue
            if r2 == z3.sat:
                mod = s2.model()
                pt = [str(mod.eval(x, model_completion=True)) for x in W]
                b.falla("%s camara %s %s: cono con camara NO implica validez; contraejemplo w=%s" % (cfg.nombre, o, desc, pt))
            else:
                b.falla("%s camara %s %s: z3 devolvio %s" % (cfg.nombre, o, desc, r2))
    # cruce de las dos implementaciones de la validez (z3 y numerica) en pesos enteros al azar
    rng2 = random.Random(SEMILLA + 7)
    verdad = 0
    for _ in range(150):
        if not parseadas:
            break
        c = rng2.choice(parseadas)
        w = [rng2.randint(1, 6) for _ in range(nw)]
        val = z3.simplify(z3.substitute(validez_z3(cfg, c, W), *[(W[i], z3.RealVal(w[i])) for i in range(nw)]))
        if not (z3.is_true(val) or z3.is_false(val)):
            b.falla("%s: validez z3 no se reduce a constante en w=%s" % (cfg.nombre, w))
        elif z3.is_true(val) != validez_num(cfg, c, w):
            b.falla("%s %s w=%s: validez z3 (%s) y numerica discrepan" % (cfg.nombre, c["desc"], w, val))
        verdad += bool(z3.is_true(val))
    det = "%d construcciones %s; el cono solo (sin camara) implica la validez en %d de %d; con la camara, en %d de %d" % (
        total, dict(tipos), total - solo_cono_mal, total, total - solo_cono_mal + b.avisos, total)
    det += "; cruce z3/numerica en 150 pesos al azar (%d validos)" % verdad
    return b, det


# ---------------------------------------------------------------------------
# V2: cubrimiento
# ---------------------------------------------------------------------------

def bloque_v2_z3(cfg, cert):
    b = Bloque("V2z3")
    nw = cfg.nw
    W = [z3.Real("w%d" % i) for i in range(nw)]
    pos = [x > 0 for x in W]
    det = []
    for cam in cert["camaras"]:
        t = time.time()
        o = cam["orden"]
        s = z3.Solver()
        s.add(pos + cadena_camara(o, W))
        for desc, cono in cam["cons"]:
            viol = [z3.Sum([int(vi) * W[i] for i, vi in enumerate(v)]) < 0 for v in cono]
            s.add(z3.Or(viol))
        r = s.check()
        det.append("%s:%s(%d conos, %.1fs)" % ("".join(map(str, o)), r, len(cam["cons"]), time.time() - t))
        if r != z3.unsat:
            if r == z3.sat:
                mod = s.model()
                pt = [str(mod.eval(x, model_completion=True)) for x in W]
                b.falla("%s camara %s: peso positivo fuera de todos los conos: w=%s" % (cfg.nombre, o, pt))
            else:
                b.falla("%s camara %s: z3 devolvio %s" % (cfg.nombre, o, r))
    return b, "z3 " + "; ".join(det)


def formas_en_coordenadas(cfg, o, v):
    """Forma v en las coordenadas u: d_j = w[o_j]-w[o_{j+1}] (j<k-1), u_{k-1}=w[o_{k-1}], anfitriones.
    En la camara estricta la region es el ortante u >= 0 (ultimo y anfitriones > 0)."""
    k = cfg.k
    f = []
    acc = 0
    for j in range(k):
        acc += v[o[j]]
        f.append(acc)
    return f + [v[k + x] for x in range(cfg.nh)]


def prim(f):
    g = 0
    for x in f:
        g = math.gcd(g, abs(x))
    return tuple(x // g for x in f) if g else tuple(f)


def cubrir_exacto(cfg, cam, tmax):
    """Decide si la camara estricta cae en la union de los conos. Devuelve (estado, nodos, detalle)."""
    k, nh = cfg.k, cfg.nh
    nv = k + nh
    o = cam["orden"]
    conos = []
    for desc, cono in cam["cons"]:
        fs = set()
        for v in cono:
            f = formas_en_coordenadas(cfg, o, v)
            if all(x >= 0 for x in f):
                continue          # nunca se viola en la camara
            fs.add(prim(f))
        if not fs:
            return "un cono contiene toda la camara", 0, None
        conos.append(sorted(fs))
    # desplazamiento: u_j = y_j (j<k-1), u_{k-1} = 1+y, u_host = 1+y
    unos = set([k - 1] + list(range(k, nv)))

    def restr(f, sentido):
        s = sum(f[j] for j in unos)
        if sentido == 'ge0':
            return (list(f), '>=', -s)
        return (list(f), '<=', -1 - s)

    nodos = [0]
    t0 = time.time()

    def u_de(y):
        return [y[j] + (1 if j in unos else 0) for j in range(nv)]

    prog = [0, 0]

    def rec(region, prof=0):
        if time.time() - t0 > tmax:
            raise TimeoutError()
        nodos[0] += 1
        y = lp_punto(region, nv)
        if y is None:
            return True, None
        u = u_de(y)
        mejor = None
        for cn in conos:
            if all(sum(fi * ui for fi, ui in zip(f, u)) >= 0 for f in cn):
                if mejor is None or len(cn) < len(mejor):
                    mejor = cn
        if mejor is None:
            return False, u
        prev = []
        if prof == 0:
            prog[1] = len(mejor)
        for f in mejor:
            ok, cx = rec(region + prev + [restr(f, 'lt0')], prof + 1)
            if not ok:
                return False, cx
            prev.append(restr(f, 'ge0'))
            if prof == 0:
                prog[0] += 1
        return True, None

    try:
        ok, cx = rec([])
    except TimeoutError:
        return "TIEMPO(ramas de la raiz cerradas %d de %d)" % (prog[0], prog[1]), nodos[0], None
    if ok:
        return "cubierta", nodos[0], None
    # u -> w
    w = [None] * nv
    acc = 0
    for j in range(k - 1, -1, -1):
        acc += cx[j]
        w[o[j]] = acc
    for x in range(nh):
        w[k + x] = cx[k + x]
    return "FUERA", nodos[0], w


def bloque_v2_exacto(cfg, cert, tmax, etiqueta_tiempo):
    b = Bloque("V2ex")
    det = []
    sin_resolver = 0
    for cam in cert["camaras"]:
        t = time.time()
        est, nodos, cx = cubrir_exacto(cfg, cam, tmax)
        det.append("%s:%s(%d LP, %.1fs)" % ("".join(map(str, cam["orden"])), est, nodos, time.time() - t))
        if est == "FUERA":
            b.falla("%s camara %s: peso fuera de todos los conos (metodo exacto): w=%s" % (
                cfg.nombre, cam["orden"], [str(x) for x in cx]))
        elif est.startswith("TIEMPO"):
            sin_resolver += 1
    return b, "exacto " + "; ".join(det), sin_resolver


# ---------------------------------------------------------------------------
# V3: grupo y orbitas
# ---------------------------------------------------------------------------

def grupo(cfg):
    k = cfg.k
    rectas = {frozenset(r) for r in cfg.rectas}
    grupos = {frozenset(frozenset(cfg.rectas[i]) for i in g) for g in cfg.patron}
    res = []
    for g in itertools.permutations(range(k)):
        if {frozenset(g[p] for p in r) for r in rectas} != rectas:
            continue
        gi = {frozenset(frozenset(g[p] for p in r) for r in gr) for gr in grupos}
        if gi != grupos:
            continue
        res.append(g)
    return res


def mapa_anfitriones(cfg, g):
    """Permutacion de anfitriones inducida por g, o None si no esta bien definida."""
    hm = {}
    idx = {frozenset(r): i for i, r in enumerate(cfg.rectas)}
    for i, r in enumerate(cfg.rectas):
        j = idx[frozenset(g[p] for p in r)]
        x, y = cfg.host[i], cfg.host[j]
        if hm.setdefault(x, y) != y:
            return None
    if sorted(hm.values()) != list(range(cfg.nh)) or sorted(hm) != list(range(cfg.nh)):
        return None
    return [hm[x] for x in range(cfg.nh)]


def bloque_v3(cfg, cert):
    b = Bloque("V3")
    G = grupo(cfg)
    k = cfg.k
    for g in G:
        if mapa_anfitriones(cfg, g) is None:
            b.falla("%s: la permutacion %s no induce biyeccion de anfitriones" % (cfg.nombre, g))
    cub = set()
    for cam in cert["camaras"]:
        o = tuple(cam["orden"])
        if sorted(o) != list(range(k)):
            b.falla("%s: orden de camara %s no es permutacion" % (cfg.nombre, o))
            continue
        for g in G:
            cub.add(tuple(g[p] for p in o))
    todos = set(itertools.permutations(range(k)))
    falt = sorted(todos - cub)
    if falt:
        b.falla("%s: %d ordenes sin cubrir por las orbitas, por ejemplo %s" % (cfg.nombre, len(falt), falt[:3]))
    return b, "|G|=%d, camaras=%d, ordenes cubiertos %d de %d" % (len(G), len(cert["camaras"]), len(cub), len(todos)), G


# ---------------------------------------------------------------------------
# Transporte de construcciones por un elemento del grupo
# ---------------------------------------------------------------------------

def transportar(cfg, c, P, Hm):
    """Aplica la permutacion de puntos P y la de anfitriones Hm a la construccion c."""
    d = {"tipo": c["tipo"], "desc": c["desc"] + "~"}
    d["sigma"] = [P[q] for q in c["sigma"]]
    d["ordenes"] = [[Hm[x] for x in o] for o in c["ordenes"]]
    if c["tipo"] == "C":
        p1, p2 = c["p"]
        d["p"] = (P[p1], P[p2])
        for nombre, pidx in (("ch2", 1), ("ch1", 0)):
            _, hs = rayos(cfg, c, pidx)
            d2 = {"tipo": "C", "p": d["p"], "sigma": d["sigma"], "ordenes": d["ordenes"]}
            _, hs2 = rayos(cfg, d2, pidx)
            nuevo = []
            for m in c[nombre]:
                m2 = 0
                for i, x in enumerate(hs):
                    if (m >> i) & 1:
                        m2 |= 1 << hs2.index(Hm[x])
                nuevo.append(m2)
            d[nombre] = nuevo
    return d


# ---------------------------------------------------------------------------
# Muestreo de pesos
# ---------------------------------------------------------------------------

class Indice:
    """Todas las construcciones de un certificado, con camara."""

    def __init__(self, cfg, cert):
        self.cfg = cfg
        self.items = []
        for cam in cert["camaras"]:
            for desc, cono in cam["cons"]:
                self.items.append((cam["orden"], parsear(cfg, desc), cono))

    def contenedoras(self, w):
        res = []
        for o, c, cono in self.items:
            if en_camara_num(o, w) and en_cono_num(cono, w):
                res.append((o, c, cono))
        return res


def muestra_camara(cfg, cert, rng, tope=40):
    """Peso entero positivo dentro de una camara del certificado, con empates frecuentes."""
    k = cfg.k
    while True:
        cam = rng.choice(cert["camaras"])
        o = cam["orden"]
        vmax = rng.choice((3, 5, 8))
        vals = sorted((rng.randint(1, vmax) for _ in range(k)), reverse=True)
        w = [0] * (k + cfg.nh)
        for j in range(k):
            w[o[j]] = vals[j]
        hmax = rng.choice((2, 4, 6))
        for x in range(cfg.nh):
            w[k + x] = rng.randint(1, hmax)
        if sum(w) <= tope:
            return w


def punto_dirigido(cfg, cam, cono, rng, tope=40):
    """Peso entero en cono y camara con suma <= tope, con fijaciones al azar. None si no hay."""
    nw = cfg.nw
    W = [z3.Int("w%d" % i) for i in range(nw)]
    base = [x >= 1 for x in W] + cadena_camara(cam["orden"], W) + [z3.Sum(W) <= tope]
    base += [z3.Sum([int(vi) * W[i] for i, vi in enumerate(v)]) >= 0 for v in cono]
    for intento in range(6):
        extra = []
        if intento < 3 and rng.random() < 0.6:
            o = cam["orden"]
            j = rng.randrange(len(o) - 1)
            extra.append(W[o[j]] == W[o[j + 1]])
        npin = max(0, 5 - intento)
        for i in rng.sample(list(range(nw)), min(nw, rng.randint(0, npin))):
            extra.append(W[i] == rng.randint(1, 4))
        s = z3.Solver()
        s.add(base + extra)
        if s.check() == z3.sat:
            mod = s.model()
            return [mod.eval(x, model_completion=True).as_long() for x in W]
    return None


def empate_R(cfg, w):
    """Hay dos puntos de R con el mismo peso."""
    return len(set(w[:cfg.k])) < cfg.k


def empate_cualquiera(cfg, w):
    return empate_R(cfg, w) or len(set(w[cfg.k:])) < cfg.nh


# ---------------------------------------------------------------------------
# V4
# ---------------------------------------------------------------------------

def bloque_v4(cfg, cert, idx, G, rng, n_vec=45):
    b = Bloque("V4")
    tipos_en = {c["tipo"] for _, c, _ in idx.items}
    cuenta = Counter()      # ideales por tipo
    vectores = []           # (w, c) para reusar en V5
    empates = 0
    empates_R = 0
    # pesos dirigidos a tipos C y A2, y pesos generales
    objetivos = []
    for tipo in ("C", "A2"):
        if tipo in tipos_en:
            objetivos += [tipo] * 14
    resto = n_vec - len(objetivos)
    objetivos += [None] * max(resto, 12)
    for obj in objetivos:
        w = None
        if obj is not None:
            cand = [(o, c, cono) for o, c, cono in idx.items if c["tipo"] == obj]
            for _ in range(30):
                o, c, cono = rng.choice(cand)
                cam = {"orden": o}
                w = punto_dirigido(cfg, cam, cono, rng)
                if w is not None:
                    break
        if w is None:
            w = muestra_camara(cfg, cert, rng)
        cont = idx.contenedoras(w)
        if not cont:
            b.falla("%s w=%s: ninguna construccion del certificado contiene este peso (cubrimiento roto)" % (cfg.nombre, w))
            continue
        if empate_cualquiera(cfg, w):
            empates += 1
        if empate_R(cfg, w):
            empates_R += 1
        # preferir el tipo pedido; probar hasta 3 construcciones de tipos distintos
        orden = sorted(cont, key=lambda t: (t[1]["tipo"] != obj, rng.random()))
        vistos = set()
        usadas = 0
        for o, c, cono in orden:
            if usadas >= 3:
                break
            if (c["tipo"] in vistos) and usadas >= 1 and c["tipo"] != obj:
                continue
            vistos.add(c["tipo"])
            usadas += 1
            if not validez_num(cfg, c, w):
                b.falla("%s w=%s: %s esta en el cono pero no es valida numericamente" % (cfg.nombre, w, c["desc"]))
                continue
            err = verificar_construccion(cfg, c, w, rng)
            cuenta[c["tipo"]] += 1
            if err:
                b.falla("%s w=%s %s: %s" % (cfg.nombre, w, c["desc"], err))
        vectores.append((w, orden[0][1]))
    # muestreo puro: todo peso aleatorio de una camara cae en algun cono
    cubiertos = 0
    for _ in range(200):
        w = muestra_camara(cfg, cert, rng, tope=60)
        if idx.contenedoras(w):
            cubiertos += 1
        else:
            b.falla("%s w=%s: peso al azar en camara fuera de todos los conos" % (cfg.nombre, w))
    # transporte por el grupo: peso arbitrario -> camara representante -> construccion transportada
    transp = 0
    reps = [tuple(cam["orden"]) for cam in cert["camaras"]]
    for _ in range(25):
        k = cfg.k
        vals = [rng.randint(1, rng.choice((3, 5, 8))) for _ in range(k)]
        w = vals + [rng.randint(1, 4) for _ in range(cfg.nh)]
        if sum(w) > 45:
            continue
        # orden estricto compatible con w (empates al azar)
        ordw = sorted(range(k), key=lambda p: (-w[p], rng.random()))
        hallado = None
        for g in G:
            og = tuple(g[p] for p in ordw)
            if og in reps:
                hallado = g
                break
        if hallado is None:
            b.falla("%s w=%s: ningun elemento del grupo lleva el orden %s a una camara" % (cfg.nombre, w, ordw))
            continue
        g = hallado
        hm = mapa_anfitriones(cfg, g)
        w2 = [0] * cfg.nw
        for p in range(k):
            w2[g[p]] = w[p]
        for x in range(cfg.nh):
            w2[k + hm[x]] = w[k + x]
        cont = idx.contenedoras(w2)
        if not cont:
            b.falla("%s w=%s: el peso transportado %s no esta en ningun cono" % (cfg.nombre, w, w2))
            continue
        gi = [0] * k
        for p in range(k):
            gi[g[p]] = p
        hmi = [0] * cfg.nh
        for x in range(cfg.nh):
            hmi[hm[x]] = x
        o, c, cono = rng.choice(cont)
        c2 = transportar(cfg, c, gi, hmi)
        if not validez_num(cfg, c2, w):
            b.falla("%s w=%s: la construccion transportada %s no es valida en w" % (cfg.nombre, w, c["desc"]))
            continue
        err = verificar_construccion(cfg, c2, w, rng)
        transp += 1
        cuenta[c["tipo"] + "~"] += 1
        if err:
            b.falla("%s w=%s transportada %s: %s" % (cfg.nombre, w, c["desc"], err))
    det = "%d vectores (empates en R %d, empates en R o anfitriones %d), ideales por tipo %s, azar en camara cubierto %d de 200, transportados %d" % (
        len(vectores), empates_R, empates, dict(cuenta), cubiertos, transp)
    return b, det, vectores, cuenta


# ---------------------------------------------------------------------------
# V5
# ---------------------------------------------------------------------------

def bloque_v5(cfg, idx, vectores, rng, objetivo=26, max_intentos=6000):
    b = Bloque("V5")
    casos = 0
    ceros_hist = Counter()
    tipos = Counter()
    intentos = 0
    nh = cfg.nh
    k = cfg.k
    if nh < 3 or not vectores:
        return b, "sin casos (menos de 3 anfitriones)", 0
    while casos < objetivo and intentos < max_intentos:
        intentos += 1
        w0, _ = rng.choice(vectores)
        nz = rng.randint(1, nh - 2)
        Z = rng.sample(list(range(nh)), nz)
        M = rng.choice((1, 2, 3))
        w = [x * M for x in w0]
        for x in Z:
            w[k + x] = 0
        if sum(w) > 90:
            continue
        cont = idx.contenedoras(w)
        if not cont:
            continue
        cont.sort(key=lambda t: (t[1]["tipo"] == "A", rng.random()))
        for o, c, cono in cont[:2]:
            if not validez_num(cfg, c, w):
                b.falla("%s w=%s: %s en el cono pero no valida con anfitriones en 0" % (cfg.nombre, w, c["desc"]))
                continue
            err = verificar_construccion(cfg, c, w, rng)
            tipos[c["tipo"]] += 1
            if err:
                b.falla("%s w=%s %s: %s" % (cfg.nombre, w, c["desc"], err))
        casos += 1
        ceros_hist[nz] += 1
    return b, "%d casos con anfitriones en 0 (por cantidad de ceros %s; ideales por tipo %s; %d intentos)" % (
        casos, dict(sorted(ceros_hist.items())), dict(tipos), intentos), casos


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    rng = random.Random(SEMILLA)
    total_fallas = 0
    resumen = []
    log("verificar_cubrimiento.py, semilla %d, z3 %s, python %s" % (SEMILLA, z3.get_version_string(), sys.version.split()[0]))

    b, det = bloque_v0(rng)
    log("[V0] simplex: %s; fallas=%d" % (det, b.fallas))
    b.volcar()
    total_fallas += b.fallas

    certs = {}
    for nom in CERTS:
        with open(os.path.join(AQUI, "cert_%s.json" % nom)) as f:
            certs[nom] = json.load(f)

    por_cert = {}
    pools = {}
    for nom in CERTS:
        cert = certs[nom]
        cfg = Cfg(cert)
        t = time.time()
        ncam = len(cert["camaras"])
        ncons = sum(len(c["cons"]) for c in cert["camaras"])
        nok = sum(1 for c in cert["camaras"] if c.get("ok") is True)
        log("[%s] k=%d rectas=%d patron=%s nh=%d camaras=%d (ok=%d) construcciones=%d" % (
            nom, cfg.k, len(cfg.rectas), cfg.patron, cfg.nh, ncam, nok, ncons))
        fcert = 0
        if nok != ncam:
            log("    AVISO: campo ok distinto de true en %d camaras" % (ncam - nok))

        bb, det = bloque_v1(cfg, cert)
        log("  V1 %s; fallas=%d (%.1fs)" % (det, bb.fallas, time.time() - t))
        bb.volcar()
        fcert += bb.fallas
        t = time.time()

        bb, det = bloque_v2_z3(cfg, cert)
        log("  V2 %s; fallas=%d (%.1fs)" % (det, bb.fallas, time.time() - t))
        bb.volcar()
        fcert += bb.fallas
        t = time.time()

        tmax = 25 if nom != "c4_0" else 60
        bb, det, sin_res = bloque_v2_exacto(cfg, cert, tmax, nom)
        log("  V2 %s; fallas=%d sin_resolver=%d (%.1fs)" % (det, bb.fallas, sin_res, time.time() - t))
        bb.volcar()
        fcert += bb.fallas
        t = time.time()

        bb, det, G = bloque_v3(cfg, cert)
        log("  V3 %s; fallas=%d (%.1fs)" % (det, bb.fallas, time.time() - t))
        bb.volcar()
        fcert += bb.fallas
        t = time.time()

        idx = Indice(cfg, cert)
        bb, det, vectores, cuenta = bloque_v4(cfg, cert, idx, G, rng)
        log("  V4 %s; fallas=%d (%.1fs)" % (det, bb.fallas, time.time() - t))
        bb.volcar()
        fcert += bb.fallas
        por_cert[nom] = (cfg, idx, vectores, cuenta)
        t = time.time()

        if nom in ("gp4_3", "k1_0", "c4_0"):
            bb, det, casos = bloque_v5(cfg, idx, vectores, rng)
            log("  V5 %s; fallas=%d (%.1fs)" % (det, bb.fallas, time.time() - t))
            bb.volcar()
            fcert += bb.fallas
            pools[nom] = casos
        log("[%s] RESUMEN fallas=%d" % (nom, fcert))
        total_fallas += fcert

    # requisitos globales de cobertura de V4 y V5
    nC = sum(v[3].get("C", 0) for v in por_cert.values())
    nA2 = sum(v[3].get("A2", 0) for v in por_cert.values())
    nV5 = sum(pools.values())
    log("[global] ideales directos tipo C=%d (requisito >=10), tipo A2=%d (requisito >=10), casos V5=%d (requisito >=60)" % (nC, nA2, nV5))
    extra = 0
    if nC < 10 or nA2 < 10 or nV5 < 60:
        extra += 1
        log("    FALLA global: no se alcanzan los minimos de cobertura de V4/V5")
    for nom in ("gp4_3", "k1_0", "c4_0"):
        if por_cert[nom][3].get("C", 0) + por_cert[nom][3].get("A2", 0) == 0:
            extra += 1
            log("    FALLA global: %s sin ideales C ni A2" % nom)
    total_fallas += extra

    log("TOTAL fallas %d" % total_fallas)
    log("tiempo total %.1f s" % (time.time() - T0))
    return 1 if total_fallas else 0


if __name__ == "__main__":
    sys.exit(main())
