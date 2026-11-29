"""Teorema de las cintas: franjas verticales con corte deslizante.

Orden de rayos o[0..t-1]. El rango j (j >= 1) tiene ancho o[j] y altura h_j = o[0]+...+o[j-1].
Una franja de ancho a vive en un rango de ancho >= a y ocupa toda su altura.
Todas las franjas de ancho a forman una cinta. La cinta a aloja rectas de tamano a y a+1.
Filas de una franja de ancho a:
  U   = (a)            un solo tramo;
  S_i = (i, a-i)       corte en la posicion i;
  F   = (a/2, 1,...,1) fila de ajuste, solo para a par;
  1^a                  fila de unidades.
Al subir una fila el corte baja una posicion, se repite, desaparece o renace en a-1.
"""
import itertools

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

import base as B


def clases(ext_todas):
    """c[l] = cantidad de exteriores con l puntos, para l >= 3."""
    c = {}
    for l in ext_todas:
        if l >= 3:
            c[l] = c.get(l, 0) + 1
    return c


def filas_necesarias(a, x, y):
    """Filas de la cinta a con x rectas de tamano a e y rectas de tamano a+1."""
    if a == 2:
        return y  # solo los dominos; las unidades van aparte
    return (x * (a - 1) + y * (a + 1) + 1) // 2


