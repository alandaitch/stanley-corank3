"""Algoritmo T (sección 6), Lema 4 y control (C1), (C2), (P2), (P3). Implementación propia desde el texto."""
import random
from math import comb


def datos(gL, otros, ext):
    k = sum(otros)
    h = max(otros) - 1
    Z = sorted({sum(max(g - u, 0) for g in otros) for u in range(1, h + 1)})
    W = gL + k
    Hs = {}
    j = {}
    for s in range(1, k + 1):
        j[s] = sum(1 for z in Z if z >= s)
        Hs[s] = W - s - j[s]
    H = max(ext)
    J = H - 2
    E = {i: sum(max(l - 1 - i, 0) for l in ext) for i in range(1, max(J, 0) + 1)}
    filas = [k] * gL + [l for l in range(1, k) if l not in Z]
    return dict(k=k, h=h, Z=Z, W=W, Hs=Hs, j=j, H=H, J=J, E=E, filas=filas, e=len(ext), r=gL)


def presupuesto_B(gL, otros, ext):
    d = datos(gL, otros, ext)
    J = d["J"]
    g2 = max(otros)
    return d["e"] >= d["k"] // 2 + comb(max(J, 0), 2) + max(J, 0) * g2


def algoritmo_T(d, traza=False):
    """Devuelve (ok, cadenas, info)."""
    k, J = d["k"], d["J"]
    if J <= 0:
        return True, [], "sin demandas"
    free = sorted(d["filas"], reverse=True)  # longitudes; multiconjunto
    nu = [None] + [d["E"][i] for i in range(1, J + 1)]
    p = J
    cadenas = []
    rondas = 0
    while True:
        if all(nu[i] == 0 for i in range(1, p + 1)):
            return True, cadenas, "ok rondas=%d" % rondas
        if len(free) <= p:
            return False, cadenas, "falta f_p (ronda %d, p=%d, filas=%d)" % (rondas, p, len(free))
        rondas += 1
        fp = free[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q + 1 <= p and nu[q + 1] >= u[q + 1]:
            q += 1
        cad = []
        if q > 0:
            for i in range(1, q + 1):
                nu[i] -= u[i]
                cad.append(u[i])
            free = free[q + 1:]
        for i in range(q + 1, p + 1):
            if nu[i] > 0:
                rho = nu[i]
                for _ in range(2 if i == 1 else 1):
                    cand = [x for x in free if x >= rho]
                    if not cand:
                        return False, cadenas, "salida sin fila (nivel %d, rho=%d)" % (i, rho)
                    w = min(cand)
                    free.remove(w)
                cad.append(rho)
                nu[i] = 0
        if cad:
            cadenas.append(cad)
        p = q
        if p == 0:
            return True, cadenas, "ok rondas=%d" % rondas


def controlar_cadenas(d, cadenas):
    k, J, Hs, E = d["k"], d["J"], d["Hs"], d["E"]
    for c in cadenas:
        if not (1 <= len(c) <= J):
            return "longitud"
        if any(not (1 <= x <= k) for x in c):
            return "rango"
        for a, b in zip(c, c[1:]):
            if not (a > b or a == b == k):
                return "no decrece %s" % c
    for i in range(1, J + 1):
        if sum(c[i - 1] for c in cadenas if len(c) >= i) != E[i]:
            return "C1 nivel %d" % i
    for s in range(1, k + 1):
        T = sum(1 + sum(1 for x in c if x >= s) for c in cadenas if c[0] >= s)
        if T > Hs[s]:
            return "C2 piso %d" % s
    return None


def lema4(d, cadenas, rng=random):
    """Construye la pared de un lado. Devuelve lista de composiciones omega_s."""
    k, Hs = d["k"], d["Hs"]
    # items: [tipo, id, tam]
    def tam(c, s):
        return 1 + sum(1 for x in c if x >= s)
    items = []
    for ci, c in enumerate(cadenas):
        if c[0] >= 1:
            items.append(["B", ci, tam(c, 1)])
    T1 = sum(it[2] for it in items)
    items += [["U", None, 1] for _ in range(Hs[1] - T1)]
    assert Hs[1] - T1 >= 0
    rng.shuffle(items)
    pared = [[it[2] for it in items]]
    for s in range(1, k):
        delta = Hs[s] - Hs[s + 1]
        afect = [idx for idx, it in enumerate(items) if it[0] == "B" and s in cadenas[it[1]]]
        nuevo = []
        ult = afect[-1] if afect else None
        for idx, it in enumerate(items):
            if idx in afect:
                w = it[2] - 1
                nb = ["B", it[1], w] if w >= 2 else ["U", None, 1]
                nuevo.append(nb)
                if not (delta == 1 and idx == ult):
                    nuevo.append(["U", None, 1])
            else:
                nuevo.append(it)
        if delta == 1 and not afect:
            us = [i for i, it in enumerate(nuevo) if it[0] == "U"]
            assert us, "no hay unidad para quitar"
            del nuevo[rng.choice(us)]
        items = nuevo
        # control de tamaños esperados
        for it in items:
            if it[0] == "B":
                assert it[2] == tam(cadenas[it[1]], s + 1), "tam"
        assert sum(it[2] for it in items) == Hs[s + 1], "masa"
        pared.append([it[2] for it in items])
    return pared


def controlar_pared(d, ext, pared):
    def ps(c):
        s, o = 0, set()
        for w in c:
            s += w
            o.add(s)
        return o
    for s in range(len(pared) - 1):
        A = ps(pared[s])
        for l in ps(pared[s + 1]):
            if l not in A and l + 1 not in A:
                return "P2 piso %d" % (s + 1)
    cnt = {}
    for c in pared:
        for w in c:
            if w >= 2:
                cnt[w] = cnt.get(w, 0) + 1
    for mu in range(2, max(ext) + 3):
        if cnt.get(mu, 0) != sum(1 for l in ext if l > mu):
            return "P3 mu=%d" % mu
    for s, c in enumerate(pared, start=1):
        if sum(c) != d["Hs"][s] or sum(c) < 1:
            return "P1"
    return None
