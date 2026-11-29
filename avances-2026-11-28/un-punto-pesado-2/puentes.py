"""Teorema TP: torres con ranuras compuestas, deslizantes y puentes (seccion 12 de RESULTADO.md).

Un puente cruza el borde B entre la torre j (derecha, altura h_j) y la torre j+1 (izquierda).
Ocupa las columnas [B-a, B+c), con u = a + c. Fases en las filas y < h_j, de abajo hacia arriba:
unidades; (u) durante Y filas; (k, u-k) durante r_k >= 1 filas, k = u-1, ..., k1, con k1 en {a, a+1};
la ultima fila es y = h_j - 1. Arriba de h_j queda el segmento [B-a, B) durante g_j filas.
"""
import itertools

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

import nucleo as K
import torres_flex as T
from torres_ext import tipos, tipos_desl


def tipos_puente(gl, gr, m):
    out = []
    for a in range(1, gl + 1):
        for c in range(1, gr + 1):
            u = a + c
            for k1 in (a, a + 1):
                if k1 > u - 1:
                    continue
                ks = range(k1, u)
                if any(k > m or u - k > m for k in ks):
                    continue
                if a > m:
                    continue
                out.append(("p", a, c, k1))
    return out


def ranuras_puentes(orden, b, tiempo=60):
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
            var += [("n", j, ty), ("Y", j, ty)] + [("Z", j, ty, k) for k in range(k1, k0 + 1)]
    for j in range(1, t - 1):  # borde entre torre j y torre j+1
        for ty in tipos_puente(orden[j + 1], orden[j], m):
            a, c, k1 = ty[1:]
            u = a + c
            var += [("z", j, ty), ("Y", j, ty)] + [("r", j, ty, k) for k in range(k1, u)]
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
        if j < t - 1:  # puente a su izquierda (con j+1): usa c columnas de j
            for ty in tipos_puente(orden[j + 1], orden[j], m):
                co[("z", j, ty)] = ty[2]
        if j > 1:  # puente a su derecha (con j-1): usa a columnas de j
            for ty in tipos_puente(orden[j], orden[j - 1], m):
                co[("z", j - 1, ty)] = co.get(("z", j - 1, ty), 0) + ty[1]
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
    for j in range(1, t - 1):
        tps = tipos_puente(orden[j + 1], orden[j], m)
        if not tps:
            continue
        fila({("z", j, ty): 1 for ty in tps}, 0, 1)
        for ty in tps:
            a, c, k1 = ty[1:]
            u = a + c
            co = {("Y", j, ty): 1, ("z", j, ty): -h[j - 1]}
            for k in range(k1, u):
                co[("r", j, ty, k)] = 1
                fila({("r", j, ty, k): 1, ("z", j, ty): -1}, 0, np.inf)
            fila(co, -np.inf, 0)
            if u > m:
                fila({("Y", j, ty): 1}, 0, 0)
    for w in range(2, m + 1):
        co = {}

        def suma(k_, v_):
            co[k_] = co.get(k_, 0) + v_
        for j in range(1, t):
            for kap in tipos(orden[j], m):
                if kap.count(w):
                    suma(("X", j, kap), kap.count(w))
                if sum(kap) == w:
                    suma(("Y", j, kap), 1)
            for ty in tipos_desl(orden[j], m):
                u, k0, k1 = ty[1:]
                for k in range(k1, k0 + 1):
                    c_ = (k == w) + (u - k == w)
                    if c_:
                        suma(("Z", j, ty, k), c_)
                if u == w:
                    suma(("Y", j, ty), 1)
        for j in range(1, t - 1):
            for ty in tipos_puente(orden[j + 1], orden[j], m):
                a, c, k1 = ty[1:]
                u = a + c
                if u == w:
                    suma(("Y", j, ty), 1)
                for k in range(k1, u):
                    c_ = (k == w) + (u - k == w)
                    if c_:
                        suma(("r", j, ty, k), c_)
                if a == w:
                    suma(("z", j, ty), orden[j])  # continuacion: g_j filas de [B-a, B)
        fila(co, b.get(w, 0), b.get(w, 0))
    if not var:
        return None
    ub = np.full(N, np.inf)
    for v, i in idx.items():
        if v[0] == "z":
            ub[i] = 1
    res = milp(c=np.array([1.0 if v[0] in ("n", "z") else 0.0 for v in var]),
               constraints=LinearConstraint(np.array(A), lo, hi),
               integrality=np.ones(N), bounds=Bounds(0, ub), options={"time_limit": tiempo})
    if res.status != 0:
        return None
    return {v: int(round(res.x[i])) for v, i in idx.items() if round(res.x[i]) > 0}


