"""Enumeracion de ideales puros y prueba de pelado.

Un ideal puro Gamma de grado d queda dado por su conjunto T de monomios de grado d.
todos_T enumera los T cuya clausura tiene funcion de Hilbert h.
pelable dice si Gamma es una pila generalizada en tres ejes:
  existe un eje v y un punto p con a_p <= c_v, donde c_v - 1 es el minimo de v en T;
  la seccion v = 0 tiene la funcion de Hilbert de la contraccion Q/p;
  el resto, trasladado a_p hacia abajo, es pelable para Q - p.
"""
import itertools
import sys
import geom_local  # noqa: F401
import geom


def rango2(ws):
    W = sum(ws)
    num = [0] * (W + 1)
    num[0] += 1
    for w in ws:
        num[W - w] -= 1
    num[W] += len(ws) - 1
    for _ in range(2):
        acc = 0
        out = []
        for c in num:
            acc += c
            out.append(acc)
        num = out
    while len(num) > 1 and num[-1] == 0:
        num.pop()
    return num


def clausura(T):
    S = set()
    for (a, b, c) in T:
        for x in range(a + 1):
            for y in range(b + 1):
                for z in range(c + 1):
                    S.add((x, y, z))
    return S


def todos_T(h, tope=None):
    """Enumera los T con clausura de Hilbert h. Poda por exceso de conteo."""
    d = len(h) - 1
    k = h[d]
    pts = [(x, y, d - x - y) for x in range(d + 1) for y in range(d + 1 - x)]
    sols = []
    cuenta = [0] * (d + 1)
    S = set()
    T = []

    def rec(i0):
        if len(T) == k:
            if cuenta == h:
                sols.append(tuple(T))
            return
        if tope and len(sols) >= tope:
            return
        for i in range(i0, len(pts) - (k - len(T)) + 1):
            a, b, c = pts[i]
            nuevos = []
            ok = True
            for x in range(a + 1):
                for y in range(b + 1):
                    for z in range(c + 1):
                        m = (x, y, z)
                        if m not in S:
                            nuevos.append(m)
            for m in nuevos:
                cuenta[sum(m)] += 1
            for j in range(d + 1):
                if cuenta[j] > h[j]:
                    ok = False
                    break
            if ok:
                S.update(nuevos)
                T.append(pts[i])
                rec(i + 1)
                T.pop()
                S.difference_update(nuevos)
            for m in nuevos:
                cuenta[sum(m)] -= 1

    rec(0)
    return sols


def pelable(g, G, Q=None, traza=None):
    """G: conjunto de monomios (ideal puro). Devuelve una lista de (eje, punto) o None."""
    if Q is None:
        Q = (1 << g.m) - 1
    if not G:
        return [] if g.collinear(Q) else None
    if g.collinear(Q):
        return None
    d = max(sum(m) for m in G)
    T = [m for m in G if sum(m) == d]
    for v in range(3):
        c = min(m[v] for m in T) + 1
        sec = [m for m in G if m[v] == 0]
        hs = [0] * (d + 2)
        for m in sec:
            hs[sum(m)] += 1
        while len(hs) > 1 and hs[-1] == 0:
            hs.pop()
        for p in range(g.m):
            if not (Q >> p & 1) or g.a[p] > c:
                continue
            ws = [g.w(x) for x in g.groups(Q, p)]
            if rango2(ws) != hs:
                continue
            ap = g.a[p]
            G2 = set()
            for m in G:
                if m[v] >= ap:
                    q = list(m)
                    q[v] -= ap
                    G2.add(tuple(q))
            r = pelable(g, G2, Q & ~(1 << p))
            if r is not None:
                return [(v, p)] + r
    return None


if __name__ == "__main__":
    import time
    casos = [
        (4, [], [1, 2, 4, 8]),
        (4, [(0, 1, 2)], [1, 2, 4, 8]),
        (4, [(0, 1, 2)], [8, 4, 2, 1]),
        (4, [(0, 1, 2)], [1, 2, 8, 4]),
        (4, [], [1, 1, 1, 1]),
        (4, [], [2, 2, 2, 2]),
        (4, [], [1, 2, 3, 4]),
    ]
    for m, big, a in casos:
        g = geom.Geo(m, big, a)
        h = geom.hvec_recursivo(g)
        t0 = time.time()
        sols = todos_T(h)
        np_ = 0
        ej = None
        for T in sols:
            if pelable(g, clausura(T)) is None:
                np_ += 1
                ej = T
        print(m, big, a, "h", h, "ideales", len(sols), "no pelables", np_, ej,
              "seg", round(time.time() - t0, 1), flush=True)