def secuencia(a, x, y):
    """Filas de contenido de la cinta a, de abajo hacia arriba. Cada fila es una composicion de a."""
    if a == 2:
        return [(2,)] * y
    n = x + y
    U = (a,)

    def S(i):
        return (i, a - i)
    out = []
    if a % 2 == 1:
        medio = [S(i) for i in range(a - 1, (a - 1) // 2, -1)]  # a-1 .. (a+1)/2
        out += [U] * y
        for _ in range(n):
            out += medio
    else:
        ciclo = [S(i) for i in range(a - 1, 0, -1)]
        if n % 2 == 1:
            out.append((a // 2,) + (1,) * (a // 2))  # fila F
        out += [U] * y
        if n % 2 == 1:
            out += [S(i) for i in range(a - 1, a // 2, -1)]  # a-1 .. a/2+1
        for _ in range(n // 2):
            out += ciclo
    assert len(out) == filas_necesarias(a, x, y), (a, x, y, len(out))
    return out


def resolver(orden, c, tiempo=20, min_franjas=True):
    """Programa entero de las cintas.

    Devuelve (n, x) o None. n[(a, j)] = franjas de ancho a en el rango j. x[l] = rectas l en la cinta l.
    """
    t = len(orden)
    h = [sum(orden[:j]) for j in range(t)]
    if not c:
        return {}, {}
    lmax = max(c)
    anchos = sorted({l - 1 for l in c} | {l for l in c})
    var = {}
    for a in anchos:
        for j in range(1, t):
            if a <= orden[j]:
                var[("n", a, j)] = len(var)
    for l in c:
        var[("x", l)] = len(var)
    for a in anchos:
        if a % 2 == 0 and a > 2:
            var[("e", a)] = len(var)
            var[("k", a)] = len(var)
    N = len(var)
    lb = np.zeros(N)
    ub = np.full(N, np.inf)
    for l in c:
        ub[var[("x", l)]] = c[l]
    for a in anchos:
        if ("e", a) in var:
            ub[var[("e", a)]] = 1
    rows, lo, hi = [], [], []

    def add(co, l, u):
        r = np.zeros(N)
        for kk, v in co.items():
            r[var[kk]] += v
        rows.append(r)
        lo.append(l)
        hi.append(u)
    for j in range(1, t):
        co = {("n", a, j): a for a in anchos if ("n", a, j) in var}
        if co:
            add(co, -np.inf, orden[j])
    for a in anchos:
        tiene = any(("n", a, j) in var for j in range(1, t))
        # x_a = rectas de tamano a en la cinta a; y_a = c_{a+1} - x_{a+1}
        xa = ("x", a) if (a in c and a > 2) else None
        ca1 = c.get(a + 1, 0)
        xa1 = ("x", a + 1) if ca1 else None
        if a == 2 and 3 in c:
            pass
        if a in c and a == 2:
            xa = None
        if not tiene:
            # sin franjas: la cinta queda vacia
            if xa is not None:
                add({xa: 1}, 0, 0)
            if xa1 is not None:
                add({xa1: 1}, ca1, ca1)
            continue
        co = {("n", a, j): 2 * h[j] for j in range(1, t) if ("n", a, j) in var}
        const = 0
        if a == 2:
            # 2 L >= 2 y
            if xa1 is not None:
                co[xa1] = co.get(xa1, 0) + 2
                const = 2 * ca1
        else:
            if xa is not None:
                co[xa] = co.get(xa, 0) - (a - 1)
            if xa1 is not None:
                co[xa1] = co.get(xa1, 0) + (a + 1)
                const = (a + 1) * ca1
            if ("e", a) in var:
                co[("e", a)] = -1
                # x_a + y_a = 2 k + e
                par = {("k", a): 2, ("e", a): 1}
                rhs = 0
                if xa is not None:
                    par[xa] = par.get(xa, 0) - 1
                if xa1 is not None:
                    par[xa1] = par.get(xa1, 0) + 1
                    rhs = ca1
                add(par, rhs, rhs)
        add(co, const, np.inf)
    # una recta de tamano l sin cinta l-1 ni l es imposible: ya lo fuerzan las igualdades
    cost = np.zeros(N)
    if min_franjas:
        for kk, i in var.items():
            if kk[0] == "n":
                cost[i] = kk[1]
    res = milp(c=cost, constraints=LinearConstraint(np.array(rows), lo, hi),
               integrality=np.ones(N), bounds=Bounds(lb, ub), options={"time_limit": tiempo})
    if res.status != 0 or res.x is None:
        return None
    n = {(kk[1], kk[2]): int(round(res.x[i])) for kk, i in var.items()
         if kk[0] == "n" and round(res.x[i]) > 0}
    x = {kk[1]: int(round(res.x[i])) for kk, i in var.items() if kk[0] == "x"}
    return n, x


def construir(orden, c, n, x):
    """Filas de E(orden) a partir de las franjas n y del reparto x. Devuelve lista de conjuntos de extremos."""
    t = len(orden)
    h = [sum(orden[:j]) for j in range(t)]
    W = sum(orden)
    izq = {j: W - h[j] - orden[j] for j in range(1, t)}
    anchos = sorted({a for (a, j) in n}, reverse=True)
    # cinta a: relleno de unidades abajo, luego el contenido
    cinta = {}
    for a in anchos:
        xa = x.get(a, 0) if a > 2 else 0
        ya = c.get(a + 1, 0) - x.get(a + 1, 0)
        cont = secuencia(a, xa, ya)
        L = sum(h[j] * n[(aa, j)] for (aa, j) in n if aa == a)
        assert L >= len(cont), ("cinta corta", a, L, len(cont))
        cinta[a] = [(1,) * a] * (L - len(cont)) + cont
    # sin franjas de ancho a no debe quedar contenido
    for l in c:
        xa = x.get(l, 0)
        if xa and l not in anchos:
            raise AssertionError("recta %d sin cinta" % l)
        if c[l] - xa and (l - 1) not in anchos:
            raise AssertionError("recta %d sin cinta" % l)
    pos = {a: 0 for a in anchos}
    # franjas[j] = lista de (columna izquierda, ancho, filas)
    franjas = {j: [] for j in range(1, t)}
    for j in range(t - 1, 0, -1):  # rango mas alto primero
        col = izq[j]
        for a in anchos:
            for _ in range(n.get((a, j), 0)):
                filas = cinta[a][pos[a]:pos[a] + h[j]]
                pos[a] += h[j]
                franjas[j].append((col, a, filas))
                col += a
        assert col <= izq[j] + orden[j]
        franjas[j].append((col, izq[j] + orden[j] - col, None))  # columnas sueltas
    out = []
    for i in range(t - 1):
        for y in range(h[i], h[i + 1]):
            ends = set()
            for j in range(i + 1, t):
                for col, a, filas in franjas[j]:
                    if filas is None:
                        for u in range(a):
                            ends.add(col + u + 1)
                    else:
                        acc = col
                        for w in filas[y]:
                            acc += w
                            ends.add(acc)
            out.append(ends)
    return out


def cintas(orden, ext_todas, tiempo=20):
    """Certificado por cintas para un orden dado. Devuelve (filas, n, x) o None."""
    c = clases(ext_todas)
    sol = resolver(orden, c, tiempo=tiempo)
    if sol is None:
        return None
    n, x = sol
    filas = construir(orden, c, n, x)
    return filas, n, x


def ordenes_canonicos(rayos):
    """Cada rayo distinto en el primer lugar; el resto creciente o decreciente."""
    vistos = []
    for g in sorted(set(rayos)):
        resto = list(rayos)
        resto.remove(g)
        for rev in (False, True):
            o = (g,) + tuple(sorted(resto, reverse=rev))
            if o not in vistos:
                vistos.append(o)
    return vistos


def buscar(rayos, ext_todas, tiempo=20):
    b = B.b_de(list(ext_todas))
    for o in ordenes_canonicos(rayos):
        if len(o) < 2:
            continue
        r = cintas(o, ext_todas, tiempo=tiempo)
        if r is not None:
            filas, n, x = r
            ok, msg = B.filas_ok(o, filas, b)
            assert ok, (o, msg, n, x)
            return o, filas, n, x
    return None
