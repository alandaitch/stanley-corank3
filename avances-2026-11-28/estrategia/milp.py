"""Buscador de ideales puros en 3 variables por programacion entera (HiGHS).

clase:
  puro      cualquier ideal de orden puro con funcion de Hilbert h.
  secz      ademas, cada seccion z = cte es un ideal puro en (x, y)
            (pila virtual con espesores; incluye pilas reales y certificados D').
  sec3      secciones puras en los tres ejes a la vez.
pared: conjunto opcional de pares (x, y) permitidos en la seccion z = 0
       (pared para el pegado (15)).
"""
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix


def buscar(h, clase="puro", pared=None, tiempo=120, espesores=None):
    d = len(h) - 1
    mons = [(x, y, z) for s in range(d + 1) for x in range(s + 1) for y in range(s + 1 - x)
            for z in [s - x - y]]
    idx = {m: i for i, m in enumerate(mons)}
    nv = len(mons)
    extra = []  # variables de grado de seccion: (eje, valor, D)
    if clase in ("secz", "sec3"):
        ejes = [2] if clase == "secz" else [0, 1, 2]
        for e in ejes:
            for c in range(d + 1):
                for D in range(d - c + 1):
                    extra.append((e, c, D))
    eidx = {t: nv + i for i, t in enumerate(extra)}
    N = nv + len(extra)
    rows, lo, hi = [], [], []

    def add(coefs, l, u):
        rows.append(coefs)
        lo.append(l)
        hi.append(u)

    for m, i in idx.items():
        for k in range(3):
            if m[k] > 0:
                q = list(m)
                q[k] -= 1
                add({i: 1, idx[tuple(q)]: -1}, -np.inf, 0)
        if sum(m) < d:
            co = {i: 1}
            for k in range(3):
                q = list(m)
                q[k] += 1
                co[idx[tuple(q)]] = co.get(idx[tuple(q)], 0) - 1
            add(co, -np.inf, 0)
    for s in range(d + 1):
        add({idx[m]: 1 for m in mons if sum(m) == s}, h[s], h[s])
    if extra:
        ejes = sorted({e for e, _, _ in extra})
        for e in ejes:
            o1, o2 = [k for k in range(3) if k != e]
            for c in range(d + 1):
                add({eidx[(e, c, D)]: 1 for D in range(d - c + 1)}, -np.inf, 1)
            for m, i in idx.items():
                c = m[e]
                s2 = m[o1] + m[o2]
                # el monomio exige grado de seccion >= s2
                co = {i: 1}
                for D in range(s2, d - c + 1):
                    co[eidx[(e, c, D)]] = -1
                add(co, -np.inf, 0)
                # si s2 < D, el monomio tiene sucesor en la seccion
                for D in range(s2 + 1, d - c + 1):
                    co = {i: 1, eidx[(e, c, D)]: 1}
                    for k in (o1, o2):
                        q = list(m)
                        q[k] += 1
                        q = tuple(q)
                        if q in idx:
                            co[idx[q]] = co.get(idx[q], 0) - 1
                    add(co, -np.inf, 1)
    ub = np.ones(N)
    if espesores is not None:
        # pila virtual con espesores fijos: pisos [c_{s-1}, c_s), seccion constante
        # en cada piso, pura de grado n - c_s - 2 (n = d + 3).
        n = d + 3
        piso = {}
        c = 0
        for s, t in enumerate(espesores):
            for z in range(c, c + t):
                piso[z] = (s, c, c + t)
            c += t
        for m, i in idx.items():
            u, v, z = m
            if z not in piso:
                ub[i] = 0
                continue
            s, c0, c1 = piso[z]
            D = n - c1 - 2
            if u + v > D:
                ub[i] = 0
                continue
            if z + 1 < c1:
                q = (u, v, z + 1)
                if q in idx:
                    add({i: 1, idx[q]: -1}, 0, 0)
                else:
                    ub[i] = 0
            if u + v < D:
                co = {i: 1}
                for q in ((u + 1, v, z), (u, v + 1, z)):
                    if q in idx:
                        co[idx[q]] = co.get(idx[q], 0) - 1
                add(co, -np.inf, 0)
    if pared is not None:
        for m, i in idx.items():
            if m[2] == 0 and (m[0], m[1]) not in pared:
                ub[i] = 0
    A = lil_matrix((len(rows), N))
    for r, co in enumerate(rows):
        for j, v in co.items():
            A[r, j] = v
    res = milp(c=np.zeros(N), constraints=LinearConstraint(A.tocsr(), lo, hi),
               integrality=np.ones(N), bounds=Bounds(np.zeros(N), ub),
               options={"time_limit": tiempo, "presolve": True})
    if res.status == 0:
        x = res.x
        return "si", {m for m, i in idx.items() if x[i] > 0.5}
    if res.status == 2:
        return "no", None
    return "?", None