def filas_puentes(orden, sol):
    from torres_ext import filas_mixtas
    t = len(orden)
    h = list(itertools.accumulate(orden))
    W = h[-1]
    izq = {j: W - h[j] for j in range(1, t)}
    puentes = {}
    for v, n in sol.items():
        if v[0] == "z":
            puentes[v[1]] = v[2]
    # estados por fila de cada puente
    est_p = {}
    for j, ty in puentes.items():
        a, c, k1 = ty[1:]
        u = a + c
        H = h[j - 1]
        Y = sol.get(("Y", j, ty), 0)
        estados = [(u,)] * Y
        for k in range(u - 1, k1 - 1, -1):
            estados += [(k, u - k)] * sol.get(("r", j, ty, k), 0)
        estados = [tuple([1] * u)] * (H - len(estados)) + estados
        assert len(estados) == H
        est_p[j] = estados
    # ranuras propias: reutilizo filas_mixtas en un orden ficticio por torre
    sol_prop = {v: n for v, n in sol.items() if v[0] not in ("z", "r") and not (v[0] == "Y" and v[2] and v[2][0] == "p")}
    base = filas_mixtas(orden, sol_prop)  # extremos con ranuras propias desde la izquierda de cada torre
    filas = []
    y = 0
    for i in range(t - 1):
        y0 = h[i - 1] if i > 0 else 0
        for yy in range(y0, h[i]):
            ends = set()
            for j in range(i + 1, t):
                L = izq[j]
                Rr = L + orden[j]
                # columnas reservadas: c del puente a la izquierda (borde con j+1) y a del puente a la derecha (borde con j-1)
                c_izq = puentes[j][2] if j in puentes else 0
                a_der = puentes[j - 1][1] if (j - 1) in puentes else 0
                # ranuras propias: tomar los extremos de base dentro de la torre y desplazarlos c_izq
                propios = sorted(e for e in base[yy] if L < e <= Rr)
                ancho_prop = orden[j] - c_izq - a_der
                for e in propios:
                    e2 = e + c_izq
                    if e2 <= L + c_izq + ancho_prop:
                        ends.add(e2)
                # completar con unidades lo que sobre del bloque propio
                ultimo = max([e for e in ends if L < e <= L + c_izq + ancho_prop], default=L + c_izq)
                for e in range(ultimo + 1, L + c_izq + ancho_prop + 1):
                    ends.add(e)
                ends.add(L + c_izq + ancho_prop)
                if c_izq:
                    ends.add(L)  # el borde izquierdo lo pone el puente
                ends.add(Rr)
            # puentes
            for j, ty in puentes.items():
                a, c, k1 = ty[1:]
                B = izq[j]
                if yy < h[j - 1]:
                    pos = B - a
                    ends.add(pos)
                    for part in est_p[j][yy]:
                        pos += part
                        ends.add(pos)
                    # quitar extremos internos que no correspondan
                    internos = {e for e in ends if B - a < e < B + c}
                    deja = set()
                    pos = B - a
                    for part in est_p[j][yy]:
                        pos += part
                        deja.add(pos)
                    ends -= (internos - deja)
                elif yy < h[j]:
                    ends.add(B - a)
                    ends -= {e for e in ends if B - a < e < B}
                    ends.add(B)
            filas.append(ends)
    return filas


def buscar(rayos, ext_todas, ordenes, tiempo=60):
    b = T.b_de(ext_todas)
    for o in ordenes:
        s = ranuras_puentes(o, b, tiempo)
        if s is not None:
            return o, s
    return None


def verificar(m, R, p, orden, sol, pesos_a=(1, 3)):
    filas = filas_puentes(orden, sol)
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
