"""Teorema TX: torres con ranuras compuestas (seccion 10 de RESULTADO.md).

Una ranura compuesta de tipo kappa (particion de u = |kappa|) en la torre j tiene tres fases,
de abajo hacia arriba: unidades, los segmentos de kappa (x filas) y un segmento de ancho u (y filas).
Programa entero: n[j,kappa] ranuras, X[j,kappa] y Y[j,kappa] filas totales en cada fase.
  sum_kappa |kappa| n[j,kappa] <= g_j,     X + Y <= h_j n,
  sum X mult_w(kappa) + sum_{|kappa| = w} Y = b_w   para todo w >= 2.
"""
import itertools

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

import nucleo as K
import torres_flex as T


def particiones(u, maxp):
    out = []

    def rec(r, mx, cur):
        if r == 0:
            out.append(tuple(cur))
            return
        for x in range(min(r, mx), 0, -1):
            cur.append(x)
            rec(r - x, x, cur)
            cur.pop()
    rec(u, maxp, [])
    return out


def tipos(g, m):
    """Particiones utiles: partes <= m, u <= g, y (u <= m o kappa != (u))."""
    out = []
    for u in range(2, g + 1):
        for kap in particiones(u, m):
            if max(kap) == 1 and u > m:
                continue
            if u > m and len(kap) == 1:
                continue
            if all(x == 1 for x in kap) and u > m:
                continue
            out.append(kap)
    return out


def ranuras_ext(orden, b, tiempo=20):
    t = len(orden)
    h = list(itertools.accumulate(orden))
    m = max([w for w in b if b[w] > 0 and w >= 2], default=1)
    if m < 2:
        return {}
    var = []
    for j in range(1, t):
        for kap in tipos(orden[j], m):
            for f in ("n", "X", "Y"):
                var.append((f, j, kap))
    idx = {v: i for i, v in enumerate(var)}
    A, lo, hi = [], [], []
    for j in range(1, t):
        row = np.zeros(len(var))
        for kap in tipos(orden[j], m):
            row[idx[("n", j, kap)]] = sum(kap)
        A.append(row)
        lo.append(-np.inf)
        hi.append(orden[j])
        for kap in tipos(orden[j], m):
            row = np.zeros(len(var))
            row[idx[("X", j, kap)]] = 1
            row[idx[("Y", j, kap)]] = 1
            row[idx[("n", j, kap)]] = -h[j - 1]
            A.append(row)
            lo.append(-np.inf)
            hi.append(0)
            if sum(kap) > m:  # la fase u no puede usarse
                row = np.zeros(len(var))
                row[idx[("Y", j, kap)]] = 1
                A.append(row)
                lo.append(0)
                hi.append(0)
    for w in range(2, m + 1):
        row = np.zeros(len(var))
        for j in range(1, t):
            for kap in tipos(orden[j], m):
                row[idx[("X", j, kap)]] += kap.count(w)
                if sum(kap) == w:
                    row[idx[("Y", j, kap)]] += 1
        A.append(row)
        lo.append(b.get(w, 0))
        hi.append(b.get(w, 0))
    if not var:
        return None
    res = milp(c=np.array([1.0 if v[0] == "n" else 0.0 for v in var]),
               constraints=LinearConstraint(np.array(A), lo, hi),
               integrality=np.ones(len(var)), bounds=Bounds(0, np.inf),
               options={"time_limit": tiempo})
    if res.status != 0:
        return None
    return {v: int(round(res.x[i])) for v, i in idx.items() if round(res.x[i]) > 0}


def buscar(rayos, ext_todas, ordenes):
    b = T.b_de(ext_todas)
    for o in ordenes:
        s = ranuras_ext(o, b)
        if s is not None:
            return o, s
    return None


def cubre(rayos, ext_todas):
    """Teorema TX con ranuras compuestas y deslizantes (seccion 9.2)."""
    ords = [tuple(sorted(rayos)), tuple(sorted(rayos, reverse=True))]
    return buscar_mixto(rayos, ext_todas, ords, tiempo=20) is not None


