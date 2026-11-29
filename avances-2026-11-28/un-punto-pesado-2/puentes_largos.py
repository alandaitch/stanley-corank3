"""Teorema TL: puentes que cruzan varias torres (seccion 14 de RESULTADO.md).

Indices 1-based de torres j = 2..t (la torre 1 no existe: el rayo 1 solo da filas).
Torre j: ancho g_j, altura h_j = g_1+...+g_{j-1}, columnas [L_j, L_j + g_j), con L_t = 0 y
L_j = L_{j+1} + g_{j+1}. La torre j desaparece en la fila h_j; en la franja [h_j, h_{j+1})
la torre j+1 es la de la derecha y el extremo final de la fila es L_j.

Un puente (J, s, a, c), s >= 1, empieza en x0 = L_{J-1} - a (dentro de la torre J), cubre las torres
J-1, ..., J-s+1 y termina en x1 = L_{J-s} + c (dentro de la torre J-s). Sea d_i = L_i - x0.
Fase 0 (filas y < h_{J-s}): unidades; (u0) durante Y0 filas; (k, u0-k) para k = u0-1, ..., k0,
con x0 + k0 = L_{J-s} + [c >= 2]; la ultima fila es h_{J-s} - 1.
Franja i, para i = J-s, ..., J-2 (filas [h_i, h_{i+1}), g_i filas): (d_i) durante Y_i >= 1 filas;
(k, d_i - k) para k = d_i - 1, ..., d_{i+1} + 1; suman exactamente g_i filas.
Franja final i = J-1 (g_{J-1} filas): el segmento (a).
"""
import itertools

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix

import nucleo as K
import torres_flex as T
from torres_ext import tipos, tipos_desl


def geometria(orden):
    t = len(orden)
    g = {j: orden[j - 1] for j in range(1, t + 1)}
    h = {}
    acc = 0
    for j in range(1, t + 1):
        h[j] = acc
        acc += g[j]
    L = {t: 0}
    for j in range(t - 1, 1, -1):
        L[j] = L[j + 1] + g[j + 1]
    return t, g, h, L


def fases(orden, J, s, a, c):
    """Lista de fases: (filas_max o 'exacto', ancho, kmin, filas_exactas?) y copias fijas."""
    t, g, h, L = geometria(orden)
    x0 = L[J - 1] - a
    d = {i: L[i] - x0 for i in range(J - s, J)}
    out = []
    u0 = d[J - s] + c
    k0 = d[J - s] + (1 if c >= 2 else 0)
    out.append(("f0", h[J - s], u0, k0, False))
    for i in range(J - s, J - 1):
        out.append(("b%d" % i, g[i], d[i], d[i + 1] + 1, True))
    return out, (a, g[J - 1])


def tipos_largos(orden, m, smax, amax=None):
    t, g, h, L = geometria(orden)
    out = []
    for J in range(3, t + 1):
        for s in range(1, min(smax, J - 2) + 1):
            for a in range(1, (amax or g[J]) + 1):
                if a > g[J]:
                    break
                for c in range(1, g[J - s] + 1):
                    fs, fin = fases(orden, J, s, a, c)
                    ok = fin[0] <= m
                    for (nom, filas, u, kmin, exacto) in fs:
                        if kmin > u - 1 and not (nom == "f0" and kmin == u):
                            ok = False
                        for k in range(kmin, u):
                            if k > m or u - k > m:
                                ok = False
                        if exacto and u > m:
                            ok = False
                        if exacto and (u - kmin) + 1 > filas:
                            ok = False
                        if not exacto and (u - kmin) > filas:
                            ok = False
                    if ok:
                        out.append((J, s, a, c))
    return out


