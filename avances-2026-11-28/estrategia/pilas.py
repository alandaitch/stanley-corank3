"""Busqueda de pilas anidadas en un eje (RESULTADO.md, secciones 2-4) con reglas.

Reglas de centro (rc):
  any     cualquier centro.
  desc    siempre un punto de peso maximo entre los restantes.
  desc1   primer centro libre, despues peso maximo.
  asc     siempre un punto de peso minimo.
  fijo    orden de borrado prescrito (parametro orden).
Reglas de grupos (rg):
  any     cualquier orden de los grupos.
  desc    grupos en orden de peso no creciente.
  asc     grupos en orden de peso no decreciente.
Regla de recta final (rf):
  any     cualquier recta final.
  max     el resto final es una recta de masa maxima de N.
  linea   el resto final es una recta completa de N.
"""
import sys
from itertools import permutations

sys.setrecursionlimit(10000)


def composiciones(ws, rg):
    """Ordenes distintos de la lista de pesos ws."""
    if rg == "desc":
        yield tuple(sorted(ws, reverse=True))
        return
    if rg == "asc":
        yield tuple(sorted(ws))
        return
    # permutaciones distintas de un multiconjunto
    cnt = {}
    for w in ws:
        cnt[w] = cnt.get(w, 0) + 1
    keys = sorted(cnt)
    n = len(ws)
    cur = []

    def rec():
        if len(cur) == n:
            yield tuple(cur)
            return
        for k in keys:
            if cnt[k]:
                cnt[k] -= 1
                cur.append(k)
                yield from rec()
                cur.pop()
                cnt[k] += 1
    yield from rec()


class Buscador:
    def __init__(self, g, rc="any", rg="any", rf="any", orden=None, primero=None,
                 limite=None):
        self.g, self.rc, self.rg, self.rf = g, rc, rg, rf
        self.orden = orden
        self.primero = primero
        self.memo = {}
        self.nodos = 0
        self.limite = limite
        if rf == "max":
            K = max(g.w(sum(1 << i for i in L)) for L in g.lines)
            self.K = K
        if rf == "linea":
            self.lineas = set(g.lmask)

    def centros(self, Q, depth):
        g = self.g
        pts = [i for i in range(g.m) if Q >> i & 1]
        if depth == 0 and self.primero is not None:
            return [self.primero]
        rc = self.rc
        if rc == "fijo":
            return [self.orden[depth]]
        if rc == "desc1" and depth == 0:
            return pts
        if rc in ("desc", "desc1"):
            M = max(g.a[i] for i in pts)
            return [i for i in pts if g.a[i] == M]
        if rc == "asc":
            M = min(g.a[i] for i in pts)
            return [i for i in pts if g.a[i] == M]
        return pts

    def ok_ventana(self, lp, prev, a):
        for l in prev:
            if lp <= l <= lp + a:
                return True
        return False

    def ordenes(self, ws, prev, a):
        """Composiciones de ws con todos sus cortes dentro de ventanas de prev."""
        if self.rg != "any":
            comp = next(composiciones(ws, self.rg))
            s = 0
            for w in comp[:-1]:
                s += w
                if prev is not None and not self.ok_ventana(s, prev, a):
                    return
            yield comp
            return
        cnt = {}
        for w in ws:
            cnt[w] = cnt.get(w, 0) + 1
        keys = sorted(cnt, reverse=True)
        n = len(ws)
        cur = []

        def rec(s):
            if len(cur) == n:
                yield tuple(cur)
                return
            for k in keys:
                if cnt[k]:
                    s2 = s + k
                    if len(cur) < n - 1 and prev is not None and not self.ok_ventana(s2, prev, a):
                        continue
                    cnt[k] -= 1
                    cur.append(k)
                    yield from rec(s2)
                    cur.pop()
                    cnt[k] += 1
        yield from rec(0)

    def resolver(self, Q=None, prev=None, depth=0):
        """Devuelve una pila [(centro, composicion)] o None."""
        g = self.g
        if Q is None:
            Q = (1 << g.m) - 1
        key = (Q, prev, depth if self.rc in ("fijo",) else min(depth, 1))
        if key in self.memo:
            return self.memo[key]
        self.nodos += 1
        if self.limite and self.nodos > self.limite:
            raise TimeoutError
        res = None
        for j in self.centros(Q, depth):
            Qn = Q & ~(1 << j)
            fin = g.collinear(Qn)
            if fin and self.rf == "max" and g.w(Qn) != self.K:
                continue
            if fin and self.rf == "linea" and Qn not in self.lineas:
                continue
            ws = [g.w(x) for x in g.groups(Q, j)]
            for comp in self.ordenes(ws, prev, g.a[j]):
                if fin:
                    res = [(j, comp)]
                    break
                cuts = []
                s = 0
                for w in comp[:-1]:
                    s += w
                    cuts.append(s)
                sub = self.resolver(Qn, tuple(cuts), depth + 1)
                if sub is not None:
                    res = [(j, comp)] + sub
                    break
            if res is not None:
                break
        self.memo[key] = res
        return res


def ideal_de_pila(g, pila):
    """Multicomplejo Gamma = union E_s x [c_{s-1}, c_s)."""
    pts = set()
    c = 0
    for j, comp in pila:
        W = sum(comp)
        cuts = []
        s = 0
        for w in comp[:-1]:
            s += w
            cuts.append(s)
        for z in range(c, c + g.a[j]):
            for l in cuts:
                for u in range(W - l):
                    for v in range(l):
                        pts.add((u, v, z))
        c += g.a[j]
    return pts


def verificar_ideal(pts, h):
    """Cierre por divisores, pureza y funcion de Hilbert."""
    S = set(pts)
    d = len(h) - 1
    for (x, y, z) in S:
        for q in ((x - 1, y, z), (x, y - 1, z), (x, y, z - 1)):
            if min(q) >= 0 and q not in S:
                return "no cerrado"
    cnt = [0] * (d + 1)
    for p in S:
        s = sum(p)
        if s > d:
            return "grado alto"
        cnt[s] += 1
        if s < d and not any(q in S for q in ((p[0] + 1, p[1], p[2]), (p[0], p[1] + 1, p[2]), (p[0], p[1], p[2] + 1))):
            return "maximal de grado %d" % s
    if cnt != list(h):
        return "conteo %s != %s" % (cnt, h)
    return "ok"