def filas_ext(orden, sol):
    """Extremos por fila del certificado TX."""
    t = len(orden)
    h = list(itertools.accumulate(orden))
    W = h[-1]
    izq = {j: W - h[j] for j in range(1, t)}
    ranuras = {j: [] for j in range(1, t)}  # (kappa, x, y)
    for (f, j, kap), n in sol.items():
        if f != "n":
            continue
        X = sol.get(("X", j, kap), 0)
        Y = sol.get(("Y", j, kap), 0)
        H = h[j - 1]
        for _ in range(n):
            y = min(Y, H)
            Y -= y
            x = min(X, H - y)
            X -= x
            ranuras[j].append((kap, x, y))
        assert X == 0 and Y == 0
    filas = []
    for i in range(t - 1):
        y0 = h[i - 1] if i > 0 else 0
        for yy in range(y0, h[i]):
            ends = set()
            for j in range(i + 1, t):
                H = h[j - 1]
                pos = izq[j]
                for kap, x, y in ranuras[j]:
                    u = sum(kap)
                    if yy >= H - y:
                        pos += u
                        ends.add(pos)
                    elif yy >= H - y - x:
                        for part in kap:
                            pos += part
                            ends.add(pos)
                    else:
                        for _ in range(u):
                            pos += 1
                            ends.add(pos)
                while pos < izq[j] + orden[j]:
                    pos += 1
                    ends.add(pos)
            filas.append(ends)
    return filas


def verificar(m, R, p, orden, sol, pesos_a=(1, 3)):
    filas = filas_ext(orden, sol)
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


# ------------------------------------------------------------ ranuras deslizantes (teorema TD)

def tipos_desl(g, m):
    """('d', u, k0, k1): ranura de ancho u con un corte que desliza de k0 a k1 (k0 >= k1)."""
    out = []
    for u in range(2, g + 1):
        for k0 in range(1, u):
            for k1 in range(1, k0 + 1):
                if max(k0, u - k1) > m:
                    continue
                out.append(("d", u, k0, k1))
    return out


def ranuras_mixtas(orden, b, tiempo=30):
    """Programa entero con ranuras compuestas (TX) y deslizantes (TD)."""
    t = len(orden)
    h = list(itertools.accumulate(orden))
    m = max([w for w in b if b[w] > 0 and w >= 2], default=1)
    if m < 2:
        return {}
    var = []
    for j in range(1, t):
        for kap in tipos(orden[j], m):
            for f in ("n", "X", "Y"):
                var.append((f, j, kap))
        for ty in tipos_desl(orden[j], m):
            u, k0, k1 = ty[1:]
            var.append(("n", j, ty))
            var.append(("Y", j, ty))
            for k in range(k1, k0 + 1):
                var.append(("Z", j, ty, k))
    idx = {v: i for i, v in enumerate(var)}
    N = len(var)
    A, lo, hi = [], [], []

    def fila(co, l, u_):
        r = np.zeros(N)
        for k_, v_ in co.items():
            r[idx[k_]] += v_
        A.append(r)
        lo.append(l)
        hi.append(u_)
    for j in range(1, t):
        co = {}
        for kap in tipos(orden[j], m):
            co[("n", j, kap)] = sum(kap)
        for ty in tipos_desl(orden[j], m):
            co[("n", j, ty)] = ty[1]
        fila(co, -np.inf, orden[j])
        for kap in tipos(orden[j], m):
            fila({("X", j, kap): 1, ("Y", j, kap): 1, ("n", j, kap): -h[j - 1]}, -np.inf, 0)
            if sum(kap) > m:
                fila({("Y", j, kap): 1}, 0, 0)
        for ty in tipos_desl(orden[j], m):
            u, k0, k1 = ty[1:]
            co = {("Y", j, ty): 1, ("n", j, ty): -h[j - 1]}
            for k in range(k1, k0 + 1):
                co[("Z", j, ty, k)] = 1
                fila({("Z", j, ty, k): 1, ("n", j, ty): -1}, 0, np.inf)
            fila(co, -np.inf, 0)
            if u > m:
                fila({("Y", j, ty): 1}, 0, 0)
    for w in range(2, m + 1):
        co = {}
        for j in range(1, t):
            for kap in tipos(orden[j], m):
                if kap.count(w):
                    co[("X", j, kap)] = co.get(("X", j, kap), 0) + kap.count(w)
                if sum(kap) == w:
                    co[("Y", j, kap)] = co.get(("Y", j, kap), 0) + 1
            for ty in tipos_desl(orden[j], m):
                u, k0, k1 = ty[1:]
                for k in range(k1, k0 + 1):
                    c_ = (k == w) + (u - k == w)
                    if c_:
                        co[("Z", j, ty, k)] = co.get(("Z", j, ty, k), 0) + c_
                if u == w:
                    co[("Y", j, ty)] = co.get(("Y", j, ty), 0) + 1
        fila(co, b.get(w, 0), b.get(w, 0))
    res = milp(c=np.array([1.0 if v[0] == "n" else 0.0 for v in var]),
               constraints=LinearConstraint(np.array(A), lo, hi),
               integrality=np.ones(N), bounds=Bounds(0, np.inf),
               options={"time_limit": tiempo})
    if res.status != 0:
        return None
    return {v: int(round(res.x[i])) for v, i in idx.items() if round(res.x[i]) > 0}