def ranuras_largas(orden, b, tiempo=120, smax=3, amax=None):
    t, g, h, L = geometria(orden)
    m = max([w for w in b if b[w] > 0 and w >= 2], default=1)
    if m < 2:
        return {}
    var = []
    for j in range(2, t + 1):
        for kap in tipos(g[j], m):
            var += [("n", j, kap), ("X", j, kap), ("Y", j, kap)]
        for ty in tipos_desl(g[j], m):
            u, k0, k1 = ty[1:]
            var += [("n", j, ty), ("Y", j, ty)] + [("Z", j, ty, k) for k in range(k1, k0 + 1)]
    puentes = tipos_largos(orden, m, smax, amax)
    for P in puentes:
        var.append(("z", P))
        fs, fin = fases(orden, *P)
        for (nom, filas, u, kmin, exacto) in fs:
            var.append(("Yp", P, nom))
            for k in range(kmin, u):
                var.append(("r", P, nom, k))
    idx = {v: i for i, v in enumerate(var)}
    N = len(var)
    filas_i, cols, vals, lo, hi = [], [], [], [], []

    def fila(co, l, u_):
        r = len(lo)
        for k_, v_ in co.items():
            filas_i.append(r)
            cols.append(idx[k_])
            vals.append(v_)
        lo.append(l)
        hi.append(u_)

    def uso(P, j):
        J, s, a, c = P
        if j == J:
            return a
        if j == J - s:
            return c
        if J - s < j < J:
            return g[j]
        return 0
    # presupuesto de ancho por torre (el indice 1-based de la torre j en ranuras propias es j)
    for j in range(2, t + 1):
        co = {}
        for kap in tipos(g[j], m):
            co[("n", j, kap)] = sum(kap)
        for ty in tipos_desl(g[j], m):
            co[("n", j, ty)] = ty[1]
        for P in puentes:
            if uso(P, j):
                co[("z", P)] = co.get(("z", P), 0) + uso(P, j)
        fila(co, -np.inf, g[j])
        H = h[j]
        for kap in tipos(g[j], m):
            fila({("X", j, kap): 1, ("Y", j, kap): 1, ("n", j, kap): -H}, -np.inf, 0)
            if sum(kap) > m:
                fila({("Y", j, kap): 1}, 0, 0)
        for ty in tipos_desl(g[j], m):
            u, k0, k1 = ty[1:]
            co = {("Y", j, ty): 1, ("n", j, ty): -H}
            for k in range(k1, k0 + 1):
                co[("Z", j, ty, k)] = 1
                fila({("Z", j, ty, k): 1, ("n", j, ty): -1}, 0, np.inf)
            fila(co, -np.inf, 0)
            if u > m:
                fila({("Y", j, ty): 1}, 0, 0)
    # cada borde L_i (entre torres i+1 e i) lo cruza a lo sumo un puente
    for i in range(2, t):
        co = {("z", P): 1 for P in puentes if P[0] - P[1] <= i <= P[0] - 1}
        if co:
            fila(co, 0, 1)
    # filas de cada fase
    for P in puentes:
        fs, fin = fases(orden, *P)
        for (nom, filas, u, kmin, exacto) in fs:
            co = {("Yp", P, nom): 1, ("z", P): -filas}
            for k in range(kmin, u):
                co[("r", P, nom, k)] = 1
                fila({("r", P, nom, k): 1, ("z", P): -1}, 0, np.inf)
            if exacto:
                fila(co, 0, 0)
                fila({("Yp", P, nom): 1, ("z", P): -1}, 0, np.inf)
            else:
                fila(co, -np.inf, 0)
                if u > m:
                    fila({("Yp", P, nom): 1}, 0, 0)
    for w in range(2, m + 1):
        co = {}

        def suma(k_, v_):
            co[k_] = co.get(k_, 0) + v_
        for j in range(2, t + 1):
            for kap in tipos(g[j], m):
                if kap.count(w):
                    suma(("X", j, kap), kap.count(w))
                if sum(kap) == w:
                    suma(("Y", j, kap), 1)
            for ty in tipos_desl(g[j], m):
                u, k0, k1 = ty[1:]
                for k in range(k1, k0 + 1):
                    c_ = (k == w) + (u - k == w)
                    if c_:
                        suma(("Z", j, ty, k), c_)
                if u == w:
                    suma(("Y", j, ty), 1)
        for P in puentes:
            fs, fin = fases(orden, *P)
            for (nom, filas, u, kmin, exacto) in fs:
                if u == w:
                    suma(("Yp", P, nom), 1)
                for k in range(kmin, u):
                    c_ = (k == w) + (u - k == w)
                    if c_:
                        suma(("r", P, nom, k), c_)
            if fin[0] == w:
                suma(("z", P), fin[1])
        fila(co, b.get(w, 0), b.get(w, 0))
    ub = np.full(N, np.inf)
    for v, i in idx.items():
        if v[0] == "z":
            ub[i] = 1
    A = coo_matrix((vals, (filas_i, cols)), shape=(len(lo), N)).tocsr()
    res = milp(c=np.array([1.0 if v[0] in ("n", "z") else 0.0 for v in var]),
               constraints=LinearConstraint(A, lo, hi),
               integrality=np.ones(N), bounds=Bounds(0, ub), options={"time_limit": tiempo})
    ESTADO[0] = {0: "si", 2: "no"}.get(res.status, "?")
    if res.status != 0:
        return None
    return {v: int(round(res.x[i])) for v, i in idx.items() if round(res.x[i]) > 0}


ESTADO = ["-"]