def buscar_pve(h, taus, tiempo=600, piso0=None):
    """Formulacion compacta de la pila virtual con espesores: una escalera por piso.
    Variables c[s][(u,v)] con u+v <= D_s = n - c_s - 2. Escalera pura, anidada,
    y conteo por grado: sum_s sum_{z en piso s} #{celdas de grado i - z} = h_i."""
    d = len(h) - 1
    n = d + 3
    cs, c = [], 0
    for t in taus:
        c += t
        cs.append(c)
    k = len(taus)
    var = {}
    for s in range(k):
        D = n - cs[s] - 2
        for u in range(D + 1):
            for v in range(D + 1 - u):
                var[(s, u, v)] = len(var)
    rows, lo, hi = [], [], []

    def add(co, l, u_):
        rows.append(co)
        lo.append(l)
        hi.append(u_)
    for (s, u, v), i in var.items():
        D = n - cs[s] - 2
        if u > 0:
            add({i: 1, var[(s, u - 1, v)]: -1}, -np.inf, 0)
        if v > 0:
            add({i: 1, var[(s, u, v - 1)]: -1}, -np.inf, 0)
        if u + v < D:
            add({i: 1, var[(s, u + 1, v)]: -1, var[(s, u, v + 1)]: -1}, -np.inf, 0)
        if s > 0:
            add({i: 1, var[(s - 1, u, v)]: -1}, -np.inf, 0)
    c0 = 0
    grado = [dict() for _ in range(d + 1)]
    for s in range(k):
        for z in range(c0, cs[s]):
            for (s2, u, v), i in var.items():
                if s2 == s and u + v + z <= d:
                    grado[u + v + z][i] = grado[u + v + z].get(i, 0) + 1
        c0 = cs[s]
    for i in range(d + 1):
        add(grado[i], h[i], h[i])
    N = len(var)
    lb, ub = np.zeros(N), np.ones(N)
    if piso0 is not None:
        # composicion prescrita para el primer piso
        W = sum(piso0)
        cortes, acc = [], 0
        for w in piso0[:-1]:
            acc += w
            cortes.append(acc)
        for (s, u, v), i in var.items():
            if s == 0:
                dentro = any(u < W - l and v < l for l in cortes)
                lb[i] = ub[i] = 1 if dentro else 0
    A = lil_matrix((len(rows), N))
    for r, co in enumerate(rows):
        for j, val in co.items():
            A[r, j] = val
    res = milp(c=np.zeros(N), constraints=LinearConstraint(A.tocsr(), lo, hi),
               integrality=np.ones(N), bounds=Bounds(lb, ub),
               options={"time_limit": tiempo, "presolve": True})
    if res.status == 0:
        pts = set()
        c0 = 0
        for s in range(k):
            for (s2, u, v), i in var.items():
                if s2 == s and res.x[i] > 0.5:
                    for z in range(c0, cs[s]):
                        pts.add((u, v, z))
            c0 = cs[s]
        return "si", pts
    if res.status == 2:
        return "no", None
    return "?", None