def filas_mixtas(orden, sol):
    t = len(orden)
    h = list(itertools.accumulate(orden))
    W = h[-1]
    izq = {j: W - h[j] for j in range(1, t)}
    # cada ranura: lista de estados por fila, de abajo hacia arriba (composiciones de u)
    ranuras = {j: [] for j in range(1, t)}
    for v, n in sol.items():
        if v[0] != "n":
            continue
        j, ty = v[1], v[2]
        H = h[j - 1]
        if ty and ty[0] == "d":
            u, k0, k1 = ty[1:]
            Y = sol.get(("Y", j, ty), 0)
            Z = {k: sol.get(("Z", j, ty, k), 0) for k in range(k1, k0 + 1)}
            reparto = [{k: 1 for k in Z} for _ in range(n)]
            for k in Z:
                Z[k] -= n
            ys = [0] * n
            for i in range(n):
                libre = H - sum(reparto[i].values())
                for k in sorted(Z, reverse=True):
                    x = min(Z[k], libre)
                    reparto[i][k] += x
                    Z[k] -= x
                    libre -= x
                y = min(Y, libre)
                ys[i] = y
                Y -= y
            assert Y == 0 and all(z == 0 for z in Z.values()), "reparto"
            for i in range(n):
                estados = []
                for k in sorted(reparto[i], reverse=True):
                    estados += [(k, u - k)] * reparto[i][k]
                estados += [(u,)] * ys[i]
                estados = [tuple([1] * u)] * (H - len(estados)) + estados
                ranuras[j].append(estados)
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
                ranuras[j].append([tuple([1] * u)] * (H - x - y) + [tuple(kap)] * x + [(u,)] * y)
            assert X == 0 and Y == 0
    filas = []
    for i in range(t - 1):
        y0 = h[i - 1] if i > 0 else 0
        for yy in range(y0, h[i]):
            ends = set()
            for j in range(i + 1, t):
                pos = izq[j]
                for est in ranuras[j]:
                    for part in est[yy]:
                        pos += part
                        ends.add(pos)
                while pos < izq[j] + orden[j]:
                    pos += 1
                    ends.add(pos)
            filas.append(ends)
    return filas


def buscar_mixto(rayos, ext_todas, ordenes, tiempo=30):
    b = T.b_de(ext_todas)
    for o in ordenes:
        s = ranuras_mixtas(o, b, tiempo)
        if s is not None:
            return o, s
    return None


def verificar_mixto(m, R, p, orden, sol, pesos_a=(1, 3)):
    filas = filas_mixtas(orden, sol)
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