def construir_filas(orden, sol):
    """Extremos por fila. Cada region (ranura o puente) da un estado por fila."""
    t, g, h, L = geometria(orden)
    W = sum(orden)
    regiones = []  # (x_inicio, lista de estados por fila y desde 0; None = fuera de la fila)
    puentes = [v[1] for v in sol if v[0] == "z"]
    usado_izq = {j: 0 for j in range(2, t + 1)}  # columnas cedidas a la izquierda de la torre j
    usado_der = {j: 0 for j in range(2, t + 1)}
    for P in puentes:
        J, s, a, c = P
        usado_der[J] += a
        usado_izq[J - s] += c
        for j in range(J - s + 1, J):
            usado_izq[j] += g[j]
        x0 = L[J - 1] - a
        fs, fin = fases(orden, *P)
        estados = []
        # fase 0
        nom, filas, u0, kmin, exacto = fs[0]
        seq = [(u0,)] * sol.get(("Yp", P, nom), 0)
        for k in range(u0 - 1, kmin - 1, -1):
            seq += [(k, u0 - k)] * sol.get(("r", P, nom, k), 0)
        seq = [tuple([1] * u0)] * (filas - len(seq)) + seq
        estados += seq
        for (nom, filas, u, kmin, exacto) in fs[1:]:
            seq = [(u,)] * sol.get(("Yp", P, nom), 0)
            for k in range(u - 1, kmin - 1, -1):
                seq += [(k, u - k)] * sol.get(("r", P, nom, k), 0)
            assert len(seq) == filas
            estados += seq
        estados += [(a,)] * fin[1]
        assert len(estados) == h[J], (len(estados), h[J])
        regiones.append((x0, estados))
    # ranuras propias
    for j in range(2, t + 1):
        H = h[j]
        pos = L[j] + usado_izq[j]
        for v, n in sol.items():
            if v[0] != "n" or v[1] != j:
                continue
            ty = v[2]
            if ty and ty[0] == "d":
                u, k0, k1 = ty[1:]
                Y = sol.get(("Y", j, ty), 0)
                Z = {k: sol.get(("Z", j, ty, k), 0) - n for k in range(k1, k0 + 1)}
                for _ in range(n):
                    rep = {k: 1 for k in Z}
                    libre = H - len(Z)
                    for k in sorted(Z, reverse=True):
                        x = min(Z[k], libre)
                        rep[k] += x
                        Z[k] -= x
                        libre -= x
                    y = min(Y, libre)
                    Y -= y
                    seq = []
                    for k in sorted(rep, reverse=True):
                        seq += [(k, u - k)] * rep[k]
                    seq += [(u,)] * y
                    seq = [tuple([1] * u)] * (H - len(seq)) + seq
                    regiones.append((pos, seq))
                    pos += u
                assert Y == 0 and all(z == 0 for z in Z.values())
            else:
                kap = ty
                u = sum(kap)
                X = sol.get(("X", j, kap), 0)
                Y = sol.get(("Y", j, kap), 0)
                for _ in range(n):
                    y = min(Y, H)
                    Y -= y
                    x = min(X, H - y)
                    X -= x
                    regiones.append((pos, [tuple([1] * u)] * (H - x - y) + [tuple(kap)] * x + [(u,)] * y))
                    pos += u
                assert X == 0 and Y == 0
        fin_prop = L[j] + g[j] - usado_der[j]
        assert pos <= fin_prop, ("ancho", j)
        if fin_prop > pos:
            regiones.append((pos, [tuple([1] * (fin_prop - pos))] * H))
    filas = []
    for y in range(h[t]):
        ancho = W - h[next(j for j in range(2, t + 1) if h[j] > y) - 1] if False else None
        ends = set()
        for x0, est in regiones:
            if y < len(est):
                pos = x0
                for part in est[y]:
                    pos += part
                    ends.add(pos)
        filas.append(ends)
    return filas


def buscar(rayos, ext_todas, ordenes, tiempo=120, smax=3, amax=None):
    b = T.b_de(ext_todas)
    for o in ordenes:
        s = ranuras_largas(o, b, tiempo, smax, amax)
        if s is not None:
            return o, s
    return None


def verificar(m, R, p, orden, sol, pesos_a=(1,)):
    filas = construir_filas(orden, sol)
    if not T.apoyo_ok(filas):
        return False, "apoyo"
    for a in pesos_a:
        pesos = [1] * m
        pesos[p] = a
        hv = K.hvec(m, R, pesos)
        I = T.ideal_lema0(orden, filas, a)
        if not (K.V.es_cerrado(I) and K.V.es_puro(I)[0] and K.V.hilbert(I) == hv):
            return False, "a=%d" % a
    return True, "ok"
